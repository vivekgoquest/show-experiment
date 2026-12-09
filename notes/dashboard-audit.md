# Full Chrome audit of the locked dashboard

**Checker:** repo-verifier. I did not build any of this.
**Date:** 9 Dec 2026.
**Checked on:** `main` at commit **401ed0e**, the newest when I finished. The live page serves that commit: 5 live files have the same checksum as the clone (`index.html`, `data.json`, `fonts/fonts.css`, `img/sb-102.jpg`, `img/face-gopal.jpg`).
**Also run earlier on 77252da:** parts 1 to 4, with the same verdicts. Request totals differ slightly (247 then, 244 now).
**This file replaces my earlier report of the same name.** Most faults listed there were fixed in 401ed0e; section 0 answers the builder's seven fixes one by one.

## Verdict

**Parts 1 to 4 pass. In part 5, five of the six tasks pass, set-up access is not proven, and two instructions are wrong.**

| # | Part | Result | Main evidence |
|---|---|---|---|
| 1 | The live page | **Pass** | Pictures loaded per tab: 16, 16, 9, 19, 273. 0 broken. Console empty |
| 2 | Everything from GitHub | **Pass** | 244 requests: 237 from `vivekgoquest.github.io`, 7 made by my own screenshots, 0 from anywhere else. 0 failed |
| 3 | Freshness | **Pass** | Frame 102 is the new drawing. Barlow fonts loaded. Live files equal `main` |
| 4 | The lock | **Pass** | Text edit: exit 0. Character rename: exit 1. GitHub has only `main` |
| 5 | Instructions | **5 of 6 tasks pass; 1 not proven; 2 wrong instructions, 3 gaps, 4 stale statements** | Section 5 |

How this report is split: by the five parts in the request. I tested parts 1 and 2 against each other, because both count pictures: part 1 counts pictures shown, part 2 counts requests made. No part is missing.

## 0. The seven fixes in 401ed0e, one by one

Asked by the builder after the first version of this file. All run at 401ed0e, as local edits that were discarded, or in a throwaway copy that was deleted. No branches, no pushes.

Split by the builder's own seven items. I tested items 2 and 3 against each other, because both are about the founder's phrase: item 3 is the block, item 2 is the way out of it. No item is missing.

| # | Fix | Result | Evidence |
|---|---|---|---|
| 1 | README says what the guard does | **Pass** | Read: a structure change "is still stored in the history, but it is never published"; the phrase "is typed by hand; GitHub cannot verify who typed it" |
| 2 | §0 step 6: undo a bad save with `git revert` | **Pass when the lock is untouched. Fail when the lock was rewritten** | Run. Lock untouched: after the revert both checks pass. Lock rewritten: after the revert the phrase check still fails (trip item 2) |
| 3 | The approval hole | **Pass: closed** | Run, table below |
| 4 | Locked now | **Pass** | Speaker, off-screen flag, who is in a frame: each refused. New file, removed file, empty picture, text file named `.jpg`: each refused |
| 5 | Free lists; dialogue | **Pass** | Add a fact, remove a fact, add a wardrobe line, change a dialogue line's words: each accepted. Add or remove a dialogue line: refused. AGENTS §7 and the "Text fields" table both say so |
| 6 | `data.json` one field per line | **Pass for fields apart. Fail for neighbouring fields** | Run. Madhavi's `who` and frame 103's dialogue merged by themselves. Vinay's `who` and `wants` clashed (trip item 4) |
| 7 | COMPONENTS.md and §7 cover the four points | **Pass** | Below |

**Item 3, the two-save case.** Run in a throwaway copy with the workflow's own line.

| Save | What it changed | Structure check | Phrase check |
|---|---|---|---|
| Start, 401ed0e | – | exit 0 | exit 0 |
| 1 | Rename plus lock rewritten, no phrase | exit 0 | **exit 1** |
| 2 | Another person's ordinary text edit | exit 0 | **exit 1**: still blocked, so the hole is closed |
| 3 | Lock saved again, with the founder's phrase | exit 0 | exit 0 |
| 4 | Another ordinary text edit | exit 0 | exit 0 |

