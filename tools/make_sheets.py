"""Build Seedream 5.5 requests from the shot plans: one empty setup plate, then one contact sheet, per camera setup.

usage:
  python3 tools/make_sheets.py plates 08:44 08:45   -> storyboard/v3/requests/plates.json  (empty room from each setup's camera)
  python3 tools/make_sheets.py sheets 08:44 08:45   -> storyboard/v3/requests/sheets.json  (the contact sheets)
  python3 tools/make_sheets.py check                -> warnings only (missing pictures, looks, camera specs)
plates and sheets stop, writing nothing, if a picture they need has no id yet in references/registry.json.
A setup is <script number>:<CAM number>, e.g. 08:44 = script r1-08, CAM 44. A CAM that returns later gets a letter: 06:37b.
"""
import json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCRIPTS = {"draft-chiroshokha-" + f.stem: f.read_text() for f in (ROOT / "script").glob("r1-*.txt")}
REG = json.load(open(ROOT / "references" / "registry.json"))
OUT = ROOT / "storyboard" / "v3" / "requests"
MISSING = {}  # (mode, setup) -> the pictures it needs whose id is still null
def need(mode, key, group, k):  # a null id is a picture not uploaded yet: name it, send nothing
    v = REG.get(group, {}).get(k); v = v.get("job") if isinstance(v, dict) else v
    if not v:
        p = REG.get("preview", {}).get(group, {}).get(k)
        MISSING.setdefault((mode, key), []).append(f"{group} '{k}' " + "(" + (f"references/{p}" if p else REG.get("source", {}).get(group, {}).get(k) or "no picture yet") + ")")
    return v

# prop pictures are matched on the NAME of a prop the camera can see, never on state text ("fish curry" must not pull in the ladle)
PROP_RE = {"tray": r"^tray$", "spectacles": r"^madhavi's spectacles", "roti tin": r"^roti tin$", "nafees": r"folding (metal )?chairs?|nafees",
           "ladle": r"^ladle$", "kachori": r"kachori", "savitri's dal": r"^savitri's separate dal$", "bell": r"^bell push$|^pencil note"}
ORD = ["first", "second", "third", "fourth", "fifth", "sixth", "seventh", "eighth", "ninth", "tenth"]
# 3 frames go in a 2x2 grid (the 4th cell repeats frame 3 and is thrown away): a tall 9:16 sheet invited phone-style captions
LAYOUT = {1: ("16:9", "A single film frame."),
          2: ("1:1", "A storyboard contact sheet: two wide film frames stacked one above the other (top, bottom), separated by a thin white line; each frame's people and action sit in its central area."),
          3: ("16:9", "A storyboard contact sheet: four film frames in a 2 by 2 grid (top left, top right, bottom left, bottom right), separated by thin white lines; the bottom-right frame is the same moment as the bottom-left one."),
          4: ("16:9", "A storyboard contact sheet: four film frames in a 2 by 2 grid (top left, top right, bottom left, bottom right), separated by thin white lines.")}
POS = {1: ["the frame"], 2: ["top", "bottom"], 3: ["top left", "top right", "bottom left"], 4: ["top left", "top right", "bottom left", "bottom right"]}

# Seedream draws whatever is named, even after "no" or "not": plan text keeps only its positive clauses
NEG = re.compile(r"\b(?:no|not|never|nothing|nobody|none|without|neither|nor|cannot)\b|n't\b", re.I)
def positive(t):
    t = re.sub(r"\s*\([^()]*\)", lambda m: "" if NEG.search(m.group()) else m.group(), t or "")
    out = []
    for sent in re.split(r"(?<=[.!?])\s+", t):
        keep = []
        for clause in sent.split(";"):
            parts = [p for p in re.split(r"\s+—\s+", clause) if not NEG.search(p) or "," in p]
            parts = [", ".join(x for x in p.split(",") if not NEG.search(x)) if NEG.search(p) else p for p in parts]
            parts = [p.strip(" ,") for p in parts if p.strip(" ,.")]
            if parts: keep.append(" — ".join(parts))
        if keep: out.append("; ".join(keep).rstrip(".") + ".")
    return " ".join(out)

