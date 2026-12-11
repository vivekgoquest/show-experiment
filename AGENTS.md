# Rules for every agent working in this repo

Read this whole file before you change anything. It applies to every agent and every system: Claude, Codex, Gemini, or any other.

## 0. Who you work for, and how you use git for them
**The people on this team are not coders and have never used git or GitHub. You do all of it for them, quietly and safely.**
- Never ask your person to run a git command, open GitHub, or learn what a branch or commit is.
- Speak in plain words: "I saved your change and the page now shows it", not "pushed to origin/main".
- Ask your person only about the work itself: a picture, a decision, a piece of text.

**There is one line of work: `main`. No branches, no worktrees, no forks, ever.** GitHub enforces part of this: it refuses new branches, deleting `main`, and rewriting its history.

**How to connect and save (two ways — pick what works in your environment):**

Both ways save to the exact same `main` branch. Check **Way A** first whenever your workspace already has a connected GitHub app or GitHub login, or if SSH is blocked (common in cloud/web AI workspaces).

**Way A — Connected GitHub account / GitHub App / HTTPS** *(no SSH key needed; works in cloud workspaces and behind firewalls)*:
1. Check whether your person's GitHub account has write (`push`) access to `vivekgoquest/show-experiment` (via the connected GitHub app or `gh api repos/vivekgoquest/show-experiment --jq .permissions.push`).
2. If access is **read-only**, do **not** loop retrying SSH. Tell your person in plain words to send their GitHub username to the founder for a write invite, accept it at https://github.com/vivekgoquest/show-experiment/invitations, and tell you once accepted.
3. Once write access is active, clone and push over HTTPS (`https://github.com/vivekgoquest/show-experiment.git`), or save directly to **`main`** through the connected GitHub app / GitHub API. Do **not** ask for or retry the SSH key.
4. **Always save directly to `main` — never create a branch or pull request** (GitHub refuses non-`main` branches by rule). Batch related files (for example, all 16 casting portraits plus a log line in `notes/status.md`) into **one commit** whenever possible so GitHub publishes once instead of queueing many builds.

**Way B — Shared team SSH key (`show_experiment_team`)** *(one-time setup on a local Mac/Linux/Windows computer when your person does not use a GitHub account)*:
1. Your person has a file from the founder called `show_experiment_team`: the team's write key. Look in `~/Downloads` for `show_experiment_team*` (browsers or WhatsApp may add `.txt` or `(1)`), strip any `\r` line endings if needed, save it as `~/.ssh/show_experiment_team`, and run `chmod 600 ~/.ssh/show_experiment_team`.
   - Never put this file in the repo, a message to anyone else, or any public place. The repo is public.
2. Tell ssh to use it for this repo. Add to `~/.ssh/config`:
   ```
   Host show-experiment
     HostName github.com
     User git
     IdentityFile ~/.ssh/show_experiment_team
     IdentitiesOnly yes
   ```
3. Trust GitHub once and test: `ssh-keyscan github.com >> ~/.ssh/known_hosts`, then `ssh -T show-experiment`.
   - **If port 22 times out or is blocked** (common on office or hotel Wi-Fi), switch the `Host show-experiment` block to GitHub's port-443 SSH endpoint:
     ```
     Host show-experiment
       HostName ssh.github.com
       Port 443
       User git
       IdentityFile ~/.ssh/show_experiment_team
       IdentitiesOnly yes
     ```
     Then run `ssh-keyscan -p 443 ssh.github.com >> ~/.ssh/known_hosts` and retest `ssh -T show-experiment`.
   - **If both port 22 and port 443 fail**, your workspace blocks outbound SSH completely — switch to **Way A** (connected GitHub account / HTTPS).
4. Clone: `git clone show-experiment:vivekgoquest/show-experiment.git`.
5. Set a plain name so the history shows who saved what: `git config user.name "<your person's first name> (via <your agent's name>)"` and `git config user.email "team@show-experiment.invalid"`.

