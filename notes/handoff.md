# Handoff: where everything stands (9 Dec 2026)

**11 Dec: partly out of date.** The repo now matches Jimmy's cast book: his faces are final, and the old cast's and old rooms' pictures, plates, sheets, frames and checks named below were removed (git keeps them). For the current state read `notes/status.md` and `notes/decisions.md`.

**This repo is the source of truth.** A fresh session, or any teammate's agent, starts here: read `README.md`, `AGENTS.md`, then this file, then `notes/status.md` (the work board). Everything needed to continue is in the repo. Pictures not stored here can be rebuilt from their Higgsfield job ids in `references/registry.json`.

## 1. The five deliverables

| Deliverable | State |
|---|---|
| Casting | Done: 16 characters, 8 faces revised and approved. On the page |
| Story world | On the page |
| Look and feel | On the page. 22 scene costume looks (`references/looks/`) |
| Production design | 8 hero props. Clean room pictures for every room (`references/plates/`); the sitting room's must be redrawn (§3) |
| Storyboard | 21 of 169 frames rebuilt with the new method and on the page (Scene 7). The other 148 still show the old drawings |

## 2. What is finished and checked
- **Shot plans** for all 9 scripts (`plans/plan_s*.json`), checked against the auteur script. Reports in `plans/checks/`.
- **Camera specs** for all setups (`plans/cameras_s*.json`). Scene 8's need one more pass (§3).
- **Empty setup plates:**
  - Scene 7: all 19, checked.
  - Chowk: 10. Saxena and the exteriors: 34. All drawn and checked; their fixes are listed on the work board.
  - Scene 8: none yet.
- **The page** (https://vivekgoquest.github.io/show-experiment/):
  - locked structure, components only;
  - a check on every push, and publishing only from `main`;
  - fonts hosted here, so it loads everything from GitHub.
- **Git:** one line of work, `main`. GitHub refuses other branches and history rewrites. The team are not coders; see AGENTS.md §0.

## 3. Open work, in order
All of it is on `notes/status.md`, with exact steps.
1. **Scene 7, the remaining 22 frames:**
   - 13 tighter crops from the sheets in `storyboard/v3/sheets/`;
   - 2 swaps with a neighbouring frame;
   - 3 redraws: setups 49, 57, 62.
   - Each needs a check, then caption and publish.
2. **Plate fixes** for Chowk and Saxena: crops, swaps, 2 redraws, with the checker's numbers in `plans/checks/plate-check-*.md`.
3. **Scene 8:**
   - Redraw the sitting-room pictures to the plan, from `plans/sitting-room-layout.md` (three pictures, one new).
   - Finish `plans/cameras_s8.json` against the plan's people.
   - Then its 13 plates.
   - Ruling made on 9 Dec: the plan wins over the room pictures.
4. **Sheets for scripts 01–06 and 09** with variant B:
   `python3 tools/make_sheets.py sheets <keys> --variant=B`, submitted by reference (AGENTS.md §4).
   Then the independent check, crop, caption and publish, scene by scene.

## 4. Decisions waiting for the founder
- **Variant B** (proposed, in use): each image gets the full intent and only the logic lines about that shot. The page still shows the full logic. Evidence: the A/B test, `storyboard/v3/checks/` and `notes/thinking.md`.
- **Checker's bar** (proposed, in use): only faults that change what a viewer understands fail a frame. A slice count or an ear stud is a note.
- **Scene 8:** the plan wins over the room pictures (ruled by Claude, 9 Dec). The founder can overrule.

## 5. Facts that save time
- **Higgsfield, Seedream 5.5:**
  - at most 12 requests per batch and 10 reference pictures per request;
  - about 3 credits per 4K sheet and 1.5 per 2K plate;
  - submit by reference from a committed file (AGENTS.md §4) and never retype prompts.
- **Crops or other local pictures** become reference pictures by upload (`media_upload`, then PUT, then `media_confirm`). Record the new id in `references/registry.json`.
- **Rolling back** any picture or text: AGENTS.md §7.
- **Full-size masters** (4K sheets, 2K plates) live outside the repo, in the founder's Dropbox under `scriptflow-learning/chiroshokha-rework/references/storyboard/v3/`. The repo holds JPG copies, enough for crops.
- The main session's separate work (a 46-scene re-cut, a room-layout file, the overnight cast) is not in this repo. Its state is in the founder's private `tasks/todo.md`, under "Handoff from the main session".