SPEECH = r"(?:says|said|tells|told|asks|asked|answers|replies|murmurs|whispers|mutters|calls)"
def unquote(t):
    """Speech in a moment line became a caption under the frame: quoted lines ("she asks 'Toh?'") and reported content
    ("says he will check downstairs and tells her to drink the milk") both. Keep that someone speaks, drop what is said."""
    t = re.sub(r"\s*[‘'\"“][^‘’'\"“”]{1,60}[?!.,]?[’'\"”](?=[\s;,.]|$)", "", t or "")
    return re.sub(r"\b" + SPEECH + r"\b[^;.]*", "speaks", t)

def wear(look):  # "no spectacles (bare eyes)" -> "bare eyes"
    items = []
    for x in REG["looks"].get(look, {}).get("wear", "").split(","):
        m = re.search(r"\(([^)]*)\)", x)
        items.append(m.group(1) if NEG.search(x) and m else ("" if NEG.search(x) else x.strip()))
    return ", ".join(i for i in items if i)

def blocks(raw):
    out, cur = {}, None
    for line in raw.split("\n"):
        m = re.match(r"^\[(REFERENCES|INTENT|LOGIC|AESTHETIC|OPENING|EXECUTION)\]\s*$", line.strip())
        if m: cur = m.group(1); out[cur] = []; continue
        if cur: out[cur].append(line)
    return {k: "\n".join(v).strip() for k, v in out.items()}

def aes(text):
    return {m.group(1).lower(): m.group(2) for m in (re.match(r"^(\w+):\s*(.*)$", l.strip()) for l in text.split("\n")) if m}

def logic(t):  # the scripts' video-model line about subtitles made the still model write captions
    return positive(re.sub(r"\s*Spoken language:[^.]*\.\s*No subtitles\.", "", t))

def room_key(sid, cam, shot):
    s = shot.lower()
    return {"01": "lane", "03": "chowklane", "07": "courtyard"}.get(sid) or (  # plate keys group by the part before the last hyphen
        ("chowk-reverse" if cam == "23" else "chowk-front") if sid == "04" else
        ("madhavi-mirror" if "mirror" in s else "madhavi-front") if sid == "08" else
        {"02": "saxena-front", "05": "saxena-front", "06": "saxena-front", "09": "sitting-courtyard"}.get(sid))

def title(w): return w.replace("’", "'").title().replace("'S", "'s")

def short(desc, key=""):
    m = re.match(r"seat_([a-z]+)$", key)
    if m: return m.group(1).title() + "'s place"
    return re.split(r"[,;:]", re.sub(r"^standing mark, not a seat:\s*", "", desc))[0].strip()

def seatify(text, seats):  # plan-internal ids (DB-2, seat_vimla, stand-M1) -> the words they stand for
    for k in sorted((k for k in seats if re.search(r"[-_0-9]", k)), key=len, reverse=True):
        text = re.sub(r"(?<![\w-])" + re.escape(k) + r"(?![\w-])", short(seats[k], k), text)
    return re.sub(r"\(\s*\)", "", text)

INVIS = re.compile(r"not in frame|not visible|not seen|below the bottom of frame|out of frame|off frame|hidden behind")
def shown(p): return not INVIS.search(p["state"].lower())
PART = re.compile(r"\bonly\b[^;.]{0,40}\b(?:hands?|forearms?|wrists?|cuffs?|shoulders?|torso)\b|\b(?:hands?|cuffs?)\b[^;.]{0,25}\bonly\b|\bhead\b[^;.]{0,20}\bout of frame|face (?:is )?(?:not in|outside) (?:the )?frame", re.I)

