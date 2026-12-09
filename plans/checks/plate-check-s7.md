# Setup-plate check, script 08, CAM 44 to 62

Checked 9 Dec by a checker who did not draw the plates. All 19 pictures were opened at full size and compared with `cameras_s7.json`, the `geography` block of `plan_s7.json`, and the two room pictures.

## Answer

**6 of 19 plates pass as drawn, 7 more need only a crop or a reused plate, and 6 need a redraw. This count holds on one condition: the sewing table stays where 9 plates already draw it, along the wall under the window.**

- Split used: by what each plate needs next (nothing, a crop or reuse, a redraw).
- Closest pair tested against each other: 46 and 50. Both show bare wall right of the cupboard; 46 stays inside the range other plates show, 50 goes past it.
- Count: 6 + 7 + 6 = 19. Nothing is left out.

| Needs | Plates |
|---|---|
| Nothing (pass) | 44, 46, 47, 56, 58, 61 |
| Crop or reuse, no redraw | 49, 50, 52, 53, 55, 57, 62 |
| Redraw with a changed spec | 45, 48, 51, 54, 59, 60 |

Clean on all 19:
- No person or part of a person, and no loose object. Every doorway and every mirror glass was zoomed.
- No glass shows a person, the camera, the window or a second piece of furniture.

## The condition: the two room pictures disagree on the sewing table

| | Front room picture | Mirror room picture |
|---|---|---|
| How the table stands | Juts out from the left wall, short end to the wall | Stands along the wall under the window, long side to the wall |
| Drawer end points at | The right wall | The cupboard |
| Agrees with the plan | Yes | No |
| Plates that copy it | 48, 51, 58, 59, 60 | 44, 46, 50, 52, 53, 55, 57, 61, 62 |

Evidence: `v3/check/plates/cmp_sewing_table.jpg`

**The plates copy whichever picture they started from, so the room now has the table two ways.**

- Three camera specs cannot be drawn from the mirror picture as written: 45 looks along the table's length at the window, 49 looks across the cover from the cupboard side, 52 wants the table end-on. All three failed.
- Plate 45's invented side wall and plate 49's second table both look like the model keeping the mirror picture's table and adding what the words asked for.
- Both room pictures are attached to every request, so the fight continues until one picture changes.

**Proposal (not yet a decision): make along-the-wall the rule.**

| | Keep the plan (juts out) | Follow the mirror picture (along the wall) |
|---|---|---|
| Plates that survive as drawn | 47, 56, 58 | 44, 46, 47, 56, 58, 61 |
| Fresh redraws | about 15, after the mirror room picture is redrawn | 6 |
| Text to change | none | one sentence in `geography`, one assumption, and the table words in specs 45, 46, 49, 50, 52, 55, 57 |
| Does the scene still work | yes | yes: the plan's own assumption says the script leaves this open. Madhavi stands at the table's near end, Vinay at its drawer end by the cupboard, and the tray lies between them. |

Either way, the room picture that loses should be redrawn or left out of the requests.

## Plate 49, the known question

**It does not read as one sewing table. It reads as two tables pushed together at a corner.**

- Front table: a top with a hinged cover, with its own four edges and rounded corners.
- Back table: a second, plain plank top on the treadle irons, running to the window wall.
- They meet at a visible step and at an angle, and together are about twice as long as the sewing table in every other plate.
- Evidence: `v3/check/plates/crop_49_tablejoin.jpg`

## Every plate

P = pass, F = fail, m = minor fault (still usable).

