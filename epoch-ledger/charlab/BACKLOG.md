# Character development backlog (known limitations, kept for later milestones)

Recorded at the M3 motion milestone. Nothing here was worked on in M3 except where noted; no static appearance pass
was started.

## Appearance (from M2.3c, deferred)
| Item | Current state | Direction for later |
|---|---|---|
| **Hairstyles: not a permanent restriction** | The procedural generator (`stylise.py`) makes short, groomed, side-parted and pulled-back styles well (a shell over the scalp with clumps, a solid edge, an optional ponytail). It cannot yet make loose, long or layered hair: fringes, hair falling past the shoulders, curls, buns or asymmetric volume. Female characters are **not** limited to pulled-back hair as a rule; it is just what is available today | (1) Extend the generator with free-hanging lock sheets (cards with thickness) for shoulder-length and long hair, plus fringe pieces; (2) or a small set of hand-shaped hair meshes per recurring cast member, modelled once in free Blender, then skinned, expression-keyed and shaded by the existing pipeline; (3) long hair in motion needs hair bones or a cheap spring layer (see Motion) |
| Ponytail in motion | Rigid to the head bone | A two- or three-bone spring chain, or the spring layer used for the bag swing |
| **Mouth and teeth** | Stock teeth texture reads grey; open-mouth shapes (surprise) look tense; lips are the weakest feature | Flat-palette teeth and tongue treatment; tune the mouth-open target per character; add a few designed mouth shapes |
| **Hair rendering** | Highlight band can read slightly glossy on Nadia; colour zones are hard-edged | Matte highlight shapes; softer zone edges |
| **Facial lighting** | Hard key light gives one big shadow across the face in three-quarter views | Per-shot face fill, or a face-specific shadow threshold; decide in look development, not in motion |
| Clothing variety | One professional outfit per gender in the CC0 pack | More garments from CC0 sources or simple modelled garments |

## Motion (found during M3; see `P2_M3_REPORT.md`)
| Item | State | Direction |
|---|---|---|
| Mocap coverage | CMU has one usable sit, a few walks with stops and turns, and conversation clips with large gestures | Add clips as needed; gestures are mostly authored with arm IK for restraint |
| Turning in place | Not demonstrated; walking turns rely on the mocap clip | Procedural step-turn or a turn clip, with the foot pinning layer |
| Walk → sit in one move | Demonstrated from standing near the chair; a long walk ending exactly at a chair is not automated | Path planning that ends on the sit clip's start pose |
| Wrist and finger data | CMU has no fingers and poor wrists; fingers are posed by the compiler and wrists are eased toward the rest stance | Hand IK and finger poses are fine for documentary gestures; fine manipulation needs authored poses per prop |
| Skirt and thighs | Fixed for sitting with `cloth_follow_legs` (skirt weights follow the thighs below the hips) | Check other garments (long coats, wide trousers) when they are added |
| Lip sync | Not part of this milestone | Viseme shapes exist in MakeHuman; drive them from the narration timing later |

## M4 findings (motion quality and environments)
| Item | State | Direction |
|---|---|---|
| Mocap pops (CMU 18_08 jumps the whole upper body at 6.7 s) and jitter | **Fixed** at clip preparation: outlier frames repaired, light 5-tap smoothing | Keep the smoothness analysis (`window.analyze()`) as a gate for new clips |
| Seated mocap 114_05 slouches (reclined, legs out) | Not used for professional seated characters; the upright seated hold of 113_15 is used instead | Find or capture an upright seated idle with subtle life |
| Restrained arms looked robotic (snapped toward one stance) | **Changed**: restraint now eases toward the clip's own slow posture | Authored gesture library per character (beat, frame, point, enumerate) |
| Reach onsets made the elbow jump | **Fixed**: IK weight blending, bend-plane-preserving pole | — |
| Feet: plant snaps, shuffling | **Fixed**: 0.2 s ramps, 3.5 cm leash | — |
| Walk-to-chair | Works by chaining walk → stop → sit backwards from the chair anchor (`place: "next"`); not phase-matched | Phase-matched chaining for 'next' placement |
| Environment props are box-built | Readable and consistent with the editorial look, but simple | Bevels and a few hand-shaped hero props (chairs, lamp) per set |
| Depth of field | **Done in M5** (editorial look: depth-based 16-tap DOF per camera key) | — |

