# show-experiment: Episode 1 pre-production package

**Start here, fresh session or new teammate:** `README.md` (this file), then `AGENTS.md`, then [notes/handoff.md](notes/handoff.md), then the work board [notes/status.md](notes/status.md). This repo is the source of truth.

**What this is:** everything needed to see and continue the pre-production of Episode 1: casting, story world, look and feel, locations and props, and a storyboard of photographic video reference frames. It is built only from the auteur script.

**Open the page:** https://vivekgoquest.github.io/show-experiment/
It is the one dashboard the whole team aligns on: the five deliverables, with the storyboard organised scene → shot → frame, plus a Screenplay tab. The screenplay and the auteur script boxes can be edited on the page; a person's agent saves those edits (AGENTS.md §0b).

**The page's structure is locked. Only its components change.**
- **Locked:**
  - the layout (`docs/index.html`);
  - the 16 characters;
  - the 9 scenes;
  - the 169 frame numbers;
  - every picture's file name.
- **A component** is one picture (a casting face, a place, a prop, a storyboard frame) or one text detail (a character's profile line, a frame's dialogue). Change it by overwriting the picture file under the same name, or by editing that text field in `docs/data.json`.
- **The map of every component:** [docs/COMPONENTS.md](docs/COMPONENTS.md).
- **The guard:** GitHub checks every save. A save that changes the structure is not published, and the page stays as it was. Every save is kept, so any change can be undone.

**Public. Kept until the founder decides otherwise.** Nothing secret belongs here. See "Before you add anything" in [AGENTS.md](AGENTS.md).

**New to the team?** Start with [JOIN_THE_TEAM.md](JOIN_THE_TEAM.md) (also as a PDF in `notes/`). Then read [TEAM_GUIDE.md](TEAM_GUIDE.md). You never need to touch git or GitHub. Your AI agent does it all, following [AGENTS.md](AGENTS.md). Connect using either a GitHub collaborator invite from the founder (works everywhere, including cloud/web assistants) or the shared team key file on a local computer, then tell your agent what you want changed in plain words.

---

## 1. The five deliverables and where each stands

| # | Deliverable | What it means | State on 11 Dec |
|---|---|---|---|
| 1 | Casting | A face, costume and profile for every character, chosen so the viewer feels the character | 16 characters: Jimmy's faces, final (founder, 11 Dec) |
| 2 | Story world | Who these people are, how the two houses live, what the episode is about | On the page |
| 3 | Look and feel | The palette, light and mood of the episode and of each scene | On the page; one costume per person for now: Jimmy's full-length pictures and Madhavi’s two after-bath references |
| 4 | Production design | Locations and hero props | Jimmy's room pictures for every scene (`docs/img/place-*`); the 8 hero prop pictures are to be remade in his rooms |
| 5 | Storyboard | One frame per line of the script (169 frames, 75 numbered camera positions across 77 script visits), dialogue displayed outside the image, no speech balloons | Internal reference only (founder, 11 Dec). All 169 frames are Jimmy's redraw with his cast and rooms, with dialogue in separate text beneath each image |

## 2. Where things are (folder map)

Folders are split by the part each plays in the work: source, decisions as data, picture inputs, code, outputs, the page, and the written guide.

| Folder | What is in it | Who changes it |
|---|---|---|
| `script/` | The 9 auteur scripts, `r1-01.txt` … `r1-09.txt` (Taruma's script). **The only source of truth**, and the contract every tool's prompts come from. Dialogue is in Devanagari | Nobody, except the cases in AGENTS.md §8 |
| `plans/` | Shot plans, one file per block of scenes, named by scene number: `plan_s1_s2.json` (scripts 01–02), `plan_s3_s4.json` (03–04), `plan_s5_s6.json` (05–07), `plan_s7.json` (08), `plan_s8.json` (09). For every frame: who is on screen and where, which seats are empty, what the mirror shows, and each prop's state. `SHOTPLAN_BRIEF.md` defines the format. Camera specs sit beside their plan as `cameras_s7.json` and so on. Check reports are in `plans/checks/` | The plan writer for that scene, then a separate checker |
| `references/` | `registry.json`: the Higgsfield id of every reference picture (empty until uploaded) and where each picture came from. `cast/<slug>/`: Jimmy's face and full-length picture for each person, and a character sheet for the first takes. `characters.json`: the cast profiles | Whoever makes a new reference picture adds its id |
| `tools/` | `make_sheets.py` builds the image prompts from the plans. `crop.py` splits a sheet into frames. `caption.py` exports a clean 16:9 video reference. Needs Python 3 and ImageMagick 7. `build_site.py` is a record of how `docs/data.json` was first built and does not run as is: to change the page, edit `docs/data.json` | Anyone, with care: every scene depends on it |
| `storyboard/` | `dialogue.json`, the captions written under each frame; the redraw's request files, sheets, frames and checker reports as it makes them | The person working that scene |
| `docs/` | The public page: `index.html` reads `data.json` and `img/` | Whoever publishes finished frames |
| `notes/` | Goals, thinking, decisions, and the work board | Anyone adding a decision or claiming work |

## 3. How a storyboard frame gets made

Each step has a gate. Nothing moves on until an agent that did not do the step has checked it.

1. **Shot plan** (`plans/plan_s*.json`): from the auteur script, written as data. Gate: a separate checker compares it with the script.
2. **Camera spec** (`plans/cameras_s*.json`, beside its plan): for each setup, where the camera stands and what an empty frame shows, left to right. The format is in AGENTS.md.
3. **Setup plate**: one picture of the empty room from that exact camera. Gate: right camera, right furniture, one of each piece.
4. **Contact sheet**: all frames of one camera setup drawn in a single picture, so faces, room and props stay the same. Gate: a checker compares every frame with the plan.
5. **Frames**: `tools/crop.py` splits the sheet; `tools/caption.py` exports each clean video reference.
6. **Publish**: copy the frames into `docs/img/` and update `docs/data.json`.

If a sheet fails its check, redraw the whole sheet. Never patch one frame.

## 4. How to join
**For a person:** open the page, then ask your AI agent to work in this repo. You never need to use git or GitHub.
**For the agent:**
1. Read [AGENTS.md](AGENTS.md) fully: the one-time setup, the session routine on `main` (no branches, ever), and the method.
2. Read [notes/thinking.md](notes/thinking.md): what went wrong before and why the method looks like this.
3. Claim a free task on [notes/status.md](notes/status.md), commit and push that line, then start.

## 5. More

- [notes/goals.md](notes/goals.md): what good looks like for each deliverable.
- [notes/decisions.md](notes/decisions.md): the founder's decisions, dated. Follow them.
- [notes/thinking.md](notes/thinking.md): the reasoning, the faults found, and the lessons from the pilot.