| CAM | Verdict | Camera | Furniture | Mirror | Empty | Same room | What the picture shows |
|---|---|---|---|---|---|---|---|
| 44 | Pass | P | P | P m | P | P | Matches the mirror room picture. In the glass a band of pale wall follows the doorway, so the doorway is not at the glass's right edge. Copied from the room picture. |
| 45 | **Fail** | F | P | none | P | F | Camera is turned about 30 degrees, not square. A second wall fills the right third. The window is a square grid of thick bars, low and wide. The table is about twice as long and stands clear of the window wall. |
| 46 | Pass | P m | P | P | P | P m | A little wide. Bare back wall runs to the right edge for half a cupboard width. |
| 47 | Pass | P | P | P | P | P | Reverse view is right: corner, bare wall, dressing table, then window. One sewing table at lower right. |
| 48 | **Fail** | m | P | none | P | F | Cupboard is three doors wide (a pair plus a third door). The room's cupboard is one pair. View is about twice as wide as 65 mm: window, sewing table, dressing-table corner, whole doorway, leaf and right wall are all in. |
| 49 | **Fail** | P | F | P | P | P | Two tables joined. See above. |
| 50 | **Fail, light** | P m | P | P | P | F | Low height is right. Bare back wall runs for a full cupboard width to the right edge, where the doorway should begin. |
| 51 | **Fail** | F | P | P | P | P | It is the wide front room picture again: mirror, window, sewing table, cupboard, doorway, leaf. Spec is an 85 mm close view of the window end and the cupboard. |
| 52 | **Fail** | F | P | P | P | F | The sewing table shows its long side, not its end. The right 40% is back wall with no cupboard at the corner. |
| 53 | **Fail** | m | F | P | P | F | A wide dark timber upright fills the left edge, in front of a complete mirror with its own two posts. A pale wall pier fills the right 30% and hides half the cupboard. The room has neither. |
| 54 | **Fail** | m | P | none | P | F | Cupboard is a free-standing wardrobe, three doors wide, with its own side and top, standing clear of the corner. The room's is built in, flush, one pair of doors. Landing beyond the door is bright; spec says dim. |
| 55 | **Fail** | m | P | P | P | F | Wider and aimed further right than the spec. The right third is bare back wall, 1.8 cupboard widths, where the doorway stands. |
| 56 | Pass | P m | P | P | P | P | Mirror and dressing-table top take the right 40%, more than "a strip". |
| 57 | **Fail** | F | P | P | P | P | Room is right, and this is the one corner plate that shows the doorway where it belongs. But the camera looks down on the cover from standing height. Spec is lens level with the cover, cover edge-on. That height is the only thing that sets CAM 57 apart from CAM 46. |
| 58 | Pass | P m | P | none | P | P m | Door side and leaf are right. Leaf stands about 60 degrees open and shows its face, not its edge. The wall between cupboard and doorway is as wide as the doorway; the room picture has a quarter of that. |
| 59 | **Fail** | F | P | P | P | P | The wide front room picture again, at standing height. Spec is a low 75 mm close view of the doorway. |
| 60 | **Fail** | F | P | P | P | P | The wide front room picture again, with the doorway darkened. Spec is an 85 mm view of the doorway. |
| 61 | Pass | P | P | P m | P | P | Same as 44, a little tighter. Same note on the glass. |
| 62 | **Fail** | P | P | P | P | F | Order along the left wall is reversed: corner, then sewing table and window, then dressing table. The room and plates 47 and 49 have corner, bare wall, dressing table, then sewing table and window. |

## Smallest fix for each failing plate

- All fixes below assume the proposal above: the table stands along the wall.
- Fix wording is proposed. None of it has been run through the image model.

### No redraw: crop or reuse (7)

- Crop sizes are in pixels on the 2720 by 1536 plate, written width x height + left + top.
- Each crop was made and looked at: `v3/check/plates/cmp_fix_by_crop.jpg`
- `setup_plates` in the registry holds job ids. A crop is a local file, so it must be uploaded and its id written in. A reused plate is only a registry line.
- The last column is the spec change to make anyway, so a later redraw comes out right.

| CAM | Fix | Result | Spec change if redrawn |
|---|---|---|---|
| 49 | Use plate 47 | 47 already shows this view: camera-side wall, corner, dressing table, and the sewing table's top at lower right for the tray. | `camera`: "Stands a step in front of the cupboard at chest height, looking toward the camera side of the room, 55 mm." `frame`: replace the "Near foreground..." sentence with "Lower right corner: the near end of the sewing table's cover." `tray_surface`: "The tray rests on the near end of the cover, at lower right." |
| 50 | Crop to the left 85%: `2312x1300+0+110` | Bare wall gone. Frame ends just past the cupboard, as the spec says. | End `frame` with: "Right edge: a narrow strip of pale back wall, then the cupboard-side jamb of the doorway." |
| 55 | Crop to the left 69%: `1877x1056+0+300` | Mirror post at left edge, window, sewing table along the bottom, cupboard in the right quarter. Matches the 65 mm spec. | Same sentence as 50. |
| 52 | Crop to the left 58%: `1578x888+0+300` | Mirror cut at left, window, sewing table at right, seen from its long side. | `frame`, table item: "the sewing table standing along the wall under the window, seen from its long side." Add: "The left wall is one flat plane across the whole frame." |
| 53 | Use the cropped 55 | CAM 53 and 55 share position and lens in the spec; height differs by a head. The cropped 55 matches 53's own frame list better than 53 does. Second choice: crop 53 to `1760x990+150+260`, which removes both extra pieces but keeps the whole mirror. | `camera`: drop "where the right wall meets the open camera side" (drawn as a wall pier). `frame`, first item: "Left edge: the dressing table's mirror, cut by the frame at its right-hand post." |
| 57 | Use the cropped 50 | Same corner, same 50 mm, and 50 is already low with the cover almost edge-on. | `camera`: replace "at the height of the sewing-machine cover" with 50's words, "at dressing-table height and tilted slightly up". |
| 62 | Use plate 56 | The spec says "same position as setup 56, a little wider". 56 passes. | `camera`: "Stands a step in front of the cupboard at standing eye height, looking toward the camera side of the room, 75 mm." `frame`, last sentence: "Soft daylight falls on the wall from the right." |

