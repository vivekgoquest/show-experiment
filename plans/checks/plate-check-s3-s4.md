# Chowk setup plates check: scripts 03 and 04

**4 of the 10 plates pass as drawn, 4 need a redraw, and 2 need only a crop.**

**That count rests on one proposal: accept the sun on the table as a grid of squares.** The settled layout has no window bars, and the plan asks for stripes from the louvres. Yet every plate that shows sun on the table shows the grid, including four of the plates that pass (17, 19, 23, 25). I propose accepting it, because it is the same everywhere and fixing it means redrawing every room plate and both room pictures. If the lead wants stripes, only plate 20 still passes.

**Both room pictures break the settled layout, and that causes most of the faults.** The front picture has five chairs, shutter leaves inside the room, and two doorways. The reverse picture has four chairs all pushed in and its doorway in the shelf wall. The tool attaches both pictures to every Chowk plate request, so a redraw will copy them again unless that changes.

| Needs next | Plates | Count |
|---|---|---|
| Nothing | 17, 19, 20, 23 | 4 |
| A crop of itself | 25 | 1 |
| A redraw | 16, 18, 21, 22 | 4 |
| A crop of the redrawn 18 | 24 | 1 |

The split is by what each plate needs next. The pair tested against each other was 24 and 25: both are drawn too wide, but a crop removes 25's fault and cannot remove 24's inner shutter leaf. All 10 plates are placed; nothing is left out.

## The three things I was asked to watch for

| Watch item | Answer |
|---|---|
| A window and the doorway on the same wall | **None.** Plate 21's fault is different: its window is on the **shelf** wall, with the doorway round the corner on the right wall (`chowk_crop_21_corner.jpg`). |
| A window with bars or inward leaves | **No bars anywhere. Inward leaves in all four plates that show the window from inside: 18, 21, 22, 24.** A leaf lies folded flat on the inside wall at the right-hand jamb; 22 also has a large leaf swung into the room at left. |
| The shelf moving walls | **It never moves.** It is on the shelf wall in 17, 19 and 21. It is **missing** in 18, where the wall facing the lens is bare. |

## The shared cause: the two room pictures

Settled layout against what the pictures show (evidence: `plates/chowk_ref_front.jpg`, `plates/chowk_ref_reverse.jpg`):

| Point | Settled layout | Front picture | Reverse picture | Plates that copied the fault |
|---|---|---|---|---|
| Chairs | Four, one per side, the window-side one pulled back | **Five**: four at the table, a fifth against the shelf wall near the window corner | Four, **all pushed in**, none pulled back | 18, 21, 22, 25 |
| Shutters | Two leaves swung outward | **Three leaves**: left one swung into the room, right one folded flat on the inside wall, only a middle one outward | Not in view | 18, 21, 22, 24 |
| Doorway | One, in the wall opposite the window | **Two**: one in the shelf wall, one in the wall opposite the window | One, **in the shelf wall** | None. The four plates that show the doorway (17, 20, 21, 23) all have one doorway, in the right wall, a short strip from the corner |
| Sun on the table | Stripes from the louvres | A grid of squares | A grid of squares | 17, 18, 19, 21, 22, 23, 25 |

**Why the fifth chair matters.** The plan says: "No place or chair is set for Madhavi." Rashmi's own chair is the fourth, empty while she serves. A fifth empty chair reads as a place set for the absent daughter, which the plan rules out.

**How the tool carries the fault.** In `tools/make_sheets.py` (line 135) a plate request attaches its own room picture first and then every other picture of the same room. For a Chowk plate that is `chowk-front` and `chowk-reverse`, both.

## Per plate

Evidence files are in `v3/check/plates/`. Each plate's full view is `chowk_full_<plate>.jpg`.