NAMES = sorted({w.split("_")[0].title() for w in REG["faces"]} | {"Varsha"}, key=len, reverse=True)
def empty_room(t, strict=False):
    """An empty plate names nobody and nothing movable: '<Name>'s mark' becomes 'a standing place'; clauses naming the tray (or, in mirror text, a person) go."""
    t = re.sub(r"\b(?:%s)'s (?:mark|place)\b" % "|".join(NAMES), "a standing place", t or "")
    t = re.sub(r"\b(?:%s)\b" % "|".join(NAMES), "the other standing place", t)
    t = re.sub(r"\b(?:a|the other|the) standing place\b", "an empty spot on the floor", t)  # "looking at a standing place" drew a woman into CAM 56's empty plate
    bad = r"\b(?:tray|people|person" + ("|his|her|faces?|shoulders?|hair|head|reflection" if strict else "") + r")\b(?!-)"
    out = []
    for sent in re.split(r"(?<=[.!?])\s+", t):
        keep = [c.strip() for c in sent.split(";") if c.strip() and not re.search(bad, c, re.I)]
        if keep: out.append("; ".join(keep).rstrip(".") + ".")
    return " ".join(out)

VARIANT = next((a.split("=")[1] for a in sys.argv if a.startswith("--variant=")), "full")  # full | A (no ROOM) | B (A + scene text trimmed to this shot)
TERMS = ["mirror", "sewing", "machine", "dressing", "cupboard", "almaari", "window", "doorway", "door", "tray", "spectacles", "glasses", "bindi",
         "packet", "milk", "banana", "rice", "handkerchief", "drawer", "shelf", "chair", "daybed", "sofa", "counter", "tap", "curtain", "ladle", "fish", "tin"]
def trim(text, vocab):  # keep only sentences whose people, furniture and props are all in this shot
    out = []
    for sent in re.split(r"(?<=[.!?])\s+", text or ""):
        words = {t for t in TERMS + NAMES if re.search(r"\b" + re.escape(t.lower()), sent.lower())}
        if words <= vocab: out.append(sent)
    return " ".join(out)

