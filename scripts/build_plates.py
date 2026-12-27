#!/usr/bin/env python3
"""Build 3 x 4 in heritage bookplates: artwork (no lettering) plus a frame and type.

Usage:
  python3 scripts/build_plates.py examples/plates.json
  python3 scripts/build_plates.py my-plates.json --out output --only my-plate

The settings file lists the plates. Paths inside it are relative to the settings
file. Needs Python 3.9+, Pillow and NumPy.
"""
import argparse
import json
import os
import sys

try:
    import numpy as np
    from PIL import Image, ImageChops, ImageDraw, ImageFilter, ImageFont
except ImportError as e:  # pragma: no cover
    sys.exit("Missing library: %s. Install with: python3 -m pip install pillow numpy" % e.name)

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(HERE)

DPI = 500
W, H = 3 * DPI, 4 * DPI            # 1500 x 2000 px; 1 pt = DPI/72 = 6.94 px
PT = DPI / 72.0
PAPER = (246, 240, 226)            # warm cream
GOLD = (140, 104, 38)              # darkened gold, for rules and lozenges only, never text
INK_LINE = (14, 14, 14)            # colour the art outlines are thickened with

WEIGHTS = {"Light": 300, "Regular": 400, "Medium": 500, "SemiBold": 600, "Bold": 700}


def find_font(name, override=None):
    """Look in --fonts, then the repo's fonts/ folder, then common system folders."""
    dirs = [override] if override else []
    dirs += [os.path.join(REPO, "fonts"),
             "/usr/share/fonts", "/usr/local/share/fonts",
             os.path.expanduser("~/.fonts"), os.path.expanduser("~/Library/Fonts"),
             os.path.join(os.environ.get("WINDIR", "C:/Windows"), "Fonts")]
    for base in dirs:
        if not base or not os.path.isdir(base):
            continue
        for root, _, files in os.walk(base):
            for f in files:
                if f.replace("[wght]", "").replace("-VariableFont_wght", "") == name.replace("[wght]", "").replace("-VariableFont_wght", ""):
                    return os.path.join(root, f)
    sys.exit("Font not found: %s. Put the Cormorant fonts in the fonts/ folder (see fonts/README.md) "
             "or pass --fonts DIR." % name)


class Fonts:
    def __init__(self, override=None):
        self.garamond = find_font("CormorantGaramond.ttf", override)
        self.italic = find_font("CormorantGaramond-Italic.ttf", override)
        self.sc = {w: find_font("CormorantSC-%s.ttf" % w, override) for w in ("Medium", "SemiBold", "Bold")}

    def cg(self, size, weight="SemiBold", italic=False):
        f = ImageFont.truetype(self.italic if italic else self.garamond, int(round(size)))
        try:
            f.set_variation_by_axes([WEIGHTS[weight]])
        except Exception:
            pass  # a static font file: use it as it is
        return f

    def smallcaps(self, size, weight="SemiBold"):
        return ImageFont.truetype(self.sc[weight], int(round(size)))


def tracked(d, cx, y, text, font, fill, track):
    """Draw text centred on cx with extra spacing between letters. Returns its width."""
    ws = [d.textlength(c, font=font) for c in text]
    total = sum(ws) + track * (len(text) - 1)
    x = cx - total / 2
    for c, w in zip(text, ws):
        d.text((x, y), c, font=font, fill=fill, anchor="ls")
        x += w + track
    return total


def lozenge(d, cx, cy, r, fill):
    d.polygon([(cx, cy - r * 1.4), (cx + r, cy), (cx, cy + r * 1.4), (cx - r, cy)], fill=fill)


def ink_mask(a):
    arr = np.asarray(a).astype(int)
    return Image.fromarray(((arr.max(2) < 60) * 255).astype("uint8"))


def thin_fraction(a, min_px):
    """Share of near-black ink pixels that sit in strokes narrower than min_px."""
    ink = ink_mask(a)
    opened = ink.filter(ImageFilter.MinFilter(min_px)).filter(ImageFilter.MaxFilter(min_px))
    thin = ImageChops.subtract(ink, opened)
    n = int((np.asarray(ink) > 0).sum())
    t = int((np.asarray(thin) > 0).sum())
    return t / n if n else 0.0


