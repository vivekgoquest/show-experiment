"""Export clean 1600 × 900 video frames. Dialogue is kept in separate text.

Usage: python3 tools/caption.py storyboard/dialogue.json frames_dir out_dir [n ...]
The historic command name and its arguments remain available to the team's tools.
"""
import json
import sys
from pathlib import Path

from PIL import Image, ImageOps

dialogue_file, source_dir, output_dir, *numbers = sys.argv[1:]
requested = {int(number) for number in numbers}
destination = Path(output_dir)
destination.mkdir(parents=True, exist_ok=True)
count = 0
for panel in json.loads(Path(dialogue_file).read_text()):
    number = panel["n"]
    if requested and number not in requested:
        continue
    source = Path(source_dir) / f"{number:03d}.png"
    if source.is_file():
        with Image.open(source) as image:
            clean = ImageOps.fit(image.convert("RGB"), (1600, 900), method=Image.Resampling.LANCZOS)
            clean.save(destination / f"{number:03d}.jpg", quality=88)
        count += 1
print(f"Exported {count} clean video frames.")
