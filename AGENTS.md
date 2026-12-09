# Rules for every agent working in this repo

Read this whole file before you change anything. It applies to every agent and every system: Claude, Codex, Gemini, a script, or a person.

## 1. The one rule above the others
**The auteur script in `script/` is the only source.** Where anything disagrees with the script (a plan, a room picture, a costume, an older storyboard), the script wins. On clothes the founder has ruled explicitly: the script beats the cast book.

## 2. Before you add anything (this repo is public)
- No passwords, API keys, tokens, cookies or login links. No `.env` files.
- No personal data about real people.
- No full-size image masters: commit JPG previews (about 1600 px on the long side for references, 2400 px for contact sheets). Every picture can be rebuilt from its job id in `references/registry.json`.
- Before every commit, run `git diff --cached --stat` and read what you are about to publish.

## 3. How to claim and hand back work
1. Open `notes/status.md` and pick a free scene and step. Write your name and the date next to it, then commit and push that one line before you start, so two agents never draw the same setup.
2. Work on a branch: `scene-NN-yourname`.
3. When you finish a step, update its row in `notes/status.md`, then open a pull request or tell the founder.
4. Record each new decision in `notes/decisions.md` with the date and who made it. Agents propose; the founder decides.
5. A helper's output file is final only when its report arrives. Three camera helpers revised their files after a first save; plates built from the first save were wrong.

## 4. The storyboard method (follow it exactly)
Why it looks like this is in `notes/thinking.md`.

**Image model:** Seedream 5.5 on Higgsfield (`seedream_5_5`). Pass reference pictures by job id with role `image_references`. At most 10 per request.

**Steps and gates** (an agent that did not do a step checks it):
1. **Shot plan**: data in `plans/plan_s*.json` (one file per block of scenes; the README lists which scripts each holds), format in `plans/SHOTPLAN_BRIEF.md`. Each frame shows the **end** of its script row.
2. **Camera spec**: a file beside its plan with the same ending (`plan_s7.json` → `cameras_s7.json`). Its shape is `{"<CAM>": {"plate": which room picture to start from, the part after the room name in references/registry.json plates (front, mirror or reverse), "camera": where it stands, its height, direction and lens, "frame": what the empty frame shows left to right, "mirror": what the mirror shows, "marks": where each person's mark falls in frame, "tray_surface": where the table top sits, "fix": any change from the plan and why}}`. Write every value in positive words.
3. **Setup plate**: `python3 tools/make_sheets.py plates <NN:CAM …>`, generate, check, then add the job id under `setup_plates` in `references/registry.json`.
4. **Contact sheet**: `python3 tools/make_sheets.py sheets <NN:CAM …>`. One sheet per camera setup, at 4K. Layouts:
   - 1 frame: 16:9;
   - 2 frames: 1:1, stacked;
   - 3 or 4 frames: 16:9, 2 by 2. With 3 frames the fourth cell is thrown away.
5. **Check**: a different agent compares each frame with the plan, using the six fault kinds below. A failed sheet is redrawn whole.

**Submitting a batch without retyping prompts:**
1. Write the requests as `{"requests": [{"index": <CAM>, "params": {...}}]}` in a file under `storyboard/v3/requests/`. Commit and push it.
2. In the Higgsfield sandbox (`sandbox_exec`), fetch the file from GitHub at that commit:
   `curl -sSf -o ~/wo/order.json https://raw.githubusercontent.com/vivekgoquest/show-experiment/<commit>/storyboard/v3/requests/<file>.json`
3. Call `generate_image_batch` with `requests: {"ref": "sandbox:~/wo/order.json#/requests"}`. The reply gives the checksum of what it read.
6. **Frames**:
   - split the sheet: `python3 tools/crop.py <sheet> <frames_dir> <n1> <n2> …` (writes `098.png` and so on);
   - write the dialogue under each frame: `python3 tools/caption.py storyboard/dialogue.json <frames_dir> <out_dir>`, in Roman script, never in speech balloons.
   - Setup keys are `<script>:<CAM>`, such as `08:44`. A CAM that returns later in the same script gets a letter: `06:37b`.

**The six fault kinds** (use them in every check):
- A. Wrong people: extra, missing, doubled, or present after leaving.
- B. Wrong look: face, clothes, hair, spectacles, jewellery.
- C. Wrong place: the room drifts, furniture is added or doubled, or a reflection a real mirror could not show.
- D. Wrong prop state.
- E. Wrong moment or framing.
- F. Any lettering.

## 5. Prompt rules learned the hard way
1. **Name only what should be in the picture.** Seedream draws whatever is named, even after "no" or "not". Write the wanted state in positive words ("her face is bare", "the table top is bare wood"). `make_sheets.py` already removes negative clauses from plan text.
2. **Never name people who are off screen or only mentioned.** End each prompt with the exact list of people in the image.
3. **A mirror shows only what stands in front of it, in line with it.** Write each frame's mirror content explicitly.
4. **The reference picture's camera wins.** Give each setup its own empty-room picture from its own camera. One front view for every setup failed in the pilot.
   - Place the camera by walls, corners and distances. Furniture named as a landmark in the camera line gets drawn into the frame.
   - Never write that the camera looks "at" a person's spot: an empty plate then gets a person in it.
   - Never say an object lies "between" two people unless that furniture already stands between them in the plate: the model adds a table to hold it.
5. **A full-length costume picture makes the face small.** Attach a face close-up as well.
   - Where the scene changes the head (a towel, spectacles), use a head crop of that scene's costume picture (`look_faces` in the registry). A plain face close-up brings back the plain hair.
   - Setups with more than 5 people use the scene's cast lineup (`lineups` in the registry), a montage of the real costume pictures. That keeps them under the 10-picture limit with props included.
6. **Never write "subtitles", and never use tall 9:16 sheets.** Both produced made-up captions under the frames.
7. **Lettering:** the only words allowed anywhere are the folding chair's stencil, "Nafees Tailors, Aminabad", where the script calls for it.
8. **No children** at the Saxena lunch scenes (scripts 02 and 05).

## 6. Writing for this team
- Lead with the answer, then the reasons.
- Plain English. Short lines and lists.
- Write what changed and how it was checked. "Done" means a checker who did not build it saw it at the real result: the picture, the page, or the file.
- Never ask the founder to pick between frames or do the selection work. Bring a recommendation.

## 7. The production page: structure locked, components only
- The page (`docs/`) is the team's single dashboard. Its structure is locked by `docs/structure.lock.json`.
  - Never add, remove or rename a character, scene, frame, place, prop or picture.
  - Never edit `docs/index.html`.
- **Change a component:**
  - Overwrite a picture file with a new one of the same name and format.
  - Or edit a text field in `docs/data.json`; [docs/COMPONENTS.md](docs/COMPONENTS.md) lists them all.
  - Then run `python3 tools/page_lock.py check` and push only when it passes.
- **A storyboard frame reaches the page only after its independent check passes.** Caption it with `tools/caption.py`, then overwrite `docs/img/sb-NNN.jpg`.
- **A structure change needs the founder's yes.**
  - Run `python3 tools/page_lock.py write` and commit the new lock.
  - Put `[structure approved by founder]` in that commit message, or GitHub refuses to publish.

## 8. Files you must not edit
- `script/`: read only.
- Another person's claimed scene in `notes/status.md`.
- `docs/data.json` entries for scenes you have not claimed.
