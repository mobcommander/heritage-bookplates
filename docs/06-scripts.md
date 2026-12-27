# Steps 5 and 6: Layout and print scripts

## Requirements

- Python 3.9 or newer
- Pillow and NumPy: `python3 -m pip install pillow numpy`
- The Cormorant fonts in `fonts/` (included)

The print script writes PDF files itself, so it needs no other tools.

## Step 5: build_plates.py

```bash
python3 scripts/build_plates.py examples/plates.json
python3 scripts/build_plates.py my-plates/plates.json --out my-plates/output
python3 scripts/build_plates.py examples/plates.json --only tamsin-calder
```

For each plate, the script:

1. Draws the cream background, a double frame in the plate's ink colour, and gold lozenges at the frame corners.
2. Sets "EX LIBRIS" at the top in spaced small capitals, with a gold rule and lozenge below.
3. Trims the white border from the artwork, fits it into the middle, thickens its dark outlines slightly, and places it on the paper.
4. Sets the motto (if any), the name lines, and the heritage line.
5. Saves a 1500 × 2000 pixel PNG (3 × 4 in at 500 dpi).
6. If there is more than one plate, saves a contact sheet.

### Settings file

```json
{
  "contact_sheet_caption": "Example heritage bookplates  ·  3 × 4 in at 500 dpi",
  "defaults": {
    "header": "EX LIBRIS",
    "paper": [246, 240, 226],
    "gold": [140, 104, 38]
  },
  "plates": [
    {
      "file": "tamsin-calder",
      "art": "art/tamsin-calder.png",
      "name_lines": ["Tamsin Reed Calder"],
      "heritage_line": "CALDER  ·  FENWICK",
      "ink": "#1b2a4e"
    },
    {
      "file": "clara-marlow",
      "art": "art/clara-marlow.png",
      "name_lines": [
        {"text": "Née Whitcombe", "style": "small"},
        "Clara June Marlow"
      ],
      "heritage_line": "MARLOW  ·  WHITCOMBE",
      "ink": "#18565c",
      "motto": "Labore et fide",
      "print_label": "Clara June Marlow"
    }
  ]
}
```

| Setting | Meaning |
|---|---|
| `file` | Output file name, without `.png`. |
| `art` | Artwork file, relative to the settings file. |
| `name_lines` | Lines under the art, in order. A plain string is a large name line. Use `{"text": "...", "style": "small"}` for a small-capital line, such as a maiden name or a second name. |
| `heritage_line` | The small-capital line at the bottom, for example `"CALDER  ·  FENWICK"`. Leave it empty to omit it. |
| `ink` | Ink colour for the frame and text, as `"#1b2a4e"` or `[27, 42, 78]`. Use a dark colour so the text is easy to read. |
| `motto` | Optional motto in italic, set above the name. |
| `print_label` | Optional label printed at the foot of the letter sheet. If omitted, the name lines are used. |
| `defaults.header` | The heading at the top. Default `EX LIBRIS`. |
| `defaults.paper`, `defaults.gold` | Background and accent colours. |

Long names and heritage lines are shrunk to fit. If the text would still run into the frame, the script stops and tells you which plate to shorten.

### Line thickening and the thin-line report

Sticker printers can warn about lines thinner than 1 pt. After fitting the art, the script grows the near-black outlines by about 0.3 pt. For each plate it prints the share of dark ink that sits in strokes thinner than about 0.72 pt, before and after thickening:

```text
tamsin-calder   text bottom 1768 px   thin strokes before 28.1%  after  5.9%
```

A lower "after" number is better. If it stays high, the artwork has a lot of fine line work; consider generating it again with thicker lines.

## Step 6: make_print.py

```bash
python3 scripts/make_print.py examples/plates.json
python3 scripts/make_print.py my-plates/plates.json --plates my-plates/output --out my-plates/print
```

Run it after `build_plates.py`, with the same settings file. It reads the plate list from that file. For each plate it writes:

| File | What it is |
|---|---|
| `print/sheets/<file>-4up-letter.pdf` | US Letter page with four copies of the plate (2 across, 2 down) and gray crop marks. Print at actual size. |
| `print/sheets/bookplate-sheets-all-4up-letter.pdf` | All the letter sheets in one PDF, when there is more than one plate. |
| `print/bleed/<file>-3.25x4.25-bleed.pdf` | A 3.25 × 4.25 in page: the 3 × 4 in plate plus 0.125 in bleed on every side, at 300 dpi. The plate's edge pixels are extended into the bleed, and the PDF marks the trim box. For print shops that ask for bleed. |
| `print/landscape/<file>-landscape.png` | The plate turned 90 degrees counter-clockwise, for labels laid out landscape, such as Avery 3 × 4 in sheet labels. |

Options: `--only <file>` limits the run to one plate, and `--fonts <folder>` points to the fonts if they are not in `fonts/`.

Next: [Step 7, the printing guide](05-printing-guide.md).