warn, plates, sheets, seen = [], [], [], {}
for pf in sorted((ROOT / "plans").glob("plan_s*.json")):
    cams = json.load(open(pf.with_name(pf.name.replace("plan_", "cameras_")))) if pf.with_name(pf.name.replace("plan_", "cameras_")).exists() else {}
    for sc in json.load(open(pf))["scenes"]:
        sid = sc["script_id"][-2:]; seats = sc["geography"].get("seats", {})
        B = blocks(SCRIPTS[sc["script_id"]]); A = aes(B.get("AESTHETIC", ""))
        room = positive(re.sub(r"\s*Mirror rule:.*", "", sc["geography"]["layout"], flags=re.S))  # each frame carries its own mirror line
        look_line = f"LOOK. {A.get('medium','')} Palette: {A.get('palette','')} Lighting: {A.get('lighting','')}"
        last = None
        for u in sc["setups"]:
            key = f"{sid}:{u['cam']}"; seen[key] = seen.get(key, 0) + 1
            if seen[key] > 1: key += "abcdefgh"[seen[key] - 1]  # a CAM that returns later in the scene is its own sheet: 06:37, then 06:37b
            frames = u["frames"]; N = len(frames)
            spec = cams.get(u["cam"], {})
            rk = room_key(sid, u["cam"], u["shot"])
            if spec.get("plate") and rk: rk = rk.rsplit("-", 1)[0] + "-" + spec["plate"]
            cam_text = positive(" ".join(x for x in (spec.get("camera"), "In frame, left to right: " + spec["frame"] if spec.get("frame") else "") if x))
            if not spec: warn.append(f"{key} no camera spec")

            # 1) the empty setup plate: this camera's view of the room, before anyone is in it
            if rk in REG["plates"]:
                plates.append({"key": key, "params": {"model": "seedream_5_5", "aspect_ratio": "16:9", "resolution": "2k",
                    "medias": [{"role": "image", "value": m} for m in (need("plates", key, "plates", k) for k in [rk] + [k for k in REG["plates"] if k != rk and k.rsplit("-", 1)[0] == rk.rsplit("-", 1)[0]]) if m],
                    "prompt": "An empty-room location plate for a naturalistic family drama, 16:9, for one camera setup. The attached reference images show this one room" + (" from different angles" if sum(k.rsplit("-", 1)[0] == rk.rsplit("-", 1)[0] for k in REG["plates"]) > 1 else "") + ": keep its architecture, furniture, materials, colours and light, and change the camera to the one described here.\n\n"
                              f"CAMERA. {empty_room(cam_text)}\n\n"  # the front-view ROOM text fought other cameras; the spec's frame list carries the layout
                              + (f"MIRROR. {empty_room(positive(spec['mirror']), strict=True)}\n\n" if empty_room(positive(spec.get("mirror", "")), strict=True) else "")
                              + (f"TABLE TOP. {empty_room(positive(spec['tray_surface']))}\n\n" if empty_room(positive(spec.get("tray_surface", ""))) else "")
                              + "The room is empty and still, every surface bare, the furniture exactly the reference images', one of each piece. Clean photography from edge to edge."}})
            else: warn.append(f"{key} no room plate for {rk}"); need("plates", key, "plates", rk)

            # 2) the contact sheet, drawn into this setup's own plate
            medias, refs = [], []
            def add(mid, text):
                if not mid: return  # need() has already named the missing picture
                if len(medias) >= 10: warn.append(f"{key} reference cap, dropped: {text[:50]}"); return
                medias.append(mid); refs.append(f"The {ORD[len(medias)-1]} attached reference image {text}")
            sp = REG.get("setup_plates", {}).get(key)
            if sp: add(sp, "is this shot's exact camera view of the empty room: keep its camera position, angle, lens, framing, architecture, furniture and light exactly, and place the people and props into it.")
            elif rk in REG["plates"]:
                warn.append(f"{key} no setup plate yet, using the room plate"); add(need("sheets", key, "plates", rk), "is the room: keep its architecture, furniture, materials and light.")
            else: need("sheets", key, "plates", rk)  # no room picture at all: the sheet would have no room
            people, partial = [], {}
            for fr in frames:
                for o in fr["on_screen"]:
                    if (o["who"], o["look"]) not in people: people.append((o["who"], o["look"]))
                    partial[o["who"]] = partial.get(o["who"], True) and bool(PART.search(o["position"] + " " + o["pose"]))
            # 10 pictures at most. Crowded setups (more than 5 people) use the scene's cast lineup (a montage of the real costume pictures)
            # instead of one costume picture each; then props; then face close-ups by prominence (speaking, then nearest)
            lineup = REG.get("lineups", {}).get(sid) if len(people) > 5 else None
            if lineup:
                add(lineup["job"], "is a lineup of this scene's people in their costumes, top row left to right: " + ", ".join(lineup["top"])
                    + "; bottom row left to right: " + ", ".join(lineup["bottom"]) + ". Match each person's face, clothes, hair and build to it; only the people named under WHO APPEARS are in this image.")
            for who, look in ([] if lineup else people):
                if look not in REG["looks"]: warn.append(f"{key} unknown look {look}"); continue
                add(need("sheets", key, "looks", look), f"is {title(who)}'s costume for this scene, for the sleeves and hands: only {title(who)}'s hands, forearms and cuffs are in this shot, entering from the frame edge." if partial[who]
                    else f"is {title(who)} in this scene's costume: {wear(look)}. Match the clothes, hair and build.")
            names = {p["prop"].lower() for fr in frames for p in fr["props"] if shown(p)}
            for k, rx in PROP_RE.items():
                if any(re.search(rx, n) for n in names) and k in REG["props"]: add(need("sheets", key, "props", k), f"is a prop in this shot ({k}): match that exact object.")
            def prominence(w):
                o = [x for fr in frames for x in fr["on_screen"] if x["who"] == w]
                return (-sum(fr.get("speaker") == w for fr in frames), -sum(bool(re.search(r"\b(near|foreground|close)\b", x["position"], re.I)) for x in o))
            for who, look in sorted(people, key=lambda p: prominence(p[0])):
                if partial[who]: continue
                if len(medias) >= 10: warn.append(f"{key} no room for {title(who)}'s face close-up (costume picture kept)"); continue
                if look in REG.get("look_faces", {}):  # a head crop of this scene's costume look: keeps hair, towel or spectacles with the face
                    add(need("sheets", key, "look_faces", look), f"is {title(who)}'s head and face close up in this scene's costume: match it exactly in every frame, seen from the front or from behind.")
                    continue
                fk = who.upper()
                if fk not in REG["faces"]: warn.append(f"{key} no face for {who}"); continue
                add(need("sheets", key, "faces", fk), f"is {title(who)}'s face, close up: match this face exactly, its age, shape and features.")
            shot_text = " ".join([u["shot"]] + [spec.get(k, "") for k in ("camera", "frame", "mirror", "tray_surface")] + [fr["end_moment"] + " " + (fr.get("mirror_shows") or "") for fr in frames]
                                 + [o["who"] for fr in frames for o in fr["on_screen"]]
                                 + [p["prop"] + " " + p["state"] for fr in frames for p in fr["props"] if shown(p)]).lower()
            vocab = {t for t in TERMS + NAMES if re.search(r"\b" + re.escape(t.lower()), shot_text)}
            has_mirror = "mirror" in vocab
            fr_txt = []
            for j, fr in enumerate(frames):
                place = (lambda t: "; ".join(c for c in t.split(";") if trim(c + ".", vocab))) if VARIANT == "B" else (lambda t: t)
                on = " ".join(f"{title(o['who'])}: {positive(place(o['position']))} {positive(o['pose'])[:1].upper() + positive(o['pose'])[1:]}"
                               + (" Hands and forearms only." if partial[o["who"]] else f" Wearing {wear(o['look'])}.") for o in fr["on_screen"])
                props = " ".join(f"{p['prop']}: {positive(p['state'])}" for p in fr["props"] if shown(p) and positive(p["state"]))
                mirror = positive(fr.get("mirror_shows") or "")
                empty = [short(seats.get(e, e), e) for e in fr.get("empty_seats_visible", [])]
                fr_txt.append(f"FRAME {j+1} ({POS[N][j]}): {positive(unquote(fr['end_moment']))} "
                              + (f"In frame, {fr['head_count']} {'person' if fr['head_count']==1 else 'people'}: {on}" if fr["on_screen"] else "The frame shows the room and props.")
                              + (f" Empty seats in view: {', '.join(empty)}." if empty else "")
                              + (f" Mirror: {mirror}" if mirror else "")
                              + (f" Props: {props}" if props else ""))
            if last is None: state_in = positive(B.get("OPENING", ""))
            else:
                st = [f"{p['prop']}: {positive(re.split(r'\s+—\s+', p['state'])[0])}" for p in last["props"] if p["prop"].lower() in names]
                state_in = "Where things stand as this shot begins: " + (" ".join(st) if st else "as the previous shot ended.")
            state_in = u.get("state_in", state_in)
            mirror_only = {o["who"] for fr in frames for o in fr["on_screen"] if re.match(r"\s*(?:seen )?only (?:in the mirror|as a reflection)", o["position"], re.I)}
            mirror_only -= {o["who"] for fr in frames for o in fr["on_screen"] if not re.match(r"\s*(?:seen )?only (?:in the mirror|as a reflection)", o["position"], re.I)}
            cast = ", ".join(title(w) + (" (hands and forearms only)" if partial[w] else " (only as a reflection inside the mirror glass; the real person stands outside the frame)" if w in mirror_only else "") for w, _ in people)
            who_line = (f"The people in this image are exactly: {cast}. " + ("Each appears once, plus a reflection only where a frame's Mirror line describes one." if has_mirror or VARIANT == "full" else "Each appears once.") if people
                        else "The image shows the room and props only.")
            if any(re.search(r"\b(hand|shoulder|torso|forefinger|wrist)\b", p["prop"] + " " + p["state"], re.I) for fr in frames for p in fr["props"] if shown(p)):
                who_line += " Hands named under Props enter from the frame edge, hands and forearms only."
            ar, head = LAYOUT[N]
            # the only lettering the script calls for: the chair stencil (01 CAM 01-02, 09) and the pencil note on the jamb (01 CAM 02)
            letters = (["the chair's white stencil: Nafees Tailors, Aminabad"] if any(re.search(PROP_RE["nafees"], n) for n in names) else []) + \
                      (["the pencil note on the jamb: Press the bell hard."] if any(n.startswith("pencil note") for n in names) else [])
            prompt = (head + (" All frames are one camera setup, one continuous take of a naturalistic family drama: the same camera position, lens, framing, room, light and props, the same people in the same places with the same faces and clothes; only what each frame's moment says changes." if N > 1 else " A naturalistic family drama.")
                      + " The furniture is exactly the furniture in the first reference image, one of each piece, and every object rests on furniture that the first reference image already shows. Each object named under Props appears exactly once in a frame. "
                      + ("A mirror reflects only what stands in front of it, in line with it. " if has_mirror or VARIANT == "full" else "")
                      + "Each frame is a photorealistic live-action cinematography still with natural skin texture and photographic light, picture edge to edge. " + (("The only lettering is " + " and ".join(letters)) if letters else "") + "\n\n"
                      + "REFERENCES. " + " ".join(refs) + "\n\n"
                      + f"INTENT. {positive(B.get('INTENT',''))}\n\n"
                      + (f"LOGIC. {logic(B.get('LOGIC',''))}\n\nROOM. {room}\n\n{look_line}\n\nSTATE IN. {state_in}\n\n" if VARIANT == "full" else
                         f"LOGIC. {logic(B.get('LOGIC',''))}\n\n{look_line}\n\nSTATE IN. {state_in}\n\n" if VARIANT == "A" else
                         f"LOGIC. {trim(logic(B.get('LOGIC','')), vocab)}\n\n{trim(look_line, vocab)}\n\nSTATE IN. {trim(state_in, vocab)}\n\n")
                      + f"SHOT. [CAM {u['cam']}] {re.sub(r',?\s*\d+\s?mm\b', '', u['shot']) if re.search(r'\d+\s?mm', cam_text) else u['shot']}. {cam_text}\n\n" + "\n".join(fr_txt) + "\n\nWHO APPEARS. " + who_line)
            last = frames[-1]
            sheets.append({"key": key, "ns": [fr["n"] for fr in frames], "params": {"model": "seedream_5_5", "aspect_ratio": ar, "resolution": "4k",
                           "medias": [{"role": "image", "value": m} for m in medias], "prompt": seatify(prompt, seats)}})