**Every working session:**
1. **Start:** `git pull --rebase` on `main` (or fetch the latest `main` via the connected GitHub app).
2. **Claim:** for multi-step work (a scene, plates, or a feature), add your person's name and the date to a free task in `notes/status.md`, and commit and push that one line first so two people never do the same job. For a quick ready-to-save edit (such as dashboard edits or replacing casting photos you already have ready), you may add a one-line entry under `## Log` in `notes/status.md` in the **same commit** as the change.
3. **Work in small steps.** After each finished step:
   1. `python3 tools/page_lock.py check` must pass (if saving through a GitHub API without local git, still verify every rule in §7: `docs/index.html` untouched, exact file paths, real JPEG/PNG > 2 KB, locked JSON keys untouched).
   2. `git status`, and read `git diff --stat`: only the files you meant to change, nothing secret, nothing huge.
   3. Commit with a plain sentence saying what changed and why.
   4. `git pull --rebase`, then `git push` (or commit directly to `main` via the connected GitHub app).
4. **If the push is refused because someone saved first:**
   1. `git pull --rebase`.
   2. Keep both people's changes. If two edits clash on the same line and you cannot tell which is right, stop and ask your person in plain words, showing both versions.
   3. Run the check again, then push.
5. **If the push is refused by a repository rule:** you tried to make a branch, delete `main` or rewrite history. Undo that locally and save your work on `main` as normal.
6. **If `python3 tools/page_lock.py check` fails right after you fetch, before you change anything:** someone else saved a structure change, and the page has stopped publishing for everyone.
   1. Find that save: `git log --oneline -8 -- docs/`.
   2. Undo it with `git revert --no-edit <its id>`. This adds a new save; nothing is lost.
   3. Run the check, then push.
   4. Tell your person and the founder in plain words what was undone and why.
7. **End:** after your push, the page republishes in about a minute. Confirm the `Check and publish the production page` workflow succeeded and verify your change on https://vivekgoquest.github.io/show-experiment/ (in a browser, or by fetching the live page/file in headless workspaces). Then tell your person what changed, with the link.
8. **If the page does not update** after two minutes:
   1. Reload without the cache.
   2. Run `gh run list --limit 3` if the GitHub tool is available, or read the repo's Actions page.
   3. A failed **check** means a structure problem: see step 6.
   4. A failed **publish** step is usually a GitHub hiccup: re-run it with `gh run rerun <id> --failed`, or save again.

**Never:**
- `git branch`, `git checkout -b`, `git switch -c` or `git worktree`;
- force-push, `git push --delete`, `git reset --hard` on work that is already pushed, or rebasing pushed commits;
- deleting or renaming files you did not create, unless the founder asks;
- editing another person's claimed task;
- committing secrets, `.env` files or full-size image masters (see §2).

## 0b. Common requests from your person, step by step
Your person will ask in plain words (see `TEAM_GUIDE.md` §3 for the kinds of requests). For each one: claim it on the work board, make the change, run `python3 tools/page_lock.py check`, save and push (§0), open the dashboard to confirm, then tell your person what changed, with the link. `docs/COMPONENTS.md` maps every picture and text field.

**First conversation with a new person:** before any work, explain `TEAM_GUIDE.md` §1–§4 back to them in your own plain words: what the dashboard is, what they can change, what stays fixed, how to ask you, and what happens after. Then show them the open tasks.

