# Work board

One row per script (scene). Anyone may add a task, for example a new casting face, as a new line under a heading below. **Owner** says who has the picture work for that scene: **free** means anyone may claim it. Shot plans and their checks are done centrally. To claim a scene, put your name and date in **Owner**, then save and publish that one line before starting (your agent does this on `main`; see AGENTS.md §0). Mark each step **done** only after a checker who did not do it has passed it.

Setups and frames are counted from the shot plans. All 9 scripts have checked plans.

| Script | Scene | Setups / frames | Shot plan | Plan check | Room picture | Camera specs | Setup plates | Sheets | Frames on page | Owner |
|---|---|---|---|---|---|---|---|---|---|---|
| r1-01 | 1. Lane near Aminabad | 2 / 2 | done | done | Jimmy's (`place-lane`) | – | – | – | Jimmy's redraw: see the dashboard | Jimmy (redraw, 10 Dec) |
| r1-02 | 2. Saxena dining room, lunch | 13 / 31 | done | done (rebuilt to the seating ruling) | Jimmy's (`place-saxena-dining_a`, `_b`) | – | – | – | Jimmy's redraw: see the dashboard | Jimmy (redraw, 10 Dec) |
| r1-03 | 3. Lane in Chowk | 1 / 1 | done | done | Jimmy's (`place-chowk-exterior`) | – | – | – | Jimmy's redraw: see the dashboard | Jimmy (redraw, 10 Dec) |
| r1-04 | 4. Chowk dining room | 9 / 21 | done | done | Jimmy's (`place-chowk-dining_a`, `_b`) | – | – | – | Jimmy's redraw: see the dashboard | Jimmy (redraw, 10 Dec) |
| r1-05 | 5. Saxena dining room | 10 / 25 | done | done (rebuilt to the seating ruling) | Jimmy's (same room as 2) | – | – | – | Jimmy's redraw: see the dashboard | Jimmy (redraw, 10 Dec) |
| r1-06 | 5 (continued) | 9 / 16 | done | done (rebuilt to the seating ruling) | Jimmy's (same room as 2) | – | – | – | Jimmy's redraw: see the dashboard | Jimmy (redraw, 10 Dec) |
| r1-07 | 6. Saxena courtyard | 1 / 1 | done | done | Jimmy's (`place-courtyard`) | – | – | – | Jimmy's redraw: see the dashboard | Jimmy (redraw, 10 Dec) |
| r1-08 | 7. Madhavi's room | 19 / 43 | done | done | Jimmy's (`place-madhavi-room_a`, `_b`) | to redo for Jimmy's room | – | – | Jimmy's redraw: see the dashboard | Jimmy (redraw, 10 Dec) |
| r1-09 | 8. Sitting room | 13 / 29 | done | done | Jimmy's (`place-sitting-room_a`, `_b`) | to redo for Jimmy's room | – | – | Jimmy's redraw: see the dashboard | Jimmy (redraw, 10 Dec) |

**Totals:** 76 setups, 169 frames.

## Log
- 11 Dec: Vivek's agent applied the cast-book clean-up. Jimmy's 16 full-length pictures are the costume cards (Madhavi's two after-bath cards wait for a towel picture) and are in `references/cast/` with his faces; the scripts' Wardrobe lines and the dashboard's character text describe his people; every storyboard frame Jimmy has not yet redrawn shows a 'being redrawn' card (his redrawn frames are kept as he saved them) and every prop a 'picture to come' card; the old cast's and old rooms' pictures, plates, sheets, frames and prompts are removed from `references/`, `storyboard/` and `plans/` (git keeps them). Registry ids wait for uploads, except the job ids of the four checked Scene 4 character sheets (Vimla, Gopal, Avinash, Rashmi). Waiting for its independent check.
- 11 Dec: Vivek's agent claimed the clean-up that makes the whole repo match Jimmy's cast book, on Vivek's instruction. Jimmy's 16 faces are final and do not change. The work: add Jimmy's 16 full-length pictures, sharpen his 7 small portraits (same faces, checked), rewrite the look and costume text in the scripts and dashboard to describe his people, and blank every picture left over from before his cast and rooms (costume cards, storyboard frames, references). Jimmy's storyboard-redraw claim stands: his new frames overwrite the blanks. Progress: applied 11 Dec; waiting for an independent check.
- 10 Dec: Jimmy (via Codex) claimed the 169-frame Episode 1 storyboard redraw with the approved Hindi cast and final Lucknow locations.
- 10 Dec: Jimmy (via Codex) updated all 11 dashboard location cards from the final Lucknow location references for Scenes 1–8. Paired cards share the supplied room view when the cast and crew have one reference.
- 10 Dec: Jimmy (via Codex) replaced all 16 casting portraits with the approved Hindi portraits from the cast book.
- 10 Dec: invited Jimmy's GitHub account as a write collaborator (for cloud/GitHub-App agents where outbound SSH is blocked), kept the shared SSH team key active for Nishant, and updated `AGENTS.md`, `JOIN_THE_TEAM.md`, `TEAM_GUIDE.md`, and `README.md` to support both GitHub-account/HTTPS and SSH (with port 443 fallback) plus Pillow image resizing.
- 9 Dec: dashboard auto-refresh done (open pages pick up published changes within about 15 s, clashes flagged, drafts kept); see TEAM_GUIDE §3–§4.
- 9 Dec: Vivek's agent claimed the dashboard auto-refresh (Nishant's request): pick up published changes every 15 s and on return to the tab; flag same-line clashes and keep drafts. Nishant: not starting his own version.
- 9 Dec: Nishant (via Codex) claimed the Scene 1 screenplay edit to clarify the opening laughter cue.
- 9 Dec: repo created. The Scene 7 pilot is in `storyboard/v3/` and failed its check: `storyboard/v3/checks/pilot-s7-check.md`. The fixes are in `tools/make_sheets.py`; see `notes/thinking.md`, section 4.
- 9 Dec: plan check done for scripts 01–08 (20 fixes; `plans/checks/plan-check-1.md`). Open: the Saxena dining-room seating for rows 56–94 (two readings of the script; the checker is ruling).
- 9 Dec: Saxena seating settled by the plan checker from the script (`plans/checks/plan-check-3-seating.md`): Maansi on the daybed at the kitchen end; Reena in the courtyard-end chair (an assumption, the script is silent); from row 67 Savitri on the daybed beside Madhavi's chair, with Vinay standing by his own empty chair; Madhavi in the courtyard-end chair from row 78; the serving aisle behind the daybed. Plans for scripts 02, 05 and 06 are being rebuilt to match; those scenes stay blocked until then.
- 9 Dec: plans for scripts 02, 05 and 06 rebuilt to the seating ruling and checked; Saxena dining-room pictures being drawn. Scene 7 has camera specs and 19 setup plates (under check).
- 9 Dec: rulings on the plan checker's Saxena points: CAM 14's near-level row accepted; the camera helper's close calls kept (Reena outside CAM 09, Madhavi outside CAM 14, Savitri covered in CAM 28); Maansi stepped aside in CAM 37 accepted; a camera spec's lens now overrides the script's printed lens in the prompt (CAM 35 at 28 mm). CAM 63 keeps the Nafees chair's picture: crowded setups use the cast lineup.
- 9 Dec: the shared team write key saved its first change (this line).
