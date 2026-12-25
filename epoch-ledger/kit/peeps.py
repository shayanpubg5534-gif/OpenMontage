"""Epoch Ledger production character layer (build side): Open Peeps 2.5D people with locked identities.

Promoted under PRODUCTION_AUDIT.md action A1 from the approved foundations: the P8 decoder and composer
(charlab/p8/peeps_compose.py, the artist's own parts), P12 identities and wardrobe-by-role with continuity validation
(charlab/p12/cast.py), P10 switchable faces, blinks and the cut-out rig (charlab/p10). The page side is kit/peeps.js.

    from kit import peeps
    cast = peeps.Cast(BODIES, IDENTITIES)        # the episode's people; raises if a variant breaks continuity
    js = cast.add_js("dale99", "pose/standing/shirt-3", host="#q01a .stage", x=820, y=900, height=520,
                     faces=[[t0, "Calm"], [t1, "Concerned"]], blinks=peeps.blinks(1, t0, t1), nods=[[t2, .5]])

BODIES maps an artist body to its fill indices by garment role (from `charlab/p10/wardrobe2.mjs --probe`):
    {"pose/standing/shirt-3": {0: "skin", 1: "shoes", 2: "top"}, ...}       roles: skin, keep, or any wardrobe role
IDENTITIES: {cid: {head: {HEAD, FACIAL HAIR, ACCESORIES}, skin, hair, wardrobe: {role: hex}, bodies: [...], who, garments,
             gear?: {hat: {fill}, vest: {over: <top colour>, fill}}}}   occupational safety gear, drawn by kit/peeps.js
An identity may only wear bodies that depict the SAME garments (a hoodie stays a hoodie); each is recoloured from the
identity by role, never by hand, so a person cannot drift between shots. The artwork is never distorted.

No silent substitution: if the Open Peeps source (restore_assets.py register) is missing, this raises and names the
restore command; nothing falls back to the legacy custom rigs (kit/characters.py, rig v3/v4). Original implementation.
"""
from __future__ import annotations

import json
import random
import re
import sys
from pathlib import Path

KIT = Path(__file__).resolve().parent
EL = KIT.parent
REPO = EL.parent
sys.path.insert(0, str(EL / "charlab" / "p8"))

FIG = REPO / ".runtime" / "charlab" / "p8" / "src" / "open-peeps.fig"
RIGS = EL / "charlab" / "p10" / "rigs"
INK, PAPER = "#1e1b19", "#efe8dc"
FACES = ["Calm", "Smile", "Serious", "Concerned", "Tired", "Awe", "Eyes Closed"]


class MissingAsset(RuntimeError):
    pass


def composer():
    if not FIG.exists():
        raise MissingAsset(f"Open Peeps source missing: {FIG}. Run: python3 epoch-ledger/scripts/restore_assets.py "
                           "(never substitute the legacy custom rigs)")
    import peeps_compose as PC  # noqa: E402  (charlab/p8)
    return PC.Composer(str(FIG))


def group_span(txt: str, gid: str):
    i = txt.find('<g id="%s"' % gid)
    if i < 0:
        return None
    depth = 0
    for m in re.finditer(r"<g[ >]|</g>", txt[i:]):
        depth += 1 if m.group(0) != "</g>" else -1
        if depth == 0:
            return i, i + m.end()
    return None


def kind(body: str) -> str:
    return "standing" if body.startswith("pose/standing") else "sitting" if body.startswith("pose/sitting") else "bust"


def blinks(seed: int, t0: float, t1: float) -> list[list[float]]:
    """natural blink times (P10): every 2.2–5.5 s, sometimes a double blink"""
    rnd = random.Random(seed)
    t, out = t0 + rnd.uniform(0.6, 1.8), []
    while t < t1 - 0.3:
        d = rnd.choice((0.10, 0.12, 0.13))
        out.append([round(t, 3), round(t + d, 3)])
        if rnd.random() < 0.18:
            out.append([round(t + d + 0.18, 3), round(t + d + 0.28, 3)])
        t += rnd.uniform(2.2, 5.5)
    return out


