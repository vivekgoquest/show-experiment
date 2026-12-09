# Rebuild of scripts 02, 05, 06: result

**The rebuild is finished and on disk. All five plan files parse, and my checks pass on rows 1–169 with no errors. The Scene 8 check is also done (report 4).**

Nothing was lost in the dropped connection: every write had landed. I re-read each file before writing this.

## Which plans changed (split by file; tested plan_s1_s2 against plan_s5_s6; no file left out)

| File | Changed by the rebuild | State now |
|---|---|---|
| `plan_s1_s2.json` | script 02, rows 3–33 | parses; script 01 untouched |
| `plan_s5_s6.json` | scripts 05 and 06, rows 56–96 | parses; script 07 untouched |
| `plan_s3_s4.json` | no | parses |
| `plan_s7.json` | no (not by me) | parses; someone else saved it at 12:16 with a sewing-table ruling; it still passes my checks |
| `plan_s8.json` | fixed in the Scene 8 check, see report 4 | parses |

All five `.v1.json` backups are in place.

## The four fixes from the floor-plan read

1. **Rows 7–11, off-frame spot.** Madhavi stood behind Kabir while "out of frame", which put her inside CAM 07's three-shot. She now stands at the table's far kitchen corner beside Vinay.
2. **Rows 91–92, CAM 40, left/right.** Madhavi and Maansi were on the wrong sides. Now Maansi is left, just behind Madhavi's chair; Madhavi is right.
3. **Row 95, CAM 37, left/right.** Madhavi walks to the tap on the open near side, so she is right of Vinay, not left.
4. **Rows 79–82, CAM 35.** Fingertips, Savitri and Vinay's chair back do not fit one 85 mm frame with the chair at the far end. The plan now says so and asks for a somewhat wider view.

## Three more fixes made after review

5. **Rows 66–96, Maansi's standing spot.** Moved from the corner between the two women to just behind Madhavi's chair. The old spot sat inside CAM 34, 35 and 39 while those frames said she was out.
6. **Room sentence.** It no longer fixes things that move (roti tin, yoghurt bowl, plates, damp cloth). Each frame's props place them.
7. **Row 3.** Madhavi's first spoonful goes onto Reena's plate, the one in front of her.

## Checks rerun just now

- Rows 1–169 once each and in order; nothing missing.
- Head counts equal the people listed.
- Look ids valid for each scene.
- No off-screen speaker drawn with a face.
- Schema keys exact.
- One room sentence and one set of seat names across scripts 02, 05, 06.

The check prints three notes, not errors:
- Row 36 (script 04): Rashmi speaks with only her ladle hand in frame; the camera line is a detail on her ladle.
- Rows 157–158 (script 09): two speakers with no "(O.S.)" are outside CAM 71; see report 4.

## Left open

1. **What the new seating costs in script 02 and 05.** Reena is not in CAM 04. Extra people sit in the line of sight in CAM 06, 09, 14 and 15. Savitri's spot is close behind the CAM 28 two-shot. All are written in the scenes' `assumptions` and listed in report 3.
2. **Walls of the Saxena dining room.** Doorway, tap, counter and clock still differ between the plans and `room_sheets.json`. The script is silent, so I left them.
3. **Four points in plan_s8 for you to rule.** See report 4.

**Proof gap:** no contact sheet has been drawn from the rebuilt scenes; closes when one Saxena sheet is drawn and looked at.

Not checked by a tool: left and right in each frame (worked by hand from the room's sizes).