## M5 findings (look, characters, narration-driven sequence)
| Item | State | Direction |
|---|---|---|
| Characters read as game NPCs | **Improved** (D redesign: smaller skull, longer neck, larger eyes, refined nose and mouth, flatter skin, editorial shading) but still the main gap | The MakeHuman base topology and stock clothes/hair cap the result. Premium hero characters need an artist pass: sculpted head (Blender Human Base Meshes, CC0, is a good start), modelled hair cards, tailored clothes with folds, hand-painted textures. Keep the rig and motion stack; replace meshes |
| Base mesh alternative (Blender Human Base Meshes v1.4.1, CC0) | Evaluated: better head/neck design, but bare sculpt bases (no clothes, hair, rig compatibility, expressions); cartoon-sized eyes | Use as a sculpt start for an artist pass, not as a drop-in |
| Head looked stuck / mechanically locked on the other person | **Fixed**: gaze shares head 72%, neck and spine take part, seeded micro-motion and short aversions, head stabilised toward upright | Per-character gaze personality (frequency of aversion) |
| Lip sync | **New**: only for a character's own spoken line (`speech` track); Kokoro voice + Whisper timing + letter-to-viseme with loudness | Phoneme-level alignment (e.g. a G2P pass) for crisper consonants; teeth read flat grey, mouth interior needs a dark cavity |
| Hands | Mocap hand poses plus IK contact; fingers stiff and thick | Hand mesh refinement and a richer gesture library |
| Clothing | Stock MakeHuman proxies with editorial ink; folds painted only by shading | Modelled garments with sculpted fold geometry |
| Bakery set | **Rebuilt** to read as a bakery (display case, breads, rack, oven, till, chalkboard, baskets, sacks, pendants, tiles, ceiling) | Hand-shaped hero props; food materials with subtle gradients |
| Lights above a closed ceiling | A ceiling slab darkened the room even with `castShadow=false`; the ceiling is now an unlit plane | Find the stage's shadow path for env meshes |
| 2D/3D style match | 2D scenes use the same paper, ink and palette as the 3D sets | A shared token file for both |

## M5 review (producer, 2026-11-26): characters rejected as an artistic standard
M5 is conditionally accepted as an experimental technical baseline only. Next gate: static artistic comparison, no
animation renders. Character problems named in the review (all open):
| Problem | Note |
|---|---|
| Helmet-like hair | Stock MakeHuman proxies and our procedural hair are shells, not designed hairstyles |
| Artificial skin and facial shading; flat, game-like lighting | Two-band shading on a generic mesh; no designed light on faces |
| Lifeless expressions (eyes, brows, cheeks, jaw) | Only 16 MakeHuman units; no cheek or jaw-driven deformation, no designed expression set |
| Thick, unnatural hands | Stock MakeHuman hand topology |
| Poor clothing geometry and materials | Stock proxies, no modelled folds |
| Limited individuality | Both characters come from the same generic base |
| Unconvincing mouths and teeth | Flat teeth, no mouth cavity |
| **Female neck: too large, pasted-on head** | Made worse by the D redesign (`measure-neck-height-incr` 0.6–0.7 lengthened it). Head, neck, jaw and shoulder integration is a mesh-design problem |
| Documentary elements to plan | Chart typography and hierarchy, financial-model-driven data (one model file per story, illustrative figures labelled), environment detail, original sound effects, render-performance bottleneck (Standard close-ups at ~5 s/frame) |

## Artistic-direction gate (static comparison, 2026-11-26) — see `P2_ARTGATE_REPORT.md`
| Item | State | Direction |
|---|---|---|
| Character foundation | Only professionally designed characters (Blender Studio, CC-BY) reach the brief; none form a consistent, customizable adult cast | Human character artist for a small stylized adult cast on Snow's construction template |
| Blender-to-runtime conversion | Naive glTF export breaks (modifiers, shaders, rig drivers) | Automated bake/convert step, proved on Snow first |
| Native Blender rendering on CPU | Cycles 10–30 s per character frame; EEVEE 59–186 s (software GL) | Only with a GPU or more cores |
| Environments vs. premium characters | Primitive-built sets look simple next to professional characters | Upgrade sets to modelled props and materials |
| Code-drawn 2D | Coherent but below premium (hands, bodies, hair) | Not the final style without an illustrator |
| CharMorph | Realistic bases; hair broken headless; Vitruvian blocked by Git LFS | Not for this brief |