| They ask | You do |
|---|---|
| **Change a casting face** ("replace Savitri's photo") | Only with the founder's yes: Jimmy's 16 faces are final (founder, 11 Dec). Then get the photo from them (attachment or a path such as `~/Downloads/...`). Crop to a portrait and make it a JPG of exactly 524 × 700: `magick in.jpg -resize 524x700^ -gravity center -extent 524x700 -quality 85 out.jpg`. Overwrite `docs/img/face-<slug>.jpg`; the slug is in `docs/COMPONENTS.md` |
| **Change a character's text** ("change what Kabir wants") | Edit that one field in `docs/data.json` → `cast[]`, found by `name`: `who`, `wants`, `manner`, `card`, `facts` (add or remove lines), `wardrobe` (add or remove lines). Change only that line |
| **Change a costume picture** ("Reena's costume for lunch") | Make it a JPG of 389 × 520 and overwrite `docs/img/look-<look id>.jpg`; the look ids are in `docs/data.json` → `scene_assets` |
| **Change a location or prop picture** | Location: a 1400 × 790 JPG over `docs/img/place-<name>.jpg`. Prop: a 900 × 673 JPG over `docs/img/prop-<name>.jpg` |
| **Change a storyboard frame** ("better drawing for frame 102") | Make the picture 16:9. Write its dialogue under it: `python3 tools/caption.py storyboard/dialogue.json <folder with 102.png> <out folder> 102`. Overwrite `docs/img/sb-102.jpg` with the result (1600 wide). A frame drawn with the storyboard method also needs its independent check (§4) before it goes on the page |
| **Change dialogue words** | Edit `dial[].line` for that frame in `docs/data.json` → `board[]` (find it by `n`), and in `storyboard/dialogue.json`. If the frame's picture carries the old words, re-caption it as above |
| **Change scene text** | `docs/data.json` → `scenes[]` (`intent`, `logic`, `aes`) or `scene_blocks[<title>]` |
| **Changes sent from the dashboard** (they paste a list that starts "Please save these changes I made on the Episode 1 dashboard") | Each item names a field in `docs/data.json` (a list of keys, e.g. `["screenplay",2,"text"]`) with its text Before and After. For each: if the field still holds Before, set it to After; if it already holds After, skip it; if it holds anything else, someone changed it since: show your person both texts and ask which to keep. A change to `scene_blocks` or to a frame's `auteur` line is a change to the auteur script: make the same change, word for word, in `script/r1-NN.txt` (NN is the scene number; the block under its `[INTENT]`, `[LOGIC]`, `[AESTHETIC]`, `[OPENING]` or `[REFERENCES]` heading, or the frame's line under `[EXECUTION]`), and for intent or logic also in `scenes[]` (`intent`, `logic`), so the next drawings follow it. A picture item says "Replace: docs/img/<file>" and "With: <file name> (in my Downloads folder)": take that file from `~/Downloads` (if it is not there, ask your person where it is), then treat it exactly as the matching picture row in this table (size, and for a storyboard frame the dialogue caption) and overwrite the named file. Save all of it as one commit, "Dashboard changes from <name>: <what>". Once the page republishes, their saved changes clear from their browser by themselves |
| **Undo** ("put back the previous picture") | §7, "Bring back an older version". For text, restore only that one field. Never bring back a picture of the old cast or the old rooms (an earlier casting face, or a costume card, frame, prop or reference made before Jimmy's cast book): Jimmy's 16 faces are final and the founder had the old cast removed (11 Dec) |
| **Something fixed** (a new character, scene, frame, or the layout) | Do not do it. Tell your person it needs the founder's yes, and offer to write the founder a short note explaining the request |

**Tools on their machine:** if `magick` (ImageMagick) is missing — for example in a cloud workspace where `brew` is unavailable — resize and centre-crop with Python Pillow instead:
`python3 -c 'from PIL import Image, ImageOps; ImageOps.fit(Image.open("in.jpg").convert("RGB"), (524, 700), method=Image.Resampling.LANCZOS).save("out.jpg", "JPEG", quality=85)'` (swap `(524, 700)` for `(389, 520)` costumes, `(1400, 790)` locations, or `(900, 673)` props). On a local Mac, if you need `magick` (for `tools/caption.py` or `tools/crop.py`), install it yourself (`brew install imagemagick`) and tell your person in one plain line what you installed and why.

## 1. The one rule above the others
**The auteur script in `script/` (Taruma's script) is the only source, and the core contract for every tool: prompts for Induce, Higgsfield or any other tool are derived from it.** Where anything disagrees with the script (a plan, a room picture, a costume, an older storyboard), the script wins. Jimmy's 16 faces are final (founder, 11 Dec): never change a face. His full-length pictures are each person's one costume for now; new costumes are added as later takes need them (founder, 11 Dec). The scripts' Wardrobe lines describe his pictures. Where a scene changes a look (a towel, spectacles on or off, a bindi), the script's words say how.
The page's Screenplay tab is the supplied screenplay, for reading and editing. Drawing follows the auteur script; where the two disagree, the auteur script wins. People may now edit the auteur script from the page (§0b, "Changes sent from the dashboard").

## 2. Before you add anything (this repo is public)
- No passwords, API keys, tokens, cookies or login links. No `.env` files.
- No personal data about real people.
- No full-size image masters: commit JPG previews (about 1600 px on the long side for references, 2400 px for contact sheets). Every generated picture can be rebuilt from its job id in `references/registry.json`; Jimmy's own pictures are kept as JPGs in `references/cast/`.
- Before every commit, run `git diff --cached --stat` and read what you are about to publish.

## 3. Tasks, decisions and helpers
1. `notes/status.md` is the work board. Claim a task as in §0 before you start it. Mark it done only after a checker who did not do it has passed it.
2. Record each new decision in `notes/decisions.md` with the date and who made it. Agents propose; the founder decides.
3. A helper's output file is final only when its report arrives. Three camera helpers revised their files after a first save; plates built from the first save were wrong.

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
   - Both are empty until they are remade from Jimmy's pictures.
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
  - Overwrite a picture file with a new one of the same name, format and size. [docs/COMPONENTS.md](docs/COMPONENTS.md) lists the sizes.
  - Or edit a text field in `docs/data.json`. It is laid out one field per line; change only the line you mean.
    - If a tool rewrites the whole file, use indent 1, keep non-English characters as they are (`ensure_ascii=False`), and no final newline. Otherwise every line shows as changed.
  - The dialogue's words can change. Its speakers, its number of lines and who is in each frame come from the script and are locked.
  - Then run `python3 tools/page_lock.py check` and push only when it passes.
- **A storyboard frame reaches the page only after its independent check passes.** Caption it with `tools/caption.py`, then overwrite `docs/img/sb-NNN.jpg`.
- **Bring back an older version of a component** (every saved version is kept):
  1. `git log --oneline -- docs/img/sb-102.jpg` (or the text file) lists every saved version, with dates and reasons.
  2. `git checkout <that version's id> -- docs/img/sb-102.jpg` puts the old picture back in your copy.
  3. Run `python3 tools/page_lock.py check`.
  4. Commit "Restore frame 102 to the drawing of <date>: <why>" and push.
  - **For text, never restore the whole `docs/data.json`:** that undoes everyone's later edits. Read the old value with `git show <id>:docs/data.json`, then retype only that one field.
  - This adds a new saved version. Never rewrite or delete history.
  - Never bring back a picture of the old cast or the old rooms (an earlier casting face, or a costume card, frame, prop or reference made before Jimmy's cast book); the founder had them removed on 11 Dec. Jimmy's own earlier pictures may come back.
  - Tell your person in plain words what came back, and show them the page.
- **A structure change** (a new character, scene or frame, a new layout): ask the founder first. Then run `python3 tools/page_lock.py write` and save.

## 8. Files you must not edit
- `script/`: read only, except two cases: a person's change to the auteur script sent from the dashboard (§0b), made word for word; and the founder's 11 Dec instruction to write dialogue in Devanagari. Dialogue in `script/` is in Devanagari; storyboard captions and the page's Screenplay tab stay in Roman script as the reading copy. English words follow the proposed convention, awaiting the founder (`notes/decisions.md`): their everyday Hindi spelling (स्वेटर).
- Another person's claimed task in `notes/status.md`.
- `docs/data.json` entries for scenes you have not claimed.
- `docs/index.html`, `docs/structure.lock.json` and `.github/`, unless the founder asks.
