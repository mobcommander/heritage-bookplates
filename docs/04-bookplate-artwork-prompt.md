# Step 4: Bookplate artwork prompt and design rules

The artwork is the picture in the middle of the plate. It has **no lettering**: the frame, "EX LIBRIS", the name and the heritage line are added later by the layout script, so the type stays sharp and correctly spelled.

## Design rules

These rules keep the art readable and printable at 3 × 4 inches.

- **Flat inks.** Solid, flat colours with clean outlines, like a woodcut or a heraldic drawing. No gradients, no soft shading, no photographic texture.
- **Limited palette.** Two or three colours plus black outlines, on a white or cream background. For example: one deep colour, one gold or yellow, and black.
- **Lines at least 1 pt** (0.35 mm) at the final printed size. Use 1.5 to 2 pt for main outlines. Avoid fine hatching.
- **Text at least 8 pt.** The layout script sets the name at about 17 pt, shrinking long names only to about 8.6 pt. The small "née" line and the motto are about 8.9 pt. The heritage line starts at about 8.6 pt and can shrink to about 5.8 pt when it is long, which is below 8 pt, so keep heritage lines short. Check any text you add yourself.
- **Gold only for accents**, such as small rules, stars or lozenges. Gold text on cream is hard to read.
- **Original art.** Draw new artwork. Do not copy museum images, other people's bookplates, flags, logos or characters from films, games or books. You can take inspiration from historical bookplates.
- **No lettering in the art.** Ask for no text, letters, numbers, signatures or watermarks.
- **Leave space around the art.** The layout script trims the white border and fits the art into the middle of the plate.
- **Portrait orientation**, about 3:4.

## Prompt

Fill in the bracketed parts. Use the motifs from your bookplate brief (Step 3).

```text
Create original bookplate artwork, portrait orientation, 3:4 ratio.

Subject: [main motif], with [smaller motifs]. These stand for [what each motif means, briefly].

Composition: [describe the arrangement, for example "a stone bridge across the lower third, fir trees and rolling hills behind, a gold sun disk above, and a small herald shield in front at the bottom, the shield plain navy blue with exactly three gold stars"]. Centre the design on one vertical axis. Keep the whole design inside the image with a clear white margin around it.

Style: medieval and heraldic, in the manner of a woodcut or heraldic bookplate. Flat solid colours, bold clean black outlines, simple shapes, no gradients, no shading, no texture. Limited palette: [colour 1], [colour 2], [gold for small accents only], and black outlines, on a plain white background. Slightly whimsical but dignified.

Line weight: every line thick enough to print clearly at 3 x 4 inches; no fine hatching or thin details.

No text: no letters, words, numbers, banners with writing, signatures, borders with lettering, or watermarks. The frame and text will be added separately. No border or frame around the image.

Original design: do not copy any existing coat of arms image, flag, logo, or artwork.
```

## Checking the result

Look at each image before using it:

- Is there any lettering, even small marks that look like letters? If so, generate again or remove it.
- Are the lines thick and clean? Thin or sketchy lines can break up in printing.
- Are the colours flat, with no gradients?
- Does each motif match the brief? Image generators sometimes change charges on a shield, such as the number of stars or the direction of a chevron. Fix errors by generating again, or redraw the part.
- Is the background plain white or near-white? The layout script turns near-white pixels white and trims the border.

Save the chosen image as PNG or JPG in your art folder, for example `my-plates/art/tamsin-calder.png`.

## Historical references

These public references show the bookplate tradition and the look to aim for. Use them for inspiration only.

1. Albrecht Dürer, bookplate of Willibald Pirckheimer (Met Museum, via Wikimedia Commons): https://commons.wikimedia.org/wiki/File:The_Book_Plate_of_Wilibald_Pirckheimer_MET_DP816448.jpg
   An early-1500s woodcut with shields, supporters and bold line. Context: https://graphicarts.princeton.edu/2017/06/05/liber-bilibaldi-pirckheimer/
2. Otto Hupp, Ex Libris Bibliothek Schloss Plathe (Wikimedia Commons): https://commons.wikimedia.org/wiki/File:Ex_Libris_Bibliothek_Schloss_Plathe.jpg
   Flat, solid colours and a clear order of shield, helm, crest and name band.
3. Seattle Art Museum Libraries, Armorial Bookplates: https://samlibraries.omeka.net/exhibits/show/exlibris/armorialbookplates
4. Seattle Art Museum Libraries, Animals and Mythical Creatures: https://samlibraries.omeka.net/exhibits/show/exlibris/animalbookplates
5. Digital Heraldry, "Otto Hupp-style bookplate": https://www.digitalheraldry.com/project/otto-hupp-style-bookplate/
6. Digital Heraldry, "Nordic bookplate": https://www.digitalheraldry.com/project/nordic-bookplate/
7. Walters Art Museum, W.88 Book of Hours, with playful marginal creatures: https://www.thedigitalwalters.org/Data/WaltersManuscripts/html/W88/
8. British Library, "Knight v Snail": https://www.bl.uk/stories/blogs/posts/knight-v-snail

More collections:
- Library of Congress, Ruthven Deane bookplate collection: https://www.loc.gov/pictures/item/2010651827/
- The Bookplate Society: https://bookplatesociety.org/

Print-size guidance:
- Minimum line thickness for stickers: https://stickymade.com/blogs/help/minimum-line-thickness
- Fonts that survive printing: https://stickymade.com/blogs/help/fonts-that-survive-printing

Next: [Step 5 and 6, the layout and print scripts](06-scripts.md).