def thicken(a):
    """Grow every near-black outline by 1 px per side (about +0.3 pt) so line work reaches 1 pt."""
    before = thin_fraction(a, 5)
    grow = ink_mask(a).filter(ImageFilter.MaxFilter(3)).filter(ImageFilter.GaussianBlur(0.9))
    grow = grow.point(lambda v: 255 if v > 100 else 0)
    b = a.copy()
    b.paste(INK_LINE, mask=grow)
    return b, before, thin_fraction(b, 5)


def colour(value, what):
    if isinstance(value, str) and value.startswith("#") and len(value) == 7:
        return tuple(int(value[i:i + 2], 16) for i in (1, 3, 5))
    if isinstance(value, list) and len(value) == 3:
        return tuple(int(v) for v in value)
    sys.exit("Bad colour for %s: %r. Use \"#1b2a4e\" or [27, 42, 78]." % (what, value))


def name_lines(plate):
    out = []
    for item in plate["name_lines"]:
        if isinstance(item, str):
            out.append((item, "name"))
        else:
            out.append((item["text"], item.get("style", "name")))
    return out


def build(plate, base, out_dir, fonts, defaults):
    fn = plate["file"]
    ink = colour(plate.get("ink", defaults.get("ink", "#1b2a4e")), fn + " ink")
    paper = colour(defaults.get("paper", list(PAPER)), "paper")
    gold = colour(defaults.get("gold", list(GOLD)), "gold")
    names = name_lines(plate)
    motto = plate.get("motto") or None
    heritage = plate.get("heritage_line", "")

    im = Image.new("RGB", (W, H), paper)
    d = ImageDraw.Draw(im)
    m = 78
    d.rectangle([m, m, W - m, H - m], outline=ink, width=14)          # 2 pt outer rule, 0.156 in inside trim
    m2 = m + 28
    d.rectangle([m2, m2, W - m2, H - m2], outline=ink, width=8)       # 1.15 pt inner rule
    for (x, y) in [(m, m), (W - m, m), (m, H - m), (W - m, H - m)]:
        lozenge(d, x, y, 22, paper)
        lozenge(d, x, y, 15, gold)
    tracked(d, W / 2, 275, plate.get("header", defaults.get("header", "EX LIBRIS")),
            fonts.smallcaps(96, "SemiBold"), ink, 22)
    d.line([(W / 2 - 170, 330), (W / 2 - 30, 330)], fill=gold, width=8)
    d.line([(W / 2 + 30, 330), (W / 2 + 170, 330)], fill=gold, width=8)
    lozenge(d, W / 2, 330, 11, gold)

    art_path = os.path.join(base, plate["art"])
    if not os.path.exists(art_path):
        sys.exit("Art file not found for %s: %s" % (fn, art_path))
    a = Image.open(art_path).convert("RGB")
    g = a.convert("L").point(lambda v: 255 if v < 235 else 0)
    box = g.getbbox()
    if box:
        a = a.crop(box)
    a = a.point(lambda v: 255 if v > 238 else v)                     # clean near-white backgrounds
    big_names = sum(1 for _, s in names if s == "name")
    top = 390
    bottom = 1500 if big_names <= 1 and not motto else 1395
    bw, bh = 1150, bottom - top
    s = min(bw / a.width, bh / a.height)
    a = a.resize((max(1, int(a.width * s)), max(1, int(a.height * s))), Image.LANCZOS)
    a = a.filter(ImageFilter.UnsharpMask(1.2, 60, 2))
    a, f0, f1 = thicken(a)
    x = (W - a.width) // 2
    y = top + (bh - a.height) // 2
    region = im.crop((x, y, x + a.width, y + a.height))
    im.paste(ImageChops.multiply(region, a), (x, y))                 # multiply keeps the cream paper showing
    d = ImageDraw.Draw(im)

    yy = bottom + 40
    if motto:
        d.text((W / 2, yy + 32), motto, font=fonts.cg(62, "Medium", italic=True), fill=ink, anchor="ms")
        yy += 76
    for text, style in names:
        if style == "name":
            size = 118
            while size > 60 and fonts.cg(size).getlength(text) > W - 2 * m2 - 140:
                size -= 2
            yy += int(size * 0.92)
            d.text((W / 2, yy), text, font=fonts.cg(size), fill=ink, anchor="ms")
            yy += 10
        else:
            yy += 62
            tracked(d, W / 2, yy, text.upper(), fonts.smallcaps(62, "SemiBold"), ink, 10)
            yy += 4
    yy += 110
    width = 0
    if heritage:
        d.line([(W / 2 - 70, yy - 72), (W / 2 + 70, yy - 72)], fill=gold, width=8)
        size = 60
        while size > 40:
            width = sum(d.textlength(c, font=fonts.smallcaps(size, "Bold")) for c in heritage) + 8 * (len(heritage) - 1)
            if width < W - 2 * m2 - 120:
                break
            size -= 2
        width = tracked(d, W / 2, yy, heritage, fonts.smallcaps(size, "Bold"), ink, 8)
    if yy > H - m2 - 45 or width > W - 2 * m2 - 120:
        sys.exit("%s: the text runs into the frame. Use fewer or shorter lines." % fn)

    os.makedirs(out_dir, exist_ok=True)
    im.save(os.path.join(out_dir, fn + ".png"), dpi=(DPI, DPI))
    print("%-28s text bottom %4d px   thin strokes before %4.1f%%  after %4.1f%%"
          % (fn, yy, f0 * 100, f1 * 100))
    return fn, im


