# Chowk plates, round 2: re-check of the four redraws

**Three of the four redraws can be used: 03-16 and 04-22 as they are, 04-18 after one crop. 04-21 fails again: its doorway is on the wrong wall. The shutter leaves folded inside do not block.**

Asked by teammate `a640db5cdff435cc4`. Checked by plate-checker, who drew none of these. Plates read from `references/storyboard/v3/setup-plates/`, files dated 13:13; every `.v1` ignored.

Split used below: one row per plate, six plates, each in exactly one row. The two closest rows, 18 and 24, were tested against each other (24 is cut from 18, so 18's faults are judged on 18 and only the framing is judged on 24). Nothing is left out.

## Verdict per plate

| Plate | Verdict | Worst fault | Smallest fix |
|---|---|---|---|
| 03-16 | **Pass** | Minor: the window still reads as a raised ground floor | None |
| 04-18 | **Pass after a crop** | Minor: Avinash's empty chair and the shelf sit in the right edge | Crop `2040x1148+0+388` |
| 04-21 | **Fail** | **Blocking: doorway drawn in the shelf wall** | Redraw from kept plate 04-17 |
| 04-22 | **Pass** | Minor: four shutter leaves, two folded inside | None |
| 04-24 | **Fix before use** | Minor by the brief's four kinds, but unusable as registered: the whole of 18 stands in for a close shot | Crop of the new 18: `1275x718+191+0`, measured on the uncropped `04-18.png` |
| 04-25 | **Not verified** | The file on disk is still the old wide picture | Save the uploaded crop as `04-25.png` |

Grading rule, the same in both reports: **blocking** is a wrong wall or direction, added or doubled furniture, a person, or lettering. A whole wide plate standing in for a tight frame is **minor**, because the room in it is right, but it still has to be fixed before use.

Evidence, all in `v3/check/plates/`:

- `r2_chowk_redraws.jpg`: the four redraws side by side.
- `r2_cmp_doorway_wall.jpg`: kept plates 17, 19, 20, 23 beside the new 21 and the corrected room picture.
- `r2_zoom_chowk.jpg`: close views of the room picture's chairs and doorway, 21's doorway, 18's chairs.
- `r2_fixcrop_04-18.jpg` and `r2_fixcrop_04-24_from_04-18.jpg`: the two crops, ready to upload.

## 04-21: the doorway moved one wall round the corner

Stand at the bare wall and look across the table.

| | Kept plates 17 and 20 | New 21 |
|---|---|---|
| Wall the doorway is in | The right-hand wall, the one opposite the window | The far wall, the one with the shelf |
| What sits between doorway and corner | A short strip of green wall | Nothing: the door frame is the corner |
| Right-hand wall | Holds the doorway | Plain green, no door |

**The plan agrees with 17 and 20.** Its layout says the doorway is in the wall "opposite the window", "toward the Avinash end". Cut from 17 to 21 and the doorway jumps from beside the shelf wall to inside it.

Two minor faults on the same plate, both fixed by the same redraw:

- The frame is wider on the left than asked: the window and Rashmi's pulled-back chair are in. The plan puts Rashmi outside the left edge.
- The nearest chair (Vimla's, bottom centre) is absent. That is fine: it can arrive with Vimla when the sheet is drawn.

**Cause: the corrected room picture.** `chowk-front.jpg` still shows the doorway in the shelf wall. 21 copied it faithfully. The picture also still holds five chairs: Rashmi's chair appears twice, once at the table and once pulled back to the corner.

**Fix: redraw 21 with kept plate 04-17 as its only room picture.** Plate 17 is already this view from a lower lens, with the doorway on the correct wall. Leave `chowk-front` out of this one draw, or the two pictures will disagree again. Suggested wording, added to the present camera line:

> Same room and same view as the reference picture, from one step further back and from standing chest height, tilted down a little. The doorway stays in the right-hand wall, with a short strip of green wall between it and the corner. From the shelf to the corner the far wall is one unbroken stretch of green plaster.

## 04-18: usable once the right edge is cut

- What is right: the window is cut by the left edge, the pulled-back chair stands near the corner, the table top is bottom right with sun across it, two chairs by count.
- Minor fault: the second chair is not Vimla's chair back close to the lens. It is the shelf-side chair, Avinash's, standing under the shelf at the right edge. Avinash is not in this frame, so his chair would show empty while he is at the table.
- Fix: crop `2040x1148+0+388`. That ends the frame on plain wall, as the camera line asks, and drops both the chair and the shelf. Vimla's chair arrives with her.

## 04-24 and 04-25

- **24.** The registry gives 24 the same picture as 18, whole. Plate 18 is a room view with two chairs and a table. Frame 24 is a head and shoulders about 1.2 m wide against the wall. Used whole, every frame of 24 comes out as a room view. Crop the new 18 to `1275x718+191+0`: window end and outer leaf at the left, the inner leaf, then plain wall. Those numbers are measured on `04-18.png` as drawn, before 18's own crop. Applied to the cropped 18 they land in the wrong place, so the safe route is to upload the saved file `r2_fixcrop_04-24_from_04-18.jpg`.
- **25.** The registry entry changed, but `04-25.png` on disk is still the wide picture from 12:40. Proof gap: I cannot see what was uploaded. It closes when the uploaded crop is saved over `04-25.png`. The same is true of `04-24.png`.

## Ruling: the shutter leaves folded inside do not block

**They are a second, inner pair of leaves, and they hold still from plate to plate.**

- Plates 18, 22 and the crop for 24 all show the same thing: the outer louvred pair swung out into the daylight, and an inner leaf opened flat against the inside wall on the right of the window.
- The view from the lane (16) shows two leaves outside and a dark opening. It cannot contradict leaves folded inside.
- It is none of the four blocking kinds: no wrong wall, no doubled furniture, no person, no lettering.
- Old houses of this kind do carry an outer and an inner pair, so the picture is believable.

Wording has now failed twice to remove them, because the room picture shows them and the picture wins over the words.

- **Recommended:** accept them, and change the layout line to match, for example "an outer pair of green louvred shutters swung out, and an inner pair opened flat against the wall". Later prompts then stop fighting the picture.
- **If bare plaster is wanted instead:** paint the inner leaves out of the room picture first, then redraw 18 and 22. More wording alone will not do it.

One loose end goes away with the 21 redraw: in 21 one inner leaf is a plain panel, where 18 and 22 show louvres.

## 03-16: pass, with one thing to know

- Fixed since round 1: the lane paving runs across the bottom, the opening is one dark shadow, the shutters are louvred, sun rakes from the left.
- Still off: the sill sits about one window-height above the paving, level with the barred ground-floor window further down the lane. The plan asks for a window one storey up. The camera also stands nearer than ten metres.
- Why it does not block: the frame holds no people, and nobody stands under the window for scale. Cause is the lane picture `chowklane.jpg`, which shows the same height.

## The shared cause, and a proposal

**All of round 2's trouble comes from `chowk-front.jpg`: doorway on the shelf wall, five chairs, inner leaves.** The plates that passed in round 1 (17, 19, 20, 23) agree with each other and with the plan.

Proposal, not done and not decided: retire `chowk-front.jpg` and use approved plates as the Chowk room pictures: 17 (shelf wall and doorway corner), 22 (window wall) and 23 (the reverse). They agree with each other, which the corrected picture does not.

## Not checked

- The uploaded copies behind the registry entries for 24 and 25.
- Any sheet drawn from these plates.
- The grid-shaped sunlight, which was accepted as a window-frame shadow.
