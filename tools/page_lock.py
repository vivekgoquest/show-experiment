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
IDENTITY = {"id", "title", "name", "slug", "n", "scene", "cam", "speaker", "os"}  # who speaks, and whether off screen, come from the script
NAMES_LISTS = {"people"}           # who is in a frame comes from the script: the names are structure
FREE_LISTS = {"facts", "wardrobe"}  # a character's facts and wardrobe items are text: lines may be added or removed
IMAGE = re.compile(r"\.(jpe?g|png|webp)$", re.I)

def skeleton(v, key=None):
    if isinstance(v, dict): return {k: skeleton(x, k) for k, x in v.items()}
    if key in FREE_LISTS: return "list"
    if key in NAMES_LISTS: return list(v)
    if isinstance(v, list): return [skeleton(x, key) for x in v]
    if key in IDENTITY or (isinstance(v, str) and IMAGE.search(v)): return v  # identities and picture paths are structure
    return type(v).__name__                                                    # any other value is a component

def files():  # the page's files are structure too: a component replaces a file, it never adds or removes one
    return sorted(str(p.relative_to(DOCS)) for p in DOCS.rglob("*") if p.is_file() and p.name != ".DS_Store")

def current():
    data = json.load(open(DOCS / "data.json"))
    return {"index_html_sha256": hashlib.sha256((DOCS / "index.html").read_bytes()).hexdigest(), "files": files(), "skeleton": skeleton(data)}, data

def is_picture(p):  # a real JPEG or PNG of some size, not an empty or renamed file
    b = p.read_bytes()[:8]
    return p.stat().st_size > 2000 and (b[:3] == b"\xff\xd8\xff" or b[:8] == b"\x89PNG\r\n\x1a\n")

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
    added, removed = sorted(set(now["files"]) - set(lock.get("files", []))), sorted(set(lock.get("files", [])) - set(now["files"]))
    problems += [f"file added under docs/: {f}" for f in added] + [f"file removed from docs/: {f}" for f in removed]
    problems += [f"picture missing: docs/{p}" for p in sorted(set(images(data))) if not (DOCS / p).exists()]
    problems += [f"not a real picture: docs/{p}" for p in sorted(set(images(data))) if (DOCS / p).exists() and not is_picture(DOCS / p)]
    print("\n".join(problems) if problems else "structure matches the lock; components only")
    return 1 if problems else 0

def components():
    _, d = current()
    L = ["# Components of the production page", "",
         "The page's structure is locked (see AGENTS.md §7). Change only what is listed here: replace a picture file with a new one",
         "of the same name, format and size, or edit a text field in `docs/data.json`. Never add, remove or rename a character, scene,",
         "frame, place, prop, picture or file. `python3 tools/page_lock.py check` must pass before you save.", "",
         "## Picture sizes (keep them)", "",
         "| Kind | File name | Size (px) |", "|---|---|---|",
         "| Casting face | `img/face-<slug>.jpg` | 524 × 700 |", "| Scene costume look | `img/look-<look id>.jpg` | 389 × 520 |",
         "| Place | `img/place-<name>.jpg` | 1400 × 790 |", "| Prop | `img/prop-<name>.jpg` | 900 × 673 |",
         "| Storyboard frame | `img/sb-<NNN>.jpg` | 1600 wide, with the dialogue strip from `tools/caption.py` |", "",
         "## Text fields", "",
         "| Where | Editable | Locked (from the script or the page's structure) |", "|---|---|---|",
         "| `cast[]` (16 characters) | `who`, `wants`, `manner`, `card`, `revised` (true when the face was revised); `facts` and `wardrobe` (lines may be added or removed) | `name`, `slug`, `face` (file name) |",
         "| `scenes[]` (9) | `intent`, `logic`, `aes` | `id`, `title` |",
         "| `scene_blocks[<title>]` | the auteur script blocks (text) | the titles |",
         "| `places[]`, `props[]` | `scenes`, `use` | `name`, `img` |",
         "| `board[]` (169 frames) | `shot`, `auteur`; the words of each dialogue line (`dial[].line`) | `n`, `scene`, `cam`, `people` (who is in the frame), `img`; each dialogue line's `speaker` and `os` (off screen), and the number of lines |", "",
         "A page picture is separate from the generation references in `references/`. If a new face should also be used for future",
         "drawings, add its Higgsfield job id to `references/registry.json` too.", ""]
    L += ["## Casting: 16 characters (fixed)", "", "| Character | Face picture |", "|---|---|"]
    L += [f"| {c['name']} | `docs/{c['face']}` |" for c in d["cast"]]
    L += ["", "## Places", "", "| Place | Picture |", "|---|---|"] + [f"| {p['name']} | `docs/{p['img']}` |" for p in d["places"]]
    L += ["", "## Props", "", "| Prop | Picture |", "|---|---|"] + [f"| {p['name']} | `docs/{p['img']}` |" for p in d["props"]]
    L += ["", "## Storyboard: 169 frames (fixed numbers)", "",
          "To publish a new drawing of frame n: it must pass its independent check; caption it; overwrite its picture (below).",
          "Page-ready copies of rebuilt frames are also kept in `storyboard/v3/frames/`.", "",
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
