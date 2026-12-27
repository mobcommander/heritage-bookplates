#!/usr/bin/env python3
"""Print files for 3 x 4 in bookplates.

Usage:
  python3 scripts/make_print.py examples/plates.json
  python3 scripts/make_print.py examples/plates.json --plates output --out output/print

For each plate built by build_plates.py this writes:
  sheets/<file>-4up-letter.pdf        four copies on US Letter, with crop marks
  sheets/bookplate-sheets-all-4up-letter.pdf   every sheet in one PDF
  bleed/<file>-3.25x4.25-bleed.pdf    3.25 x 4.25 in page: 3 x 4 in trim plus 0.125 in bleed
  landscape/<file>-landscape.png      the plate turned 90 degrees for landscape 3 x 4 labels

Needs Python 3.9+ and Pillow. PDF files are written directly, with no other tools.
"""
import argparse
import json
import os
import sys
import zlib

try:
    from PIL import Image, ImageDraw, ImageFont
except ImportError as e:  # pragma: no cover
    sys.exit("Missing library: %s. Install with: python3 -m pip install pillow" % e.name)

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(HERE)
PAPER = (246, 240, 226)
D = 500                      # sheet resolution, dpi
PLATE = (1500, 2000)         # 3 x 4 in at 500 dpi


def find_italic(override=None):
    dirs = [override] if override else []
    dirs += [os.path.join(REPO, "fonts"), "/usr/share/fonts", "/usr/local/share/fonts",
             os.path.expanduser("~/.fonts"), os.path.expanduser("~/Library/Fonts")]
    for base in dirs:
        if not base or not os.path.isdir(base):
            continue
        for root, _, files in os.walk(base):
            for f in files:
                if f.startswith("CormorantGaramond-Italic") and f.endswith(".ttf"):
                    return os.path.join(root, f)
    return None


def pdf_escape(s):
    return s.replace("\\", "\\\\").replace("(", "\\(").replace(")", "\\)")


def write_pdf(path, pages, title="Bookplate print file"):
    """Write a PDF. pages is a list of (PIL image, width_pt, height_pt, trim_box or None).

    Each page holds one lossless Flate RGB image. trim_box, if given, is written as
    the page TrimBox so print shops know where the finished sticker is cut.
    """
    out = bytearray(b"%PDF-1.4\n%\xe2\xe3\xcf\xd3\n")
    offsets = {}

    def add(num, body):
        offsets[num] = len(out)
        out.extend(b"%d 0 obj\n" % num + body + b"\nendobj\n")

    n = len(pages)
    kids = " ".join("%d 0 R" % (3 + 3 * i) for i in range(n))
    add(1, b"<</Type/Catalog/Pages 2 0 R>>")
    add(2, ("<</Type/Pages/Kids[%s]/Count %d>>" % (kids, n)).encode())
    for i, (img, w_pt, h_pt, trim) in enumerate(pages):
        page_no, content_no, image_no = 3 + 3 * i, 4 + 3 * i, 5 + 3 * i
        boxes = "/MediaBox[0 0 %s %s]" % (fmt(w_pt), fmt(h_pt))
        if trim:
            boxes += "/TrimBox[%s]" % " ".join(fmt(v) for v in trim)
        else:
            boxes += "/TrimBox[0 0 %s %s]" % (fmt(w_pt), fmt(h_pt))
        add(page_no, ("<</Type/Page/Parent 2 0 R%s/Contents %d 0 R/Resources<</XObject<</Im0 %d 0 R>>>>>>"
                      % (boxes, content_no, image_no)).encode())
        content = ("q %s 0 0 %s 0 0 cm /Im0 Do Q" % (fmt(w_pt), fmt(h_pt))).encode()
        add(content_no, b"<</Length %d>>\nstream\n" % len(content) + content + b"\nendstream")
        rgb = img.convert("RGB")
        raw = zlib.compress(rgb.tobytes(), 6)
        add(image_no, ("<</Type/XObject/Subtype/Image/Width %d/Height %d/ColorSpace/DeviceRGB/BitsPerComponent 8/"
                       "Filter/FlateDecode/Length %d>>\nstream\n" % (rgb.width, rgb.height, len(raw))).encode()
            + raw + b"\nendstream")
    info_no = 3 + 3 * n
    add(info_no, ("<</Title(%s)>>" % pdf_escape(title)).encode())
    size = info_no + 1
    xref = len(out)
    out.extend(b"xref\n0 %d\n0000000000 65535 f \n" % size)
    for k in range(1, size):
        out.extend(b"%010d 00000 n \n" % offsets[k])
    out.extend(b"trailer\n<</Size %d/Root 1 0 R/Info %d 0 R>>\nstartxref\n%d\n%%%%EOF\n" % (size, info_no, xref))
    with open(path, "wb") as f:
        f.write(bytes(out))


def fmt(v):
    s = ("%.3f" % v).rstrip("0").rstrip(".")
    return s


def load_plate(folder, name):
    path = os.path.join(folder, name + ".png")
    if not os.path.exists(path):
        sys.exit("Plate not found: %s. Run build_plates.py first." % path)
    p = Image.open(path).convert("RGB")
    if p.size != PLATE:
        sys.exit("%s is %dx%d px; expected 1500x2000 (3 x 4 in at 500 dpi)." % (path, p.size[0], p.size[1]))
    return p


