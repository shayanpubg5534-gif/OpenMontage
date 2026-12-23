"""HyperFrames-native word-highlight captions: the approved Epoch Ledger look (presets/captions.json, Episode 006).

caption_layer(pages) draws the approved look. caption_layer(pages, style="pilot") draws the 2026-11 pilot look described
below, kept so that earlier pages build as they did. Frames drawn outside HyperFrames: kit/plate_captions.py.

The pilot look:

The pilot burned captions with Remotion's CaptionOverlay in a second full-length pass.
This module renders the *same* design inside the HyperFrames composition instead, so
captions are captured with the scene frames (no extra pass, no re-encode) and each
caption page is its own cache unit for scripts/render.py.

Reproduced from remotion-composer/src/components/CaptionOverlay.tsx:
  * page timing: from = round(start*fps); until = min(next page start, end + 0.7 s)
  * box: centred, bottom offset, radius 12, padding 14px 28px, max-width 80%
  * text: weight 700, line-height 1.4; words inline-block, never broken
  * word state: active = highlight + glow, past = full colour, upcoming = 60 % alpha
  * entrance: spring(damping 18, stiffness 120) on opacity and a 20 px rise
"""
from __future__ import annotations

import json
import math
from pathlib import Path

PRESET = json.loads((Path(__file__).resolve().parent.parent / "presets" / "captions.json").read_text())

STYLE = {  # pilot caption styling (Remotion props in the pilot run); the default look is PRESET
    "font_size": 46,
    "color": "#F8FAFC",
    "highlight": "#f2c66d",
    "background": "rgba(20,33,61,0.82)",
    "font_family": "Inter, system-ui, sans-serif",
    "bottom_offset": 60,
    "max_words_per_page": 6,
}

CSS = """
.ecap{position:absolute;left:0;top:0;width:1920px;height:1080px;display:flex;justify-content:center;align-items:flex-end;pointer-events:none}
.ecap .box{border-radius:12px;padding:14px 28px;max-width:80%;text-align:center;opacity:0}
.ecap .txt{font-weight:700;line-height:1.4;white-space:pre-wrap}
.ecap .w{display:inline-block;white-space:nowrap;text-shadow:0 2px 4px rgba(0,0,0,0.5)}
"""

HELPER_JS = """
// Epoch Ledger captions — Remotion CaptionOverlay parity (seek-safe, per-page tweens)
function ecapSpring(t){const k=120,c=18,w0=Math.sqrt(k),z=c/(2*w0),wd=w0*Math.sqrt(1-z*z);
  return t<=0?0:1-Math.exp(-z*w0*t)*(Math.cos(wd*t)+(z*w0/wd)*Math.sin(wd*t));}
function ecapPage(tl,id,start,dur,pageStartMs,words,color,hl,look){
  if(look)return ecapLook(tl,id,start,dur,pageStartMs,words,color,hl,look);
  const box=document.querySelector('#'+id+' .box'),spans=box.querySelectorAll('.w');
  const o={t:0};
  tl.to(o,{t:dur,duration:dur,ease:'none',onUpdate:()=>{
    const e=ecapSpring(o.t),ms=pageStartMs+o.t*1000;
    box.style.opacity=e; box.style.transform='translateY('+(20*(1-e))+'px)';
    words.forEach((w,i)=>{const s=spans[i],act=w[0]<=ms&&w[1]>ms,past=w[1]<=ms;
      s.style.color=act?hl:(past?color:color+'99');
      s.style.textShadow=act?'0 0 20px '+hl+'66, 0 2px 4px rgba(0,0,0,0.5)':'0 2px 4px rgba(0,0,0,0.5)';});
  }},start);
}
// the approved look: words in three colours, a gold underline that grows, fades only beside silences (look.fi, look.fo)
function ecapLook(tl,id,start,dur,pageStartMs,words,spoken,hl,look){
  const box=document.querySelector('#'+id+' .box'),spans=box.querySelectorAll('.w'),lines=box.querySelectorAll('.u');
  const o={t:0};
  tl.to(o,{t:dur,duration:dur,ease:'none',onUpdate:()=>{
    const ms=pageStartMs+o.t*1000;
    box.style.opacity=Math.max(0,Math.min(1,look.fi?o.t/look.fi:1,look.fo?(dur-o.t)/look.fo:1));
    words.forEach((w,i)=>{const act=w[0]<=ms&&w[1]>ms,past=w[1]<=ms,u=Math.min(1,(ms-w[0])/Math.max(1,w[1]-w[0])/look.grow);
      spans[i].style.color=act?hl:(past?spoken:look.next);
      lines[i].style.opacity=act?look.uo:0; lines[i].style.transform='scaleX('+(act?1-Math.pow(1-u,3):0)+')';});
  }},start);
}
"""


def _esc(s: str) -> str:
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def _rgba(h: str, a: float) -> str:
    return "rgba(%d,%d,%d,%g)" % (int(h[1:3], 16), int(h[3:5], 16), int(h[5:7], 16), a)


