"""Burn each panel's dialogue into a caption strip under the picture (ImageMagick).
usage: python3 tools/caption.py storyboard/dialogue.json <frames_dir> <out_dir> [n ...]
reads <frames_dir>/098.png, writes <out_dir>/098.jpg; needs ImageMagick 7 (the `magick` command)"""
import json, os, subprocess, sys

panels = {p["n"]: p for p in json.load(open(sys.argv[1]))}
raw_dir, out_dir = sys.argv[2], sys.argv[3]
only = {int(x) for x in sys.argv[4:]}
os.makedirs(out_dir, exist_ok=True)
FONT = next((f for f in ("/System/Library/Fonts/Supplemental/Arial.ttf", "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", "C:/Windows/Fonts/arial.ttf") if os.path.exists(f)), None)  # Mac, Linux, Windows; else ImageMagick's default
W, PAD = 1600, 26

done = 0
for n, p in sorted(panels.items()):
    if only and n not in only: continue
    src = f"{raw_dir}/{n:03d}.png"
    if not os.path.exists(src): continue
    dst = f"{out_dir}/{n:03d}.jpg"
    lines = []
    for d in p["dial"]:
        who = d["speaker"].replace("’", "'") + (" (off screen)" if d["os"] else "")
        lines.append(f"{who}:  {d['line']}")
    cmd = ["magick", src, "-resize", f"{W}x"]
    if lines:
        text = "\n".join(lines).replace("\\", "\\\\")
        cmd += ["(", "-size", f"{W - 2 * PAD}x", "-background", "#111111", "-fill", "#F2F2EE"] + (["-font", FONT] if FONT else []) + ["-pointsize", "30",
                "-interline-spacing", "6", f"caption:{text}", "-bordercolor", "#111111", "-border", f"{PAD}x{PAD - 6}", ")", "-append"]
    cmd += ["-quality", "86", dst]
    subprocess.run(cmd, check=True)
    done += 1
print("captioned", done)
