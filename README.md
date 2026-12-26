# ThumbGrid

Study viral YouTube thumbnails the smart way: as grids, not one by one.

ThumbGrid takes a folder of thumbnail images and a CSV of their view counts,
then builds contact-sheet grids (12 thumbnails per sheet) with a coloured dot
on each thumbnail:

- 🟡 Yellow — top performers
- ⚪ White — middle
- 🔴 Red — low performers

Drop the sheets into ChatGPT or Claude, explain the dots, give it your video
topic, and ask what pattern the yellow-dot thumbnails share. That pattern is
your next thumbnail design brief.

![ThumbGrid demo grid](docs/demo.svg)

## Install

```bash
pip install pillow
```

## Usage

```bash
python thumbgrid.py thumbnails/ --views views.csv --out sheets/
```

`views.csv` format:

```csv
file,views
video1.jpg,1250000
video2.jpg,84000
```

Options: `--per-sheet 12` (default), `--cols 3` (default).

## Why

Creators copy thumbnails by gut feeling. Grids with performance dots turn
50–70 competitor thumbnails into one picture an AI (or a human) can actually
learn from.

## License

MIT