def contact_sheet(plates, path, fonts, caption):
    cw, ch, pad, cols = 480, 640, 40, min(4, max(1, len(plates)))
    rows = (len(plates) + cols - 1) // cols
    sheet = Image.new("RGB", (cols * cw + (cols + 1) * pad, rows * ch + (rows + 1) * pad + 70), (222, 218, 210))
    sd = ImageDraw.Draw(sheet)
    for i, (_, im) in enumerate(plates):
        r, c = divmod(i, cols)
        sheet.paste(im.resize((cw, ch), Image.LANCZOS), (pad + c * (cw + pad), pad + r * (ch + pad)))
    if caption:
        sd.text((sheet.width / 2, sheet.height - 34), caption, font=fonts.cg(40, "Medium", italic=True),
                fill=(60, 55, 50), anchor="ms")
    sheet.save(path, quality=92)


def main():
    ap = argparse.ArgumentParser(description="Build 3 x 4 in bookplates from a settings file.")
    ap.add_argument("settings", help="JSON settings file listing the plates")
    ap.add_argument("--out", help="output folder (default: 'output' next to the settings file)")
    ap.add_argument("--only", action="append", help="build only this plate file name (repeatable)")
    ap.add_argument("--fonts", help="folder holding the Cormorant font files")
    args = ap.parse_args()

    settings_path = os.path.abspath(args.settings)
    base = os.path.dirname(settings_path)
    with open(settings_path, encoding="utf-8") as f:
        cfg = json.load(f)
    out_dir = os.path.abspath(args.out) if args.out else os.path.join(base, "output")
    fonts = Fonts(args.fonts)
    defaults = cfg.get("defaults", {})

    plates = [p for p in cfg["plates"] if not args.only or p["file"] in args.only]
    if not plates:
        sys.exit("No plates to build.")
    print("Thin strokes = share of near-black art ink in strokes under 5 px (0.72 pt), before and after thickening.")
    built = [build(p, base, out_dir, fonts, defaults) for p in plates]
    if len(built) > 1:
        contact_sheet(built, os.path.join(out_dir, "contact-sheet.jpg"), fonts,
                      cfg.get("contact_sheet_caption", "Heritage bookplates  ·  3 × 4 in at 500 dpi"))
        print("contact sheet:", os.path.join(out_dir, "contact-sheet.jpg"))


if __name__ == "__main__":
    main()
