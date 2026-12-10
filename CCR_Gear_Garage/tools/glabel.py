"""CCR Gear Garage - lettering on the pictures from gcatalog.py (system Python: Pillow).

  python glabel.py <key,key|all>

Per item, in its folder: c00_<key>.jpg (190 x 135, There's catalog size) and c00_<key>_large.png (760 x 540).
In Previews/: <ID>_<Name>.png, a sheet with every side and the facts, and Views/<ID>/ with the single pictures.
overview(): Previews/CCR_Gear_Garage_Collection.png, all items in one picture.
"""
import json, os, sys
from PIL import Image, ImageDraw, ImageFilter, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__)); SET = os.path.dirname(HERE); sys.path.insert(0, HERE)
import items
from items.info import INFO
RAW, PREV, LOGO = os.path.join(HERE, "_raw"), os.path.join(SET, "Previews"), os.path.join(SET, "CCR_Branding", "Logos")
RAR = {"Common": (158, 170, 190), "Uncommon": (60, 200, 90), "Rare": (50, 130, 255), "Epic": (170, 80, 255), "Legendary": (255, 160, 30), "Limited Edition": (235, 30, 36)}
INK, PAPER, DIM = (16, 17, 21), (246, 247, 249), (158, 164, 176)


def font(n, v="Bold"):
    f = ImageFont.truetype("C:/Windows/Fonts/bahnschrift.ttf", int(n)); f.set_variation_by_name(v); return f


def title(key): return INFO[key]["name"].replace("JBD Designs ", "").replace("CCR ", "", 1)


def fitfont(t, w, n, v="Bold"):
    while font(n, v).getlength(t) > w: n -= 1
    return font(n, v)


XCR = os.path.join(SET, "CCR_Branding", "Cross_Country_Racers")
CORNER = {"xcrtrophy": (LOGO, "ccr_wordmark"), "xcrceremony": (LOGO, "ccr_wordmark"), "xcrwinner": (LOGO, "ccr_wordmark")}   # the Cross Country Racers trophies say only CCR in the corner, not CCR Gear Garage


def corner(key):
    return CORNER.get(key, (LOGO, "ccr_gear_garage_stacked"))


