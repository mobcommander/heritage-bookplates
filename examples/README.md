# Examples

Two made-up example plates:

- **Tamsin Reed Calder**, heritage line "CALDER · FENWICK", navy ink. The art shows a stone bridge, fir trees, hills, a gold sun and a shield with three gold stars.
- **Clara June Marlow**, with a small "NÉE WHITCOMBE" line, the motto "Labore et fide", heritage line "MARLOW · WHITCOMBE", teal ink. The art shows a sheaf of wheat tied with a teal ribbon, a small gold oil lamp, three gold stars and low teal hills.

Files:

- `plates.json`: the settings for both plates.
- `art/`: the artwork, made with an image generator and the prompt from Step 4.
- `artwork-prompts.md`: the exact filled-in prompts used to generate the two pictures.
- `output/`: the finished plates and the contact sheet, made by `scripts/build_plates.py`.
- `output/print/`: letter sheets, bleed PDFs and landscape copies, made by `scripts/make_print.py`.

To rebuild them from the repository root:

```bash
python3 scripts/build_plates.py examples/plates.json
python3 scripts/make_print.py examples/plates.json
```