## Producer decision after the artistic-direction gate (option D, hybrid)
- Snow is the reference for craft, anatomy, expressiveness, hair and shading. Rain to be investigated as a mature adult
  professional (no unjustified proportion changes; the M5 neck mistake is not to be repeated).
- Victoria, Ellie, Rex unsuitable as the standard cast; Einar too realistic to mix with Snow. CharMorph and code-drawn 2D
  stay experimental alternatives; M5 stays an experimental technical baseline.
- No artist hire, purchases or subscriptions at this stage; automated character development continues.
- **Environment upgrade (recorded separately, not this milestone):** the bank set looks too simple beside professionally
  designed characters; sets need modelled props, real materials and designed light to the same standard.
- Production direction stays a narration-driven hybrid: professional 3D characters only when they serve the story,
  cinematic 3D environments and object visualisations, advanced financial charts and diagrams, documents, maps,
  timelines and editorial illustration. Target: 2–3 quality documentaries per week.

## Conversion feasibility (Snow) — see `P2_CONVERT_REPORT.md`
| Item | State | Direction |
|---|---|---|
| Blender → runtime conversion | **Works** (geometry, skeleton, weights, 21 face morphs from his own rig, baked materials, clips) | Adopt as the experimental ingestion path |
| Eyes | Glassier than the original (no cornea refraction or placed highlight) | Runtime eye shader |
| Skin | No subsurface scattering in the runtime | Wrap-lighting term |
| Texture memory | ~350 MB GPU for one character | Half-resolution tiles / LOD |
| Gestures | Mocap 'talk' too theatrical; IK palm orientation wrong in the test | Calm conversational gesture library, palm presets |
| HyperFrames | Same loader path, not yet rendered through render.py | One render.py run after approval |
| Rain | Not adaptable to a mature adult without re-sculpting | Artist work or a different character |
| Cast | Only one suitable professional character (Snow) | Mikassa/Victor (login) or artist-designed characters, ingested by the converter |


## P3 — professional character runtime and cinematic integration — see `../P3_REPORT.md`
| Item | State | Direction |
|---|---|---|
| Snow's proportions | 5.9 heads tall, shoulders 1.25 head heights, eyes 27% of head width: inherent in the design (camera adds 7%) | **Technical test character only**; not a cast member |
| Rain | Young by design | Younger roles only |
| Adult cast | None meets the requirements (`CAST.md`) | **Your decision:** one month of Blender Studio membership (Mikassa, Victor, Storm; CC-BY) and/or a commissioned artist |
| Skin | Wrap + scatter approximation; tone matches native | Real SSS only with a heavier renderer |
| Eyes | Iris colour, pupil size, dark interior and catch-light now match the native | Cornea refraction is still approximated |
| Hair / shirt | Slightly darker than native | Per-character material tuning |
| Texture memory | 1024 px tiles: 84 MiB GPU vs 336, no visible close-up loss (PSNR 50 dB) | Use half resolution by default for converted characters |
| Gestures | Library of 11 presets; palms correct; seated rest hands; mocap sit clip still drives the torso | More seated clips; gesture variety per character |
| Cinematic set | CC0 PBR textures, detail, motivated light; about 2× the editorial render cost | Apply to the bakery set; textured books, real chairs |
| Window view | Painted plate, softened | A 3D street or photographic plate |

## P4 — mature standard, cinematic quality, CPU optimisation — see `../P4_REPORT.md`
| Item | State | Direction |
|---|---|---|
| HyperFrames cold starts | The local planner splits renders into chunks of about 10 frames, each a new page (GLB, textures, about 14 s of shader compile); this dominates cinematic render time | Single-session 3D shot renderer, composited in HyperFrames as a video layer (needs approval) |
| Balanced speed | 0.62–1.44 s per 1080p frame single-session (target 3–5 min per 10 s met only for locked-off wide shots) | GPU or many-core machine; locked-off or slow-move cinematography |
| Anchor switches on moving cameras | Small edge steps every 4–6 frames | Cross-fade between anchors, or a finer tolerance on edge-heavy shots |
| Balanced shadows | PCF (harder than VSM) | Soft PCF filter in the composed map |
| P4 look cost | +0.2–0.4 s per frame in Balanced (extra lights, bevels, street) | Move the rim and face key onto character-only lighting |
| Furniture | Bevelled boxes; books and chairs still simple | Modelled props (CC0 or commissioned) |
| Cast | No adult meets the standard; Mikassa is the closest (paid membership needed to measure) | Your decision: one month of membership and/or an artist commission |

