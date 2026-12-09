"""Split a contact sheet into its frames: equal cells, 1% inset to drop the white rules, then centre-crop each to 16:9.
usage: python3 tools/crop.py <sheet.png> <out_dir> <n1> [n2 n3 n4]   (frame numbers in sheet order; writes 098.png etc., the names caption.py reads)
needs ImageMagick 7 (the `magick` command)"""
import os, subprocess, sys

sheet, out, ns = sys.argv[1], sys.argv[2], sys.argv[3:]
os.makedirs(out, exist_ok=True)
W, H = map(int, subprocess.check_output(["magick", "identify", "-format", "%w %h", sheet]).split())
cols, rows = {1: (1, 1), 2: (1, 2), 3: (2, 2), 4: (2, 2)}[len(ns)]  # 3 frames sit in a 2x2 grid; the 4th cell is thrown away
cw, ch = W / cols, H / rows
for k, n in enumerate(ns):
    x0, y0 = (k % cols) * cw + cw * 0.01, (k // cols) * ch + ch * 0.01
    w, h = cw * 0.98, ch * 0.98
    if w / h > 16 / 9: x0, w = x0 + (w - h * 16 / 9) / 2, h * 16 / 9
    else: y0, h = y0 + (h - w * 9 / 16) / 2, w * 9 / 16
    dst = f"{out}/{int(n):03d}.png"
    # cut the cell, trim the white rules and border Seedream draws around cells, then centre-crop to 16:9
    subprocess.run(["magick", sheet, "-crop", f"{int(cw)}x{int(ch)}+{int((k % cols) * cw)}+{int((k // cols) * ch)}", "+repage",
                    "-fuzz", "12%", "-trim", "+repage", "-fuzz", "12%", "-trim", "+repage", "-gravity", "center", "-crop", "%[fx:min(w,h*16/9)]x%[fx:min(h,w*9/16)]+0+0", "+repage", dst], check=True)
    print(n, subprocess.check_output(["magick", "identify", "-format", "%wx%h", dst]).decode())
