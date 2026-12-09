# Thinking: how the method came to look like this

**In short:** frames drawn one at a time disagree with each other. Faces, rooms, mirrors and props drift. So every camera setup is now drawn as one contact sheet, inside an empty picture of the room taken from that setup's camera. It is driven by a shot plan written as data from the auteur script, and checked by someone who did not draw it.

## 1. What went wrong first (versions 1 and 2, 8–9 Dec)

All 169 frames were drawn one by one, each from a long text prompt plus face and room pictures. The checks found faults of six kinds:

| Kind | Example |
|---|---|
| A. Wrong people | Vinay still in the room in frames 139–140, after he has left. Gopal sitting between Vimla and Nikhil, then gone in the next frame |
| B. Wrong look | Glasses on the wrong person; a towel on the wrong person; the wrong age |
| C. Wrong place | CAM 45: a reflection in the mirror of a woman who is not in front of it. The dining room laid out five different ways |
| D. Wrong prop state | A spare pair of spectacles; the tray metal changing; people eating when the plate is empty |
| E. Wrong moment or shot | The wrong beat of the line, or a different framing for the same camera |
| F. Lettering | Hindi letters on walls; a chair label reading "Madhavi" |

## 2. Why it went wrong (root causes)

1. **The reference pictures leaked content.**
   - Face pictures carried hair, tops and glasses into every scene.
   - The room pictures carried props, people and reflections, and a layout copied from old stills rather than from the script.
2. **The prompt wording named things that should not be drawn:** people who were off screen or only mentioned, spectacles that should be absent, a chair label without its exact words.
3. **No memory between frames.** Each frame was drawn alone. Nothing tracked who was in the room or where each prop was.
4. **Edits copy errors.** Editing a frame to fix one thing keeps every other fault in it.

## 3. The method that answers those causes

The founder's idea: draw all frames of one camera setup in a single picture, a contact sheet. One picture keeps the faces, room and props consistent, because the model draws them once. Taruma's auteur script already plans the logic and the state of every shot; the method uses that planning directly.

| Cause | Answer |
|---|---|
| References leak content | Clean references: one costume look per person per scene; empty rooms with fixed furniture only; one prop picture per hero prop |
| Wording names unwanted things | Prompts built by code from the plan, in positive words only. Each prompt ends with the exact list of people |
| No memory between frames | A shot plan as data: for every frame, who is where, which seats are empty, what the mirror shows, and each prop's state. Written by one agent, checked by another |
| Edits copy errors | Redraw the whole sheet when it fails. Never patch a frame |

## 4. What the tests showed

- **CAM 71 test (8 Dec):**
  - A 2 by 2 sheet stayed consistent in room, framing, people, costumes and the chair stencil.
  - Redrawing single frames from the sheet at full size came out near-identical.
  - One fault: Gopal appeared and vanished. It was traced to a seating description written in a hurry, which is why shot plans became data.
- **Scene 7 pilot (9 Dec), 4 sheets:**
  - Consistent inside each sheet, but every frame missed the plan somewhere.
  - The independent check failed all four sheets. Findings and fixes:

| Finding | Fix now in the tools |
|---|---|
| The model kept the room picture's camera, so one front view gave every setup the same camera. A second table appeared so the tray could sit between the two people | One empty "setup plate" per camera setup, drawn from that camera (`plates` mode) |
| Things named inside "not" got drawn: spectacles, a handkerchief, Vinay in the mirror | `positive()` removes negative clauses from all plan text. Unseen props are left out entirely |
| Made-up captions under the frames, only on the tall 9:16 sheet. The scripts also carry a video-model line, "No subtitles" | The line is stripped; 3-frame setups now use a 2 by 2 grid |
| Faces younger and fuller, with jewellery, because the full-length costume picture makes the face small | A face close-up is attached next to each costume picture, and the costume is written into each frame |

## 5. Open questions
- Can a model reliably draw a mirror shot, with the person seen from behind and their face only in the glass? If not, those few frames may need a simpler camera.
- How far can a setup plate be pushed from its room picture before the room starts to drift?
