#!/usr/bin/env python3
"""ThumbGrid: build thumbnail contact sheets with view-count dots.

YouTube creators study viral thumbnails in grids. ThumbGrid takes a folder
of thumbnail images plus a CSV of view counts and builds grid sheets
(12 per sheet by default), marking each thumbnail with a coloured dot:
yellow = top performers, white = middle, red = low performers.
Feed the sheets to an AI chat to spot the pattern behind viral thumbnails.
"""
import argparse, csv, math, os, sys
from PIL import Image, ImageDraw, ImageFont

EXTS = {".jpg", ".jpeg", ".png", ".webp"}

def load_views(csv_path):
    views = {}
    if not csv_path:
        return views
    with open(csv_path, newline="", encoding="utf-8-sig") as f:
        for row in csv.DictReader(f):
            name = (row.get("file") or row.get("filename") or "").strip()
            raw = str(row.get("views") or "0").replace(",", "").strip()
            try:
                views[name] = int(float(raw))
            except ValueError:
                views[name] = 0
    return views

def dot_color(rank, total):
    if total <= 1:
        return (255, 210, 0)
    frac = rank / (total - 1)
    if frac < 0.34:
        return (255, 210, 0)      # yellow: top
    if frac < 0.67:
        return (255, 255, 255)    # white: middle
    return (230, 40, 40)          # red: low

def fmt_views(v):
    if v >= 1_000_000:
        return f"{v/1_000_000:.1f}M"
    if v >= 1_000:
        return f"{v/1_000:.1f}K"
    return str(v)

def build(folder, out, csv_path=None, per_sheet=12, cols=3, thumb_w=480):
    files = sorted(f for f in os.listdir(folder)
                   if os.path.splitext(f)[1].lower() in EXTS)
    if not files:
        raise SystemExit(f"No images found in {folder}")
    views = load_views(csv_path)
    items = [(f, views.get(f, 0)) for f in files]
    items.sort(key=lambda x: -x[1])
    thumb_h = int(thumb_w * 9 / 16)
    label_h = 34
    rows = math.ceil(per_sheet / cols)
    sheets = []
    os.makedirs(out, exist_ok=True)
    for s in range(math.ceil(len(items) / per_sheet)):
        chunk = items[s * per_sheet:(s + 1) * per_sheet]
        sheet = Image.new("RGB", (cols * thumb_w, rows * (thumb_h + label_h)), (18, 18, 18))
        d = ImageDraw.Draw(sheet)
        try:
            font = ImageFont.truetype("DejaVuSans-Bold.ttf", 22)
        except Exception:
            font = ImageFont.load_default()
        for i, (name, v) in enumerate(chunk):
            x, y = (i % cols) * thumb_w, (i // cols) * (thumb_h + label_h)
            img = Image.open(os.path.join(folder, name)).convert("RGB")
            img = img.resize((thumb_w, thumb_h))
            sheet.paste(img, (x, y))
            rank = s * per_sheet + i
            color = dot_color(rank, len(items))
            d.ellipse([x + 12, y + 12, x + 44, y + 44], fill=color, outline=(0, 0, 0), width=3)
            d.text((x + 10, y + thumb_h + 5), f"{fmt_views(v)} views  {name[:38]}",
                   fill=(255, 255, 255), font=font)
        path = os.path.join(out, f"thumbgrid-{s + 1}.png")
        sheet.save(path)
        sheets.append(path)
    return sheets

def main(argv=None):
    p = argparse.ArgumentParser(description="Build thumbnail grid sheets with view dots")
    p.add_argument("folder", help="Folder containing thumbnail images")
    p.add_argument("--views", help="CSV with columns: file,views")
    p.add_argument("--out", default="thumbgrid-out", help="Output folder")
    p.add_argument("--per-sheet", type=int, default=12)
    p.add_argument("--cols", type=int, default=3)
    a = p.parse_args(argv)
    for path in build(a.folder, a.out, a.views, a.per_sheet, a.cols):
        print(path)

if __name__ == "__main__":
    main()
