# -*- coding: utf-8 -*-
"""Crop flat icons from the provided sprite sheet into individual PNGs."""
import os
from PIL import Image

ROOT = r"C:\Users\sunke\Desktop\cheapec2.com"
SPRITE = os.path.join(ROOT, "imgs", "Copilot_20260319_071622.png")
OUT = os.path.join(ROOT, "assets", "icons")

# name -> (left, top, right, bottom) in sprite pixels
ICONS = {
    "search":         (189, 184, 307, 303),
    "home":           (340, 184, 472, 294),
    "gear":           (509, 183, 647, 297),
    "chat":           (678, 195, 811, 296),
    "heart":          (840, 186, 966, 292),
    "cart":           (996, 190, 1127, 296),
    "envelope":       (1166, 191, 1303, 292),
    "user":           (190, 337, 306, 464),
    "globe":          (343, 338, 473, 466),
    "envelope-open":  (508, 339, 649, 456),
    "lock-yellow":    (686, 336, 795, 456),
    "lock-gray":      (842, 336, 956, 456),
    "chart":          (986, 341, 1131, 456),
    "laptop":         (1158, 357, 1313, 453),
    "shield":         (676, 663, 798, 790),
    "dollar":         (511, 502, 636, 625),
    "cloud":          (820, 663, 999, 789),
}

def main():
    os.makedirs(OUT, exist_ok=True)
    img = Image.open(SPRITE).convert("RGBA")
    print("sprite size:", img.size)
    for name, box in ICONS.items():
        x1, y1, x2, y2 = box
        crop = img.crop((x1, y1, x2, y2))
        path = os.path.join(OUT, name + ".png")
        crop.save(path)
        print(f"{name}: {crop.size} -> {path}")

    # contact sheet for visual verification
    import math
    names = list(ICONS.keys())
    n = len(names)
    cols = 6
    rows = math.ceil(n / cols)
    cell_w, cell_h, pad = 200, 190, 20
    sheet = Image.new("RGBA", (cols * cell_w, rows * cell_h), (18, 24, 40, 255))
    from PIL import ImageDraw, ImageFont
    draw = ImageDraw.Draw(sheet)
    try:
        font = ImageFont.truetype("arial.ttf", 18)
    except Exception:
        font = ImageFont.load_default()
    for i, name in enumerate(names):
        col, row = i % cols, i // cols
        x, y = col * cell_w + pad, row * cell_h + pad
        icon = Image.open(os.path.join(OUT, name + ".png"))
        icon.thumbnail((cell_w - 2 * pad, cell_h - 2 * pad - 24))
        sheet.paste(icon, (x, y), icon)
        draw.text((x, y + cell_h - pad - 20), name, fill=(255, 255, 255, 255), font=font)
    sheet_path = os.path.join(ROOT, "_build", "icons_sheet.png")
    os.makedirs(os.path.dirname(sheet_path), exist_ok=True)
    sheet.save(sheet_path)
    print("sheet:", sheet_path)

if __name__ == "__main__":
    main()
