# Before the first take: the checklist

**First take = clip 11, Scene 4, the Chowk dining room (Vimla, Gopal, Avinash, Rashmi), 25 s at 720p, made twice: in Story (Induce's script format) and in Studio (our shot-by-shot format), about 200 Induce credits each. Vivek makes the first paid press (Generate in Studio, `SESSION.md` step 20) only when every item under "Before the first press" is ticked. "During the session" is what the three do at the table after that; nothing there is ticked beforehand.**

Spend: up to 3 takes in each format (item 3), about 200 credits each, so at most about 1,200 for the session, Story's drawings included. Every retake is agreed at the table first.

Status words: **ASSISTANT**, **VIVEK**, **JIMMY**, **NISHANT** (who must act next).

*Split: by when (before the first press, during the session, later); within "before", by kind of readiness (decisions, pictures, words, the Induce screen, the repo). Closest pair: item 14 (the Studio take's words and format checked) and item 15 (its staging re-tested): 14 checks what is written, 15 checks that the bodies can do it in Jimmy's room. Anything not needed for take 1 is under "Later", so nothing is left out.*

## Before the first press

### A. Decisions: all six agreed by Vivek, 11 Dec ("on decision - agree wiht your recommendations")
- [x] 1. Takes of at most 30 s instead of 45 (Seedance 2.5 stops at 30). Recommended: yes.
- [x] 2. The 63-take re-cut is the unit of work. Recommended: yes.
- [x] 3. Up to 3 takes a clip; aim for 1. Recommended: yes.
- [x] 4. The story is set in the present day. Recommended: yes.
- [x] 5. Write take 1 in Induce's own script format (its Director picks the shots), in our shot-by-shot format (Studio), or both. Recommended: both, one take each, because the answer sets the format for all 63 takes.
- [x] 6. GO for the spend up to take 1: about 200 credits for one format, about 400 for both, plus about 2 Higgsfield credits for room fix 3. Widened by item 3 to up to 3 takes a format (see "Spend" above).

### B. Pictures for take 1
- [x] 7. Jimmy's own 8 pictures for the four people are in the repo: `references/cast/<name>/face.jpg` and `outfit.jpg` for Vimla, Gopal, Avinash and Rashmi (the repo's latest local commit, 11 Dec). They are re-saved copies, so not byte-identical to Jimmy's files; all 8 were compared side by side with his files by eye (11 Dec) and are the same pictures. Jimmy's own look at step 5 is the final check.
- [ ] 8. Room fix 3 is in the repo at `references/places/s4-chowk-dining-fix3.jpg`: Jimmy's Chowk dining room with the fish taken out of the steel dish, because the scene starts with the fish in the curry pot. Made on Higgsfield; passed an independent check (only the dish and its reflection in the curry bowl changed). Added when the package is assembled. ASSISTANT.
- [ ] 9. Jimmy approves room fix 3 (`SESSION.md`, step 2). JIMMY. If he does not, stop: both takes start with the fish in the curry pot, so the assistant rewrites both openings and runs the checks again before anything is pressed.
- [ ] 10. `tools/take-pictures.sh` has made the 9 named copies (`vimla-face`, `vimla-full`, `gopal-face`, `gopal-full`, `avinash-face`, `avinash-full`, `rashmi-face`, `rashmi-full`, `chowk-dining-room`), and Jimmy has looked at all 9 (`SESSION.md`, step 5). ASSISTANT, JIMMY.

### C. Words for take 1
- [x] 11. Scene 4's lines are in Devanagari in the Taruma script, `script/r1-04.txt` (the repo's latest local commit, 11 Dec). The Studio take's 8 spoken pieces match its three lines word for word, same speakers (compared by script, 11 Dec). Whether the Hindi is right is Nishant's call (item 12).
- [ ] 12. Nishant reads take 1's three lines in `hindi-scene4.md` (`SESSION.md`, step 3). Any fix goes the contract-first way (`SESSION.md`, appendix B). Nothing else waits on him (Vivek, 11 Dec). NISHANT.
- [ ] 13. The Story script (`take1-induce.txt`) passes check 3 and check 2 (`SESSION.md`, appendix B). Check 2 passes only with a judge's answers; with none, Vivek rules aloud at step 4 whether to go on the count rules alone, and this item is ticked with his ruling. ASSISTANT, VIVEK.
- [ ] 14. The Studio take (`take1-studio.txt`) passes check 3 and the Taruma linter (0 errors, 0 warnings on 11 Dec), and Nishant has compared its 8 spoken pieces with his sheet (`SESSION.md`, step 4). ASSISTANT, NISHANT.
- [ ] 15. Take (b)'s staging is re-tested by an independent checker against room fix 3 and Taruma's check 29 ("plausible kinetic transitions"), and the result is written here. No result is recorded yet. ASSISTANT.
- [ ] 16. The plan, this checklist, the run sheet and both prompts are re-checked by an agent that did not write them, after the 22 review findings of 11 Dec were fixed. ASSISTANT.

