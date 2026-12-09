"""The production page's structure is locked; only its components change.

Locked: docs/index.html (byte for byte), and the skeleton of docs/data.json: every key, every list length, every identity
(scene ids and titles, character names and slugs, frame numbers, scene and camera of each frame, place and prop names) and
every picture's file path. Components that may change: the contents of any picture file (same path, same name), and any text
that is not an identity.

usage:
  python3 tools/page_lock.py check        exit 1 and list every structural difference from docs/structure.lock.json
  python3 tools/page_lock.py write        rewrite the lock (structure changes need the founder's yes; see AGENTS.md)
  python3 tools/page_lock.py components   rewrite docs/COMPONENTS.md, the map of every changeable component
"""
import hashlib, json, re, sys
from pathlib import Path

DOCS = Path(__file__).resolve().parents[1] / "docs"
LOCK = DOCS / "structure.lock.json"
IDENTITY = {"id", "title", "name", "slug", "n", "scene", "cam"}
IMAGE = re.compile(r"\.(jpe?g|png|webp)$", re.I)

def skeleton(v, key=None):
    if isinstance(v, dict): return {k: skeleton(x, k) for k, x in v.items()}
    if isinstance(v, list): return [skeleton(x, key) for x in v]
    if key in IDENTITY or (isinstance(v, str) and IMAGE.search(v)): return v  # identities and picture paths are structure
    return type(v).__name__                                                    # any other value is a component

def current():
    data = json.load(open(DOCS / "data.json"))
    return {"index_html_sha256": hashlib.sha256((DOCS / "index.html").read_bytes()).hexdigest(), "skeleton": skeleton(data)}, data

def diff(a, b, path="data"):
    if type(a) != type(b): return [f"{path}: was {json.dumps(a)[:80]}, now {json.dumps(b)[:80]}"]
    if isinstance(a, dict):
        out = [f"{path}.{k}: removed" for k in a if k not in b] + [f"{path}.{k}: added" for k in b if k not in a]
        return out + [d for k in a if k in b for d in diff(a[k], b[k], f"{path}.{k}")]
    if isinstance(a, list):
        if len(a) != len(b): return [f"{path}: {len(a)} items locked, {len(b)} now"]
        return [d for i, (x, y) in enumerate(zip(a, b)) for d in diff(x, y, f"{path}[{i}]")]
    return [] if a == b else [f"{path}: locked {json.dumps(a)[:80]}, now {json.dumps(b)[:80]}"]

def images(v):
    if isinstance(v, dict): return [i for x in v.values() for i in images(x)]
    if isinstance(v, list): return [i for x in v for i in images(x)]
    return [v] if isinstance(v, str) and IMAGE.search(v) else []

def check():
    lock = json.load(open(LOCK)); now, data = current()
    problems = []
    if lock["index_html_sha256"] != now["index_html_sha256"]: problems.append("docs/index.html: changed (the page layout is locked)")
    problems += diff(lock["skeleton"], now["skeleton"])
    problems += [f"picture missing: docs/{p}" for p in sorted(set(images(data))) if not (DOCS / p).exists()]
    print("\n".join(problems) if problems else "structure matches the lock; components only")
    return 1 if problems else 0

def components():
    _, d = current()
    L = ["# Components of the production page", "",
         "The page's structure is locked (see AGENTS.md). Change only what is listed here: replace a picture file with a new one",
         "of the same name and format, or edit a text field in `docs/data.json`. Never add, remove or rename a character, scene,",
         "frame, place, prop or picture. `python3 tools/page_lock.py check` must pass before you push.", ""]
    L += ["## Casting: 16 characters (fixed)", "", "| Character | Face picture | Text fields in `data.json` → `cast` |", "|---|---|---|"]
    L += [f"| {c['name']} | `docs/{c['face']}` | who, wants, manner, wardrobe, facts, card |" for c in d["cast"]]
    L += ["", "## Places", "", "| Place | Picture | Text |", "|---|---|---|"] + [f"| {p['name']} | `docs/{p['img']}` | scenes |" for p in d["places"]]
    L += ["", "## Props", "", "| Prop | Picture | Text |", "|---|---|---|"] + [f"| {p['name']} | `docs/{p['img']}` | use |" for p in d["props"]]
    L += ["", "## Scenes: 9 (fixed)", "", "Text fields: `scenes[].intent`, `logic`, `aes`; `scene_blocks[<title>]` (the auteur script's blocks).",
          "Per-scene pictures (costume looks, places, props) are listed in `scene_assets[<title>]`.", "",
          "## Storyboard: 169 frames (fixed numbers)", "",
          "Each frame `n` has one picture at `docs/img/<file>` (below) and text fields `shot`, `dial` (dialogue), `auteur` (the script line).",
          "To publish a new drawing of frame n, overwrite its picture file, keeping the name and the JPG format.", "",
          "| Frame | Scene | CAM | Picture |", "|---|---|---|---|"]
    L += [f"| {b['n']} | {b['scene'][:40]} | {b['cam']} | `docs/{b['img']}` |" for b in d["board"]]
    (DOCS / "COMPONENTS.md").write_text("\n".join(L) + "\n")
    print("wrote docs/COMPONENTS.md")

if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "check"
    if cmd == "write":
        json.dump(current()[0], open(LOCK, "w"), ensure_ascii=False, indent=1); print("wrote", LOCK.name)
    elif cmd == "components": components()
    else: sys.exit(check())
