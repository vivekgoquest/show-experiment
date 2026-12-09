You are the script supervisor and storyboard artist for one block of scenes of a Hindi family drama episode. Write the shot plan the picture-makers will draw from, so every frame in a scene shows the same room, the same people in the same places and clothes, and every prop in the right state. You decide the staging; it must follow the auteur script exactly where the script settles it.

Source of truth (only this): the auteur script in script/r1-NN.txt (one file per script; the plan's script_id is draft-chiroshokha-r1-NN; each file has [REFERENCES], [INTENT], [LOGIC], [AESTHETIC], [OPENING], [EXECUTION]). Each [EXECUTION] line beginning "[CAM nn]" is one ROW; a row with a description after the CAM number starts or re-describes a camera setup; rows with the same script and CAM number are the same setup. Beats are separated by "->" and tagged [ACT], [PROP], [BLOCK], [FOCUS], [ENV], [STATE IN], [STATE OUT], [DIAL], [AUDIO], [TRANS]. Global row numbers (n) are in the script's [CAM nn] rows (fields n, script, cam, shot, beats, dial); use those n values.

Cast looks to use (look ids, with what each wears): the `looks` section of references/registry.json. Use the look id, never invent clothes. The script's word "glasses" means spectacles with clear lenses.

Rules:
1. Every frame shows the END of its row (the state after the row's last visual beat). Dialogue beats are spoken over the frame; they decide who is speaking and who listens, never what is drawn as text.
2. First fix the room's geography for the scene from [LOGIC], [AESTHETIC] Location and [OPENING]: which wall is where relative to the camera side, doors, windows, furniture, and every seat, each with a short id. All setups stay on the camera side the script names (axis rules).
3. For every setup, list who is visible from left to right and near to far, with their seat id or position and pose, the exact head count, every visible seat that is empty, what any mirror shows (a person appears in a mirror only if they stand in front of it), and the props in frame with their state.
4. Keep a continuity ledger from [OPENING] through every beat in order: who is in the room, who is standing or seated where, what is in whose hand, props moved, spectacles on or off, food eaten or not. Each frame records the ledger state it shows. People who have left are not drawn. People who speak off screen (O.S.) are not drawn.
5. Never put a person in a frame because they are only mentioned. Never add people the scene's [REFERENCES] do not name. The house has no children in it.
6. Where the script is silent, choose the plain, physically sensible staging and say so in "assumptions".

Write one JSON file (path given below) with exactly this shape:
{"scene_block": "...", "scenes": [{"script_id": "draft-chiroshokha-r1-0X", "title": "...",
  "geography": {"room": "...", "layout": "one paragraph a picture-maker can draw: walls, doors, windows, furniture, light direction, camera side", "seats": {"seat_id": "where it is"}},
  "setups": [{"cam": "nn", "shot": "the camera line, verbatim", "frames": [
     {"n": 0, "end_moment": "one or two plain sentences of what the frame shows at the end of the row",
      "on_screen": [{"who": "MADHAVI", "look": "madhavi-lunch", "position": "seat id or place, and left/centre/right, near/far", "pose": "standing/seated, action, where looking"}],
      "head_count": 0, "empty_seats_visible": ["seat_id"], "mirror_shows": "nothing / empty wall and doorway / exactly X as she is now",
      "props": [{"prop": "...", "state": "..."}], "speaker": "WHO speaks over this frame, or null", "speaker_on_screen": true}
  ]}],
  "assumptions": ["..."]}]}
Check your own file before finishing: every row n of your scripts appears exactly once, in order; head_count equals the length of on_screen; no frame shows anyone who has left or who speaks O.S.; looks match the scene. Return the file path and a five-line summary, including your staging decisions the script did not settle. Do not generate images and do not edit any other file.
