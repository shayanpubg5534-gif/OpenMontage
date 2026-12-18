# Honest assessment

What I can deliver with the resources available, what is likely but unproven, and what I cannot do. I would rather you approve this direction knowing its weak points than discover them in a finished chapter.

## What I am confident about

The identity is real, and it was produced with the same tools that would make the film. All eight styleframes are the output of production code. None is a mock-up or a painted concept. The opening street can be animated from the file that drew it, and the blueprint's lines can draw themselves, because both already exist as geometry, light and paper.

The figures will be right. Every number in the styleframes comes from the locked narration or the verified claims register, and the plan adds a mechanical guard that fails a build if any other number is printed. Where the record is silent, the picture uses a shadow, a torn edge or an unmarked ruler.

Paper-theater animation at the showcase level is within reach, because I have already done twenty seconds of it. The new front-lit renderer fixes the limits I reported then: paper now catches light, has an edge and drops a shadow, and figures can be seen from behind as well as in profile.

Path-traced stills of paper look like paper. Fibers, perforations, curl, translucency and glass are physically simulated, and they give the film a tactile quality the earlier acts never had.

## What is likely but not yet proven

Speed. The theater styleframes take 17 to 21 seconds per 1080p frame when every sheet is drawn from nothing. The film is only practical if layer caching brings animated shots down to 4 to 8 seconds. I expect it to, because the showcase ran at 3.1 seconds, but I have not measured it on scenes this rich.

Paper that moves under a path tracer. A sheet tearing along its perforations and a pop-up street folding flat are the hardest things in the plan. I would animate them with hand-set hinges and bends on twos. If a tear does not look convincing, the fallback is to cut on the action: the sheet whole, a close burst of the perforation parting, the strip lying free.

Two renderers reading as one film. The theater is drawn and the table is photographed, so they do not look identical. They share a palette, a lens treatment, grain and the same paper stocks, and I believe they will cut together the way a stop-motion film cuts between a set and an insert. The pilot is designed to test exactly this.

Holding attention for sixteen minutes. The structure gives the viewer a story, a change of register about every half minute and an ending that pays off. Whether it works as a viewing experience is something only a viewer can say, which is why the plan includes an animatic of the whole film before any expensive rendering.

## What I cannot do

I cannot hear. Every sound would be synthesized from code and checked by measurement: loudness, peaks, timing against the picture. I cannot tell you whether a tear sounds like paper or whether the music is moving. The showcase mix was built the same way, and a check by ear has to happen here for every chapter.

I cannot watch motion. I review still frames, contact sheets and frame-to-frame differences. That catches flicker, jumps and mistimed cues, but a movement that is technically smooth and still feels wrong can get past me. Only your viewing can test that, and the low-resolution motion checks exist so you can do it early.

I cannot make realistic people. The film's people are cut-paper figures and window silhouettes by design. No hands appear, so paper moves on its own as it does in stop-motion animation. Real faces appear only in the authentic photographs.

I cannot compose a rich score. I can synthesize sparse, tuned cues and room tone. If you want music with real instruments, it would need a properly licensed recording that you choose or approve, and no purchases are authorized.

I have no graphics card. Four processor cores make path tracing slow, so it is rationed to the moments that need it, and the plan leans on plates, lamp passes and compositing for everything else.

The working sessions are temporary and this session's disk is nearly full. The storage plan avoids deletion by moving production into fresh sessions, which costs a tool installation at the start of each one and makes the work proceed chapter by chapter.

## How the styleframes measure against the showcase

You set the showcase as the minimum. My own reading of each frame, including what is wrong with it:

| Frame | Against the showcase | What is wrong with it |
| --- | --- | --- |
| S1 The walk | Above. It has more depth and light than the showcase scene, and the paper now catches light | The couple is small and a little stiff. Stones six to nine sit partly behind the 1970 frame |
| T1 The sheet of one hundred | Above in material | The bright table washes it out, and the torn strips are hidden under their labels, so forty-one cannot be counted by eye |
| S2 The cheap loans are still out there | About level. It is the clearest count in the set | The houses are simple and repeat. It is the weakest frame in craft |
| T2 The bust | Above in material and in idea | The houses are plain white card. The partly raised fifth house could be read as a mistake |
| S3 It isn't the same house | About level | It is a flat drawing laid in perspective. The ruler and pencil are simple |
| T3 The record under glass | Below the others as a picture. Its value is that the photographs are real | The table around the photographs is flat and barely glows. The lighting needs another pass |
| S4 Who they were | Above in idea, plain in craft | The page text cannot be read on a phone at this framing, and the couple hides part of one section |
| T4 Eighteen against ten | Above in material | Both tapes end in a clean cut where the film's grammar calls for a torn edge. The table is mostly empty at this framing |

As still images I judge the strongest of these to be at or above the showcase. None of them has been proven in motion, and motion was what impressed you. That is the main thing the pilot has to earn.

## Risks and what I would do about them

| Risk | Likelihood | What I would do |
| --- | --- | --- |
| Theater shots render too slowly even with caching | Medium | Simplify sheet counts in wide shots; render long holds once and animate only the changing regions |
| Path-traced paper motion looks stiff | Medium | Cut on the action; shorten the traced bursts; move more of the motion to compositing |
| The two renderers do not match | Low to medium | Unify in the grade; if needed, render theater backgrounds as textures onto path-traced card |
| Sound disappoints by ear | Medium | Keep it sparse; give you the stems so levels can be changed without re-rendering picture |
| A session ends in the middle of a render | Certain to happen sometimes | Jobs under two hours; every finished shot pushed and verified before the next begins |
| The renders repository grows too large for GitHub | Low, with high impact | Push only finished shots and masters; you keep a copy of the final film on your own device |
| Sixteen minutes of paper feels samey | Low to medium | Five registers, light that changes with the year, and the animatic to catch it early |

## Scale of the work

Rendering is roughly 45 to 70 machine hours for one pass of the film at 1080p, and I would plan for double. In working sessions of the kind we have had, that is about two sessions for the pilot, two for the animatic, two or three for each of the seven chapters, and two for assembly and checks: between twenty and thirty sessions. The pilot will tell us whether that figure is right before most of it is spent.

## My recommendation

Approve the direction and the pilot only. The pilot is small, it answers the three open questions (speed, paper in motion, and whether the two renderers cut together), and it produces the film's actual first minute. If it does not clear the showcase benchmark in motion, you will have lost little, and the existing Act 1 R2 and Act 2 remain untouched and usable.