def _preset_css() -> str:
    f, c, b, u, sh, pl = (PRESET[k] for k in ("font", "color", "plate", "underline", "shadow", "place"))
    up = PRESET["css"]["text_up_px"]
    return (f".ecap{{box-sizing:border-box;position:absolute;left:0;top:0;width:1920px;height:1080px;display:flex;justify-content:center;"
            f"align-items:flex-end;pointer-events:none;padding-bottom:{pl['bottom']}px}}"
            f".ecap .box{{box-sizing:border-box;max-width:{pl['max_width'] + 2 * b['pad_x']}px;padding:{b['pad_y'] - up}px {b['pad_x']}px "
            f"{b['pad_y'] + b['extra_bottom'] + up}px;text-align:center;opacity:0;border-radius:{b['radius']}px;"
            f"background:{_rgba(b['fill'], b['opacity'])};outline:{b['hairline_width']}px solid {_rgba(b['hairline'], b['hairline_opacity'])};"
            f"outline-offset:-{b['hairline_width']}px;box-shadow:0 {sh['dy']}px {2 * sh['blur']}px rgba(0,0,0,{sh['opacity']})}}"
            f".ecap .txt{{font-family:{f['family']},system-ui,sans-serif;font-weight:{f['weight']};font-size:{f['size']}px;"
            f"line-height:{PRESET['css']['line_px']}px;white-space:pre-wrap;color:{c['next']}}}"
            f".ecap .w{{position:relative;display:inline-block;white-space:nowrap}}"
            f".ecap .u{{position:absolute;left:0;right:0;bottom:{PRESET['css']['underline_bottom_px']}px;height:{u['height']}px;border-radius:2px;"
            f"background:{c['current']};transform-origin:0 50%;opacity:0}}")


def caption_layer(pages: list[dict], fps: int = 30, style: dict | str | None = None, track_index: int = 20,
                  id_prefix: str = "cap") -> tuple[str, str, str]:
    """Return (css, html, js) for a caption layer.

    pages: [{"words": [{"word", "start", "end"}, ...]}, ...] — one entry per caption page
    (e.g. artifacts/caption_phrases.json). Each page's JS sits in a /*scene:<id>*/ region
    so render.py caches captions per page.
    style: None for the approved look; "pilot" or a dict of STYLE overrides for the pilot look.
    """
    pilot = style is not None
    st = {**STYLE, **(style if isinstance(style, dict) else {})}
    css = CSS + (f".ecap{{padding-bottom:{st['bottom_offset']}px}}"
                 f".ecap .box{{background:{st['background']}}}"
                 f".ecap .txt{{font-size:{st['font_size']}px;font-family:{st['font_family']}}}") if pilot else _preset_css()
    col, tm = PRESET["color"], PRESET["time"]
    html, js, spans_at = [], [HELPER_JS], []
    for i, page in enumerate(pages):                                          # when each page is on screen
        words = page["words"]
        start_ms = int(words[0]["start"] * 1000)
        end_ms = int(words[-1]["end"] * 1000)
        next_ms = int(pages[i + 1]["words"][0]["start"] * 1000) if i + 1 < len(pages) else math.inf
        from_f = round(start_ms / 1000 * fps)
        dur_f = max(1, round((min(next_ms, end_ms + 700) - start_ms) / 1000 * fps))
        spans_at.append((start_ms, from_f / fps, dur_f / fps))
    for i, page in enumerate(pages):
        words = page["words"]
        start_ms, start, dur = spans_at[i]
        cid = f"{id_prefix}{i:03d}"
        data = json.dumps([[int(w["start"] * 1000), int(w["end"] * 1000)] for w in words])
        if pilot:
            spans = " ".join(f'<span class="w" style="color:{st["color"]}99">{_esc(w["word"])}</span>' for w in words)
            call = f"ecapPage(tl,'{cid}',{start:.4f},{dur:.4f},{start_ms},{data},'{st['color']}','{st['highlight']}');"
        else:
            spans = " ".join(f'<span class="w">{_esc(w["word"])}<span class="u"></span></span>' for w in words)
            quiet = tm["fade_only_beside_silence_over"]
            before = i == 0 or start - (spans_at[i - 1][1] + spans_at[i - 1][2]) > quiet
            after = i + 1 == len(pages) or spans_at[i + 1][1] - (start + dur) > quiet
            opt = json.dumps({"next": col["next"], "grow": PRESET["underline"]["grows_in"],
                              "uo": PRESET["underline"]["opacity"], "fi": tm["fade"] if before else 0, "fo": tm["fade"] if after else 0})
            call = f"ecapPage(tl,'{cid}',{start:.4f},{dur:.4f},{start_ms},{data},'{col['spoken']}','{col['current']}',{opt});"
        html.append(f'<div id="{cid}" class="clip ecap" data-start="{start:.4f}" data-duration="{dur:.4f}" '
                    f'data-track-index="{track_index}"><div class="box"><span class="txt">{spans}</span></div></div>')
        js.append(f"/*scene:{cid}*/{call}/*/scene:{cid}*/")
    return css, "\n".join(html), "\n".join(js)