**Item 7, point by point.**
- **Picture sizes:** the table matches the real files for faces (16 of 16 at 524×700), looks (22 of 22 at 389×520), places (11 of 11 at 1400×790) and props (8 of 8 at 900×673).
  - Frames: the table says "1600 wide". The 21 new frames are. The 148 old ones are 1200 wide. So for a frame, "same size" in §7 means 1600 wide, not the size of the file being replaced. Worth one clause.
- **Registry note:** present. A page picture is separate from `references/`; a new face meant for future drawings also needs its id in `references/registry.json`.
- **Frames folder:** present. `storyboard/v3/frames/` holds 21 pictures, each identical to the page's file.
- **"If the page does not update":** present as §0 step 8.

**Item 1, one claim not checked:** that GitHub's file-path push rules exist only for organisation-owned repos. I did not look it up.

**One slip of mine, corrected:** my first wardrobe probe wrote to the wrong file, so its "accepted" did not count. I removed the stray file and ran it again properly: 5 lines became 6, check exit 0.

## What a teammate would trip on (worst first)

Split by what the teammate's agent is doing when it bites. I tested items 1 and 3 against each other, because both damage `data.json`: item 1 loses words, item 3 loses only the layout. Nothing I found is left out: every finding in section 5 is one of these seven or is listed under "Smaller notes".

1. **Bringing old text back undoes everyone's later text.**
   - AGENTS §7 says the picture recipe also works for "the text file".
   - Tested: `git checkout f946f15 -- docs/data.json` puts back the **whole** file, as one line in place of 4,562. The check passes.
   - Today no words are lost, because nobody has edited text since. From the first text edit on, this would silently undo every later edit by every person.
   - Fix: one line in §7. For text, read the old value with `git show <id>:docs/data.json` and retype that one field.
2. **A lock changed without the founder's phrase freezes the page, and the stated cure does not unfreeze it.**
   - Tested on a local stand-in for GitHub, with the workflow's own two check lines. Not run on GitHub.
   - The bad save: a rename plus `page_lock.py write`, no phrase. GitHub's second check would fail (exit 1). Correct.
   - The next person's local check **passes**, because the lock now matches. So §0 step 6 never fires. They only learn through step 8, when the page does not update.
   - They undo it with `git revert`, as step 6 and the workflow's own message say. The name is back to "Gopal" and the local check passes. GitHub's second check **still fails**: the revert is now the last change to the lock, and its message has no phrase.
   - The page stays frozen for everyone until someone types the founder's phrase.
   - Fix for the builder: pass when the lock's content equals its content at the last approved save, whatever the last message says.
3. **Re-saving `data.json` through a JSON tool rewrites every line.**
   - Tested: load and save with indent 2 changes 4,515 lines. Default settings give one line. The check passes both times.
   - Expected, not run: after such a save, anyone else's text edit clashes, because every line has changed.
   - The file's layout is reproduced only by `indent=1`, `ensure_ascii=False`, no final newline. No document says so.
   - Fix: say "change only the one line", or name the three settings.
4. **Edits on neighbouring lines clash.**
   - Tested: two people editing `who` and `wants` of one character: clash. Two people claiming rows r1-01 and r1-02 on the work board: clash.
   - Edits far apart merged by themselves (Madhavi's `who` and frame 103's dialogue).
   - §0 step 4 covers the cure (keep both). The agent must merge by hand; it is not automatic.
5. **Setup has two holes.**
   - **No teammate can save yet:** the repo has 0 deploy keys today.
   - **First contact fails on a fresh machine:** with no saved GitHub host key, a non-interactive ssh ends with "Host key verification failed". No document mentions it.
6. **The README and the work board's table are behind the handoff note.** Four statements disagree with `notes/handoff.md`; section 5.4 lists them. A casting-face change also has nothing to claim on the board.
7. **The guard does not check picture size or format.**
   - Tested: a face at 1600×2000 passes. PNG data saved under a `.jpg` name passes.
   - §7 asks for "same name, format and size"; only the name and "is a real picture" are enforced.

## 1. The live page: pass

New Chrome tab, window 1352×652, at 401ed0e. Each tab was scrolled to the bottom in steps, then I waited until every picture finished.

