import csv, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from PIL import Image
from thumbgrid import build, dot_color, fmt_views

def test_fmt():
    assert fmt_views(500) == "500"
    assert fmt_views(1500) == "1.5K"
    assert fmt_views(2_500_000) == "2.5M"

def test_dots():
    assert dot_color(0, 12) == (255, 210, 0)
    assert dot_color(11, 12) == (230, 40, 40)

def test_build(tmp_path):
    src = tmp_path / "in"; src.mkdir()
    rows = []
    for i in range(13):
        Image.new("RGB", (320, 180), (i * 10 % 255, 80, 120)).save(src / f"t{i}.jpg")
        rows.append({"file": f"t{i}.jpg", "views": (13 - i) * 1000})
    csv_path = tmp_path / "views.csv"
    with open(csv_path, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["file", "views"]); w.writeheader(); w.writerows(rows)
    sheets = build(str(src), str(tmp_path / "out"), str(csv_path))
    assert len(sheets) == 2
    assert all(os.path.exists(s) for s in sheets)