## P5 — continuous-session rendering and mature cast research — see `../P5_REPORT.md`
| Item | State | Direction |
|---|---|---|
| Cinematic shot rendering | Continuous session: 9.96 s cold end-to-end in 505.5 s (8.4 min); warm re-render 1.6 s; resume frame-identical | GPU or many-core host for the 3–5 min target; locked-off and slow moves where the story allows |
| Per-frame render cost | 1.19 s per frame Balanced (SwiftShader) dominates | Hardware; fewer anchor rebuilds; lighter character shaders |
| Revision granularity | Per demo (shot) file | One demo per shot in documentaries; per-camera-cut ranges later if needed |
| Mature cast | No free or automatic route reaches the approved aesthetic; proportions solvable (CharMorph bases 7.4–7.9 heads) | Your decision: Mikassa (membership) and/or an artist-made stylised style kit on a parametric base |
| Einar | 6.98 heads; realistic; costume and prosthetic arm | Only with sculpting and wardrobe work |
| CharMorph bases | Exports unrigged; particle hair broken | Re-verify Rigify face-rig generation if pursued |

## P6 — permanent documentary animation standard (narration is not dialogue)
| Item | State | Direction |
|---|---|---|
| Narrator lip sync | Forbidden by standard; never existed in code (mouth tracks only from explicit `speech` / `say()`); now documented and test-guarded | Keep |
| Scripted dialogue lip sync | Retained, opt-in per line with an assigned voice, off by default | Use only where the script gives a character a line |
| Acting in narrated scenes | Breathing, blinks, gaze, expressions and gesture presets exist (elmotion, perflib) | More environmental interactions (handling documents, tools) and listening/reacting presets; no animation tests run in P6 |

## P6 — mature stylised character prototype — see `../P6_REPORT.md`
| Item | State | Direction |
|---|---|---|
| Proportions and maturity | Measured pass for A/B/C: 7.41 / 7.51 / 7.74 heads, shoulders 1.50 / 1.53 / 1.59 hh, eyes 17–19% | Keep Reom plus the measured morph recipe as the base |
| Premium stylised look | **Not reached:** undesigned smooth forms, helmet-like hair, ribbon brows, plain eyes, plastic skin | Artist-made style kit on this base (your decision) |
| Wardrobe | Procedural shirt, collar, tie, trousers, belt and shoes, separate reusable meshes; padded sleeve heads, generic folds | Tailored garment meshes or cloth sim on cut patterns |
| Rig and face | Rigify weights and joints and 51 facial blendshapes present; only static LBS posing tested | Rigify profile for `convert_char.py`; map the blendshapes to our expression and viseme units (lip sync off by default) |
| Runtime | Static GLB, 252k triangles, in the P4 bank set | Skinned conversion after appearance approval |
| Female and other identities | Antonia (CC-BY 3.0) on the same system; not built | After the style kit |

## P7 — professional character asset research — see `../P7_ASSET_RESEARCH.md`
| Item | State | Direction |
|---|---|---|
| Existing systems | None verified to meet the premium stylised standard out of the box; CC5 + ActorMIXER is the only complete system that plausibly can | Your decision: a CC5 trial look test on a Windows PC, or the Reom style kit |
| Preview inspection | Vendor hosts are blocked from this environment; previews not viewed by me | Review the links, or allow the hosts so they can be compared |
| Licence open points | Reallusion: confirm that real-time (three.js) rendering for video is covered. Daz: interactive licence risk. AutoCharacters: inconsistent licence fields | Confirm in writing before any purchase |

## P7b — Android + Linux automation, affordable assets, 2D vs 3D — see `../P7B_AUTOMATION_AND_AFFORDABLE_ASSETS.md`
| Item | State | Direction |
|---|---|---|
| CC5 | Windows-only GUI; Python runs inside the GUI; headless reported crashing | Withdrawn under the phone + Linux constraint |
| Affordable 3D cast | None verified as a consistent premium 6–10 cast; Lab3 Studio is the candidate | Screenshots from your phone before any decision |
| 2.5D / hybrid | 3.6× faster than 3D (measured); already automated; limited by artwork source | Proposed P8 direction (your decision) |