| Tab | Pictures | Loaded | Broken | Still loading |
|---|---|---|---|---|
| Casting | 16 | 16 | 0 | 0 |
| Story world | 16 | 16 | 0 | 0 |
| Look and feel | 9 | 9 | 0 | 0 |
| Production design | 19 | 19 | 0 | 0 |
| Storyboard | 273 | 273 | 0 | 0 |
| **Total** | **333** | **333** | **0** | **0** |

- "Broken" means the browser finished the picture and its width is 0.
- The page holds 334 picture elements. The one extra is the empty zoom box (`#zi`), which has no picture until someone clicks a frame.
- The 333 picture slots use 226 different picture files.
- The storyboard shows 9 scenes and 169 frames.
- **Console:** no messages. Tracking was switched on before the reload.

**Screenshots** (all taken at 401ed0e):
- `v3/check/dashboard_lock_shots/audit-1-casting.jpg`
- `v3/check/dashboard_lock_shots/audit-2-story-world.jpg`
- `v3/check/dashboard_lock_shots/audit-3-look-and-feel.jpg`
- `v3/check/dashboard_lock_shots/audit-4-production-design.jpg`
- `v3/check/dashboard_lock_shots/audit-5-storyboard.jpg`
- `v3/check/dashboard_lock_shots/audit-6-frames-102-103.jpg`
- `v3/check/dashboard_lock_shots/audit-7-frame-137.jpg`

Each screenshot shows the top of its tab's pictures, not the whole tab. The counts above cover the whole tab.

## 2. Everything from GitHub: pass

Read with `read_network_requests`. Tracking was switched on, the list cleared, then the page reloaded and all five tabs visited.

| Where the request went | Count |
|---|---|
| `https://vivekgoquest.github.io/show-experiment/` | 237 |
| `data:` (made by my 7 screenshots, no server contacted) | 7 |
| Anywhere else | **0** |
| **Total** | **244** |

The 237 GitHub requests, by kind:
- 1 page;
- 1 `data.json`;
- 6 font files: `fonts/fonts.css` and 5 `.woff2`;
- 229 pictures.

**Failed requests: 0.** How I know, at 401ed0e:
- the browser's own record lists 233 files, all from `https://vivekgoquest.github.io`, all with status 200 (1 css, 1 json, 5 woff2, 226 jpg);
- all 333 picture slots rendered;
- the page itself and each request I read one by one returned 200.
- At 77252da I also read the network tool's full list: 240 GitHub requests, every one status 200.

Cross-checks:
- **No other server:** searches of the request list for `google`, `gstatic`, `higgsfield`, `cloudfront`, `claude`, `favicon` and `http://` each returned nothing. 237 plus 7 equals the total of 244.
- **No outside links in the page:** 0 `src` or `href` values point away from the site, and the page's files name no outside address.
- **Why the 7 `data:` items are mine:** the page's files contain no `data:` addresses, and I took exactly 7 screenshots.
- **One number I did not trace:** the network tool saw 229 picture requests for 226 different pictures. The 3 extra matched the GitHub picture address. I did not find which pictures repeated.

## 3. Freshness: pass

- **Frame 102 is the new drawing:** Madhavi in a beige towel and grey sari, Vinay in white, a dark dialogue strip under the picture. Size 1600×982. See `audit-6-frames-102-103.jpg`.
- **Frame 137** is also new, at 1600×982. See `audit-7-frame-137.jpg`.
- **Fonts are Barlow, from the repo:**
  - loaded: Barlow 400, 500, 600 and Barlow Condensed 600, 700;
  - body text uses "Barlow, system-ui, sans-serif"; headings use "Barlow Condensed".
- **The live page is the newest save:** 5 live files equal `main` at 401ed0e by checksum.
- **Publishing takes about 40 seconds:** the last four publish runs each took 38 to 42 seconds, all successful.

## 4. The lock: pass

All tests were local edits in a fresh clone at 401ed0e, discarded afterwards. **No branches, no pushes, no commits in that clone.**

