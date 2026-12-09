"""One sheet with every JBD Designs Christmas catalog image, grouped by category and set.

  python make_full_catalog.py "<There FIles dir>"

Writes JBD_Christmas_Catalog_All.png (full size) and JBD_Christmas_Catalog_All_small.jpg (half size) in that folder.
Each set's catalog images (<set>/<Product>/c00_*_large.png, or the 190x135 c00_*.jpg when a set has no large ones)
are shown in the order of its Catalog_Names_and_Descriptions.md, then any others alphabetically. Small sets share a
row (first fit) so the sheet stays compact.
"""
import glob, os, re, sys
from PIL import Image, ImageDraw, ImageFont

ROOT = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# category -> [(set folder, title, extra md files that give the product order)]
CATEGORIES = [
    ("Candy & Sweets", [
        ("ChristmasHandheldCanes", "Handheld Candy Canes", []),
        ("ChristmasLanternCanes", "Lantern Candy Canes", []),
        ("ChristmasLollipops", "Giant Lollipops", []),
        ("ChristmasSugarCandy", "Sugared Candy", ["Submit2There"]),
        ("ChristmasCandyStones", "Candy & Nut Stepping Stones", []),
    ]),
    # left off the sheet on request: Candy Knick Knacks (ThereCandy), all the tree sets (ChristmasTrees, Decorated,
    # Remix, TreeRibbons, TreeLights, TreeTrims, Toon*), Christmas Gnomes, Christmas Town and Christmas Stockings
    ("Snowmen, Gnomes & Plushies", [
        ("ChristmasSnowmen", "Snowmen", []),
        ("GnomeDeerRemix", "Plush Gnomes & Reindeer", []),
        ("PlushRemix", "Christmas Plushies", []),
    ]),
    ("Home & Holiday Decor", [
        ("ChristmasGifts", "Gift Packs", []),
        ("ChristmasWreaths", "Wreaths", []),
        ("StockingRemix", "Cozy Christmas Stockings", []),
        ("ChristmasSigns", "Christmas & New Year Porch Signs", []),
        ("ChristmasSignpostTrees", "Signpost Trees", []),
        ("ChristmasSantaLetter", "Santa's Lost Letters Quest", []),
        ("ChristmasToyCollectibles", "Christmas 2026 Toy Collectibles", []),
    ]),
    ("Wearables", [
        ("ChristmasSantaHats", "Santa Hats", []),
    ]),
]

TW, TH, GAP, COLS = 380, 270, 8, 12
HEAD, CAT_HEAD, TOP, MARGIN = 54, 96, 190, 24
BG, GOLD, TEXT, DIM = (16, 22, 20), (240, 200, 90), (236, 236, 230), (150, 160, 150)
F_TITLE = ImageFont.truetype("C:/Windows/Fonts/segoescb.ttf", 92)
F_SUB = ImageFont.truetype("C:/Windows/Fonts/georgia.ttf", 34)
F_CAT = ImageFont.truetype("C:/Windows/Fonts/segoescb.ttf", 60)
F_SET = ImageFont.truetype("C:/Windows/Fonts/georgiab.ttf", 34)


def product_order(folder, extra):
    names = []
    for d in [folder, folder + "_Export"] + extra:
        md = os.path.join(ROOT, d, "Catalog_Names_and_Descriptions.md")
        if os.path.exists(md):
            names += re.findall(r"^#{2,3} \d+\. (\S+)", open(md, encoding="utf-8").read(), re.M)
    return names


def set_images(folder, extra):
    ims = {}
    for p in glob.glob(os.path.join(ROOT, folder, "*", "c00_*_large.png")):
        ims[os.path.basename(os.path.dirname(p))] = p
    if not ims:
        for p in glob.glob(os.path.join(ROOT, folder, "*", "c00_*.jpg")):
            ims[os.path.basename(os.path.dirname(p))] = p
    order = [n for n in dict.fromkeys(product_order(folder, extra)) if n in ims]
    order += sorted(n for n in ims if n not in order)
    return [ims[n] for n in order]


def pack(sets):
    """First-fit sets into rows of COLS cells. Returns rows: [[(set index, first cell, count, starts set)], ...]."""
    rows = []
    for si, (_, _, ims) in enumerate(sets):
        n = len(ims)
        if n > COLS:                    # big set: whole rows, its remainder starts a row others may share
            k = 0
            while n - k > COLS:
                rows.append([(si, k, COLS, k == 0)])
                k += COLS
            rows.append([(si, k, n - k, False)])
            continue
        for r in rows:
            if COLS - sum(seg[2] for seg in r) >= n:
                r.append((si, 0, n, True))
                break
        else:
            rows.append([(si, 0, n, True)])
    return rows


def main():
    layout, total, nsets = [], 0, 0
    for cat, sets in CATEGORIES:
        sets = [(f, t, set_images(f, ex)) for f, t, ex in sets]
        sets = [s for s in sets if s[2]]
        total += sum(len(s[2]) for s in sets); nsets += len(sets)
        layout.append((cat, sets, pack(sets)))
    width = 2 * MARGIN + COLS * TW + (COLS - 1) * GAP
    height = TOP + MARGIN
    for cat, sets, rows in layout:
        height += CAT_HEAD + sum((HEAD if any(seg[3] for seg in r) else GAP) + TH for r in rows) + 30
    out = Image.new("RGB", (width, height), BG)
    d = ImageDraw.Draw(out)
    d.text((width / 2, 78), "JBD Designs - Christmas Collection", font=F_TITLE, fill=GOLD, anchor="mm")
    d.text((width / 2, 150), f"{total} items in {nsets} sets", font=F_SUB, fill=DIM, anchor="mm")
    y = TOP
    for cat, sets, rows in layout:
        d.text((MARGIN, y + CAT_HEAD / 2), cat, font=F_CAT, fill=GOLD, anchor="lm")
        tw = d.textlength(cat, font=F_CAT)
        d.line((MARGIN + tw + 30, y + CAT_HEAD / 2 + 6, width - MARGIN, y + CAT_HEAD / 2 + 6), fill=(110, 92, 44), width=3)
        y += CAT_HEAD
        for r in rows:
            head = HEAD if any(seg[3] for seg in r) else GAP
            col = 0
            for j, (si, k, n, starts) in enumerate(r):
                folder, title, ims = sets[si]
                x0 = MARGIN + col * (TW + GAP)
                if starts:
                    d.text((x0 + 4, y + head / 2), f"{title}  ({len(ims)})", font=F_SET, fill=TEXT, anchor="lm")
                if j > 0:                                   # thin gold divider between sets sharing a row
                    d.line((x0 - GAP / 2, y + 8, x0 - GAP / 2, y + head + TH), fill=(150, 120, 50), width=3)
                for i in range(n):
                    im = Image.open(ims[k + i]).convert("RGB").resize((TW, TH), Image.LANCZOS)
                    out.paste(im, (x0 + i * (TW + GAP), y + head))
                col += n
            y += head + TH
        y += 30
    out.save(os.path.join(ROOT, "JBD_Christmas_Catalog_All.png"), optimize=True)
    out.resize((width // 2, height // 2), Image.LANCZOS).save(os.path.join(ROOT, "JBD_Christmas_Catalog_All_small.jpg"), quality=90)
    for cat, sets, rows in layout:
        print(cat, "|", ", ".join(f"{t} {len(i)}" for _, t, i in sets))
    print(total, "items,", nsets, "sets ->", out.size)


if __name__ == "__main__":
    main()