## P8 — free assets, 2.5D vs 3D — see `../P8_REPORT.md`
| Item | State | Direction |
|---|---|---|
| Open Peeps 2.5D | Six-adult cast, consistent style, in the real bank set (still) | Animation test after approval: blink and face swaps, head motion, breathing, pose-swap gestures, plate parallax |
| Wardrobe gap | Casual contemporary only; no suits or period dress | New parts in the Open Peeps style (decision) |
| Limb motion | Arms and legs drawn into poses | Cut-out limbs (new art) if bending gestures are needed |
| Fab businessman | MPFB/MakeHuman look (M5-rejected family); rig and face bones work | Not pursued as cast; 3D kept for sets and props |
| Runtime prop rotation | `rot` had no visible effect on the static GLB prop | Investigate in `runtime.js` (worked around by baking facing) |

## P9 — 2.5D animation test in the bank — see `../P9_REPORT.md`
| Item | State | Direction |
|---|---|---|
| Front-only art | Cameras must stay in front; no reverse, over-the-shoulder or turning shots | Three-quarter (and profile) views in the Open Peeps style (needs new art; decision) |
| Limb motion | Cut-out arm works up to about 5°, then an elbow seam shows | Separate arm and hand parts for real gestures (new art) |
| Pose changes | Hidden by cuts; the banker keeps one pose because other blazer poses change the legs | Compatible pose sets per character (new art) |
| Formal wardrobe | Suit trousers and shoes by recolouring; collar and tie added by us; the investor's ink trousers cannot be recoloured; banker shirt opening set by hand | Formal and period wardrobe parts (new art) |
| Integration | Painted shading; characters do not receive set shadows (window frame); no haze on the far character | Projected shadow mask from the depth pass; distance haze |
| Shot 1 framing | Client small and partly behind the desk; foreground plant reads as a green smear | Different foreground element or framing |
| Render cost | 21.5 min for 17 s (4 vCPU); the 3D plate is 53% | Static or illustrated plates for dialogue-free beats; parallel shots |
| Fab businessman | **Archived as an evaluated alternative** | Not pursued; raw files stay in `.runtime/` only |

## P10 — fast 2.5D path and character improvements — see `../P10_REPORT.md`
| Item | State | Direction |
|---|---|---|
| Render cost | 9.2 min per finished minute (video), 15.1 with narration, captions and graphics; P9 was 76 | Cache plates across episodes per set and camera; 2D camera only where it suffices |
| Memory | 6.5 GB peak with 4 workers | 2 workers on smaller machines (≈3.2 GB, about 30% slower) |
| Views | Three-quarter only (mirrorable); no profile, back or front | New art (decision) |
| Limbs | Elbow and wrist rigs on two poses; no shoulder rotation; rigs placed by hand per pose | Art drawn in separate parts (decision); a small rig library for the poses we use |
| Pose continuity | One pose per character per film (raised hand carries into the close-up) | Compatible pose sets; cut on a pose change |
| Parallax | Subtle by design (2D camera on a still) | Moving 3D plate only for shots that need it (P5/P9 path) |
| Wardrobe | Ink-drawn trousers stay black; ties are ours; no period dress | New parts in the Open Peeps style (decision) |
| Lighting | Painted, fixed per shot; no set shadows on characters | Shadow mask from the depth pass |

## P11 — narration-driven visual storytelling — see `../P11_REPORT.md`
| Item | State | Direction |
|---|---|---|
| Planning method | `visual_map.py` check + inspect; maps written by hand per passage | Template maps per recurring explanation (balance sheet, flows, timelines); use for every narrated passage |
| Hand-to-hand actions | The form slides; the baker cannot reach to push it (elbow range) | Pose or limb art for handing over (decision) |
| Wardrobe continuity across busts | The banker's laptop bust is a navy shirt, not her blazer | Bust bodies recoloured or redrawn to match each character |
| 3D cost | The vault is 44% of render time (software WebGL ≈ 2.5 s per frame) | 3D only where space or physical state is the point; 0.75 internal scale; cache reusable 3D moves |
| Procedural 3D look | Vault clean but simpler than the bank set | Wear, decals and a matching painterly treatment for reusable 3D locations |
| Sync measurement | 21/23 within ±0.2 s; fades and early card fade-ins sit at the threshold | Per-event tolerance by medium (writing, fades) |