| Test | Edit | Result |
|---|---|---|
| Baseline | none | exit 0: "structure matches the lock; components only" |
| Text edit | Madhavi's `who` line, one word added | **exit 0** |
| Rename | Gopal to "Gopal Ji" in the cast list | **exit 1**: `data.cast[9].name: locked "Gopal", now "Gopal Ji"` |

- Afterwards: 0 changed files; local branches: `main` only; 1 worktree (the clone itself).
- `git ls-remote --heads origin` shows only `refs/heads/main`, at 401ed0e. No tags.
- Both rulesets are active: "Only main: no other branches" and "Protect main: no deletion, no history rewrite".

**Gaps from my last report, tested again at 401ed0e:**

| Probe | Result now | Was |
|---|---|---|
| Change a dialogue speaker (frame 102) | refused, exit 1 | accepted |
| Flip a line's off-screen flag (frame 102) | refused, exit 1 | – |
| Change who is in a frame (frame 98) | refused, exit 1 | accepted |
| Add a dialogue line (frame 98) | refused, exit 1 | accepted |
| Remove a dialogue line (frame 102) | refused, exit 1 | – |
| Remove a picture file | refused: "file removed from docs/" | – |
| Empty picture file | refused: "not a real picture" | accepted |
| Text file renamed `.jpg` | refused: "not a real picture" | accepted |
| New file under `docs/` | refused: "file added under docs/" | accepted |
| One byte added to `index.html` | refused | refused |
| Change a dialogue line's words | accepted, as designed | accepted |
| Add a fact, remove a fact, add a wardrobe line | accepted, as designed | – |
| Flip a character's "revised" badge | accepted | – |
| Edit `docs/COMPONENTS.md` | accepted | – |
| Face at the wrong size (1600×2000) | **accepted** | – |
| PNG data under a `.jpg` name | **accepted** | – |
| Re-save `data.json` with other JSON settings | **accepted**, 4,515 lines change | – |

**The GitHub side, read and run locally, not on GitHub:**
- The check job fetches the full history, then runs two steps: the structure check, and "the last save that changed the lock must carry the founder's phrase".
- A bad save with the lock untouched: step 1 fails. After `git revert`, both steps pass. The cure works.
- A bad save with the lock rewritten: step 2 fails, as intended. After `git revert`, step 2 **still fails**. See trip item 2.

## 5. Instructions: 5 of 6 tasks pass, 1 not proven

Read as a fresh agent working for a non-coder: `README.md`, `AGENTS.md` (§0 and §7), `notes/handoff.md`, plus `notes/status.md` and `docs/COMPONENTS.md` where they point.

Counts: 2 wrong instructions, 3 gaps, 4 stale statements.

### 5.1 The six tasks

The request lists six; "swap one casting face and one storyboard frame" takes two rows here.

| Task | Can the agent do it without its person touching git? | How I know |
|---|---|---|
| Set up access | **Not proven.** On paper the person only forwards one line of text to the founder. The clone step stumbles on a fresh machine (trip item 5) | Read only. Proof gap 1 |
| Start a session | **Yes** | Read; the pull was run. The board explains the **Owner** column |
| Swap one casting face | **Yes** | Run: new `face-gopal.jpg` at 524×700, check exit 0 |
| Swap one storyboard frame | **Yes** | Run: `crop.py` on `cam57.jpg`, `caption.py` on frame 126, result 1600×1024, check exit 0 |
| Bring an old picture back | **Yes** | Run: `git log` lists 2 versions of `sb-102.jpg`; the old one came back (1200×739); check exit 0 |
| Recover from a refused push | **Yes** | Run on a local stand-in: push refused, `pull --rebase`, check, push accepted |
| Finish | **Yes** | Read only. The agent can compare the live file with its own, as I did in section 3 |

- **Run means up to the check.** The swaps and the restore stopped before the save: nothing was committed or pushed, and the swapped pictures were not looked at on a page at 401ed0e.
- Earlier today, before 401ed0e, I did render one face swap and one frame swap on a local copy of the page:
  - `v3/check/dashboard_lock_shots/local-face-swap-gopal.jpg`
  - `v3/check/dashboard_lock_shots/local-frame-swap-112.jpg`
