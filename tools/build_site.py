"""Legacy: built docs/data.json on the founder's machine from his local working folders; it does not run from this repo.
shortcut: to change the page, edit docs/data.json and docs/img/ directly; port this script when the storyboard frames are final."""
"""Build the team page data + images for the five deliverables."""
import json, os, re, subprocess

ROOT = "<local project folder>"
REF = ROOT + "/references"
SB = "/private/tmp/claude-501/s/503270066564/scratchpad/sb"
OUT = "/private/tmp/claude-501/s/503270066564/scratchpad/hub/site"
os.makedirs(OUT + "/img", exist_ok=True)

def jpg(src, dst, px, q=80):
    if not os.path.exists(OUT + "/" + dst):
        subprocess.run(["sips", "-Z", str(px), "-s", "format", "jpeg", "-s", "formatOptions", str(q), src, "--out", OUT + "/" + dst], check=True, capture_output=True)
    return dst

def slug(n): return n.lower().replace(" ", "-")

scripts = json.load(open("/private/tmp/claude-501/s/503270066564/scratchpad/sf_scripts.json"))
rows = json.load(open(SB + "/rows.json"))
panels = json.load(open(SB + "/panels.json"))
chars = json.load(open(ROOT + "/characters.json"))["characters"]
prompts = json.load(open(REF + "/prompts.json"))
RECAST = {"madhavi", "vinay", "savitri", "kabir", "meethi", "gopal", "avinash", "varsha-ki-maa"}

# scenes (from the auteur script)
scenes = []
for s in scripts:
    r0 = next(r for r in rows if r["script"] == s["id"])
    scenes.append({"id": s["id"][-2:], "title": s["title"], "intent": r0["intent"], "logic": r0["logic"], "aes": r0["aes"],
                   "rows": sum(1 for r in rows if r["script"] == s["id"]), "lines": sum(len(r["dial"]) for r in rows if r["script"] == s["id"])})

# casting
def wardrobe_by_scene(name):
    out = []
    key = {"Varsha Ki Maa": "VARSHA'S MOTHER", "Varsha Ke Papa": "VARSHA'S FATHER"}.get(name, name.upper()).replace("’", "'")
    for sc in scenes:
        for part in re.split(r";\s*", sc["aes"].get("wardrobe", "")):
            who = part.split("—")[0].strip().upper().replace("’", "'")
            if who == key and "—" in part:
                txt = part.split("—", 1)[1].strip()
                txt = txt.replace("dark glasses", "dark-framed spectacles").replace("black glasses", "black-framed spectacles")
                out.append({"scene": sc["title"].split(".")[0], "wear": txt})
    return out

cast = []
for c in chars:
    s = slug(c["name"])
    face_src = f"{REF}/recast/{s}.png" if s in RECAST else f"{REF}/characters/{s}/face.png"
    f = prompts[c["name"]]["facts"]
    facts = [l.strip() for l in f.split("\n") if l.strip()] if isinstance(f, str) else f
    cast.append({"name": c["name"], "slug": s, "face": jpg(face_src, f"img/face-{s}.jpg", 700),
                 "revised": s in RECAST, "card": c["card"], "who": c["profile"].get("who", ""), "wants": c["profile"].get("wants", ""),
                 "manner": c["profile"].get("manner", ""), "wardrobe": wardrobe_by_scene(c["name"]), "facts": facts})

# places and props
PLACES = [("saxena-dining_a", "Saxena dining room", "Scenes 2, 5"), ("saxena-dining_b", "Saxena dining room, towards the courtyard", "Scenes 2, 5"),
          ("chowk-dining_a", "Parents' dining room, Chowk", "Scene 4"), ("chowk-dining_b", "Parents' dining room, window side", "Scene 4"),
          ("madhavi-room_a", "Madhavi's room: mirror and door", "Scene 7"), ("madhavi-room_b", "Madhavi's room, wide", "Scene 7"),
          ("sitting-room_a", "Saxena sitting room", "Scene 8"), ("sitting-room_b", "Sitting room, towards the street door", "Scene 8"),
          ("lane", "The lane near Aminabad", "Scene 1"), ("chowk-exterior", "Parents' house from the lane, Chowk", "Scene 3"), ("courtyard", "Saxena courtyard", "Scene 6")]
places = [{"name": n, "scenes": sc, "img": jpg(f"{REF}/places/{k}.png", f"img/place-{k}.jpg", 1400)} for k, n, sc in PLACES]
PROPS = [("roti-tin", "Roti tin", "Scene 2: Nikhil's sweater-shop act"), ("nafees-chair", "Nafees Tailors chair", "Scenes 1, 8: the borrowed chair that stays empty"),
         ("fish-ladle", "Fish in the ladle", "Scene 4: the piece Vimla refuses"), ("spectacles-bindi", "Madhavi's spectacles and bindi packet", "Scene 7"),
         ("milk-tray", "Vinay's tray: milk, poha, banana", "Scene 7"), ("kachori-platter", "Khasta kachoris", "Scene 8"),
         ("savitri-dal-cloth", "Savitri's separate dal and the damp cloth", "Scene 5"), ("bell-note", "\"Press the bell hard.\"", "Scene 1")]
