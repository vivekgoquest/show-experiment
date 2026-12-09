# Saxena dining room and the two exteriors: check of 34 plates

**11 plates pass as they are. 22 more are fixed without drawing anything: 11 by a crop of themselves, 11 by swapping in a plate that already passes. Only 05-32 needs a redraw.**

Asked by teammate `a640db5cdff435cc4`. Checked by plate-checker, who drew none of these. Plates read from `references/storyboard/v3/setup-plates/`. Specs from `plans/cameras_s1_s2.json` and `cameras_s5_s6.json`; room from `geography` in `plans/plan_s1_s2.json`.

Split used below: by what must happen to the plate before sheets are drawn. Four groups: keep (11), crop of itself (11), swap (11), redraw (1). That is 34, and each plate is in one group. The two closest groups, crop and swap, were tested against each other: a crop keeps the plate's own picture, a swap throws it away for another plate's. Nothing is left out.

Faults are graded the way the brief asks. **Blocking** means a wrong wall or direction, added or doubled furniture, a person, or lettering. Everything else is **minor**. Ten plates carry a blocking fault. No readable lettering was found.

One rule to know: a whole wide plate standing in for a tight frame is graded minor, because the room in it is right. It still cannot be used until it is swapped. That applies to 02-07, 06-38 and 06-41.

## Why swaps are the smallest fix

Seven of the ten blocking plates rebuilt the room wrongly, and each was trying for a view that another plate already holds correctly. For example, 05-33 and 06-37 are the same view from the courtyard, one standing and one seated. 33 came out with a pillar on an actor's mark. 37 came out right. Using 37 for both costs nothing and cannot disagree with itself.

**A swap gives up the exact lens or height, and keeps the room right.** Where that loss is real, the table says so.

## Verdict per plate

Crop numbers are `width x height + left + top` in the plate's own pixels. Every crop is saved, ready to upload, in `v3/check/plates/` under the file name shown.

### Keep as they are (11)

| Plate | Minor notes |
|---|---|
| 02-03 | Two curtains at the kitchen doorway, the room picture has one. Shelf empty. |
| 02-05 | Wider than its frame: the far-left corner and the counter are in. |
| 02-12 | A steel glass stands on the counter. The plan's one glass is on the ledge by the tap. |
| 05-28 | Two curtains. No tap in frame. |
| 05-29 | Shelf empty. |
| 05-34 | A strip of floor shows between daybed and table. |
| 05-35 | None. |
| 06-35 | None. |
| 06-37 | Shelf empty. Cloth hangs in the kitchen window. |
| 06-39 | A little wide. Counter painted sage like the wall. Shelf empty. |
| 07-43 | Rug is patterned red. The plan says sun-bleached ochre. |

### Crop of itself (11)

| Plate | Grade | Fault | Crop | File |
|---|---|---|---|---|
| 01-01 | **Blocking** | Two small figures at a stall at the far end of the lane, far left | `2560x1440+160+45` | `sax_fixcrop_01-01.jpg` |
| 01-02 | Minor | A soft board at the right edge reads as a door leaf standing open, while the door behind it is shut | `2100x1181+0+355` | `sax_fixcrop_01-02.jpg` |
| 02-04 | Minor | Reena's empty chair fills the left foreground, and the opening is in | `1840x1035+880+300` | `sax_fixcrop_02-04.jpg` |
| 02-06 | Minor | The kitchen-end chair stands in the right edge | `2310x1299+0+117` | `sax_fixcrop_02-06.jpg` |
| 02-08 | Minor | Post, a sliver of courtyard and the counter's edge are in | `1955x1100+589+436` | `sax_fixcrop_02-08.jpg` |
| 02-13 | Minor | Counter, doorway, tap and Vinay's chair are in | `1488x837+0+693` | `sax_fixcrop_02-13.jpg` |
| 02-14 | Minor | Post and Meethi's place are in at the left | `2263x1273+457+64` | `sax_fixcrop_02-14.jpg` |
| 05-26 | Minor | The wide room view, where the frame is the kitchen end only | `1500x844+620+560` | `sax_fixcrop_05-26.jpg` |
| 05-30 | Minor | Doorway, tap and ledge are in at the right | `2080x1170+0+366` | `sax_fixcrop_05-30.jpg` |
| 06-36 | Minor | The wide room view, where the frame is the table's courtyard end | `1588x893+606+638` | `sax_fixcrop_06-36.jpg` |
| 06-42 | Minor | The left half shows the room behind the tap | `1530x861+1190+340` | `sax_fixcrop_06-42.jpg` |