def logo(im, name, x, y, w=None, h=None, anchor="lt", folder=LOGO):
    q = Image.open(os.path.join(folder, name + ".png")); k = min((w or 1e9) / q.width, (h or 1e9) / q.height); q = q.resize((int(q.width * k), int(q.height * k)), Image.LANCZOS); x -= {"l": 0, "m": q.width // 2, "r": q.width}[anchor[0]]; y -= {"t": 0, "m": q.height // 2, "b": q.height}[anchor[1]]; im.paste(q, (int(x), int(y)), q); return q.size


def slash(d, x, y, w, h, col, k=.35): d.polygon([(x + h * k, y), (x + w, y), (x + w - h * k, y + h), (x, y + h)], fill=col)


def catalog(key):
    """Catalog image: big and simple, because it is shown 190 pixels wide."""
    _, n, _, s, rar, _ = items.BY[key]; im = Image.open(os.path.join(RAW, key + "_hero.png")).convert("RGB"); W, H = im.size; g = Image.new("L", (1, H), 0); [g.putpixel((0, y), int(235 * max(0, min(1, (y - H * .70) / (H * .16))))) for y in range(H)]; im.paste(Image.new("RGB", (W, H), INK), (0, 0), g.resize((W, H))); d = ImageDraw.Draw(im)
    d.rectangle([0, H - 26, W, H], fill=RAR[rar]); t = (items.plaque_name() or title(key)).upper(); f = fitfont(t, W - 90, 150, "Bold SemiCondensed"); d.text((W / 2, H - 128), t, font=f, fill=PAPER, anchor="mm"); logo(im, corner(key)[1], 36, 34, w=350, folder=corner(key)[0])   # an engraved copy shows the winner's name as its title
    folder = items.folder(SET, key); im.resize((760, 540), Image.LANCZOS).save(os.path.join(folder, f"c00_{key}_large.png"), optimize=True); im.resize((190, 135), Image.LANCZOS).filter(ImageFilter.UnsharpMask(.6, 60, 1)).save(os.path.join(folder, f"c00_{key}.jpg"), quality=95, subsampling=0)


def wraptext(d, t, x, y, w, f, fill, lead):
    L = ""
    for word in t.split():
        if f.getlength(L + " " + word) > w: d.text((x, y), L, font=f, fill=fill); y += lead; L = word
        else: L = (L + " " + word).strip()
    d.text((x, y), L, font=f, fill=fill); return y + lead


def sheet(key):
    _, n, name, s, rar, cat = items.BY[key]; I = INFO[key]; sp = json.load(open(os.path.join(items.folder(SET, key), "specs.json"))); col = RAR[rar]; W, H = 2000, 1390; im = Image.new("RGB", (W, H), INK); d = ImageDraw.Draw(im)
    im.paste(Image.open(os.path.join(RAW, key + "_hero.png")).convert("RGB").resize((1267, 900), Image.LANCZOS), (0, 0)); logo(im, corner(key)[1], 34, 34, w=250, folder=corner(key)[0]); x, w = 1317, 640
    slash(d, x, 44, 300 if len(rar) > 9 else 220, 46, col); d.text((x + (300 if len(rar) > 9 else 220) / 2, 68), rar.upper(), font=font(27), fill=INK if rar in ("Common", "Uncommon", "Legendary") else PAPER, anchor="mm"); d.text((x + w, 68), items.item_id(key), font=font(34), fill=DIM, anchor="rm")
    t = title(key); f = fitfont(t, w, 66); d.text((x, 128), t, font=f, fill=PAPER); y = 128 + f.size + 26; d.text((x, y), f"Series {s}: {items.SERIES[s]}   |   {cat}", font=fitfont(f"Series {s}: {items.SERIES[s]}   |   {cat}", w, 27, "SemiBold"), fill=col); y = wraptext(d, I["desc"], x, y + 56, w, font(28, "Regular"), PAPER, 39) + 20
    for h, v in (("HOW TO EARN IT", I["earn"]), ("BRANDING", I["brand"]), ("WHY THIS RARITY", I["show"]), ("SIZE AND THERE CLASS", f"{sp['size'][0] * 100:.0f} x {sp['size'][1] * 100:.0f} x {sp['size'][2] * 100:.0f} cm (wide, deep, high). Shop Config 3C. {sp['tris'][0]} / {sp['tris'][1]} / {sp['tris'][2]} triangles, {sp['pixels']:,} texture pixels.")): d.text((x, y), h, font=font(21), fill=DIM); y = wraptext(d, v, x, y + 28, w, font(25, "Regular"), PAPER, 33) + 16
    for i, (nm, lb) in enumerate((("front", "FRONT"), ("side", "SIDE"), ("rear", "REAR"), ("close", "CLOSE-UP"))): q = Image.open(os.path.join(RAW, f"{key}_{nm}.png")).convert("RGB").resize((476, 476), Image.LANCZOS); px = 20 + i * 495; im.paste(q, (px, 900 + 14)); d.text((px + 14, 900 + 24), lb, font=font(24), fill=(60, 63, 72) if nm != "close" else PAPER, stroke_width=0 if nm != "close" else 3, stroke_fill=INK)
    d.rectangle([0, H - 8, W, H], fill=col); os.makedirs(PREV, exist_ok=True); im.save(os.path.join(PREV, f"{items.item_id(key)}_{name}.png"), optimize=True); v = os.path.join(PREV, "Views", f"{items.item_id(key)}_{name}"); os.makedirs(v, exist_ok=True)
    for a, b in (("hero", "product"), ("front", "front"), ("side", "side"), ("rear", "rear"), ("close", "close_up")): Image.open(os.path.join(RAW, f"{key}_{a}.png")).convert("RGB").save(os.path.join(v, b + ".jpg"), quality=93)


def overview(keys=None, name="CCR_Gear_Garage_Collection", head="THE COLLECTION", group=None):
    """Everything at a glance: the group picture if there is one, then a card per item in ID order."""
    keys = keys or [r[0] for r in items.ITEMS if os.path.exists(os.path.join(RAW, r[0] + "_hero.png"))]; C = 5; cw, ch = 470, 334 + 92; W = C * (cw + 20) + 20; gp = os.path.join(RAW, f"group_{group}.png") if group else None; gh = int(W * 9 / 16) if gp and os.path.exists(gp) else 0; top = gh or 190; R = (len(keys) + C - 1) // C; H = top + 24 + R * (ch + 20) + 60; im = Image.new("RGB", (W, H), INK); d = ImageDraw.Draw(im)
    if gh:
        im.paste(Image.open(gp).convert("RGB").resize((W, gh), Image.LANCZOS), (0, 0)); logo(im, "ccr_gear_garage_wide", 40, 36, h=130); d.text((W - 44, 100), head, font=font(62), fill=PAPER, anchor="rm", stroke_width=2, stroke_fill=INK)
    else: logo(im, "ccr_gear_garage_wide", 30, 36, h=120); d.text((W - 34, 96), head, font=font(58), fill=PAPER, anchor="rm")
    for i, k in enumerate(keys):
        _, n, _, s, rar, _ = items.BY[k]; x, y = 20 + (i % C) * (cw + 20), top + 24 + (i // C) * (ch + 20); q = Image.open(os.path.join(RAW, k + "_hero.png")).convert("RGB").resize((cw, 334), Image.LANCZOS); im.paste(q, (x, y)); d.rectangle([x, y + 334, x + cw, y + ch], fill=(34, 36, 43)); d.rectangle([x, y + 334, x + cw, y + 340], fill=RAR[rar])
        d.text((x + 16, y + 366), title(k), font=fitfont(title(k), cw - 130, 30), fill=PAPER, anchor="lm"); d.text((x + cw - 14, y + 366), items.item_id(k), font=font(22), fill=DIM, anchor="rm"); d.text((x + 16, y + 400), f"{rar}  |  {items.SERIES[s]}", font=font(22, "SemiBold"), fill=RAR[rar], anchor="lm")
    im.save(os.path.join(PREV, name + ".png"), optimize=True); print("overview", name, im.size)


if __name__ == "__main__":
    for k in items.pick(sys.argv[1]):
        I = INFO[k]; assert len(I["name"]) <= 39 and len(I["desc"]) <= 200, (k, len(I["name"]), len(I["desc"])); have = [os.path.exists(os.path.join(RAW, f"{k}_{s}.png")) for s in ("hero", "front", "side", "rear", "close")]
        if have[0]: catalog(k)
        if all(have): sheet(k)
        print("LABEL", k, have)