assert all("subtitle" not in s["params"]["prompt"].lower() for s in sheets), "subtitle wording leaked into a prompt"
warn += [f"{k} {m}: no id yet for " + "; ".join(v) for (m, k), v in sorted(MISSING.items())]
print("\n".join("WARN " + w for w in warn) or "no warnings")
mode, sel = (sys.argv[1] if len(sys.argv) > 1 else "check"), {a for a in sys.argv[2:] if not a.startswith("--")}
if mode in ("plates", "sheets"):
    gap = [f"  {k}: " + "; ".join(v) for (m, k), v in sorted(MISSING.items()) if m == mode and k in sel]
    if gap: sys.exit("Stopped, nothing written. These pictures have no Higgsfield id in references/registry.json yet:\n" + "\n".join(gap) + "\nUpload each one, put its id in the registry, then run this again.")
    pick = [x for x in (plates if mode == "plates" else sheets) if x["key"] in sel]
    OUT.mkdir(parents=True, exist_ok=True)
    json.dump(pick, open(OUT / f"{mode}{'' if VARIANT == 'full' else '_' + VARIANT}.json", "w"), ensure_ascii=False, indent=1)
    print(mode, len(pick), [(x["key"], x["params"]["aspect_ratio"], len(x["params"]["medias"]), len(x["params"]["prompt"].split())) for x in pick])