Notes on three of these:

- **01-01.** The left edge of the crop was checked: the figures are gone. One of the two chairs stands open with its seat down in both lane plates; the plan says both folded. It is the same in 01-01 and 01-02, so it holds across the cut.
- **01-02.** The camera line itself asked for "the nearer leaf of the door, close and soft", which a shut door cannot give. The crop removes the contradiction.
- **06-36.** After the crop the counter still stands behind the daybed's kitchen half. Minor.

### Swap for a plate that passes (11)

| Plate | Grade | What is wrong with it | Use instead | File |
|---|---|---|---|---|
| 02-07 | Minor | The wide room from head height: both end chairs, opening, doorway and tap, in a frame for three daybed places | Plate 02-05, whole | (no file) |
| 02-09 | **Blocking** | Courtyard opening drawn in the far wall beside the counter. Tap on the far wall. | Plate 05-30, whole | (no file) |
| 02-10 | **Blocking** | Looks at the far wall, not into the opening. Daybed missing. Chair at the kitchen end. | Crop of 02-06: `1150x647+0+700` | `sax_fixcrop_02-10_from_02-06.jpg` |
| 02-11 | **Blocking** | An added chair stands on the far side of the table, in front of the daybed | Crop of 02-06: `1280x720+1050+720` | `sax_fixcrop_02-11_from_02-06.jpg` |
| 02-15 | **Blocking** | Looks at the far wall. Table turned to run away from the lens, daybed across its end. | Plate 05-28, whole | (no file) |
| 05-27 | **Blocking** | Courtyard opening drawn in the far wall, between the shelf and the counter | Plate 05-30, whole | (no file) |
| 05-31 | **Blocking** | Daybed drawn on the near side of the table | Crop of 05-30: `1063x598+1020+234` | `sax_fixcrop_05-31_from_05-30.jpg` |
| 05-33 | **Blocking** | A second round pillar stands in mid-frame, on Savitri's mark. Shelf, counter, doorway and tap all on one flat wall. | Plate 06-37, whole | (no file) |
| 06-38 | Minor | The whole furnished room, where the frame is plain wall behind one head | Crop of 02-08: `1360x765+560+255` | `sax_fixcrop_06-38_41_from_02-08.jpg` |
| 06-40 | **Blocking** | An added chair stands against the far wall: two chairs at the courtyard end | Crop of 02-06: `1500x844+0+580` | `sax_fixcrop_06-40_from_02-06.jpg` |
| 06-41 | Minor | Same as 06-38 | Same crop as 06-38 | same file |

**The light is the same in every swap.** Six swaps borrow a plate from another script. Scripts 02, 05 and 06 all play in this room in the afternoon, and the plan gives all three the same line: courtyard daylight from frame left, lying across the table toward the right.

What each swap gives up:

- **02-07.** The low lens just above the table top. 02-05 looks from normal seated height.
- **02-09 and 05-27.** Plate 05-30 shows doorway, tap and ledge at its right edge. Both frames end at the doorway, so the tap and ledge are extra.
- **02-10, 02-11, 05-31.** These crops are 1150, 1280 and 1063 pixels wide. They are sharp enough to copy a background from. Redraw from the same source plate if a sheet comes back soft.
- **02-15.** The tap at the right edge.
- **05-33.** Standing height. 06-37 is the same view from a seated eye.
- **06-40.** The chair lands left of centre, in front of the opening, where the frame asked for right of centre against the far wall. If that matters, redraw 40 from its own plate and name one chair.
- **06-38 and 06-41.** Nothing. Sage fills the lower two thirds, mustard above, as asked.

