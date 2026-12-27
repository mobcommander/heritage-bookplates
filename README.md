# Heritage bookplate stickers

Make personalized 3 × 4 inch bookplate stickers that picture a family's heritage: a framed plate with "EX LIBRIS" at the top, original heraldic-style artwork in the middle, and the person's name and family lines at the bottom.

This repo walks through the whole process, from setting up a family-history assistant to printing the stickers. The people in the examples (Tamsin Reed Calder and Clara June Marlow) are made up.

![Two example bookplates](examples/output/contact-sheet.jpg)

## The steps

| Step | File | What it does |
|---|---|---|
| 0 | [docs/00-family-history-agent-prompt.md](docs/00-family-history-agent-prompt.md) | A prompt that sets up a dedicated family-history assistant (a Grok Bot, or any AI assistant) that keeps a sourced tree and research log. |
| 1 | [docs/01-getting-started.md](docs/01-getting-started.md) | Get your family tree in one place and export it as a GEDCOM file. Separate notes for members of The Church of Jesus Christ of Latter-day Saints and for everyone else. |
| 2 | [docs/02-name-meanings-and-motifs-prompt.md](docs/02-name-meanings-and-motifs-prompt.md) | A prompt that researches what each name means and lists candidate heritage motifs, with sources. |
| 3 | [docs/03-heraldry-titles-textiles-page.md](docs/03-heraldry-titles-textiles-page.md) | A prompt and instructions for a heraldry, titles and textiles page: arms, lineage, royal ancestry, titles, lineage societies, notable ancestors, tartans and regional textiles, coverage, gaps. This is the step between research and artwork. A blank outline is in [templates/heraldry-page-template.md](templates/heraldry-page-template.md). |
| 4 | [docs/04-bookplate-artwork-prompt.md](docs/04-bookplate-artwork-prompt.md) | A prompt for generating the artwork with no lettering, the design rules for sticker size, and historical bookplate references. |
| 5 | [scripts/build_plates.py](scripts/build_plates.py) | Adds the frame, "EX LIBRIS", the name lines, an optional motto and the heritage line to the artwork. Plates are listed in a settings file such as [examples/plates.json](examples/plates.json). |
| 6 | [scripts/make_print.py](scripts/make_print.py) | Makes 4-up US Letter sheets with crop marks, PDFs with 0.125 in bleed, and rotated copies for landscape labels. |
| 7 | [docs/05-printing-guide.md](docs/05-printing-guide.md) | Compares ordering from Sticker Mule with printing at home, with Avery WePrint and MOO as other options. Prices are from December 2026. |

## Quick start for the scripts

You need Python 3.9 or newer, Pillow and NumPy:

```bash
python3 -m pip install pillow numpy
```

The fonts (Cormorant Garamond and Cormorant SC) are included in [fonts/](fonts/) under the SIL Open Font License.

Build the example plates, then make their print files:

```bash
python3 scripts/build_plates.py examples/plates.json
python3 scripts/make_print.py examples/plates.json
```

The plates go to `examples/output/`, and the print files go to `examples/output/print/`.

For your own plates:

1. Put each piece of artwork (PNG or JPG, no lettering) in a folder, for example `my-plates/art/`.
2. Copy `examples/plates.json` to `my-plates/plates.json` and edit the entries: file name, art file, name lines, heritage line, ink colour, and an optional motto.
3. Run `python3 scripts/build_plates.py my-plates/plates.json`, then `python3 scripts/make_print.py my-plates/plates.json`.

See [docs/06-scripts.md](docs/06-scripts.md) for every setting and option.

## Examples

[examples/](examples/) holds the two example plates: the artwork, the settings file, the finished plates, and all the print files. The example artwork was made with an image generator and the prompt from Step 4. [examples/artwork-prompts.md](examples/artwork-prompts.md) gives the exact filled-in prompts used for both pictures.

## Privacy

Family trees hold details about living people. Keep your tree, research notes and finished plates wherever you normally keep private files, and leave living people's details out of anything you share. The prompts in this repo tell the assistant to do the same.

## Credits

See [CREDITS.md](CREDITS.md).

## License

This repository is released under the MIT License (see [LICENSE](LICENSE)). The fonts in `fonts/` are under the SIL Open Font License 1.1 (see [fonts/OFL.txt](fonts/OFL.txt)).