class Cast:
    def __init__(self, bodies: dict, identities: dict, used_before: set[str] | None = None, C=None):
        self.B, self.I, self.C = bodies, identities, C or composer()
        self.used_before = used_before or set()
        bad = {k: v for k, v in self.validate().items() if v}
        if bad:
            raise ValueError("cast continuity: " + json.dumps(bad, indent=1))

    # ── composition ──────────────────────────────────────────────────────────────────────────────────────────────
    def palette(self, ident: dict) -> dict:
        return {"ink": INK, "paper": PAPER, "skin": ident["skin"], "hair": ident["hair"], "cloth": ident.get("props", "#e4d9c6")}

    def dress(self, svg: str, body: str, ident: dict) -> str:
        a, b = group_span(svg, "BODY")
        seg, roles, parts, last = svg[a:b], self.B[body], [], 0
        for k, m in enumerate(re.finditer(r"<path [^>]*>", seg)):
            role = roles.get(k)
            col = ident["skin"] if role == "skin" else ident["wardrobe"].get(role) if role not in (None, "keep") else None
            tag = m.group(0) if not col else re.sub(r'fill="#[0-9a-fA-F]{6}"', 'fill="%s"' % col, m.group(0))
            parts.append(seg[last:m.start()] + tag)
            last = m.end()
        return svg[:a] + "".join(parts) + seg[last:] + svg[b:]

    def svg(self, cid: str, body: str, faces: list[str] | None = None, pad: float = 600.0) -> str:
        """the identity in this body; with several faces, FACE holds one switchable group per expression (P10)"""
        ident = self.I[cid]
        if body not in ident["bodies"]:
            raise ValueError(f"{cid} may not wear {body} (allowed: {ident['bodies']})")
        faces = faces or ["Calm"]
        parts = {**ident["head"], "BODY": body}
        one = lambda f: self.dress(self.C.svg(kind(body), {**parts, "FACE": "face/" + f}, self.palette(ident), pad=pad), body, ident)
        svg = one(faces[0])
        if len(faces) == 1:
            return svg
        a, b = group_span(svg, "FACE")
        stack = []
        for k, f in enumerate(faces):
            s = one(f)
            fa, fb = group_span(s, "FACE")
            stack.append(s[fa:fb].replace('<g id="FACE"', '<g data-face="%s" style="display:%s"' % (f, "inline" if k == 0 else "none"), 1))
        return svg[:a] + '<g id="FACE">' + "".join(stack) + "</g>" + svg[b:]

    # ── continuity (P12 rules) ───────────────────────────────────────────────────────────────────────────────────
    def check_variant(self, svg: str, cid: str, body: str) -> list[str]:
        ident, errs = self.I[cid], []
        for slot, sym in ident["head"].items():
            if sym.endswith("* None"):
                continue
            if sym in self.used_before:
                errs.append(f"{cid}: {sym} was used by an earlier cast")
            if 'data-symbol="%s"' % sym not in svg:
                errs.append(f"{cid}/{body}: {slot} is not {sym}")
        a, b = group_span(svg, "BODY")
        ps = list(re.finditer(r"<path [^>]*>", svg[a:b]))
        for k, role in self.B[body].items():
            if role == "keep" or k >= len(ps):
                if k >= len(ps):
                    errs.append(f"{cid}/{body}: role map index {k} out of range")
                continue
            want = ident["skin"] if role == "skin" else ident["wardrobe"].get(role)
            if role != "skin" and want is None:
                errs.append(f"{cid}/{body}: identity has no colour for role {role}")
                continue
            got = re.search(r'fill="(#[0-9a-fA-F]{6})"', ps[k].group(0)).group(1).lower()
            if got != want.lower():
                errs.append(f"{cid}/{body}: {role} is {got}, identity says {want}")
        h = group_span(svg, "HEAD")
        if h and ident["hair"].lower() not in svg[h[0]:h[1]].lower():
            errs.append(f"{cid}/{body}: hair colour differs from {ident['hair']}")
        return errs

    def validate(self) -> dict:
        rep = {}
        for cid, ident in self.I.items():
            for body in ident["bodies"]:
                if body not in self.B:
                    rep[f"{cid}:{body}"] = [f"{body} has no role map"]
                    continue
                rep[f"{cid}:{body}"] = self.check_variant(self.svg(cid, body), cid, body)
        return rep

    # ── scene spec for kit/peeps.js ──────────────────────────────────────────────────────────────────────────────
    def rig(self, name: str, disc_role: str | None, cid: str) -> list[dict]:
        spec = json.loads((RIGS / f"{name}.json").read_text())["pieces"]
        for p in spec:
            if not p.get("disc"):
                continue
            if disc_role:
                p["disc"]["fill"] = self.I[cid]["wardrobe"].get(disc_role) or self.I[cid]["skin"]
            elif p["disc"].get("fill") == "skin":            # a bare joint (elbow below a short sleeve)
                p["disc"]["fill"] = self.I[cid]["skin"]
        return spec

    def spec(self, cid: str, body: str, *, host: str, x: float, y: float, height: float, faces=None, rig: str | None = None,
             disc_role: str | None = None, **motion) -> dict:
        faces = faces or [[0, "Calm"]]
        names = list(dict.fromkeys([f for _, f in faces] + ["Eyes Closed"]))
        gear = motion.pop("gear", self.I[cid].get("gear"))      # the identity's occupational gear unless the shot says otherwise
        out = {"svg": self.svg(cid, body, names), "host": host, "x": x, "y": y, "height": height, "faces": faces, **motion}
        if gear:
            out["gear"] = {k: v for k, v in gear.items() if v}
        if rig:
            if body.rsplit("/", 1)[-1] != rig:
                raise ValueError(f"rig {rig} was cut for its own pose, not {body}")
            out["rig"] = self.rig(rig, disc_role, cid)
        return out

    def add_js(self, sid: str, cid: str, body: str, **kw) -> str:
        """JS for a scene: register character instance `sid` (unique per shot) with the page runtime"""
        return "Peeps.add(%s, %s);" % (json.dumps(sid), json.dumps(self.spec(cid, body, **kw), separators=(",", ":")))