## P12 — production-quality refinement — see `../P12_REPORT.md`
| Item | State | Direction |
|---|---|---|
| Art coverage | Three-quarter only; no hands-on actions; inserts and framing carry actions | Small art brief: hand actions, more garment families with props (decision) |
| Locations | Bank set reused (office, window, desk) | A home interior and an exterior as cached plates |
| Chart data | Indicative shape | Plot published series from the episode's Ledger of figures |
| 3D cost | About 1.0–1.5 s per 3D frame (static holds reused) | Cache reusable 3D moves; keep 3D to scale and physical-state beats |
| Received shadows | Characters do not receive set shadows | Shadow mask from the depth pass |
| Memory | 6.7 GB peak in HyperFrames with 4 jobs | 2–3 jobs on smaller machines |

## Creative direction layer and P13 storyboard — see `../P13_STORYBOARD_REPORT.md`
| Item | State | Direction |
|---|---|---|
| Creative direction standard | Implemented (STANDARD §3A, director skill, `kit/treatment.py`, storyboard gate, director's review) | Use on every episode; log devices in `direction/used_devices.json` on approval |
| P13 storyboard (P12 passage) | Approved 2026-11-28; animated pilot rendered (`../P13_PILOT_REPORT.md`), awaiting review | On approval: promote, or apply review notes |
| Home interior (P12 item) | Done: the family's kitchen, dusk and night variants from existing components | Reuse and re-light for other households |
| Hand actions at a table | Not in the free art; told with cut-on-action inserts | Small art brief for table poses (signing, hands on papers) — needs approval |
| Wardrobe change across time | Approved for the 2008 bookend (declared, identity checked) | Allow declared time-jump changes in `cast` when a story needs them |
| q2 and q5 sequences | Implemented in the pilot (journey map, price town) | — |
| 3D cost of animated miniatures | 322 s for 6.6 s of building (≈ 49 s per second) | Cache shadow maps after the build; render state changes as holds where possible |
| Sync measure on moving 3D | 5 events 0.21–0.34 s off by onset measure | Hold the camera on key words in 3D; consider a per-shot noise floor in `inspect` |
| Automatic direction workflow | Template build gate, `direction` quality gate, scene-plan direction 2 beside a treatment | Watch the overhead on the first full episodes |

## Viewer comprehension and pacing — see `../PACING_PROPOSAL.md`, `../P13R_PLAN.md`
| Item | State | Direction |
|---|---|---|
| Pacing standard and checks | Implemented (STANDARD §3B, `kit/pacing.py`, treatment compression warning, held compositions, pacing gate) | Calibrate the load budgets from the user's first viewing of P13R (evidence, not to pass a film) |
| P13R (refined ~74 s narration) | Rendered (`../P13R_REPORT.md`); awaiting the user's first viewing | On approval: promote; calibrate load budgets from the viewing |
| Text dwell on the rendered film | Measured on the plan only | Detect label appearance in the frames (layout_check) for a film-level reading-time check |
| Sync measure for small changes | Thin routes and payment dots unmeasurable by region change | A per-event minimum-strength note in `inspect` (report, not fail) |

## Storytelling through action — see `../STORYTELLING_PROPOSAL.md`, `../P13R2_REPORT.md`
| Item | State | Direction |
|---|---|---|
| §3C principles and checks | Implemented (beats, carry_forward, narrated-action reminder, storytelling review) | Watch that beats stay creative choices, not a checklist, on the first full episodes |
| P13R2 | Accepted by the user as a development preview (not promoted; no P13R3) | On approval: promote; calibrate the pacing load budgets from the viewings of P13R and P13R2 |
| Hands on objects | The pen signs with the hand out of frame (art limit) | A small set of hand-on-object inserts would let more beats be performed directly (needs approval) |

## Explanatory intelligence — see STANDARD §3D
| Item | State | Direction |
|---|---|---|
| §3D principles and workflow | Implemented (research material, step 1a explanation design, treatment `explanation` reminders, guide §6C, Explanation review) | On the first full episode, check the explanation block stays a few lines of thinking, not paperwork |
| Payoff of key events (Lehman feedback) | Recorded as a worked example in `direction/CONCEPT_NOTES.md` (links to verify in research) | Next crisis episode: show why the failure mattered (money funds, interbank freeze, commercial paper), not only that it happened |