### D. The Induce screen (0 credits, nothing pressed)
- [x] 17. Rehearsal done 11 Dec 10:55-11:11, 0 credits (balance 18,116.4 before and after). Report: `REHEARSAL.md` with its screenshots, kept on Vivek's Mac, outside the repo. What it changed:
  - Studio prices: 25 s at 720p = 200, 30 s = 240, 4 s at 480p = 14.4. Sound, pictures and prompt length do not change the price. The takes counter reads "1/4": keep it at 1.
  - Sound is OFF by default: switch it on ("Native audio on (click to mute)"), or the take has no voices.
  - A reload wipes everything (mode back to pictures, sound off, all pictures dropped). Fill the screen once, never reload, and read the button (200) aloud just before pressing.
  - No prompt-enhance switch; no style card on. The 6,220-character Devanagari take pasted whole and displayed correctly. Copy the take again just before pasting: the clipboard changed mid-rehearsal.
  - Pictures are linked by file name: "@vimla" finds Vimla's pictures, and clicking inserts a tag reading the file name. A typed tag that was not clicked links to nothing.
  - Story takes pasted text in full, or one file. The quality menu shows no prices. Nothing says what Send costs, so Send is the first step that can spend.
- [x] 18. Tag test done 11 Dec 11:42-11:45, 0 credits. What it changed:
  - An "@" typed at the very start of a line opens no list: type a space first. Every `[REFERENCES]` line starts with a tag, so every one needs the space.
  - Inserting a tag attaches its picture to the strip; deleting the tag does not detach it. Before Generate, the strip must show exactly the 9 pictures, in the upload order, and nothing else. A wrong picture is removed from the strip itself.
  - Tag in the upload order: whether the strip follows the tag order or the upload order is not known, so both are kept the same.
  - A tag shows as a small thumbnail with the file name; Induce adds one space after it.
  - The rehearsal's "New Project" opens in its own Studio view, with the old room picture. The live take starts in a fresh Studio.

### E. The repo
Vivek: "We consolidate everything in the GitHub repo and then Jimmy, me, and Nishant later in the day will sit together and do the generation together."
- [ ] 19. Everything for the session is in the GitHub repo: in `induce/`, the plan, this checklist, the run sheet, the cut list, the Hindi sheets, both take 1 prompts and the picture script (checks 2 and 3 stay on Vivek's Mac, because they hold Induce's private guide); in `references/`, the 8 cast pictures and room fix 3. The check in `SESSION.md`, appendix G, prints nothing. ASSISTANT.

## During the session (after the first press; not ticked beforehand)
- Nishant corrects any Hindi live, contract first (`SESSION.md`, appendix B).
- Jimmy, Nishant and Vivek judge each take together against the pass test (`SESSION.md`, appendix E): faces hold; the Hindi is word for word, with matching lips; the room holds; the props start where the script says; the clothes match Jimmy's pictures.
- Every retake is agreed at the table first: one change, at most 3 takes a format.
- Jimmy sees the 4 reference sheets (not attached to take 1) and answers where the 16 faces came from (`PLAN.md`, section 7, unknown 16).

## Later: not needed for take 1
- The four reference sheets for Vimla, Gopal, Avinash and Rashmi (made on Higgsfield from Jimmy's pictures): for Jimmy's eyes and later work. Not attached to take 1, because a sheet shows the same person several times, which can make a model draw duplicates.
- Before take 2: whether Induce can continue a take (its Extend currently fails), and the join method.
- Before Vinay's first take: a picture of him wearing his spectacles.
- Before Scene 7: Madhavi after her bath (towel, no spectacles).
- Before their chains: room fixes for Madhavi's room and the sitting room; camera lists for the 14 joins.
- Before the lunch chain: the 8-person crowd test.
- Before production spend passes the balance: the top-up rule.
- The repo clean-up going live: useful for the team, not a blocker (Induce uses the local files).