- No instruction tells anyone to make a branch. Branches are mentioned on seven lines; none tells anyone to make one.
- No instruction asks the person to run git or open GitHub.

### 5.2 Wrong (2)
1. **§7, "or the text file".** The restore recipe is right for a picture and wrong for text. See trip item 1.
2. **§0 step 6 and the workflow's message, "undo it with git revert".** Right when the lock is untouched, wrong when the lock was rewritten. See trip item 2.

### 5.3 Missing or unclear (3)
1. **How to edit `data.json` safely.** See trip item 3.
2. **The first ssh contact with GitHub.** See trip item 5.
3. **What to claim for a casting face.** §0 step 2 says to claim a free task on the board first. The board has one row per scene and two task lists (Scene 7 frames, empty-room plates). Nothing on it covers a face.

### 5.4 Out of date (4)
`notes/handoff.md` is the newest account, and the page and the files agree with it. These four statements do not:

| Where | It says | Handoff and files say |
|---|---|---|
| README §1, Storyboard | "Old version on the page" | 21 new frames are on the page (seen in section 1) |
| README §1, Production design | Room pictures done for 2 of 4 rooms | Every room has one; `references/plates/` holds 9 |
| README §2, `plans/` row; board line 5 and row r1-09 | Script 09 has no plan yet | `plans/plan_s8.json` exists |
| Board row r1-08 (Scene 7) | Frames on page "–"; owner "Claude (pilot)" | 21 of 43 on the page; the list below the table says "free to claim" |

The last row matters for the frame swap: §0 forbids editing another person's claimed task, and the Scene 7 row still names an owner.

### 5.5 Smaller notes
- **Neighbouring lines clash.** See trip item 4.
- **The guard enforces less than §7 asks.** See trip item 7.
- **Publish results without a GitHub login.**
  - §0 step 8 offers `gh run list`. Tested without a login: it answers "please run: gh auth login".
  - The Actions page is public (it opened without a login), and step 8 names it as the other route.
  - Expected, not run: `gh run rerun` needs a login too. "Save again" does not.
- **Needed software is named once:** the README's folder table says "Needs Python 3 and ImageMagick 7". §0's setup steps do not repeat it.
- **Old pictures come back at their old size.** Frame 102's first version is 1200×739; today's is 1600×982. I did not look at the old one on the page.
- **`notes/handoff.md` points to two places a teammate cannot reach:** the founder's Dropbox folder of full-size masters and his private `tasks/todo.md`. It says so plainly. The JPG copies in the repo were enough for the frame swap above.
- **The founder's phrase is typed by hand.** The README now says GitHub cannot verify who typed it.
- **A bad save still lands on `main`.** Only publishing is held back. The README now says this too.

## 6. Proof gaps

1. **A teammate's key has never saved a change.**
   - Missing: set-up, a clone and a real save by an agent that holds only a deploy key. The repo has 0 deploy keys.
   - Closes when: the founder adds one teammate's key and that agent saves one small text edit.
2. **The guard was not run on GitHub by me.**
   - Missing: a failed check and a skipped publish on GitHub for a bad change. I was told to make no pushes and no branches.
   - What I have: the workflow file read in full, and its two steps run locally on four cases.
   - Closes when: a bad change reaches GitHub, which nobody should do on purpose. Until then this rests on the local run.
3. **One browser, one size.**
   - Missing: phone screens, Safari and Firefox.
   - Closes when: the same sweep runs there.
4. **Three repeat picture requests were not traced** (section 2).

## 7. What I changed

- **On GitHub: nothing.** No push, no branch, no tag.
- **In my clone** (`verify-clone-lock`): local edits only, all discarded. It is on `main` at 401ed0e with 0 changes.
- **Local stand-in for GitHub:** one bare copy and two throwaway clones, each on `main` only, used for the two-people tests and the revert tests. All three are deleted.
- **Throwaway copy for the two-save case:** one local copy on `main` only, four test saves, never sent anywhere. Deleted.
- **One stray probe file** in my clone, made by my own slip (section 0). Removed.
- **Chrome:** two tabs opened, both closed.
- **Left alone:** `locktest` and `locktest2` in the old scratch folder. I cannot tell whose they are. They are plain folders, not git copies.
