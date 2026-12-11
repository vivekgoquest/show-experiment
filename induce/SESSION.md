# Session run sheet: take 1 (clip 11), in Studio and in Story

**Today: take 1 in Studio and in Story.**
- About 200 credits a take. Up to 3 takes a format, so at most about 1,200 credits.
- Every retake is agreed at the table first.
- Vivek presses every paid button, after Jimmy reads the price aloud.
- Nobody ever presses "Film and cut →".

Take 1 = clip 11: Scene 4, the Chowk dining room, 25 s at 720p.
Its lines: `r1-04:L26:1` Rashmi, `r1-04:L27:1` Vimla, `r1-04:L28:1` Rashmi.

**Three rules from the rehearsal:**
- **Never reload an Induce tab once filling starts.** It wipes the screen. Studio: start again at step 6. Story before Send: start again at step 21. Story after Send: send nothing more until Vivek has seen whether the chat and its plan are still there.
- **Sound starts OFF.** Switch it on, or the take has no voices.
- **Read the price on the button aloud just before every press.**

## The run

**Before any press (0 credits)**
1. Open tabs: Induce STUDIO, Induce STORY, Billing → Usage & analytics. Note the balance.
2. Jimmy approves room fix 3 (the fish taken out of the dish). If not, nothing is pressed.
3. Nishant reads take 1's three lines in `hindi-scene4.md`. Any fix: appendix B.
4. The assistant runs the checks (appendix B). Each take is pasted only after its checks pass (check 2 with no judge's answers: Vivek's call, aloud). Nishant compares the Studio take's 8 pieces.
5. The assistant runs `tools/take-pictures.sh`. Jimmy checks the 9 pictures in its folder are his.

**Studio (tab 1): fill once, in this order**

6. A fresh STUDIO screen. Never the rehearsal's "New Project": if the strip shows the old room picture (fish in the dish), leave it.
7. Switch to **Video**.
8. Model: **Seedance 2.5**.
9. Aspect: **16:9**.
10. Length: **25s**.
11. Resolution: **720p**.
12. Takes counter: leave it at **1** (it reads "1/4").
13. Sound: click until it reads **"Native audio on (click to mute)"**.
14. "+": upload the 9 pictures **one at a time, in this order**. Check the bottom strip:
    vimla-face, vimla-full, gopal-face, gopal-full, avinash-face, avinash-full,
    rashmi-face, rashmi-full, chowk-dining-room.

15. The assistant copies the prompt again (appendix C) and pastes it with Cmd+V.
    **Generate is now live. Never press Enter or Return in the box.**

16. Check the box ends "…as Vimla sits still over her rice".
17. The tags, top to bottom, in the step 14 order. The 5 lines under [REFERENCES] start with "as".
    On each: click just before "as", **type a space**, then "@" and the name; click the match.
    - Vimla: `@vimla-face`, `@vimla-full`. Gopal: `@gopal-face`, `@gopal-full`.
    - Avinash: `@avinash-face`, `@avinash-full`. Rashmi: `@rashmi-face`, `@rashmi-full`.
    - The dining room: `@chowk-dining-room`.
    - Read each tag after the click. If "@" opens no list: stop. Nobody presses; Vivek decides.
18. Check all of it:
    - The bar: Video · Seedance 2.5 · 16:9 · 25s · 720p · 1/4 · Native audio on.
    - START FRAME, END FRAME and SOURCE VIDEO are empty. The box holds 9 tags.
    - The strip holds exactly the 9 pictures, in the step 14 order ("9/30 img"), and nothing else.
19. **Hands off:** the assistant saves the prompt (appendix E) and lets go of the mouse and keys. Jimmy reads the price on Generate aloud. It must be **200**, or nobody presses.
20. Vivek says "200" and presses **Generate**, once. The assistant logs the time.

**Story (tab 2), while Studio renders**

