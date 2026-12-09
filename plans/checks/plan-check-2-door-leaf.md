# plan_s7.json door-leaf fix (from "plan-checker", received by the main session 2026-12-09; text as sent)

One more fix in plan_s7.json (script 08): the door leaf is now described one way everywhere, matching both Madhavi room plates.

- Who asked: agent a640db5cdff435cc4, not you. I applied it because it falls under your check C (one room, laid out one way) and I confirmed it myself first.
- What I confirmed: `front_v2_small.jpg` and `rooms_m.jpg` both show the leaf hinged at the right-hand jamb, open at about 90 degrees, standing out into the room. The plan's layout and prop states already said this; the mirror lines and one assumption still said "folded flat against the far wall".
- What changed (20 strings, nothing else):
  - Layout: leaf sentence now adds "hinged at the right-hand jamb… parallel to the screen-right wall"; the Mirror rule says "open door leaf face-on".
  - Rows 98, 99, 113, 114, 137, 138, 139: `mirror_shows` reworded from "folded" to the open leaf; order in the mirror is unchanged (wall, her face, leaf, doorway), which is what the mirror plate shows.
  - Row 98: `end_moment` and Vinay's pose say "the open door leaf beside him"; the left-elbow tap stands.
  - Rows 129–131: "open door leaf" prop state adds the hinge side.
  - Rows 98–99, 137–139 (CAM 44, 61): the leaf prop now starts "seen only in the mirror:", the same as the doorway prop beside it, so the leaf is not drawn twice. This is the one step beyond pure rewording.
  - One assumption rewritten to the new state.
- Checks: all four plans still pass (rows 1–140 in order, head counts, look ids, schema); a diff shows only those rows changed.

One thing to watch, not changed: in rows 130–136 Vinay's right hand rests on the right-hand jamb, which is now the hinge side, so the open leaf will show just behind him in those frames.

plan_s8.json has still not landed; message me when it does.