def letter_sheet(plate, label, font):
    """Four copies of the plate on US Letter (2 across, 2 down), with crop marks."""
    page = Image.new("RGB", (int(8.5 * D), int(11 * D)), (255, 255, 255))
    dr = ImageDraw.Draw(page)
    x0, y0 = int(1.25 * D), int(1.5 * D)
    for r in range(2):
        for c in range(2):
            page.paste(plate, (x0 + c * 1500, y0 + r * 2000))
    gray = (173, 173, 173)
    L, G, t = int(.3 * D), int(.1 * D), 4
    xs = [x0, x0 + 1500, x0 + 3000]
    ys = [y0, y0 + 2000, y0 + 4000]
    for x in xs:
        dr.rectangle([x - t // 2, y0 - G - L, x + t // 2, y0 - G], fill=gray)
        dr.rectangle([x - t // 2, ys[-1] + G, x + t // 2, ys[-1] + G + L], fill=gray)
    for y in ys:
        dr.rectangle([x0 - G - L, y - t // 2, x0 - G, y + t // 2], fill=gray)
        dr.rectangle([xs[-1] + G, y - t // 2, xs[-1] + G + L, y + t // 2], fill=gray)
    text = "%s  \u00b7  bookplate sticker sheet  \u00b7  4-up, 3 \u00d7 4 in  \u00b7  print at 100%% (actual size)" % label
    f = ImageFont.truetype(font, int(9 * D / 72)) if font else ImageFont.load_default()
    w = dr.textlength(text, font=f)
    dr.text(((page.width - w) / 2, int(10.1 * D)), text, font=f, fill=(120, 120, 120))
    return page


def bleed_page(plate, paper=PAPER):
    """3.25 x 4.25 in at 300 dpi: the plate centred, with its edge pixels extended into the bleed.

    Built at 600 dpi so the 0.125 in bleed is a whole 75 px, then scaled to 300 dpi.
    """
    big = Image.new("RGB", (1950, 2550), paper)
    p = plate.resize((1800, 2400), Image.LANCZOS)
    big.paste(p, (75, 75))
    big.paste(p.crop((0, 0, 1, 2400)).resize((75, 2400)), (0, 75))
    big.paste(p.crop((1799, 0, 1800, 2400)).resize((75, 2400)), (1875, 75))
    big.paste(big.crop((0, 75, 1950, 76)).resize((1950, 75)), (0, 0))
    big.paste(big.crop((0, 2474, 1950, 2475)).resize((1950, 75)), (0, 2475))
    return big.resize((975, 1275), Image.LANCZOS)


def main():
    ap = argparse.ArgumentParser(description="Make print files for bookplates built by build_plates.py.")
    ap.add_argument("settings", help="the same JSON settings file used by build_plates.py")
    ap.add_argument("--plates", help="folder holding the built plate PNGs (default: 'output' next to the settings file)")
    ap.add_argument("--out", help="folder for print files (default: <plates folder>/print)")
    ap.add_argument("--only", action="append", help="only this plate file name (repeatable)")
    ap.add_argument("--fonts", help="folder holding the Cormorant font files")
    args = ap.parse_args()

    settings_path = os.path.abspath(args.settings)
    base = os.path.dirname(settings_path)
    with open(settings_path, encoding="utf-8") as f:
        cfg = json.load(f)
    plates_dir = os.path.abspath(args.plates) if args.plates else os.path.join(base, "output")
    out_dir = os.path.abspath(args.out) if args.out else os.path.join(plates_dir, "print")
    paper = tuple(cfg.get("defaults", {}).get("paper", PAPER))
    font = find_italic(args.fonts)
    if not font:
        print("Note: Cormorant Garamond Italic not found; sheet captions use a plain font.")

    for sub in ("sheets", "bleed", "landscape"):
        os.makedirs(os.path.join(out_dir, sub), exist_ok=True)

    sheets = []
    for plate in cfg["plates"]:
        fn = plate["file"]
        if args.only and fn not in args.only:
            continue
        label = plate.get("print_label") or " / ".join(
            (n if isinstance(n, str) else n["text"]) for n in plate["name_lines"]
            if isinstance(n, str) or n.get("style", "name") == "name")
        img = load_plate(plates_dir, fn)

        sheet = letter_sheet(img, label, font)
        sheet_path = os.path.join(out_dir, "sheets", "%s-4up-letter.pdf" % fn)
        write_pdf(sheet_path, [(sheet, 612, 792, None)], title="%s 4-up letter sheet" % label)
        sheets.append((sheet, 612, 792, None))

        bl = bleed_page(img, paper)
        # page 3.25 x 4.25 in = 234 x 306 pt; trim box is 0.125 in (9 pt) inside each edge
        write_pdf(os.path.join(out_dir, "bleed", "%s-3.25x4.25-bleed.pdf" % fn),
                  [(bl, 234, 306, (9, 9, 225, 297))], title="%s with 0.125 in bleed" % label)

        img.transpose(Image.ROTATE_90).save(os.path.join(out_dir, "landscape", "%s-landscape.png" % fn), dpi=(D, D))
        print("print files:", fn)

    if len(sheets) > 1:
        combined = os.path.join(out_dir, "sheets", "bookplate-sheets-all-4up-letter.pdf")
        write_pdf(combined, sheets, title="Bookplate 4-up letter sheets")
        print("combined sheets:", combined)


if __name__ == "__main__":
    main()