props = [{"name": n, "use": u, "img": jpg(f"{REF}/props/{k}.png", f"img/prop-{k}.jpg", 900)} for k, n, u in PROPS]

# storyboard
board = []
for p in panels:
    f = f"{REF}/storyboard/final/{p['n']:03d}.jpg"
    board.append({"n": p["n"], "scene": p["scene"], "cam": p["cam"], "shot": p["shot"], "people": [x.title() for x in p["people"]],
                  "dial": p["dial"], "img": (jpg(f, f"img/sb-{p['n']:03d}.jpg", 1200, 76) if os.path.exists(f) else None)})

raw_lines, scene_blocks = [], {}
for s in scripts:
    cur, sec = None, {}
    for line in s["rawText"].split("\n"):
        m = re.match(r"^\[(REFERENCES|INTENT|LOGIC|AESTHETIC|OPENING|EXECUTION)\]\s*$", line.strip())
        if m: cur = m.group(1); sec[cur] = []; continue
        if cur: sec[cur].append(line)
        if cur == "EXECUTION" and line.strip().startswith("[CAM"): raw_lines.append(line.strip())
    scene_blocks[s["title"]] = {k: "\n".join(v).strip() for k, v in sec.items() if k != "EXECUTION"}
assert len(raw_lines) == len(board)
for b, l in zip(board, raw_lines):
    assert l.startswith("[CAM " + b["cam"] + "]"); b["auteur"] = l
data = {"scenes": scenes, "cast": cast, "places": places, "props": props, "board": board, "scene_blocks": scene_blocks}
json.dump(data, open(OUT + "/data.json", "w"), ensure_ascii=False)
print("cast", len(cast), "places", len(places), "props", len(props), "panels with image", sum(1 for b in board if b["img"]), "/", len(board))

# --- scene assets: cast (face + this scene's costume look), locations, props, per scene ---
LOOKS = json.load(open("/private/tmp/claude-501/s/503270066564/scratchpad/v3/looks.json"))
WHO_SLUG = {"MADHAVI": "madhavi", "VINAY": "vinay", "SAVITRI": "savitri", "REENA": "reena", "NIKHIL": "nikhil", "KABIR": "kabir",
            "MEETHI": "meethi", "MAANSI": "maansi", "VIMLA": "vimla", "GOPAL": "gopal", "AVINASH": "avinash", "RASHMI": "rashmi",
            "VARSHA'S MOTHER": "varsha-ki-maa", "VARSHA'S FATHER": "varsha-ke-papa", "TAUJI": "tauji", "TAIJI": "taiji"}
face_of = {c["slug"]: c["face"] for c in cast}
name_of = {c["slug"]: c["name"] for c in cast}
SCENE_PLACES = {"01": ["lane"], "02": ["saxena-dining_a", "saxena-dining_b"], "03": ["chowk-exterior"], "04": ["chowk-dining_a", "chowk-dining_b"],
                "05": ["saxena-dining_a", "saxena-dining_b"], "06": ["saxena-dining_a", "saxena-dining_b"], "07": ["courtyard"],
                "08": ["madhavi-room_a", "madhavi-room_b"], "09": ["sitting-room_a", "sitting-room_b"]}
SCENE_PROPS = {"01": ["nafees-chair", "bell-note"], "02": ["roti-tin"], "04": ["fish-ladle"], "05": ["savitri-dal-cloth"], "06": ["savitri-dal-cloth"],
               "08": ["spectacles-bindi", "milk-tray"], "09": ["nafees-chair", "kachori-platter"]}
place_img = {k: f"img/place-{k}.jpg" for k, _, _ in PLACES}
place_name = {k: n for k, n, _ in PLACES}
prop_img = {k: f"img/prop-{k}.jpg" for k, _, _ in PROPS}
prop_name = {k: n for k, n, _ in PROPS}
assets = {}
for s in scripts:
    sid = s["id"][-2:]
    refs = [l for l in s["rawText"].split("\n") if l.strip().startswith("@image")]
    names = []
    for l in refs:
        nm = re.sub(r"^@image\d+\s+as\s+", "", l.strip()).split(",")[0].strip().replace("’", "'").upper()
        if nm in WHO_SLUG: names.append(nm)
    people = []
    for nm in names:
        sl = WHO_SLUG[nm]
        lk = [k for k, v in LOOKS.items() if v["who"] == nm and any(x.startswith(sid) for x in v["scenes"])]
        people.append({"name": name_of.get(sl, nm.title()), "face": face_of.get(sl),
                       "looks": [{"id": k, "wear": LOOKS[k]["wear"], "img": jpg(f"{REF}/looks/{k}.png", f"img/look-{k}.jpg", 520)} for k in lk]})
    assets[s["title"]] = {"cast": people,
                          "places": [{"name": place_name[k], "img": place_img[k]} for k in SCENE_PLACES.get(sid, [])],
                          "props": [{"name": prop_name[k], "img": prop_img[k]} for k in SCENE_PROPS.get(sid, [])]}
data["scene_assets"] = assets
json.dump(data, open(OUT + "/data.json", "w"), ensure_ascii=False)
print("scene assets", {k.split('.')[0]: (len(v["cast"]), len(v["places"]), len(v["props"])) for k, v in assets.items()})