### Redraw with a changed spec (6)

| CAM | Change to `cameras_s7.json` | Why |
|---|---|---|
| 45 | `camera`: "Stands a step out from the long side of the sewing table, a hand above the cover and tilted slightly down, facing the left wall square-on, 60 mm." `frame`: "Bottom half, edge to edge: the flat wooden cover of the sewing table, seen from its long side. Upper half, edge to edge: the room's tall window with thin horizontal bars, its sill just above the cover. The left wall is one flat plane across the whole frame." | The old line looks along a table that the mirror picture draws the other way. The model invented a corner, a side wall and a new window to fit both. |
| 48 | `camera`: "Stands in the middle of the room at standing eye height, facing the cupboard, 65 mm." `frame`, first item: "Left edge to right of centre: the cupboard's one pair of tall doors above one pair of short doors, top to bottom of frame." | The dressing table and sewing table named in `camera` were both drawn in and widened the view. The door count was left open. |
| 51 | `camera`: "Stands at the camera side of the room, half a metre out from the left wall, at chest height, facing the back wall, 85 mm: a close view, about one metre wide at the back wall." | "Along the front of the dressing table" describes the front picture's own camera, so the model returned it. |
| 54 | `frame`, first item: "Left half: the built-in cupboard, one pair of doors flush with the back wall, reaching the corner at the left edge. Next: a narrow strip of pale back wall." | The door count and "built in" were left open. |
| 59 | `camera`: "Stands one step in front of the doorway with the lens at table height, tilted up, facing the right-hand jamb, 75 mm: a close view of the upper half of the doorway, about one metre wide." | Nothing but the lens number asked for a close view. |
| 60 | `camera`: "Stands at the camera side of the room, half a metre out from the left wall, at standing eye height, looking diagonally at the right-hand side of the doorway, 85 mm: a close view, about one metre wide at the doorway." | "Beside the near end of the dressing table" put the dressing table in the picture. |

Cheaper route for 51 and 60 only: both cameras stand close to where the front room picture was taken, so a crop of that picture is a true long-lens view. The crop is only about 900 pixels wide. The spec asks for a soft background, so it may be enough.

## Faults shared across plates

1. **The sewing table stands two ways.** Covered above. It is the cause behind 45, 49 and 52.

2. **A piece of furniture named in the `camera` line as a landmark gets drawn into the frame.**
   - 48 names the dressing table and sewing table: both appear.
   - 51 and 60 name the dressing table: the whole dressing table appears.
   - 62 names the sewing table: it appears, with the window, on the wrong side of the mirror.
   - 54 names no furniture in `camera`: none strays in.
   - Fix: place the camera by walls, corners and distances. Name each piece once, in `frame`.

3. **What lies beyond the doorway has four versions.**
   - Bright landing with a wooden balustrade and a window: 51, 54, 57, 59 (as in the front room picture).
   - Dark passage with a far glazed door: 58. Dark passage with a side door: 60. Black: 48. Dim with a pale window: the glass in 44 and 61.
   - The specs say only "dim beyond", so the model invents.
   - Fix: one sentence in every spec that holds the doorway, for example "beyond it the landing with its wooden balustrade, in dim light".
   - Evidence: `v3/check/plates/cmp_beyond_door.jpg`

4. **The cupboard and the wall beside it drift.**
   - Doors: one pair in the room picture and in 46, 50, 53, 55, 57; three doors wide in 48 and 54.
   - Wall between cupboard and doorway, measured in cupboard widths: 0.2 in the room picture and 57; about 0.5 in 48, 54, 58; no doorway at all within 1.0 in 50 and 1.8 in 55.
   - Evidence: `v3/check/plates/cmp_cupboard.jpg`

5. **Most plates are wider than the lens in the spec.** Minor on its own. It is what exposes the bare wall in 50, 52 and 55.

What agrees on all 19: wall colour (sampled, all the same pale grey), red skirting, grey floor, wood colour, and the door leaf hinged at the right-hand jamb. Window bars agree on every plate except 45: `v3/check/plates/cmp_window_a.jpg` and `cmp_window_b.jpg` in the same folder.

## How it was checked, and what was not

- Each plate was opened whole, then zoomed where in doubt. Crops are in `v3/check/plates/`.
- Lens and position were judged by eye and by rough geometry from the room's 2.8 m by 3.4 m plan, not measured.
- No plate was regenerated. The spec wording above is untested.
- The four trial crops were checked by eye only. They are evidence, not delivered plates, and have no job id yet.
- The script text was not read. That it leaves the table's position open comes from the plan's own `assumptions`.
- The registry was not touched. No file in the repo was changed.
