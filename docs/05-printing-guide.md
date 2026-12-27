# Step 7: Printing guide

Two main ways to get the stickers: order them from a sticker printer such as Sticker Mule, or print them at home on full-sheet label paper. Avery WePrint and MOO are other ordering options.

All prices below are from December 2026 and are in US dollars. Prices change, so check the current price before ordering.

## Comparison

| Option | What you get | Price (December 2026) | Notes |
|---|---|---|---|
| **Sticker Mule** rectangle stickers, 3 × 4 in | Single stickers, matte vinyl, exact 3 × 4 in portrait | $20 per 10 of one design; free standard shipping | Small discount for more than one design in an order ($2.50 off for two designs). Proofs must be approved, and payment is taken when you approve. |
| **Home printing** on Avery 94269 matte full-sheet labels | Four plates per letter sheet, cut out by hand | About $22 for 25 sheets | Priced but not tested. See below. |
| **Avery WePrint** custom sheet labels, 3 × 4 in, matte white paper | Labels printed by Avery on sheets, 6 per sheet | 2 sheets $15.90; 4 sheets $31.80; 16 sheets $74.08; plus $6.95 shipping, free on orders of $75 or more (checked Dec 8, 2026) | The labels are laid out landscape (4 in wide × 3 in tall), so use the rotated copies. Paper, not vinyl. |
| **MOO** large rectangular vinyl stickers, 3 × 4 in | Matte vinyl stickers, sold in packs of 25, 50, 75 or 100 | 25 for $30; 50 for $60; 100 for $116; shipping shown only at checkout (checked Dec 8, 2026) | MOO can print a different design on each sticker in a pack at no extra cost, up to 25 designs. |

## Sticker Mule

- Product: rectangle stickers, 3 × 4 in, matte vinyl.
- Upload each plate's PNG, or the bleed PDF if the site asks for bleed.
- After you order, Sticker Mule sends a proof for each design. Check the spelling of every name on the proof before you approve it. Payment is taken when the proofs are approved.
- The proof check may warn about thin lines. The original set of bookplates these instructions are based on printed well despite those thin-line warnings. The layout script thickens the art's outlines and reports how much thin line work is left, which helps keep lines above 1 pt.
- Order page: https://www.stickermule.com/products/rectangle-stickers

## Home printing

Home printing was priced but never tried for these plates, so there are no results to report on print quality, cutting or how the labels hold up.

What you would need:
- Avery 94269 matte full-sheet labels (8.5 × 11 in, no gaps), about $22 for 25 sheets in December 2026.
- A colour inkjet or laser printer that takes label sheets.
- A craft knife or paper trimmer, and a metal ruler.

Steps:
1. Run `make_print.py` and open the 4-up letter sheet for the plate (`print/sheets/<file>-4up-letter.pdf`).
2. Load a label sheet into the printer, following the printer's instructions for labels.
3. Print at **actual size** (100%). Turn off "fit to page" or "shrink to fit", which would change the size.
4. Print one test sheet on plain paper first, and measure a plate to check it is 3 × 4 in.
5. Cut along the gray crop marks. Each sheet gives four plates.
6. Trim carefully: the frame sits about 0.156 in inside the edge, so a small cutting error will show as an uneven margin.

Tips:
- Matte labels suit the bookplate look and are easy to write on.
- Full-sheet labels have no gaps, so the crop marks are your only guide.

## Avery WePrint sheet labels

- Avery prints the labels and ships them to you.
- The 3 × 4 in sheet layout is landscape, 6 labels per sheet. Use the rotated copies from `print/landscape/`, or rotate the plate yourself. The finished label is still 3 × 4 in and can be turned when it goes in a book.
- The material is matte paper, which is less tough than vinyl but fine for a bookplate inside a book.
- You approve a PDF proof yourself on the site.
- Check in the cart whether adding several designs changes the price.
- Page: https://www.avery.com/custom-printing/labels/calculator/rectangle

## MOO

- Large rectangular vinyl stickers are 3 × 4 in, smooth matte white vinyl.
- Packs start at 25, so MOO suits larger quantities.
- Different designs can share one pack.
- Page: https://www.moo.com/us/stickers/rectangular/vinyl-stickers

## Which to choose

- **Few designs, about 10 of each, vinyl:** Sticker Mule is simple, and the original set of bookplates these instructions are based on printed well.
- **Many designs in small numbers:** MOO lets different designs share a pack, or Avery WePrint prints sheets.
- **Lowest cost, and you don't mind cutting:** home printing, once you have tested it.