| Plate | Verdict | What I saw | Smallest fix |
|---|---|---|---|
| 03-16 lane | **Fail (small)** | It is the lane room picture almost unchanged (`chowk_cmp_16_vs_lane.jpg`). Good: one window, two louvred leaves swung out, dark opening, no bars, no people, no readable lettering. Three misses against its spec: (1) the window sits just above the plinth, on the level of the barred ground-floor window further along, so it reads as **ground floor**, and the plan's one fact for this scene is the upper storey; (2) the paving is a wedge at bottom left, not a band across the bottom; (3) the camera is nearer than 10 m. | Redraw with two added lines (below). No crop can raise the window. Lowest priority of the four redraws: nobody is drawn into this plate. |
| 04-17 | Pass | Shelf end top left, shelf-side chair, corner right of centre, short strip, doorway at right, table across the bottom. Gopal's chair stands against the wall in the corner, not at the table edge (`chowk_crop_17_chair.jpg`); from this low angle it still reads as behind the table. The shelf shows two steel tins here and three in 19 and 21. | None. |
| 04-18 | **Fail** | (1) A chair stands at the table's window side **and** the pulled-back chair stands in the corner: two empty chairs where the plan has one. (2) Avinash's chair is in frame at the right edge, though the plan frames him out. (3) The wall facing the lens is about 1.6 m wide, with a second corner three quarters across and no shelf: a smaller room than in the other plates (`chowk_crop_18_right.jpg`). (4) The right shutter leaf is folded flat on the inside wall. | Redraw. A crop was tried (`chowk_trialcrop_18_not_a_fix.jpg`): it removes Avinash's chair but not the extra chair. |
| 04-19 | Pass | Shelf wall, shelf top left, Avinash's chair under it, table across the lower half, Vimla's chair back at right. A faint corner shows two thirds across (`chowk_crop_19_corner.jpg`), so the wall is not one flat plane; Vimla's head and shoulder will cover most of it. The shelf sits further left than asked. | None. |
| 04-20 | Pass | Plain wall on the left half, corner, short strip, doorway cut by the right edge, chair in front of the strip, table corner at bottom. The table is in shade, so no grid shows. The wall is a slightly paler, cleaner green than in 21 and 23. | None. |
| 04-21 | **Fail** | (1) A window is drawn on the shelf wall, between the shelf and the corner. The window belongs on the left wall, out of this frame. (2) Five chairs are in frame; one stands in the corner beside the doorway. (3) The doorway shows a door leaf and a second dark doorway beyond; the layout asks for a plain dim passage. Evidence: `chowk_cmp_21_vs_room.jpg`. | Redraw. No crop works: the window is in the middle of the frame. |
| 04-22 | **Fail** | (1) A chair at the table's window side plus the pulled-back chair in the corner: the same extra chair as 18. (2) Avinash's chair is in frame at the right edge. (3) Three shutter leaves: a large one swung into the room at left, one folded flat inside at right, one outward. (4) Through the window, a wide open yard with a doorway, an awning, pipes and buckets (`chowk_crop_22_outside.jpg`). The spec asks for the pale wall of the house across the lane, and plate 16 shows that lane is narrow. | Redraw. |
| 04-23 | Pass | The one reverse angle. Plain shelf wall at left, corner, short strip, doorway just right of centre, plain wall, three chairs, table lower left. Watch: Avinash's chair sits at the far left (6% to 21% of the width), where Rashmi's shoulder is due. The spec's note wanted it nearer the centre. The two right-hand chairs stand clear of the table. | None. If Avinash comes out hidden behind Rashmi, see wording below. |
| 04-24 | **Fail** | (1) The view is about 2.7 m wide; the spec asks for about 1.2 m. (2) The corner sits at 42% and the next wall fills the right 58%; the spec asks for plain window wall there. (3) The right leaf is folded flat on the inside wall. | Cut it from the redrawn 18, around the window's right-hand jamb. The two stands are near enough the same (2.1 m against 2.2 m from the window wall, both low), so the tighter view is a crop. A crop of today's plate was tried (`chowk_trialcrop_24_keeps_inner_leaf.jpg`): it fixes (1) and (2) but keeps the inner leaf. |
| 04-25 | Pass after crop | Straight down, bare table, window light from the left. But the view is about three times too wide: the whole table and a chair pushed in on all four sides (`chowk_crop_25_edges.jpg`). A dark shape at top left may be part of a fifth chair. The spec asks for the table top only. | Crop `1360x768+650+640` from the original. Made and viewed: `chowk_fixcrop_25.jpg`. Table top fills the frame, Vimla's edge at the bottom. |

