# Induce take 1: everything for the live session

**This folder holds everything Vivek, Jimmy and Nishant need to make take 1 together in Induce. Read `SESSION.md` first: its first page is the run of the session.**

- Take 1 = clip 11: Scene 4, the Chowk dining room (Vimla, Gopal, Avinash, Rashmi), 25 s at 720p.
- It is made in Story (Induce's script format) and in Studio (our shot-by-shot format, Seedance 2.5), about 200 credits a take.
- Up to 3 takes in each format, so at most about 1,200 credits. Every retake is agreed at the table first.
- Vivek presses every paid button. Jimmy reads each price aloud first. Nobody ever presses "Film and cut →".

For voice generation and lip-sync, use the Devanagari text in [voice-lines.json](voice-lines.json), indexed by panel, speaker and line. Off-screen dialogue is flagged. The screenplay’s Roman Hindi is a reading copy.

## Read in this order
1. `SESSION.md`: the run sheet. Page one is the numbered run; the appendix holds the detail.
2. `CHECKLIST.md`: what must be ticked before the first press.
3. `hindi-scene4.md`: Nishant's sheet. Take 1's lines are `r1-04:L26:1` Rashmi, `r1-04:L27:1` Vimla and `r1-04:L28:1` Rashmi.
4. `take1-studio.txt` and `take1-induce.txt`: the two prompts we paste.
5. `PLAN.md`: the plan for the whole episode, for after take 1.

## File map
*Split by where each file is: in this folder, or kept outside it. Closest pair: `take1-studio.txt` (in this folder) and the old pilot card (kept outside): the prompt replaces the card in the repo. Every file in this folder, other than this README, is listed.*

**In this folder**

| File | What it is |
|---|---|
| `SESSION.md` | The run sheet for the session |
| `CHECKLIST.md` | What must be ticked before the first press, and what happens at the table |
| `PLAN.md` | The Episode 1 plan: 63 takes, budget, roles |
| `cut-list.csv` | The 63 takes. The last two columns are the speech check. Its `r1_lines` column counts lines across the episode; it is not a line id |
| `cut-list-speech.md` | The speech check: about 2 spoken words a second |
| `hindi-scene4.md` | Scene 4's lines in Devanagari, by line id and speaker. Draft; Nishant corrects live, changes the line's row and logs each fix at the end |
| `hindi-all.md` | Every scene's lines in Devanagari, by line id and speaker. Draft |
| `take1-studio.txt` | The Studio prompt for take 1, with Induce's own picture tags and the contract's cameras (CAM 17 and CAM 18) |
| `take1-induce.txt` | The Story script for take 1, in Induce's format |
| `takes-log.csv` | One row per press. Header only for now |
| `tools/take-pictures.sh` | Makes take 1's 9 named picture copies and prints their folder. It checks all 9 sources exist before copying anything |
| Checks 2 and 3 | Not here: they stay on Vivek's Mac, because they hold the full text of Induce's private writing guide. Check 2 asks whether the Story script follows Induce's guide; check 3 whether each take says exactly what the Taruma script says. `SESSION.md` appendix B runs them |

**Kept outside this folder**
- In the repo: the Taruma script for Scene 4, the contract, `script/r1-04.txt` (its lines are in Devanagari); Jimmy's pictures, `references/cast/<name>/face.jpg` and `outfit.jpg`; room fix 3, `references/places/s4-chowk-dining-fix3.jpg`.
- On Vivek's Mac, never in the repo: the old pilot card (`take1-studio.txt` and `take1-induce.txt` take its place in the repo; its camera plan for take (b) is superseded), the research notes the plan cites, the Taruma linter, and the rehearsal report.
- The take videos and any still from them, in a takes folder on Vivek's Mac. They never go into the repo.
- Check output and judge packets go to the Mac's temporary folder (`$TMPDIR`), never into this folder.

## Pictures: what take 1 uploads
- **Run `tools/take-pictures.sh`, then upload the 9 pictures from the folder it prints,** one at a time, in the order `SESSION.md` gives (step 14 in Studio, step 22 in Story).
- The 9 names read plainly, because Induce tags each picture by its file name: `vimla-face`, `vimla-full`, `gopal-face`, `gopal-full`, `avinash-face`, `avinash-full`, `rashmi-face`, `rashmi-full`, `chowk-dining-room`.
- The script copies the repo's `references/cast/<name>/face.jpg` and `outfit.jpg` for Vimla, Gopal, Avinash and Rashmi (Jimmy's own pictures), and `references/places/s4-chowk-dining-fix3.jpg` for the room. If any of the 9 is missing, it says which and copies nothing.
- At the table, Jimmy looks at all 9 in the printed folder before anything is uploaded (`SESSION.md`, step 5).
- **The four reference sheets are not attached to take 1.** A sheet shows the same person several times, which can make a model draw duplicates. They are for Jimmy's eyes and later work.
- Pictures are not copied into this folder.

## The repo is public
No client name, no money figure other than credits, no local or personal paths, no phone numbers, no emails. Before any commit, run the check in `SESSION.md`, appendix G.
