# Episode 1 in Induce: the production plan

*Rewritten 11 Dec for this afternoon's live session. Section 9 lists, one line each, what this version cuts from the morning plan.*

**The answer in five lines**

1. **What:** Episode 1 is 63 takes of 4 to 30 seconds, 1,283 seconds in all (21 min 23 s). The Taruma script is the contract. Each Induce prompt is derived from it and checked before anyone presses: by check 2 (Induce's guide), which applies only to the Story script, and check 3 (word for word the script), which reads both forms. The Studio take also passes the Taruma linter, and Nishant compares its spoken lines with the Hindi sheet.
2. **Today:** Vivek, Jimmy and Nishant sit together and make take 1 (clip 11: Scene 4, the Chowk dining room, 25 s at 720p) twice, side by side: (a) in Induce's own script format in Story, where Induce's Director plans the shots; (b) in our shot-by-shot format in Studio on Seedance 2.5. About 200 credits a take, up to 3 takes in each format (decision 3, section 6), so at most about 1,200 for the session, Story's drawings (4.6 each) included. Every retake is agreed at the table first.
3. **Who presses:** people press every paid button, never the assistant. Vivek presses every one (Generate in Studio, Send in Story), after Jimmy reads the price aloud (`SESSION.md`). The assistant fills the boxes and pastes last. Nobody ever presses Story's orange "Film and cut →", which spends about 1,000 credits in one click.
4. **Hindi and faces:** every spoken line is in the Taruma script in Devanagari (all 118, since 11 Dec). Nishant corrects any word live: the Taruma script first, then both prompts are re-derived and checks 2 and 3 re-run, then press. Jimmy's 16 faces are final, with one costume each (Jimmy's full-length).
5. **After take 1:** at one gate, the three choose the format for the other 62 takes. Production then runs chain by chain, up to 3 chains side by side. One pass costs about 10,300 credits. The balance of 18,116 (read 11 Dec) covers about 1.5 takes a clip.

Labels: **DECIDED** means the founder said it (quoted). **PROPOSED** means my craft call. **UNKNOWN** means not yet seen; the cheapest test is named. **[Studio]** marks a part that holds only if Studio wins at the gate.

Files (`README.md` in this folder maps them):
- `cut-list.csv` (63 takes) and `cut-list-speech.md` (the speech check)
- `SESSION.md` (the run sheet for today) and `takes-log.csv`
- the two take 1 prompts: `take1-induce.txt` (Story) and `take1-studio.txt` (Studio). In the repo they take the place of the pilot card, which stays on Vivek's Mac; its camera plan for take (b) is superseded (craft decision 13)
- `tools/take-pictures.sh`, which makes take 1's 9 named picture copies. Checks 2 and 3 stay on Vivek's Mac, because they hold the full text of Induce's private guide
- in the repo's `references/`: Jimmy's pictures (`cast/<name>/face.jpg` and `outfit.jpg`) and room fix 3 (`places/s4-chowk-dining-fix3.jpg`)
- on Vivek's Mac, outside the repo: Jimmy's 32 cast and 8 place pictures as he sent them, the four upscales, the head crops and the four reference sheets

## 1. DECIDED: what the founder said, and what this plan keeps

**11 Dec, verbatim:**
- "no recasting. jimmy is certain he wants to use those exact same faces. we do not change the faces or casting"
- "We will, for now, just have one costume per person. We will generate additional costumes and clothing as we do those subsequent takes. This will be an evolving process. We start with what we need for the first scene or the first set of takes."
- "the storyboard is only for internal alignment and reference. It's not something we will use and produce right away."
- "Taruma script is the internal representation of our intention and prompt... That becomes my core contract and from there I will derive prompts for Induce."
- "Yes we should use Devanagari inside Taruma script as well for dialogues."
- "on decision - agree wiht your recommendations. E - We consolidate everything in the GitHub repo and then Jimmy, me, and Nishant later in the day will sit together and do the generation together."
- "Any corrections to be made by Nishant, we will do together so don't wait on him to make any corrections. We will do that together live when we are doing generations."
- "Increase the concurrency. I don't have that much time."
- Cast: "his final casting options message pdf is the one"

**Earlier, still held:**
- "I would take one intent, think of that as one scene, and then try to generate one script for that scene as long as that scene is within the 45-second limit." (8 Dec 20:39). Takes are now at most 30 s (agreed 11 Dec; craft decision 2).
- "the next scene start from the previous clip (Taruma's way)" (8 Dec 21:07). How Induce can do this is UNKNOWN, because its Extend currently fails (craft decision 3).
- Clothes: "Script wins" (9 Dec 08:17).
- "Every individual generation requires the details of a specific logic intent." (9 Dec 09:59)

**How the two clothes rules fit (PROPOSED, my reading):** "Script wins" still holds. Each person starts with Jimmy's one costume. Where the script later needs other clothes, that costume picture is made before the first take that needs it (phase 3).