### Look-alikes side by side

| Strip | What it shows |
|---|---|
| `chowk_cmp_window.jpg` | The window in the front room picture and in plates 18, 22, 24 and 21, beside the lane plate 16. Inside, a leaf lies flat on the wall in every one. From the lane, both leaves swing out. |
| `chowk_cmp_doorway.jpg` | The doorway in both room pictures and in plates 17, 20, 21 and 23. The plates agree with each other: right wall, short strip from the corner. Only 21 adds a door leaf and a second doorway. |
| `chowk_cmp_chairs_a.jpg`, `chowk_cmp_chairs_b.jpg` | Chair counts. Five in the front room picture; the extra chair in 18, 21, 22 and 25. |
| `chowk_cmp_fix_by_crop.jpg` | The trial crops for 25, 24 and 18. |

## Recommendation (a proposal, not a decision)

**Correct the front room picture once, keep the reverse picture off the redraws, then redraw four plates.**

1. Correct `chowk-front.jpg` to the settled layout:
   - four chairs: take out the chair at the table's window side, keep the one standing back near the window corner;
   - two shutter leaves, both outside the wall;
   - one doorway, in the wall opposite the window.
2. Leave `chowk-reverse.jpg` off the requests for 18, 21 and 22. It shows a chair at the table's window side and the doorway in the shelf wall, and these three cameras do not look that way. The other way is to correct the reverse picture too; that is one more picture to get right.
3. Keep the sun on the table as the grid of squares in the redraws, so they match the plates that stay.
4. Redraw 18, 21 and 22 from the corrected picture, and 16 from the lane picture.
5. Cut 24 from the new 18.
6. Crop 25 as above. A crop is a local file, so it needs uploading to get a job id before it can go in `setup_plates`.

Cost: one room picture, four plates, two crops.

**A cheaper way for 24, if the lead prefers it:** accept the leaf folded flat on the inside wall as part of the room. Then 24 passes today with the crop `1700x960+0+200`, and the redraws of 18 and 22 must keep that leaf so all three agree. I did not recommend it because the layout is settled as two leaves swung outward.

### Wording for the four redraws (untested)

Positive words only, since the model draws whatever is named.

- **16**
  - "The window sits one storey up. Below it, the ground floor's wall with a closed plank door."
  - "The stone paving runs across the whole bottom of frame."
  - The lane room picture has the same low window. If the redraw copies it again, the lane picture itself needs correcting.
- **18**
  - "Two chairs in frame: the pulled-back chair standing near the corner, and the back of the nearest chair."
  - "The table's window-side edge stands clear, with stone floor beside it."
  - "The right edge of frame falls on the nearest chair's back. The shelf wall runs on past the right edge."
- **21**
  - "From the shelf to the corner, the shelf wall is one unbroken stretch of plain green plaster."
  - "Three chairs in frame: the shelf-side chair, the doorway-side chair at the table, and the nearest chair at bottom centre."
  - "The doorway opens on one dim, plain passage wall."
- **22**
  - "One chair in frame: the pulled-back chair in the right quarter."
  - "The table's window-side edge stands clear, with stone floor beside it."
  - "Both shutter leaves stand outside the wall in the daylight. The inside wall beside the window is bare plaster."
  - "Through the opening, close: the pale plastered wall of the house across the lane fills the opening."

### Wording held in reserve

- **24**, only if the cut from the new 18 does not hold: "The right two thirds of frame are one flat plane of plain green window wall, running past the right edge. The shutter leaf stands outside the wall in the daylight."
- **23**, only if Avinash comes out hidden: "The left-hand chair stands one third of the way across the frame."

## What was not checked

- The proposed wording has not been run through the image model.
- Lens, camera position and the lane window's height were judged by eye and by rough sizes of chairs, shutter leaves and windows, not measured.
- The script itself was not read. Who sits where, and "upper storey", come from the plan's own notes.
- In the reverse room picture, a dark strip at the left edge may be a shutter leaf. I could not tell which wall it belongs to, so it is not counted.
- The crop for 25 was judged by eye and has no job id yet.
- No file in the repo was changed.