Three plates serve more than one camera after this: 05-30 (30, 09, 27), 02-06 (06, 10, 11, 40) and 02-08 (08, 38, 41).

### Redraw (1)

| Plate | Grade | What is wrong with it | Fix |
|---|---|---|---|
| 05-32 | **Blocking** | The foreground chair stands at the table's courtyard end, beside the opening. The kitchen end has no chair. The table is pushed up to the opening. | Redraw with plate 05-30 as the only room picture |

No passing plate holds this view: the kitchen-end chair from behind in the left foreground, with the counter on the right. The present camera line is fine. The picture it was drawn from is the problem.

## Shared causes

Split by where the fault comes in. Four causes, tested the closest two (1 and 2) against each other: cause 1 is the model lacking a picture of the view, cause 2 is the model having the right view and drawing it too wide.

1. **One room picture, one direction.** Only `saxena-front` is registered, and it looks at the far wall from the near side. Asked to look left into the opening, along the table, or tight on a piece of wall, the model did one of two things:
   - gave back the same wide view: 07, 26, 36, 38, 41;
   - rebuilt the room wrongly: 09, 10, 15, 27, 31, 32, 33.
   The camera helper named 13 plates as hard. Seven of them are in these two lists: 10, 15, 31, 32, 33, 38, 41. One more, 40, failed a third way, on an added chair. Five came out right or nearly right: 06, 34, 35, 37, 42. Six plates failed without being on the helper's list: 07, 09, 11, 26, 27, 36.
2. **Plates drawn wider than their frame.** They pull in seats the plan keeps out, so an empty chair would show while its owner is at the table: 04, 06, 08, 13, 14, 30.
3. **The shelf loses its steel tins.** Tins in 04, 05, 12, 14, 30 and 06-35. Bare shelf in the others. The likely cause is the plate prompt's closing words, "every surface bare" (`tools/make_sheets.py`, line 140).
4. **Small free changes.** Two curtains or one (03, 28). A glass on the counter (12). Rug colour (43). One lane chair open (01, 02).

## Proposals, not done and not decided

- **For any future redraw, draw from a passing plate that already faces the same way,** as the only room picture. Good sources: 05-30 (toward the counter corner), 02-06 (toward the opening), 06-37 (along the table from the courtyard), 02-12 (square on).
- **Change the plate prompt's closing line** so it says what stays: for example, "the table top, the daybed and the floor are clear; the wall shelf keeps what the reference picture shows on it".
- **For the six kept plates with a bare shelf in frame (03, 06, 29, 33 as 37, 37, 39),** name the steel tins on the shelf as a prop in their sheet prompts. That matches them to the rest without a redraw.
- **Do not register `references/plates/saxena-courtyard.jpg` as it stands.** At the size I viewed it, it seems to put a chair on the table's far side and the bench on its near side.

## Evidence

In `v3/check/plates/`:

- `sax_m1.jpg` to `sax_m9.jpg`: all 34 plates, four to a sheet.
- `r2_rooms.jpg`: the three room pictures.
- `sax_recheck.jpg`: eight doubtful plates beside the room picture.
- `sax_zoom_lane.jpg`, `sax_zoom_a.jpg`, `sax_zoom_b.jpg`, `sax_zoom_37_33.jpg`: close views of the figures in 01-01, the added chair in 11, the pillar in 33, the chairs in 37.
- `sax_trial_c.jpg`, `sax_trial_d1.jpg`, `sax_trial_d2.jpg`, `sax_trial_e.jpg`, `sax_cmp_fix_by_crop_a.jpg`: the crops and swaps as viewed. Where a crop appears twice, the saved file holds the later one.

## Not checked

- Any sheet drawn from a crop or a swap. The crops were viewed, not used.
- Whether the upload step accepts crops of different sizes.
- Lettering inside the small framed picture on the left pier, beyond one close view (06-40), which showed none.
- The actors' marks against each swapped plate, beyond the frame and marks text in the camera files.