**Pictures:**
- The 32 cast pictures are byte-identical to Jimmy's final cast PDF (checked by md5).
- The 8 place pictures are byte-identical to Jimmy's location PDF.
- These are made from them, not his originals:
  - upscales of the portraits of Nikhil, Kabir, Varsha Ke Papa and Taiji (Jimmy's originals for the rest);
  - room fix 3;
  - the four reference sheets.
- **Places rest on relayed words:** the founder's line on Jimmy's place updates is not in the record of the founder's messages.

**Rules of this task (not founder quotes):**
- Only people at the session press paid buttons; the assistant never does.
- Induce's connector stays off, because it runs jobs under 500 credits without anyone tapping.
- The repo is public. No client name, no money figures other than credits, no local or personal paths, no phone numbers, no emails.

**PROPOSED, from Jimmy's "Don't ask me to pick a frame. Don't ask me to do the work for you." (9 Dec 08:16, said about pictures):** Jimmy picks the takes. Vivek has the last word on spend and at the gate.

## 2. How a prompt is made: script, then prompt, then checks, then press

*Split check: by order of work. The two most alike are steps 2 and 3. Step 2 writes the prompt; step 3 tests it and changes nothing. Nothing is left out: a prompt with no Taruma script behind it is never pressed.*

1. **The Taruma script is the contract.** Take 1's script is `script/r1-04.txt` in the repo. Its spoken lines are in Devanagari (since 11 Dec; checklist item 11). Scene 4's 16 lines are also in `hindi-scene4.md`, by line id and speaker.
2. **The prompt is derived from it.** Take 1 has two forms of the same contract:
   - **(a) Story:** Induce's format: Format, THE PLACE, THE PEOPLE, AT THE START, WHAT HAPPENS, SOUND and HOW TO SAY. The Director picks the camera.
   - **(b) Studio:** the shot-by-shot form: `[INTENT] [REFERENCES] [LOGIC] [AESTHETIC] [OPENING] [EXECUTION]`.
3. **Checks 2 and 3 run** (`SESSION.md`, appendix B): both free and instant.
4. **A person presses** (Vivek, today), after Jimmy reads the price aloud.

**Nishant's live fix, every time:**
1. Change the line in the Taruma script.
2. Re-derive both prompts, Story and Studio.
3. Change the line's row in the Hindi sheet, and log the fix under its Corrections.
4. Re-run checks 2 and 3.
5. Refill and press.

Never edit only the prompt: the script and the prompt would then disagree, and check 3 would fail the next take. If Story has already read the script, give the Director the corrected line in the chat, word for word, and read it back in the Scenes tab before filming.

**Which check covers which take (decided 11 Dec):**
- **Check 2 (Induce's guide) applies only to the Story script,** take (a).
- **Check 3 (word for word the Taruma script) reads both takes,** the Story script and the Studio take. It compares each line's words, speaker, order and voice source (on screen or O.S.), so a prompt may not move a line off screen where the script has it on screen.
- **Take (b) is also checked two more ways:** the Taruma linter (0 errors, 0 warnings on 11 Dec), and its spoken lines compared with the Hindi sheet, by line id and speaker (Nishant, at the table).
- **Check 2 passes in full only with a judge's answers,** which are tied to the Story script's exact text. After any change to the script, a live fix included, the judge answers again.
- **Check 3 never transliterates.** The script's lines are in Devanagari, and so are the prompts'.
- **Neither check can tell whether the Hindi is right.** Nishant does that, live.

**The speech budget: about 2 spoken words a second, per take.** Induce's guide: "60 words for a 30-second film".
- Check 2 fails a prompt above 2.2, its reading of "about 2".
- Take 1 has 37 words in 25 s: 1.48 a second.
- 1 of 63 takes is over 2.0: clip 30a (35 words in 17 s, 2.06). `cut-list-speech.md` proposes taking a second from 30b. It is decided before 30a is made.
- Ten takes sit at 1.90 to 2.00. A live Hindi fix that adds words can push them over, so the word rate is re-counted after every fix.

**Hindi writing:**
- Lines are in Devanagari.
- **English words (decided 11 Dec):** the Devanagari draft writes everyday English-origin words in Devanagari, for example कॉलेज and मिनट (rule 4 of its conventions). Induce's guide says English words *can* stay in English letters, so Devanagari is allowed too. We keep it. Nishant can change any word live.
- Lines are named by line id and speaker everywhere, for example `r1-04:L26:1` RASHMI (Scene 4's script, line 26, the first spoken line on it). The cut list's `r1_lines` column counts lines across the episode and is not a line id.

## 3. The plan in five phases; credits are spent only from phase 2

*Split check: by time order. The two most alike are phase 2 (take 1) and phase 3 (production). Phase 2 makes one clip in two formats to choose the format; phase 3 makes the other 62 takes in the chosen format. Nothing is left out: any spend outside these phases needs Vivek.*

### Phase 0. Rehearsal before the session: done 11 Dec, 10:55 to 11:11, 0 credits spent

The assistant filled the boxes, read the prices and pressed nothing. The balance read 18,116.4 before and after. What it found, and what the run sheet now does:
- **Studio prices,** read on the Generate button: 25 s at 720p = 200; 30 s at 720p = 240; 4 s at 480p = 14.4. Sound, pictures and prompt length do not change the price. The takes counter reads "1/4"; it stays at 1, because more was never priced.
- **Sound is OFF by default.** The run sheet switches it on, or the take has no voices.
- **A page reload wipes everything:** mode back to pictures, sound off, all pictures dropped. Fill the screen once, never reload, and read the button (200) aloud just before pressing.
- **Nothing adds words on screen:** no prompt-enhance switch, and no style card is on. Whether Induce rewrites the prompt on its server after Generate is UNKNOWN.
- **The paste:** the whole 6,220-character Devanagari take went in and displayed correctly, with no limit shown. The clipboard changed mid-rehearsal, so the take is copied again just before pasting.
- **Pictures are linked by file name, not by number.** Typing "@vimla" finds Vimla's pictures; clicking one inserts a tag reading the file name. A typed tag that was not clicked links to nothing. Up to 30 pictures; no warning with 9.
- **Story:** the box takes pasted text in full, or one file (.pdf .fountain .fdx .fdr .celtx .txt .md .docx). The quality menu offers Default, Draft, Refined and Cinematic (ticked), with no prices. Nothing says what Send costs, so Send is the first step that can spend.
- **Left behind:** an extra "New Project" in Induce holding the old room picture (fish in the dish). Not for the live take; delete it at the session if wanted.
- **The tag test (11 Dec, 11:42 to 11:45, 0 credits):** an "@" at the very start of a line opens no list, so a space is typed first; a tag attaches its picture, and deleting the tag does not detach it, so the strip is checked before Generate (exactly the 9, in upload order); tags go in the upload order; the live take starts in a fresh Studio, not the rehearsal's "New Project".
- **Vivek reads the "Add credits" prices himself.** The assistant never opens that page, because it leads to paying real money.

**The assistant's allowlist. Everything not on it is for the people at the session.**
- **Clicks:**
  - Studio: the Video/Image switch; the model, aspect, length and resolution boxes; the sound switch; the + and upload buttons and the file picker; a reference's remove (×); tiles in the "@" picker.
  - Story: the STORY tab and its quality menu; "+" (Add images or references) and its file picker; the Workspace tabs (Library, Assets, Script, Scenes, Memory), for reading only.
  - Anywhere: tabs, menus and dropdowns.
  - In a finished take: Download and the free tools Clip (trim), Timing, Look and Reframe's Crop. Download has never been clicked, so the first time is done with Vivek watching.
- **Keys:**
  - Cmd+V, Cmd+A and Delete in a prompt or Story box. In Story, the assistant may paste the script and a prepared message; a person types any reply and presses Send.
  - Typing "@" and a picture's name in a prompt box (after a space, at the start of a line), then clicking the match.
  - Never Enter or Return in a box. Never the browser extension's type action for text with a line break, since each line break would be an Enter.
- **Order:** set the boxes and upload the pictures while the box is empty; paste last; then insert the tags by clicking; then hands off.
- **Never:** reload a filled tab, since a reload wipes the mode, the sound and every picture.
- **For the people at the session (priced, or price unknown):**
  - Generate, Extend, Upscale, Retake, Change, Replace, Remove, Motion, Reframe's "Fill edges", "Apply a preset", the Reshoot tools.
  - Story: chat Send, any typed yes to a price, Re-film, "Add character".
  - The rest: "Make the clip", "Use template", Subscribe, "Add credits", Save, "Export CSV".
- **Nobody presses:**
  - "Film and cut →" (about 1,000 credits in one click);
  - "Regenerate in Story" and "Adjust any shot setup first →" (never clicked, so treated as a spend).

### Phase 1. Prep for take 1 (0 Induce credits)

- **1.1 Room fix 3:** Jimmy's Chowk dining room with the fish taken out of the steel dish, because the scene starts with the fish in the curry pot.
  - Made on Higgsfield (about 2 Higgsfield credits), with an independent check.
  - In the repo at `references/places/s4-chowk-dining-fix3.jpg`.
  - Jimmy approves it at the session.
- **1.2 Pictures for take 1:** 9 in both formats: Jimmy's own 8 (a face and a full length for each person) and room fix 3. `tools/take-pictures.sh` makes copies named so Induce's tags read plainly (`vimla-face` … `chowk-dining-room`) just before the session.
  - The four reference sheets for Vimla, Gopal, Avinash and Rashmi (made from Jimmy's pictures) are **not** attached to take 1: a sheet shows the same person several times, which can make a model draw duplicates. They are for Jimmy's eyes and later work.
- **1.3 Words:** Scene 4's lines are in Devanagari in the Taruma script (section 2, step 1). Nothing waits on Nishant.
- **1.4 Prompts:**
  - Both take 1 prompts are derived from the converted script.
  - Take (a) passes checks 2 and 3. Take (b) passes check 3 and the Taruma linter, and Nishant compares its spoken lines with the Hindi sheet (section 2).
  - Before take (b) is pressed, an independent checker re-tests its staging against room fix 3 and Taruma's check 29 ("plausible kinetic transitions"); the result goes in checklist item 15.
- **1.5 The repo:** everything for the session is in the GitHub repo (checklist item 19): plan, checklist, cut list, the two take 1 prompts, checks, the 9 source pictures in `references/`, and the run sheet (`SESSION.md`). `takes-log.csv` exists.
- **1.6 The takes folder:** the assistant makes the folder for clip 11's videos outside the repo, on Vivek's Mac (`SESSION.md`, appendix C). Videos and stills never go into the repo.

### Phase 2. The live session: take 1 in both formats, then the gate (at most about 1,200 credits)

Who: the assistant fills; Jimmy reads each price aloud; Vivek presses (`SESSION.md`). The three judge together.

**Budget:** up to 3 takes in each format (decision 3, section 6), about 200 credits each, so at most about 1,200 for the session, Story's drawings included. Every retake is agreed at the table first. Nobody presses a price above 250.

**Side by side, in the run sheet's order:** take (b) in Studio (tab 1) is filled and pressed first; take (a) in Story (tab 2) is started while Studio renders (`SESSION.md`, steps 6 to 30). Whether Induce renders two jobs at once is UNKNOWN; this session shows it. Even if it queues them, the work overlaps.

| # | What happens | Who presses | Credits | Passes when |
|---|---|---|---|---|
| 2.1 | **Take (b), Studio,** in tab 1, first: Video, Seedance 2.5, 16:9, 25 s, 720p, takes 1, sound on, the 9 pictures, the prompt pasted last, then the 9 tags clicked in. The strip is checked: exactly the 9, in upload order. Just before pressing, Jimmy reads the button aloud: 200 | Vivek: Generate, once | About 200 | The pass test below |
| 2.2 | **Take (a), Story,** in tab 2, started while Studio renders: the eight steps below the table | Vivek: Send, and each reply | About 200, plus 4.6 a drawing (about 18 for 4 cast drawings) | The pass test below, and the Scenes tab matched the script word for word before filming |
| 2.3 | **Judge both together** against the pass test (`SESSION.md`, appendix E): faces hold; the Hindi is word for word, with matching lips; the room holds; the props start where the script says; the clothes match Jimmy's pictures. Nishant's corrections go through the live fix (section 2) | — | 0 | — |
| 2.4 | **A retake,** if needed: one change only, never just more words. It is agreed at the table first; at most 3 takes in each format (decision 3, section 6) | The same button | About 200 each | The pass test |
| 2.5 | **The gate** | — | 0 | The three choose the format, then GO, ADJUST or STOP |

**Take (a) in Story, step by step:**
1. **Quality:** leave Cinematic (ticked by default). The 8 credits a second was seen on Cinematic at 720p; the menu shows no prices, so what the other qualities cost is UNKNOWN.
2. **Script:** the assistant attaches the same 9 named pictures as Studio, then pastes the Story script and our message. Vivek presses Send, the first step that can spend. Usage & analytics is read straight after.
3. **Never** the orange "Film and cut →": it appears with the plan, and spends about 1,000 credits in one click.
4. **Read the plan:** "The plan", the Script tab and the Scenes tab (no charge seen). If the plan is not one clip of about 25 s, the Director is told to make it one clip, and not to film yet.
5. **Cast:** answer "upload a reference photo" with Jimmy's pictures, never "create them from the written description".
6. **Approve the drawings:** Induce's guide says each person "is drawn in the film's clothes from the photo and filmed from that drawing". So if Story draws the cast (4.6 each), Vivek decides on the spend and Jimmy approves every drawing before filming. Skip the storyboard.
7. **Check the words:** Nishant checks the Scenes tab's lines against the Hindi sheet, word for word, before any film command.
8. **Film one clip:** first the Director states the price of filming it, and Jimmy reads it aloud. Above 250, nobody sends. Then Vivek repeats the price, types "Film only clip 1." (or the Director's name for the clip) and presses Send. The typed command is itself the go-ahead: in Jimmy's project, "film only shot 1" charged 208 credits for 26 s.

**At the gate, the three choose:**
- **The format for takes 2 to 63:** the format that passes the pass test, keeps our words and Jimmy's clothes, and costs fewer credits and fewer person-minutes per kept second.
- **GO:** take 1 passes within 3 takes in the chosen format.
- **ADJUST:** change one thing and repeat only that take.
- **STOP:** the same failure 3 times in a row. We re-plan with Vivek.

**If Story wins (written now):**
- **Still holds:**
  - the contract chain, checks 2 and 3, and Nishant's live fix;
  - the 63-take cut list, given to the Director as split points (Induce's guide: "say where");
  - one costume each, the costume pictures before first takes, the stop rules, and the budget (Story films at about 8 credits a second).
- **Drops:** everything marked [Studio]: the video-reference join, camera lists, per-take picture tags and voice samples. Story's Director picks shots and joins, and holds the cast in Library → Elements.
- **New UNKNOWNs:**
  - whether Story keeps each voice steady from clip to clip;
  - how many drawings it makes for each clip.
- **Story's checks:** before each clip is filmed, its Scenes tab is checked against the Taruma script. "Film and cut →" stays unpressed. We film one clip at a time by chat.

### Phase 3. Production, chain by chain (about 10,300 credits for one pass)

**Tests and pictures that unlock production. Each comes just before the take that needs it, not before take 1.**

| What | When | Credits | Passes when |
|---|---|---|---|
| Extend probe: a person presses Extend once on one of Jimmy's existing clips | Before take 2 | 0 if it fails (credits are released); at most 64 | We learn whether Seedance 2.5 extension works at the provider today |
| [Studio] SOURCE VIDEO rehearsal: which slot takes video, Induce's length cap, and whether the input video is billed | Before take 2 | 0 | All three are noted |
| [Studio] P2, clip 12a, the join test: the last 8 s of clip 11 as a video reference, Vimla's voice sample as a sound reference, each tagged by its file name | Take 2 | About 104, plus the video price | The seam doesn't jump after trimming. The voice test is partial: Vimla has only about 3 s of sample from take 1. Clip 12b completes it |
| Costume pictures 3, 4 and 5: Nikhil's mustard polo, Kabir's broad-striped shirt, Vinay wearing his glasses (white kurta) | Before clip 02, lunch's first take | About 9 each in Studio; 0 Induce credits if made on Higgsfield | Jimmy approves each |
| P3, clip 02, the crowd test: 8 people at lunch | Lunch's first take | About 240 | At least 7 of the 8 faces are right, and the clothes are right. It is lunch's first take only if all 8 faces are right |
| Costume picture 1 (Madhavi after the bath: towel, no spectacles, no bindi) and room fix 1 (Madhavi's room) | Before clip 27 | About 9 each | Jimmy approves |
| Costume picture 2 (Reena, pink sari) and room fix 2 (the sitting room) | Before clip 39 | About 9 each | Jimmy approves |
| P4, clip 39, 13 people | The sitting room's first take, with the chain's credits held back | One take | Every face is right; if not, craft decision 5's crowd fallbacks |

Each picture goes the same way: Jimmy writes one line on what it must show; the assistant fills the image box; a person presses; Jimmy approves.

**[Studio] A chain is the takes in one room at one time; each continues the one before.**
- A chain runs strictly in order.
- A chain that uses a speaker another chain introduces waits until that chain has the speaker's voice sample.
- A sample under 6 s is completed by the next take where that speaker talks most.

If Story wins, chains still set the order and the side-by-side plan, but the voice-sample waits drop.

| Order | Chain (takes) | Takes | Seconds | Starts when |
|---|---|---|---|---|
| 1 | Parents' dining room (11 to 15b) | 8 | 160 | After the gate. Take 1 is its first take |
| 1 | Lunch (02 to 09) | 11 | 248 | After the gate, side by side with the parents' chain, since they share no speaker. P3 is its first take |
| 2 | After lunch (16 to 25b) | 15 | 304 | Once lunch's last take (09) is chosen. Vinay's sample is short (10 words in 08b); take 16, where he speaks 24 words, completes it |
| 3 | Madhavi's room (27 to 38) | 15 | 315 | Once take 16 is chosen |
| 3 | Sitting room (39 to 46) | 11 | 232 | Also once take 16 is chosen. P4 first |
| Any time | Lanes 01 and 10, courtyard 26 | 3 | 24 | No cast |

**For every take:**
1. **Match.** [Studio] The draft's first line is fitted to the real last frame of the take before.
2. **Check.** Check 2 for a Story script; check 3 for both forms; the Taruma linter and the Hindi sheet for a shot-by-shot prompt (section 2). An independent audit reads every full script, the 14 flagged joins, and every fifth take in a chain.
3. **Fill.** The assistant fills the tab, keeping to the allowlist. The price is read aloud before the press (Jimmy, at today's session).
4. **Press.** A person at the session presses.
5. **Collect.** The assistant downloads the take, extracts stills and the last frame, and compares a transcript with the script.
6. **Judge.** The three judge it together. Jimmy picks; Nishant passes the Hindi or fixes it live.
7. **Log.** One row goes into `takes-log.csv`, with its 12 columns: `take_id`, `clip`, `format`, `started`, `credits`, `verdict_faces`, `verdict_hindi`, `verdict_room`, `verdict_props`, `verdict_clothes`, `decision`, `notes` (faults and minutes spent go in the notes; `SESSION.md`, appendix E).
8. **Unlock.** Choosing a take unlocks the next take in its chain.

**Speed and concurrency (PROPOSED):**
- **Live sittings replace press windows.** A take is pressed, judged and logged in the same sitting, so nobody waits on a message.
- **Up to 3 tabs from 3 chains in one sitting.** Two chains run from the gate; after take 16, three run.
- **The longest path:** lunch, then take 16, then Madhavi's room, 27 takes in a row. At about 1.5 tries a take, that is about 41 press-and-judge rounds.
- **In all, about 97 takes** are pressed (63 at about 1.5 each), plus take 1's second format.
- **Days are UNKNOWN until take 1 shows the render time.** More sittings a day and 3 chains side by side are the levers ("Increase the concurrency. I don't have that much time.").

### Phase 4. Assembly and delivery (about 900 credits)

1. **Assemble.** The assistant cuts the chosen takes in DaVinci Resolve (free), cutting 6 frames from the end of the first take and 1 from the start of the next at each seam. That trim is the BytePlus guide's fix for jumps, read through a summary (UNKNOWN; checked on the first seam). Jimmy approves the seams. Done when: the cut plays with no jump.
2. **Sound.** The editor lays room tone per room and levels the dialogue; no music in the first cut. Done when: Nishant signs off.
3. **Upscale.** The assistant fills Induce's Upscale at 1080p for each chosen take (17.5 credits per 25 s, as seen in the clip viewer). A person presses each. About 900. Done when: all 63 are at 1080p.
4. **Deliver.** The assistant exports the 16:9, 1080p master with the take log. Done when: Vivek signs off.

## 4. The thirteen craft decisions (PROPOSED unless marked DECIDED)

*Split check: by stage of making, from route to delivery, with the departures gathered last. The two most alike are 3 (the join, from the previous take) and 5 (the still pictures). Nothing is left out: sound after generation is in 11.*

**1. Route: take 1 in both Story and Studio; the gate picks the route for the rest (DECIDED 11 Dec).**
- **Against Story:** Story's agent rewrote Jimmy's train scene (22 Nov). It changed his shots, copied the outfit from the reference photo and brought back a rejected actor. Guards: the Scenes tab checked word for word, casting from Jimmy's pictures, and filming one clip at a time by chat.
- **For Story:** Induce's Director plans the shots and holds the cast, and Induce's own guide is written for it.
- **Studio:** no agent; it shows the price and waits for Generate (the research notes, on Vivek's Mac). The rehearsal found no prompt-enhance switch and no style card on. Whether Induce rewrites the prompt on its server after Generate is UNKNOWN until a take's stored prompt is read.

**2. One take is at most 30 seconds, so the episode has 63 takes (DECIDED 11 Dec).**
- In Induce, Seedance 2.5 tops out at 30 s (the research notes).
- The 46 re-cut scenes become 63 takes in three ways:
  - **17 scenes are split in two,** at a change of camera or a breath.
  - **3 scenes are squeezed to 30 s:** scenes 2, 14 and 43. Their speech runs at 1.1, 1.7 and 1.8 words a second.
  - **26 scenes are unchanged.**
- Checked by script: all 169 lines once and in order; no take over 30 s; the fastest speech 2.06 words a second (30a, the open item in section 2).

**3. [Studio] The join: three methods, tried in this order, from take 2.**
1. The last 8 s of the chosen take before goes in as a video reference, tagged by its file name. Evidence against it: Induce's own Seedance 2.5 Extend "currently fails at the provider", and method 1 may go through the same provider. The Extend probe and P2 decide.
2. If that fails, the last frame goes in as START FRAME, and the editor cuts the repeated frame. Voices then rest on the audio samples alone.
3. If that fails, text and pictures only, with a hard cut to a new camera.

Always: every seam cuts to a new camera. Each of the 14 joins where R1 keeps one camera gets a new opening camera, written before its chain starts. The take before ends on a movement, never mid-speech. A continuation stays a draft until the take before it is chosen. Jimmy compares every fifth take in a chain with the chain's first take, for drift.

**4. What each prompt carries: the Taruma script's words, the script's clothes, Jimmy's rooms.**
- **Speech** is the Taruma script's words exactly, in Devanagari. In the Studio form: `Rashmi says in Hindi {हर बार यही।}`, one piece per line, at most 10 words a piece. In the Story form: `RASHMI: हर बार यही। …`, under its moment.
- **Clothes** are one costume each for now (Jimmy's full-length). The script's other clothes come as costume pictures (section 5).
- **Rooms** come from Jimmy's pictures. [Studio] Each room gets one set of room words and one camera list, written before its chain.
- **[Studio] If Induce turns out to cut long prompts,** each script has a shortest form: `[INTENT]`, `[REFERENCES]` and `[EXECUTION]` only. The rehearsal showed no limit: 6,220 characters went in whole.

**5. Pictures per take: for each person seen or heard, pictures that show only what the take allows, plus the room.**
- **The rule covers every attached picture:** no attached picture may show clothes, props or a look the take's Wardrobe row does not allow. Jimmy's own complaint: "The male actor's outfit matched the reference photo I had supplied, rather than the intended outfit from the clip." (22 Nov)
- **Normally:** Jimmy's face picture and full-length picture. For Nikhil, Kabir, Varsha Ke Papa and Taiji, the face picture is the upscale. Take 1's four people match their scripts, so take 1 needs no costume picture.
- **Where they clash (39 takes; the cut list's `costume_refs` column):** the costume pictures in phase 3, made before the first take that needs them. The head crops (on Vivek's Mac) stay for those takes. Nikhil's and Kabir's crops were cut from 380 × 449 portraits, so they are re-cut from the upscales before lunch (PROPOSED).
- **Kept on purpose:** Madhavi's face picture shows a maroon bindi where the script says black. It stays attached: she is the lead, and her face is the likeness to protect. The text says "black bindi" and Jimmy checks it.
- **[Studio] Tags (decided 11 Dec, after the rehearsal):** Induce links each picture by its file name. Each take's pictures are copies named so the tags read plainly, for example `vimla-face`. One line at the top of the prompt introduces each person with their tags, inserted by clicking; the rest of the prompt uses names.
- **Crowds:** stability may drop with more than 4 people in the references (the BytePlus guide, through a summary). P3 and P4 test it. Fallbacks, in order: faces only; group pictures of at most 4 people; re-staging so no shot needs more than 4 sharp faces.

**6. Voices: the model's own Hindi voices for Episode 1.**
- [Studio] Each speaker's sample is the longest clean stretch from accepted takes (aim for 6 to 10 s). Later takes attach it as a sound reference, tagged by its file name, and it is fixed before a second chain uses that speaker.
- UNKNOWN: Hindi is not among the eight languages named in Runware's Seedance 2.5 language guide. Take 1 settles it.
- If it fails: a voice pass in Remake, or offline dubbing. Any dubbing that costs money comes back to Vivek.

**7. Tests:**
- Take 1 tests the faces, the Devanagari Hindi at 720p, the room, the price and the format.
- The Extend probe and P2 test the join.
- P3 tests the 8-person crowd and the costume pictures; P4 tests 13 people.
- Each test is a real take, so a pass costs nothing extra.

**8. Judging: one pass test, judged live, at most 3 takes a clip (DECIDED 11 Dec: aim for 1, stop at 3).**
- The pass test (`SESSION.md`, appendix E): faces hold; the Hindi is word for word, with matching lips; the room holds; the props start where the script says; the clothes match Jimmy's pictures. All five must pass. Anything else (the order of the cameras, the acting, subtitles, music) goes in the notes, and Vivek decides whether it sinks a take.
- Clothes are part of it because every later take in a chain continues from the one before: a changed costume breaks all of them.
- If the same fault comes back, change the tactic rather than adding words. On Jimmy's clip 4 in Story, the agent kept adding words and needed 3 retakes for one posture fault.
- Fixes, in order:
  1. Induce's free Trim, Timing, Look and Crop.
  2. A new take with one change.
  3. A paid Retake or Change, only when the rest is precious, since it charges the whole clip (200 credits for 25 s).

**9. Budget: 18,116 credits (read 11 Dec) cover one pass plus about half of another.**

| Line | Credits |
|---|---|
| One pass: 1,283 s at 8 a second (Studio 720p; Story films at about the same rate) | 10,264 |
| Take 1's second format, plus Story's drawings at 4.6 each | about 250 |
| Extend probe | at most 64 |
| Costume pictures 1 to 5 and room fixes 1 and 2: 7 at 9, with retries; 0 if made on Higgsfield | about 150 |
| Upscale to 1080p | about 900 |
| Reserve for paid fixes and voice tests | 1,000 |
| [Studio] Video fed into each join | UNKNOWN until the SOURCE VIDEO rehearsal. If billed like output: 55 × 8 s × 8 = 3,520 a pass |
| Left for retakes | about 5,490: about 1.5 takes a clip on average, or about 1.1 if the join video is billed in full |

- **Approved now:** take 1 in both formats, up to 3 takes each (decision 3, section 6), so at most about 1,200 credits for the session, every retake agreed at the table first; plus about 2 Higgsfield credits for room fix 3 (checklist item 6).
- **At 2.2 takes a clip** (Jimmy's past rate), the episode needs about 24,900 credits: about 6,800 more than we have.
- **Stop rules:**
  - At most 3 takes a clip.
  - **Top-up rule (DECIDED 11 Dec, yes):** after each chosen take, the assistant projects the rest: credits spent so far, plus the current average takes a clip × the seconds left × 8, plus the fixed lines not yet spent. If that exceeds the balance, top up before the next chain starts: one month of Growth (7,500 credits), unless "Add credits" is cheaper. The purchase itself is Vivek's press.
  - **Chain start:** no chain starts unless the balance covers its seconds × 8 × the current average, plus 1,000. For the sitting room at about 1.5 that is about 3,800.
  - Work stops if a chain cannot start and no top-up is made.

**10. Fill and press:**
- The assistant fills through Claude's Chrome extension ("use your own browser extension", 8 Dec 16:56). It keeps to the phase 0 allowlist and pastes last.
- The price is read aloud (Jimmy, today), then a person at the session presses (Vivek, today).

**11. Assembly and sound happen in the editor (phase 4).** The prompts carry no music; none in the first cut. No 4K and no vertical 9:16 version are made; none was asked for, and a crop later is free.

**12. Roles:**
- **Vivek** decides spend and the gate, and presses (run sheet).
- **Jimmy** owns the pictures (he specifies each one, and approves room fix 3 and any Story drawing; the 4 reference sheets are for his eyes and later work), reads each price aloud before the press, and picks the takes.
- **Nishant** owns the Hindi and corrects it live.
- **The assistant** writes the Taruma-derived prompts, runs the checks, fills, downloads and logs, and cuts the assembly.
- **An independent checker** compares each prompt with its script and audits the full scripts.

**13. Departures from R1, the rules and earlier work, listed so none is silent.**
- **Take length:** 30 s, not 45 (agreed 11 Dec).
- **Route:** take 1 is made in Story as well as Studio, where the morning plan said "none in Story" (agreed 11 Dec).
- **Speech budget:** Induce's about 2 words a second per take, in place of the earlier 2.5.
- **Hindi writing:** Devanagari by decision, with no writing test.
- **Clothes:** one costume each for now; the script's other clothes come later as costume pictures.
- **[Studio] Picture tags:** Induce's own file-name tags per take, not rule 18's fixed handles.
- **Rooms and cameras:** from Jimmy's pictures, not `room_sheets.json`. So rule 30 (copy the sheets' room words), rule 12 (the sheets' camera lists) and rule 9's room-sheet fixed sentences are dropped. The sheets' parents' room is cream; Jimmy's and R1's is green.
- **The take (b) cameras (PROPOSED, 11 Dec, the first assistant director's call):** R1's own CAM 17 and CAM 18, with R1's shot sizes, lenses, order and voice sources. Only where each camera stands is added, to fit Jimmy's room: CAM 17 sees Rashmi from behind her right shoulder, her hand and the ladle in frame, so her first line is on screen as R1 has it, though her lips may not show; CAM 18 stands low at the near corner, so Vimla and Rashmi are both seen for the next two lines. The layout is the mirror image of the checked shot plan's. The old pilot card's added CAM 01 wide master and its replacements for CAM 17 and CAM 18 are dropped, because the Taruma script is the contract and take 1 tests whether each format carries it as written.
- **Wardrobe wording:**
  - "dark glasses" is written "dark-framed spectacles" (Madhavi, Maansi), so it cannot become sunglasses.
  - Vinay's beard and Meethi's shoulder-length waves are dropped, because Jimmy's faces are final.
- **The era:** present-day (agreed 11 Dec).
- **Places:** treated as approved on relayed words (section 1).

## 5. Where the scripts and Jimmy's pictures disagree

**The text decides clothes and actions. Jimmy's pictures decide faces and rooms. No attached picture may contradict the text.** For now, everyone wears Jimmy's one costume. The rows below say which costume picture is made, and before which take.

*Split check: one row per person per costume, by R1 file; each row covers face and full-length pictures together. The two most alike are Nikhil at lunch and Nikhil at four o'clock; only the lunch row clashes. Nothing is left out: every person not listed matches in every file.*

- **Vimla, Gopal, Avinash, Rashmi (take 1):** match. Attach face and full-length.
- **Madhavi, day:** grey sari, tortoiseshell spectacles. Every prompt writes "black bindi" (her face picture shows maroon) and "dark-framed spectacles". Attach face and full-length.
- **Madhavi, after the bath (r1-08):** wet hair in a towel, no spectacles until Vinay hands them over, and no bindi until she places the black one. Costume picture 1 alone, before clip 27. Her face picture is not attached, because it shows spectacles and a dry bun.
- **Vinay (32 takes):** no beard; he wears his own glasses (r1-08: "Vinay keeps his own glasses on; only her pair changes hands"). Costume picture 5 alone, before clip 02: Jimmy's Vinay wearing rectangular glasses, in his white kurta. Neither of Jimmy's two Vinay pictures is attached, because he holds his glasses in both.
- **Reena, four o'clock (r1-09):** pink sari, not Jimmy's indigo. Head crop 04 and costume picture 2, before clip 39.
- **Nikhil, lunch:** mustard polo, not Jimmy's blue band-collar shirt. Head crop 05 and costume picture 3, before clip 02. At four o'clock Jimmy's pictures stand.
- **Kabir, lunch:** broad-striped shirt, not Jimmy's green check. Head crop 06 and costume picture 4, before clip 02. At four o'clock Jimmy's pictures stand.
- **Meethi:** Jimmy's long plait wins. Attach.
- **Maansi:** write "dark-framed spectacles". Attach.
- **Everyone else, in every file:** matches. Attach.

*Split check for places: one row per Jimmy picture, judged against R1's [OPENING] rows and props. The two most alike are s2 and s5, which are the same file. Three pictures need a fix (s4, s7, s8) and one needs words (s2). All 8 pictures are covered.*

- **s1 lane (01):** the picture prints "Press the bell hard." on the wall; R1 pencils it on the door jamb. The text wins; watch for stray writing.
- **s2 Saxena dining (02 to 09, 16 to 25b):** no wall clock, but L61 needs one. The prompt adds "a round wall clock on the back wall".
- **s3 Chowk lane (10):** terracotta walls and green shutters.
- **s4 Chowk dining (11 to 15b):** green walls, and the fish already in a steel dish. **Fix 3** takes the fish out, leaving the dish clean and empty. Take 1 uses it once Jimmy approves.
- **s5 sink:** the same file as s2. It is never attached: one picture, one tag.
- **s6 courtyard (26):** broad dappled sun; R1's "small square of low sun" wins.
- **s7 Madhavi's room (27 to 38):** **fix 1**, before clip 27: the sewing machine closed under a wooden cover, and a small packet of black bindis in place of the red card.
- **s8 sitting room (39 to 46):** **fix 2**, before clip 39: the Nafees chair folded, a sixth seat, and the street door closed and latched.

## 6. Decisions: every question is answered

*Split check: one row per choice, split by who decided: DECIDED where the plan departed from the founder's words or spends money (all answered yes on 11 Dec: "on decision - agree wiht your recommendations"), SETTLED where it is a craft call. The two most alike are 1 (how long a take is) and 2 (whether the re-cut is the unit). Nothing open is missing except the gate's choice of format, which the three make at the session.*

| # | Status | Question | Answer |
|---|---|---|---|
| 1 | DECIDED (yes) | Takes of at most 30 s instead of 45, squeezing scenes 2, 14 and 43 by 1 to 5 s? | Yes |
| 2 | DECIDED (yes) | Is the 63-take re-cut the unit of work? | Yes. The storyboard is for internal alignment and reference only |
| 3 | DECIDED (yes) | Budget up to 3 takes a clip? | Yes: aim for 1, stop at 3 |
| 4 | DECIDED (yes) | GO for the spend before production? | Yes, re-scoped to take 1: up to 3 takes in each format (decision 3, section 6), at most about 1,200 credits, every retake agreed at the table first; plus about 2 Higgsfield credits. Later tests are priced in phase 3 |
| 5 | SETTLED | [Studio] Tag the pictures per take by file name, inserted by clicking | Done: decided 11 Dec, after the rehearsal |
| 6 | SETTLED | Where Jimmy's pictures disagree with `room_sheets.json` or `characters.json`, the pictures win, except where the script's text says otherwise | Done |
| 7 | DECIDED (yes) | Top up when the projected spend exceeds the balance? | Yes, by the rule in craft decision 9 |
| 8 | SETTLED | Music | None in the first cut |
| 9 | SETTLED | The model's own voices for Episode 1; dubbing decided after take 1 and the first chain | Done |
| 10 | SETTLED | Group pictures of at most 4 people | Only if P3 or P4 fails |
| 11 | SETTLED | Who judges | The three, live; Jimmy picks the take |
| 12 | SETTLED | Who edits, and in what software | The assistant, in DaVinci Resolve; Jimmy approves the seams |
| 13 | DECIDED (yes) | Is the story set in the present day? | Yes. Each full script says "present-day" once |
| 14 | DECIDED (yes) | Take 1 in Induce's format (Story), our shot-by-shot format (Studio), or both? | Both, one take each |
| 15 | DECIDED | Hindi in Roman letters or Devanagari? | Devanagari, inside the Taruma script |
| 16 | AT THE GATE | The format for takes 2 to 63 | The three choose after take 1 (phase 2) |

## 7. Unknowns and how we find out

*Split check: by how we find out: never tested on purpose or not needed (1, 4, 5), the session (2, 3 and 6 to 10), later tests (11 to 15), people and records (16, 17). The two most alike are 3 (whether Induce rewrites the prompt) and 7 (whether Story keeps our words): one is Studio's server, the other Story's Director. Nothing known is missing. The rehearsal (phase 0) answered the old items on Studio prices, added words, picture linking, the paste and Story's script box.*

1. Whether Enter submits: **never tested; we paste and never press Enter**.
2. Whether "@" after a space opens the picture list inside the full pasted take (the tag test showed it does after a space, and not at the very start of a line); and whether a tag for a picture already in the strip adds a second copy: **take 1, steps 17 and 18 of the run sheet**.
3. Whether Induce cuts or rewrites the prompt on its server after Generate: **reading the prompt Induce stored with take 1**.
4. Whether "Lock references" keeps the pictures through a reload: **not needed; we never reload**.
5. What the takes counter ("1/4") does above 1, and its price: **not needed; it stays at 1**.
6. What Story charges after Send, and how many drawings it makes: **take (a)**.
7. Whether Story keeps our words, Jimmy's faces and his clothes: **take (a)'s Scenes tab and the take itself**.
8. Hindi quality in Devanagari at 720p, and the render time: **take 1**.
9. Whether Induce renders two jobs at once: **take 1's two tabs**.
10. Whether a Studio take gets Download, Trim and Upscale: **take (b)**.
11. Whether the join holds, and whether input video is billed: **the Extend probe, the SOURCE VIDEO rehearsal, P2**.
12. Whether an audio sample holds a voice: **P2 (partly), clip 12b (fully)**.
13. Whether 8 faces hold, and 13; whether the text beats the clothes shown in a picture: **P3, P4**.
14. Drift down a 15-take chain: **Jimmy's check on every fifth take**.
15. The BytePlus guide's claims (upload order, the 4-person limit, the 6-frame and 1-frame trims, the voice wording), read only through a summary: **P2, P3, and the first seam in phase 4**.
16. Where the 16 portraits came from (a commercial show needs the right to use each face; this does not change the cast): **Jimmy, at the session**.
17. What we really pay per credit: **Vivek, from the invoices**.

## 8. Risks and their guards

*Split check: by where the harm lands: picture, sound, money, time, process. The two most alike are drift (builds over takes) and seam jumps (one seam). Nothing known is missing.*

- **Story rewrites our words, clothes or cast.** The Scenes tab is checked word for word before filming; cast only from Jimmy's pictures; one clip at a time by chat.
- **Clothes leak in from the pictures.** No attached picture may contradict the take's Wardrobe row; head crops and costume pictures before the takes that need them.
- **The room changes on reverse angles.** The room picture is on every take. [Studio] One set of room words and one camera list per room.
- **Bodies do impossible things.** The independent re-test against Taruma's check 29 gates take (b).
- **Jumps at the seams.** Trim 6 frames and 1 frame; the join's fallback order.
- **Drift down a chain.** The fifth-take check; restart with a full script at a camera change.
- **Wrong Hindi words or lips.** Devanagari in the script; Nishant's live fix; dubbing as the fallback.
- **A live Hindi fix breaks the contract or the pace.** The fix goes into the Taruma script first; the prompt is re-derived; checks 2 and 3 re-run; the word rate is re-counted.
- **Voices change between takes.** [Studio] Samples of at least 6 s, fixed before a second chain uses the speaker; Nishant's check.
- **Money runs out.** The top-up rule; the chain-start rule.
- **Production runs long.** Live sittings; up to 3 chains side by side.
- **A wrong click spends credits.** The allowlist; boxes first, paste last; Cmd+V only; tags by clicking, never Enter; only people press; nobody presses "Film and cut →".
- **A take comes back silent or from a wiped screen.** Sound switched on and read as "Native audio on"; never reload; the button read aloud (200) just before the press.
- **Leaks into the public repo.** No client name, no money figures other than credits, no local or personal paths, no phone numbers or emails in any file; the check in `SESSION.md`, appendix G, runs before every commit.

## 9. What this version cuts or changes from the morning plan, one line each

*Split check: by what happened to each part: cut, shrunk, moved, or changed. The two most alike are "moved" and "shrunk": a moved item is unchanged but comes later; a shrunk item is smaller now. Nothing else changed: every other part of the morning plan holds.*

**Cut:**
- The Hindi-writing test (step 2.0a, about 110 credits) is gone: Devanagari is decided.
- All the questions marked YOURS are answered: yes to every recommendation (section 6).
- The Dropbox review link, WhatsApp verdicts and fixed press windows are gone: the three judge live.
- The questions to Jimmy about his login and turnaround are gone: the three sit together. The face-source question stays (unknown 16).
- Every money figure other than credits is gone; credits stay.
- `check-take.mjs` (step 1.6) is replaced by checks 2 and 3, kept on Vivek's Mac.

**Shrunk:**
- The five costume pictures become one costume each (Jimmy's full-length) for now.
- Prep before take 1 is room fix 3 and the 9 named picture copies. The 4 reference sheets are not attached to take 1.

**Moved later:**
- The after-bath Madhavi and Vinay-with-spectacles pictures, with Reena's, Nikhil's and Kabir's costumes: each before its person's first take that needs it.
- Room fixes 1 and 2: before their chains.
- The Extend probe, the SOURCE VIDEO rehearsal and P2: before take 2.
- P3: lunch's first take.
- Camera lists for 7 rooms and the 14 flagged joins: before each chain, and only if Studio wins.

**Changed:**
- **Architecture:** Taruma script (contract), then the derived Induce prompt, then checks 2 and 3, then press.
- **Take 1:** made in both formats, Story and Studio, side by side, with a gate that chooses the format.
- **Presses:** people press paid buttons at the session (Vivek at the mouse, per the run sheet); the assistant never does.
- **Speech budget:** 2 words a second per take (Induce's guide).
- **Nishant:** corrects Hindi live, through the Taruma script.
- **Rehearsal (11 Dec):** picture tags by file name replace numbered handles; sound switched on; never reload; the button read aloud before each press.
- **Session budget:** up to 3 takes in each format, at most about 1,200 credits, every retake agreed at the table first.
- **Budget:** re-derived. It now covers about 1.5 takes a clip, where the morning plan said 1.55, and about 6,800 more credits are needed at 2.2 takes a clip.

**How this version was checked:**
- The morning version was reviewed by an independent script supervisor and line producer. They found 14 issues; 12 were fixed in full and 2 in part.
- **This rewrite has not yet been re-checked by an agent that did not write it** (checklist item 16). Proof gap; it closes when that agent reads it against the founder's 11 Dec decisions and the sources.
- **Re-checked by script for this version:** the cut list totals (63 takes, 1,283 s, 1,967 words, 10,264 credits), the speech rates (only 30a over 2.0), the budget lines, and the costume picture counts and first takes.
- **Still proof gap:** no take exists yet, so nothing here proves what Induce will produce.