21. On STORY, the quality menu reads **Cinematic**. Leave it.
22. "+": the same 9 pictures, in the same order. If it will not take all 9: stop. Nothing is sent; Vivek decides.
23. The assistant runs the Story copy command (appendix D) and pastes with Cmd+V. Never Enter.
24. Check the box starts and ends with the two lines the copy command printed. The end reads "…the price of filming this one clip."
25. **Hands off.** **Send can spend, and no price shows.** Vivek says "Send" aloud and presses it. The assistant logs the time.
26. Tab 3, Usage & analytics: any charge from that Send goes in the log.
27. **The plan appears with an orange "Film and cut →" button. Never press it** (about 1,000 credits in one click).
28. Read the plan, free: Workspace → Script, Scenes. Jimmy: one clip of about 25 s, the four people and nobody else. Nishant: the three lines in Scenes, word for word against `hindi-scene4.md`. Anything wrong: appendix D, before any film command.
29. Jimmy reads the Director's filming price aloud. No price shown: ask for it (appendix D); never type a film command without one. Above 250: stop.
30. Vivek repeats the price aloud, types `Film only clip 1.` (or the Director's own name for the clip) and presses Send. The assistant logs the time.

**When a take lands**

31. Download it, Vivek watching. Judge it against the pass test (appendix E). Log one row.
32. Keep it, agree one retake (one change; at most 3 takes a format), or stop.

**After**

33. When "Held for running jobs" reads 0, read the balance (appendix G).
34. If wanted, delete the rehearsal's extra "New Project".

---
---

# Appendix: the detail behind the run

*Everything above the double line is the session. Everything below is detail, in the same order.*

## A. People, screens and files

**Who sits where**
- **Vivek:** at the keyboard and mouse. The only one who presses Generate in Studio or Send in Story.
- **Jimmy:** beside Vivek, facing the main screen. Approves room fix 3; judges faces, clothes, room and props; reads each price aloud.
- **Nishant:** at a second screen with the Hindi sheet open, wearing headphones. Corrects the Hindi; judges words and lips.
- **The assistant** (Claude Code on Vivek's Mac): edits files, runs the checks, copies and pastes, fills free boxes, keeps the takes log. It never presses a paid button.

**Screens**
1. Chrome, tab 1: Induce **STUDIO**. Tab 2: Induce **STORY**. Tab 3: **Billing → Usage & analytics** (every charge, and anything "Held for running jobs").
2. Terminal, in this folder.
3. Nishant's screen: `hindi-scene4.md`.
4. Jimmy's screen: room fix 3, and the four Higgsfield reference sheets. The sheets are for his eyes and later work only. They are **not** attached to take 1: a sheet shows the same person several times, which can make a model draw duplicates.

**Only one screen at the table?** Nishant reads `hindi-scene4.md` on a laptop, tablet or printout, and Jimmy sees room fix 3 the same way. Open files in a separate window; never move an Induce tab to another page.

**Files at the table**

| What | Where | State |
|---|---|---|
| The Taruma script, Scene 4 (the contract) | `script/r1-04.txt` in the repo | Its lines are in Devanagari |
| The Hindi sheet, Scene 4 | `hindi-scene4.md` | Draft. Nishant corrects it live |
| The Studio take | `take1-studio.txt` | Taruma linter: 0 errors. 8 spoken pieces. The contract's own cameras, CAM 17 and CAM 18 |
| The Story script | `take1-induce.txt` | Checks 2 and 3 (appendix B) |
| The 9 pictures to upload | the folder `tools/take-pictures.sh` prints | Named copies of Jimmy's own pictures in the repo (`references/cast/<name>/face.jpg` and `outfit.jpg`) for the four people, and room fix 3 (`references/places/s4-chowk-dining-fix3.jpg`) |
| The four reference sheets | Jimmy's screen | For his eyes only. Not attached to take 1 |
| Checks 2 and 3 | On Vivek's Mac, not in the repo (they hold the full text of Induce's private guide) | Appendix B |
| The takes log | `takes-log.csv` | Header only |

**If a picture in the printed folder is not Jimmy's** (step 5): nothing is uploaded. The assistant puts his own picture in place in the repo's `references/` and runs the script again.

**If the script stops with "MISSING":** it has copied nothing. The assistant puts the missing picture in place and runs it again.

**If Jimmy rejects room fix 3:** neither take is pressed. His own picture shows a fish in the dish, and the script says the dish is empty. He says what is wrong, the assistant makes fix 4, and Vivek presses for it.

## B. Nishant's live fix, and the checks

**A correction goes in this order.** The assistant does it; Nishant watches the screen.
1. **The Taruma script first.** Change the line in `script/r1-04.txt`. Nishant reads the changed line back.
2. **Then both prompts:** the Story script (`take1-induce.txt`) and the Studio take (`take1-studio.txt`). The Studio take splits each line into short pieces, so the change may land in one piece.
3. **Then the Hindi sheet.** Change the line's own row in `hindi-scene4.md` (and in `hindi-all.md`) to the new words, so Nishant always compares against the current words. Then add one line to "Corrections" at the end of `hindi-scene4.md`: line id and speaker, old words → new words, "Nishant", the time.
4. **Then the checks below.** Nothing is pasted into Induce until they pass.
5. **If Story has already read the script** (after step 25): the assistant pastes a prepared message giving the Director the corrected line, word for word; Vivek sends it. Nishant reads the line back in Workspace → Scenes before any film command.
6. **If the Studio box is already filled** (after step 15): redo it by the Studio retake steps (appendix C).

- **Word limit:** clip 11 holds at most 50 spoken words (2 a second × 25 s). It has 37 now.
- **A fix to any line after `r1-04:L28:1`** goes into the script, its row in the sheet and the Corrections list only. It changes no prompt for take 1.

**Which check covers which take**

| Take | Checked by |
|---|---|
| Story script (`take1-induce.txt`) | Check 2: Induce's guide; it applies only to the Story script. Check 3: word for word the Taruma script |
| Studio take (`take1-studio.txt`) | Check 3: word for word the Taruma script. The Taruma linter: 0 errors. Nishant compares its 8 spoken pieces with the Hindi sheet |

**The commands** (Terminal, in this folder). First set four names, one line each:
- `CHECKS`, the checks folder (on Vivek's Mac, not in the repo, because it holds the full text of Induce's private writing guide): type `CHECKS=`, drag the checks folder from Finder after the =, then press Return.
- `SCRIPT`, the Taruma script: type the line below as it is; it finds the script from the repo.
- `LINT`, the Taruma linter (on Vivek's Mac, not in the repo): type `LINT=`, drag `lint.mjs` from Finder after the =, then press Return.
- `JUDGE`, a judge's answers for `take1-induce.txt`: if a judge has answered, type `JUDGE=`, drag the answers file after the =, then press Return. If not, type `JUDGE=` and press Return.
```
SCRIPT="$(git rev-parse --show-toplevel)/script/r1-04.txt"
```

Then run these six, in order. What each must print:
1. Nothing. A `MISSING:` line names any file that is not there.
2. `ALL PASS`: the checks themselves still work.
3. `CHECK 3 STORY PASS`, then `CHECK 3 STUDIO PASS`: each take says exactly what the Taruma script says for clip 11.
4. `CHECK 2 PASS`: the Story script follows Induce's guide, for 25 seconds.
5. `"errors": 0`: the Taruma linter on the Studio take.
6. The Studio take's 8 spoken pieces, in order.
```
for f in "$SCRIPT" "$LINT" take1-induce.txt take1-studio.txt "$CHECKS/check-fidelity.mjs" "$CHECKS/check-induce.mjs" "$CHECKS/induce-prompt.mjs" "$CHECKS/induce-guide-rules.json" "$CHECKS/run-tests.mjs"; do [ -s "$f" ] || echo "MISSING: $f"; done
(cd "$CHECKS" && node run-tests.mjs | tail -1)
node "$CHECKS/check-fidelity.mjs" "$SCRIPT" 11 take1-induce.txt --cut-list cut-list.csv > "$TMPDIR/check3-story.json" && echo "CHECK 3 STORY PASS" || echo "CHECK 3 STORY FAIL: open $TMPDIR/check3-story.json"
node "$CHECKS/check-fidelity.mjs" "$SCRIPT" 11 take1-studio.txt --cut-list cut-list.csv > "$TMPDIR/check3-studio.json" && echo "CHECK 3 STUDIO PASS" || echo "CHECK 3 STUDIO FAIL: open $TMPDIR/check3-studio.json"
node "$CHECKS/check-induce.mjs" take1-induce.txt 25 --packet "$TMPDIR/judge-packet.json" ${JUDGE:+--judge} ${JUDGE:+"$JUDGE"} > "$TMPDIR/check2.json"; grep -q '"ready": true' "$TMPDIR/check2.json" && echo "CHECK 2 PASS" || echo "CHECK 2 NOT PASSED: open $TMPDIR/check2.json"
node "$LINT" take1-studio.txt | grep '"errors"'
grep -oE '[A-Z][a-z]+ says in Hindi( \([^)]*\))? \{[^}]*\}' take1-studio.txt
```

- **Check 2 passes only when it prints CHECK 2 PASS,** which needs a judge's answers (`JUDGE`): yes/no answers from a judge who did not write the Story script. The answers are tied to the script's exact text, so any change to `take1-induce.txt`, a live Hindi fix included, means the judge answers again. Without answers, check 2 has not passed, though `check2.json` still shows whether the count rules pass (`"ready": false`). Pasting the Story script without a judge's answers is Vivek's call, made aloud at step 4.
- **Check output goes to `$TMPDIR`,** never into this folder.
- **How the 8 pieces map to the lines:** pieces 1 and 2 = `r1-04:L26:1` Rashmi; pieces 3 and 4 = `r1-04:L27:1` Vimla; pieces 5 to 8 = `r1-04:L28:1` Rashmi. Nishant reads them against the sheet: every word, same speaker, same order, nothing added.

## C. Studio detail

**Notes on steps 6 to 20**
- **6:** uploading makes a new project. The rehearsal's "New Project" opens in its own Studio view and holds the old room picture, with the fish in the dish. If the strip shows that picture, this is the rehearsal project, not a fresh Studio.
- **7 to 11:** the Video switch sits left of the box. Aspect, length and resolution start on Auto, 4s and 480p.
- **12:** above 1 was never priced.
- **13:** the switch reads "Native audio off (click to include when supported)" until clicked, then "Native audio on (click to mute)".
- **14:** "+" opens the pictures panel. Read the order in the strip at the bottom ("9/30 img"). The grid above it shows the newest first.
- **15:** copy again just before pasting: the clipboard changed once during the rehearsal.
- **17:** what the tag test showed (11 Dec, 11:42 to 11:45, 0 credits):
  - An "@" typed at the very start of a line opens no list. Type a space first.
  - A tag shows as a small thumbnail with the file name. Induce adds one space after it; the text around it is unchanged.
  - Tag in the upload order. Whether the strip follows the tag order or the upload order is not known, so both are kept the same.
  - "@vimla" lists both of Vimla's pictures, so read each tag after the click. Never Enter.
- **18:** inserting a tag attaches its picture to the strip, and deleting the tag does **not** detach it. So the strip, not the box, says what is sent. A wrong picture is removed from the strip itself, with its ×.
- **19:** any number but 200 means a setting is wrong: recheck step 18.
- **20:** go to Story while it renders.

**The copy command** (run just before the paste, step 15):
```
sed -n '/^\[INTENT\]/,$p' take1-studio.txt | sed -E 's/@[a-z-]+ //g' | pbcopy
```
- It copies from `[INTENT]` to the end. The notes above the dashed line are never pasted.
- It leaves out the 9 tag names, so the 5 `[REFERENCES]` lines start with "as". A tag name that is pasted, not clicked, stays plain text and links to nothing. The real tags go in by clicking (step 17).
- The paste is 6,211 characters. The rehearsal pasted 6,220 with no limit shown.

**What the rehearsal showed** (11 Dec, 10:55-11:11, 0 credits spent):
- **Prices on the Generate button:** 25 s at 720p = 200; 30 s at 720p = 240; 4 s at 480p = 14.4. Sound, pictures and prompt length do not change it.
- **Generate** is grey only while the box is empty. One letter or one tag makes it live.
- **Sound** reads "Native audio off (click to include when supported)" until clicked.
- **Pictures are linked by file name.** Typing "@vimla" lists Vimla's pictures; clicking one inserts a tag reading its file name. A typed tag that was not clicked links to nothing.
- **Nothing adds words.** There is no prompt-enhance switch. The style panel (the stacked-squares button) has no card on. Characters reads "0 selected".
- **The Devanagari** pasted whole and displayed correctly.
- **A reload** goes back to pictures mode, 4 s, 480p, sound off, and drops every picture.
- **Uploading made a new project.** The rehearsal's "New Project" holds the old room picture, with the fish in the dish. It is not for the live take.

**Leave alone in Studio:** "Clear" beside the strip (it drops every picture), "Lock references" (not tested), the style panel, Characters, START FRAME, END FRAME, SOURCE VIDEO.

**If something goes wrong**
- **A reload happened:** start again at step 6.
- **"@" opens no list, even after a space:** stop. Nobody presses; Vivek decides.
- **A tag shows the wrong picture:** delete the tag and insert the right one. Then remove the wrong picture from the strip with its ×: deleting its tag left it attached.
- **The strip is not exactly the 9, in order:** nobody presses. Remove any extra picture with its ×. If one is missing or the order is wrong, Vivek decides.
- **Generate reads anything but 200:** recheck step 18. Nobody presses until it reads 200.

**A Studio retake, step by step** (one change, agreed at the table):
1. Stay on the Studio tab. Never reload.
2. The assistant makes the one change in `take1-studio.txt` (a Hindi change goes the appendix B way) and re-runs the appendix B checks for the Studio take.
3. If the change drops the 4 full-length pictures: their tags and words come out of `[REFERENCES]` in the file, and vimla-full, gopal-full, avinash-full and rashmi-full come out of the strip, each with its ×. The strip then holds 5: vimla-face, gopal-face, avinash-face, rashmi-face, chowk-dining-room.
4. In the box: Cmd+A, then Delete. The assistant copies again (the command above) and pastes with Cmd+V.
5. The tags go in again by clicking, as in step 17, one for each picture in the strip, in the strip's order.
6. Check steps 16 to 18 again: the end of the box, the tags, the bar (sound included) and the strip.
7. Then steps 19 and 20: hands off, the price read aloud (200), Vivek presses, a new row in the log.

**When the take lands:** the assistant downloads it with Vivek watching (Download has never been clicked before). It goes into the takes folder outside the repo, `$HOME/Desktop/induce-takes/11/` on Vivek's Mac, named by its take ID (for example `11-studio-1.mp4`). The assistant makes that folder before the session.

## D. Story detail

**Notes on steps 21 to 30**
- **21:** the quality menu sits beside the Send arrow, at the right of the box.
- **22:** the rehearsal uploaded no pictures in Story, so this is the first time "+" is given 9.
- **24:** the copy command prints the first and the last line it copied. The box must start and end with them.
- **25:** Send is that arrow. Nothing on the page says what it costs.
- **26:** log that Send as its own row, take ID `11-story-send`, with the credits it charged (0 if none) and the verdicts left empty. Look again after every later Send.
- **27:** the plan comes with the orange buttons. None of them is pressed today (see "Leave alone today" below).

**The copy command** (step 23): the Story script, a blank line, then our message, in one paste. If the script carries notes above a dashed line, only the part below the line is copied. If the file is missing or empty, it copies nothing and says STOP.
```
if [ -s take1-induce.txt ]; then
  { if grep -q '^-----' take1-induce.txt; then awk 'f; /^-----/{f=1}' take1-induce.txt; else cat take1-induce.txt; fi
    printf '\n\n%s\n' "Plan this script as one clip of about 25 seconds: Seedance 2.5, 720p, 16:9. Keep every spoken line exactly as written. Use the attached photos as they are for the four people and the room. Do not draw new references and do not make a storyboard. Do not film anything yet. Show me the plan and the price of filming this one clip."; } | pbcopy
  pbpaste | awk 'NF{print "FIRST: " $0; exit}'; pbpaste | awk 'NF{l=$0} END{print "LAST:  " l}'
else
  printf '' | pbcopy; echo "STOP: take1-induce.txt is missing or empty. Nothing copied; the clipboard is now empty."
fi
```

**What the screen offers** (rehearsal, 11 Dec):
- The box takes pasted text in full, or one file through "Upload your script" (.pdf .fountain .fdx .fdr .celtx .txt .md .docx). We paste: that is what was tested.
- The quality menu offers Default, Draft, Refined and Cinematic (ticked). It shows no prices.
- Nothing on the page says what Send costs, so Send is the first step that can spend.
- An earlier visit (not re-tested) saw the agent answer with a brief and a plan, end each turn with a priced "NEXT" offer, and wait for a typed yes before filming. Casting drawings cost 4.6 each.

**Reading the plan (step 28).** Each reply below is a prepared message the assistant pastes; Vivek sends it.
- **More than one clip:** "Make it one clip of about 25 seconds. Do not film yet."
- **It asks how to cast:** "upload a reference photo", with Jimmy's pictures. Never "create them from the written description".
- **It offers a storyboard:** no (Vivek, 11 Dec).
- **It wants to draw a person** (4.6 credits each): Vivek decides from the price it states. Jimmy approves every drawing before filming. The assistant logs it.
- **A line in Scenes differs from `hindi-scene4.md`:** the line from the sheet, word for word, asking the Director to use it exactly. Nishant reads it back in Scenes.

**The film command (steps 29 and 30)**
- **No price shown:** "What will filming this one clip cost? Do not film yet." Never type a film command before the price is known. In Jimmy's project, typing "film only shot 1" was itself the go-ahead: "Filming charged 208 credits for 26s."
- Use the Director's own name for the clip if it differs, for example "shot 1".

**Leave alone today:** "Film and cut →", "Adjust any shot setup first →", "Regenerate in Story", "Assemble with score", and any orange button this sheet does not name.

**What "retake" means today**
- **Studio:** a fresh Generate with one change, by the Studio retake steps (appendix C), the price read aloud again.
- **Story:** typing `Re-film clip 1` after the Director has stated its price.
- **Never** the clip viewer's Retake, Change or Extend buttons. Retake and Change charge for the whole clip, and Extend currently fails.

## E. Judging a take together

Watch each take twice: once with sound, for the words; once on mute, for faces, clothes, room and props.

**The pass test. A take passes only when all five pass: faces hold; the Hindi is word for word, with matching lips; the room holds; the props start where the script says; the clothes match Jimmy's pictures.**

| Check | Pass means | Judge | Log column |
|---|---|---|---|
| Faces | Vimla, Gopal, Avinash and Rashmi are each clearly Jimmy's person whenever they are in frame. Nobody extra appears | Jimmy | `verdict_faces` |
| Hindi | Every word of `r1-04:L26:1` Rashmi, `r1-04:L27:1` Vimla and `r1-04:L28:1` Rashmi, in order, with nothing added. When the speaker's mouth is in frame, the lips match the line; nobody else's lips move to the words. In Studio, CAM 17 sees Rashmi from behind for her first line, so her lips may not show there | Nishant | `verdict_hindi` |
| Room | Jimmy's room in every shot: green walls, one barred window with green shutters, the dark table, the sideboard. No second window | Jimmy | `verdict_room` |
| Props | At the start, every piece of fish is in the curry pot, the ladle rests in the pot, and the serving dish and Vimla's katori are empty. One piece is lifted and stays in the ladle to the end | Jimmy | `verdict_props` |
| Clothes | Each of the four wears the clothes in Jimmy's full-length picture: Vimla's blue sari, Gopal's pale rose shirt, Avinash's small-print kurta, Rashmi's cream print sari and brick-red blouse, and each one's glasses | Jimmy | `verdict_clothes` |

- **Why clothes fail a take:** the next 7 takes in this room continue from this one, so a changed costume breaks all of them.
- **The Faces fix costs the clothes pictures.** Dropping the 4 full-length pictures (the first Faces fix in Studio) also drops the pictures that show the clothes; only the Wardrobe line is left. The three agree on that trade before the retake; the clothes are still judged.
- **Write anything else in the notes, without failing the take for it:** the order of the cameras, the acting, subtitles, music. Vivek decides whether one of these sinks the take.

**The takes log: one row for each press**
- `take_id`: `11-studio-1`, `11-studio-2`, `11-story-1`, and so on; Story's first Send is `11-story-send`. `clip`: `11`. `format`: `studio` or `story`.
- `started`: the time of the press.
- `credits`: the price read aloud. If Usage & analytics shows a different charge, put that number here and say so in the notes.
- `verdict_faces`, `verdict_hindi`, `verdict_room`, `verdict_props`, `verdict_clothes`: `pass` or `fail`.
- `decision`: `keep`, `retake` or `stop`.
- `notes`: what failed and when (in seconds), the one change for the retake, and the render minutes. Put the notes in double quotes if they contain a comma.
- **Before each press** (step 19 in Studio, step 25 in Story), the assistant saves the prompt behind it under the take ID: `cp take1-studio.txt 11-studio-1.prompt.txt` (Story: `cp take1-induce.txt 11-story-1.prompt.txt`).

Example row (made up):
```
11-studio-1,11,studio,14:05,200,fail,pass,pass,pass,pass,retake,"Gopal's face drifts on CAM 18 at 14 s; retake drops the 4 full-length pictures; render 6 min"
```

**When to retake, and when to stop**
- **Retake only if a check failed,** and only once the three agree at the table. Each format gets at most 3 takes (`PLAN.md`, section 6, decision 3).
- Each retake changes one thing, written in the notes. Any change to a prompt re-runs the checks in appendix B.
- **The first fix to try for each failed check:**
  - **Faces:** in Studio, drop the 4 full-length pictures (appendix C, retake step 3). In Story, ask it to use only the attached photo for that person.
  - **Hindi:** first, check the prompt against the script. If the prompt was wrong, fix it the appendix B way. If the prompt was right but a word was said wrong, Nishant writes how it should sound. In Story it goes in the script's HOW TO SAY line, and the checks re-run. Studio has no HOW TO SAY line and no tested way to steer a sound: Nishant's note goes in the log, and Vivek decides between a new take of the same prompt and leaving the word for the dub.
  - **Room:** Jimmy names the one change.
  - **Props:** reword how the props stand at the start, then re-run the checks.
  - **Clothes:** Jimmy names the one change. In Story, first ask it to dress each person as in their attached full-length photo.
- **Stop a format** when it has a take that passes (keep it), or after its third take.
- **Stop everything:** when about 1,200 credits are spent; when a price reads above 250; when Usage & analytics shows a charge that is not in the log, or a job "Held for running jobs" that nobody pressed.

## F. Budget for the session

| Line | Credits |
|---|---|
| First take in Studio (the button read 200 in rehearsal) | 200 |
| First take in Story (about 8 a second, as in Jimmy's project) | about 200 |
| Up to 2 more takes in each format (`PLAN.md`, section 6, decision 3: up to 3 takes a clip), each agreed at the table first | up to about 800 |
| **Most for the session** | **about 1,200** |

- Story's drawings, at 4.6 credits each, count toward the 1,200.
- One press above 250 credits: nobody presses.
- The takes counter stays at 1 (it reads "1/4"). Above 1 was never priced.
- Induce's connector for outside apps stays off. It can run jobs under 500 credits without anyone tapping.

## G. After the session, and the record

1. **Balance before** goes in the record at step 1.
2. **Balance after.** Wait until "Held for running jobs" reads 0, then read the balance in tab 3. The balance before, minus the balance after, should equal the total of the log's `credits` column. If it does not, list the charges from Usage & analytics in the notes.
3. **Into the repo.** The assistant commits these when Vivek asks:
   - `takes-log.csv`, every row;
   - the corrected lines in `script/r1-04.txt`, and the matching rows and Corrections list in `hindi-scene4.md` and `hindi-all.md`;
   - `take1-studio.txt` and `take1-induce.txt` as they stand, and each take's prompt (`<take_id>.prompt.txt`);
   - this sheet, with the record below completed.
4. **Never in the repo** (the repo is public):
   - the video files, and any still or frame taken from them;
   - the folder of 9 picture copies;
   - this session's check output and judge packets (they go to `$TMPDIR`), and any `work/` scratch folder;
   - the old pilot card, the rehearsal report and the Taruma linter, which stay on Vivek's Mac.
5. **Before the commit:**
   - Vivek checks by eye that the client's name appears nowhere.
   - The assistant runs this command in this folder, over every file in it. It must print nothing:
     `grep -rnIiE "$(printf '\342\202\271|\342\202\254|\302\243')|\bRs\b|\bIN[R]\b|\bUS[D]\b|rupe[e]|dolla[r]|lak[h]|cror[e]|[$] ?[0-9]{2,}|[$][0-9][.,]|[[:alnum:]._%+-]+@[[:alnum:].-]+\.[a-z]{2,}|(^|[^0-9a-z])[0-9]{10}($|[^0-9a-z])|\+[0-9]{2}[ -]?[0-9]{4}|/Use[r]s/|/hom[e]/|/privat[e]/|~[/]" .`
   - It looks for money figures other than credits, emails, phone numbers and local paths. (The `printf` part and the square brackets keep this line from matching itself.)

**The record** (filled in at the table)
```
Balance before:  ________   read at ____
Balance after:   ________   read at ____   held for running jobs: 0
Total of the credits column: ________   before − after: ________   match: yes / no
Kept take, Studio: ________   Kept take, Story: ________
Format for the remaining 62 takes: ________   (Vivek's call)
```

## H. Still not known (closes at the session or later)

| Unknown | Closes when |
|---|---|
| Whether "@" after a space opens the list inside the full pasted take (the tag test showed it does after a space) | Step 17 |
| Whether a tag for a picture already in the strip adds a second copy of it | Step 18: the strip must show exactly 9 |
| Whether Story's "+" takes the 9 pictures (the rehearsal uploaded none in Story) | Step 22 |
| Whether Induce cuts or rewrites the prompt after Generate | Reading the prompt Induce stored with the take |
| What Story's first Send costs; Story's prices for Default, Draft and Refined; whether Story asks before spending | Steps 25 to 30 |
| The render time, and whether Induce renders two jobs at once | Take 1 |
| What the takes counter does above 1, and its price | Not needed today: the counter stays at 1 |

*How this sheet is split: page one by the session's order (before, Studio, Story, when a take lands, after); the appendix by topic, in the same order. The two closest parts, C (Studio detail) and D (Story detail), were tested against each other: each holds only its own tab's buttons, copy command and retake steps. Nothing in the task is left out.*
