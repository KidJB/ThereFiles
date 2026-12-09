"""CCR Gear Garage - writes the reusable texture library in Textures/ (system Python).      python gtextures.py

Every picture is painted by gpaint.py, the same code the items use: original work, power-of-two sizes, ready for There.
To add one: a line in LIB. Run again, and the folders, the contact sheets and Textures/README.md are rebuilt.
"""
import math, os, sys
import numpy as np
from PIL import Image, ImageDraw

HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from gpaint import *
from gpaint_base import wood, marble, over, mix, blur
OUT = os.path.join(SET, "Textures"); N = 1024
LIB = {}


def tex(folder, name, size, fn, tiles=False, note=""): LIB.setdefault(folder, []).append((name, size, fn, tiles, note))


def plate(W, H, base, draw, ppm):
    """A label, plate or decal painted on a canvas in metres."""
    def go(h, w):
        c = Cv(None, None, W, H, base, ppm=w / W); draw(c); return c.img if c.al is None else np.concatenate([c.img, c.al[..., None]], -1)
    return go


Q = (256, 256); P = (256, 128); L = (256, 64)
# ---------------------------------------------------------------- metals as panoramas, looked up by the direction a surface faces
for n, rp, b in (("chrome", "chrome", .46), ("steel", "steel", .46), ("gunmetal", "graphite", .46), ("gold", "gold", .46), ("bronze", "bronze", .46), ("red_lacquer", "red", .46), ("black_lacquer", "black", .36), ("blue_lacquer", "blue", .46), ("yellow_lacquer", "yellow", .50), ("white_lacquer", "white", .60)):
    tex("Metallic_Finishes", f"metal_{n}", P, lambda h, w, rp=rp, b=b: env(h, w, rp, .95, b), note="studio panorama: use on region names that start with env_")
for n, kw in (("black_twill", {}), ("black_twill_fine", dict(n=48)), ("silver_twill", dict(rp="graphite", lv=.60)), ("red_twill", dict(rp="red", lv=.36)), ("blue_twill", dict(rp="blue", lv=.40)), ("gold_twill", dict(rp="gold", lv=.40))): tex("Carbon_Fiber", f"carbon_{n}", Q, lambda h, w, kw=kw: carbon(h, w, **{"n": 24, **kw}), True)
for n, f in (("smooth", lambda h, w: rubber(h, w)), ("worn", lambda h, w: rubber(h, w, .52, 9, .18)), ("floor_mat", lambda h, w: np.clip(rubber(h, w) * (1 + .55 * np.sin(grid(h, w)[0] * TAU * 24)[..., None] * .6), 0, 1))): tex("Rubber", f"rubber_{n}", Q, f, True)


def tread(h, w):
    """Rain tyre tread: V grooves and sipes."""
    f, g = grid(h, w); im = rubber(h, w, .50); v = (g * 4 + np.abs(f - .5) * 1.6) % 1; m = np.clip((.11 - np.abs(v - .5)) * 60, 0, 1) * (np.abs(f - .5) > .05); m = np.maximum(m, np.clip((.030 - np.abs(np.abs(f - .5) - .25)) * 200, 0, 1)); s = np.clip((.02 - np.abs((g * 16 + np.abs(f - .5) * 3) % 1 - .5)) * 60, 0, 1) * (np.abs(f - .5) > .30)
    over(im, im * .30, np.maximum(m, .7 * s)); return im


tex("Rubber", "rubber_tread_rain", Q, tread, True)
for n, rp, lv in (("red", "red", .50), ("black", "black", .40), ("white", "white", .70), ("blue", "blue", .50), ("yellow", "yellow", .52), ("orange", "orange", .50), ("gray", "graphite", .55)): tex("Painted_Metal", f"paint_{n}", Q, lambda h, w, rp=rp, lv=lv: painted(h, w, rp, lv, 0, .02), True)


def chipped(h, w):
    im = painted(h, w, "red", .50, 0, .03); n = fbm(h, w, (7, 7), 11, 5, True); m = np.clip((n - .655) * 60, 0, 1); e = np.clip((n - .640) * 60, 0, 1); over(im, im * .45, np.clip(e - m, 0, 1)); over(im, ramp("steel", .48 + .3 * (fbm(h, w, (20, 20), 5, 3, True) - .5)), m); return im


tex("Painted_Metal", "paint_red_chipped", Q, chipped, True)
for n, f in (("silver", lambda h, w: brushed(h, w, "alu", .60)), ("silver_vertical", lambda h, w: brushed(h, w, "alu", .60, along=0)), ("dark", lambda h, w: brushed(h, w, "graphite", .55)), ("gold", lambda h, w: brushed(h, w, "gold", .56)), ("diamond_plate", lambda h, w: diamond(h, w, 8)), ("diamond_plate_black", lambda h, w: diamond(h, w, 8, "graphite", .42))): tex("Brushed_Aluminum", f"aluminum_{n}", Q, f, True)


def ribbed(h, w):
    f, g = grid(h, w); return ramp("alu", .50 + .34 * np.sin(g * TAU * 12) + .06 * (vnoise(h, w, (h // 3, 6), 3, True) - .5))


tex("Brushed_Aluminum", "aluminum_cooling_fins", Q, ribbed, True)
for n, rp, lv in (("black", "black", .46), ("red", "red", .48), ("gray", "graphite", .60), ("yellow", "yellow", .50)): tex("Plastic", f"plastic_{n}", Q, lambda h, w, rp=rp, lv=lv: plastic(h, w, rp, lv), True)
for n, rp, lv in (("black", "black", .46), ("brown", "leather", .56), ("red", "red", .40), ("tan", "walnut", .72)): tex("Leather", f"leather_{n}", Q, lambda h, w, rp=rp, lv=lv: leather(h, w, rp, lv), True)


def quilt(h, w):
    f, g = grid(h, w); im = leather(h, w, "black", .50); u, v = (f * 4 + g * 4) % 1, (f * 4 - g * 4) % 1; d = np.minimum(.5 - np.abs(u - .5), .5 - np.abs(v - .5)); im = np.clip(im * (.35 + .95 * np.clip(d * 3.2, 0, 1) ** .5)[..., None], 0, 1); t = np.clip((.030 - d) * 60, 0, 1) * (((f * 40) % 1) < .6); over(im, ramp("red", np.full((h, w), .62)), t); return im


tex("Leather", "leather_quilted_red_stitch", Q, quilt, True)
for n, rp, lv in (("black", "black", .52), ("red", "red", .50), ("blue", "blue", .52), ("gray", "graphite", .62), ("white", "white", .62)): tex("Fabric", f"fabric_{n}", Q, lambda h, w, rp=rp, lv=lv: fabric(h, w, rp, lv), True)


def embroid(mark, rp, base, W, H):
    def d(c):
        c.stitch([(.012, .012), (W - .012, .012), (W - .012, H - .012), (.012, H - .012)], .008, .0022, rp, .8, True); c.logo(W / 2, H / 2, W * .80, H * .72, "stitch", rp, .80, mark=mark)
    return plate(W, H, lambda h, w: fabric(h, w, base, .50, 96), d, 1)


for n, a in (("ccr_white_on_black", ("ccr", "white", "black", .2, .1)), ("ccr_gold_on_black", ("ccr", "gold", "black", .2, .1)), ("gear_garage_white_on_red", ("name", "white", "red", .24, .06)), ("ccr_badge_white_on_blue", ("badge", "white", "blue", .2, .2))): tex("Embroidery", f"embroidery_{n}", {.5: P, .25: L, 1: Q}.get(a[4] / a[3], L if a[4] / a[3] < .3 else P), embroid(*a))


def stripes(bands, base, slant=0.0):
    def go(h, w):
        f, g = grid(h, w); im = painted(h, w, base, .50 if base != "white" else .72, 0, .01); x = f + slant * (g - .5)
        for a, b, rp, lv in bands: over(im, ramp(rp, np.full((h, w), lv)), np.clip(np.minimum(x - a, b - x) * w * .7 + .5, 0, 1))
        return im
    return go


tex("Racing_Stripes", "stripes_twin_white_on_red", Q, stripes([(.30, .46, "white", .85), (.54, .70, "white", .85)], "red"), True); tex("Racing_Stripes", "stripes_twin_white_on_blue", Q, stripes([(.30, .46, "white", .85), (.54, .70, "white", .85)], "blue"), True)
tex("Racing_Stripes", "stripes_thick_thin_red_on_black", Q, stripes([(.24, .56, "red", .52), (.62, .67, "red", .52), (.71, .73, "white", .8)], "black"), True); tex("Racing_Stripes", "stripes_slant_white_black_on_red", Q, stripes([(.28, .52, "white", .86), (.56, .62, "black", .30)], "red", .45)); tex("Racing_Stripes", "stripes_checker_band", P, lambda h, w: checker(h, w, 8, 4), True)
tex("Racing_Stripes", "stripes_gold_pinstripe_on_black", Q, stripes([(.40, .415, "gold", .66), (.44, .56, "gold", .56), (.585, .60, "gold", .66)], "black"), True)


def label(W, H, bg, lv, head, lines, ink="black", il=.12, icon=None, logo=True):
    def d(c):
        c.fill(c.frame(.005, .005, W - .005, H - .005, .0025, .006), ink, il); x = W * .62 if icon else W / 2; mw = W * .62 if icon else W * .86; c.text(head, x, H * .80, H * .145, ink, il, fnt="heavy", maxw=mw)
        for i, t in enumerate(lines): c.text(t, x, H * (.60 - .135 * i), H * .082, ink, il, fnt="din", maxw=mw)
        if icon: icon(c, W * .16, H * .54, H * .50)
        if logo: c.fill(c.rect(.0075, .0075, W - .0075, H * .22), "black", .25); c.logo(W / 2, H * .125, W * .5, H * .13, "decal", "white", .95, mark="name")
    return plate(W, H, lambda h, w: ramp(bg, np.full((h, w), lv)), d, 1)


ink = lambda fn, rp, lv: lambda c, x, z, s: c.fill(fn(c, x, z, s), rp, lv)
tex("Product_Labels", "label_race_fuel", P, label(.2, .1, "red", .50, "RACE FUEL", ["HIGH OCTANE BLEND", "20 L  /  5.3 GAL", "TRACK USE ONLY"], "white", .95, ink(ic_flame, "white", .95))); tex("Product_Labels", "label_motor_oil", P, label(.2, .1, "white", .80, "MOTOR OIL", ["HIGH TEMP RACE BLEND", "SAE 20W-50", "FULLY SYNTHETIC"], "black", .20, ink(ic_drop, "red", .5)))
tex("Product_Labels", "label_piston_kit", P, label(.2, .1, "blue", .50, "PISTON KIT", ["FORGED RACE SET", "8 PIECES", "READY TO FIT"], "white", .95, ink(ic_piston, "white", .95))); tex("Product_Labels", "label_wrench_set", P, label(.2, .1, "graphite", .45, "WRENCH SET", ["8 TO 24 MM", "POLISHED STEEL", "LIFETIME SHINE"], "white", .95, ink(ic_wrenches, "yellow", .55)))


def numplate(t, bg, lv, ink_, il, round_=False):
    def d(c):
        if round_: c.fill(c.disc(.1, .1, .092), bg, lv); c.fill(c.ring(.1, .1, .086, .006), ink_, il); c.text(t, .1, .106, .088, ink_, il, fnt="race", maxw=.13); c.logo(.1, .040, .07, .016, "decal", ink_, il, mark="ccr")
        else: c.fill(c.frame(.004, .004, .196, .096, .003, .01), ink_, il); c.text(t, .1, .050, .050, ink_, il, fnt="dinsc", maxw=.165, spacing=.06); c.logo(.1, .086, .06, .011, "decal", ink_, il, mark="name"); c.text("CAR CLUB RACING", .1, .0135, .0075, ink_, il, fnt="din", spacing=.12); [c.bolt(x, .086, .0035, "phillips") for x in (.02, .18)]
    return plate(.2, .2 if round_ else .1, (lambda h, w: painted(h, w, "red", .5, 0, .01)) if round_ else (lambda h, w: ramp(bg, np.full((h, w), lv))), d, 1)


for t in ("01", "07", "10"): tex("Number_Plates", f"number_roundel_{t}", Q, numplate(t, "white", .86, "black", .2, True))
tex("Number_Plates", "plate_gear_01", P, numplate("CCR 001", "white", .84, "blue", .35)); tex("Number_Plates", "plate_black_gold", P, numplate("FAST 1", "black", .30, "gold", .66)); tex("Number_Plates", "plate_yellow", P, numplate("PIT BOSS", "yellow", .56, "black", .15))


def warn(head, lines, icon):
    def d(c):
        c.fill(c.frame(.004, .004, .196, .096, .0025, .006), "black", .15); c.fill(c.rect(.0065, .070, .1935, .0935), "black", .2); c.text(head, .1, .0815, .017, "yellow", .6, fnt="heavy", spacing=.08, maxw=.17)
        if icon == "flame": flammable(c, .040, .037, .054)
        else: c.fill(c.poly([(.012, .012), (.068, .012), (.040, .062)]), "black", .15); c.fill(c.poly([(.0185, .0160), (.0615, .0160), (.040, .0545)]), "yellow", .6); c.fill(c.poly([(.0375, .045), (.0425, .045), (.0415, .029), (.0385, .029)]) if icon == "!" else c.poly([(.043, .048), (.032, .032), (.039, .032), (.036, .020), (.048, .036), (.041, .036)]), "black", .15); icon == "!" and c.fill(c.disc(.040, .0225, .0028), "black", .15)
        for i, t in enumerate(lines): c.text(t, .130, .054 - .0155 * i, .0105, "black", .15, fnt="din", maxw=.115)
    return plate(.2, .1, lambda h, w: ramp("yellow", np.full((h, w), .56)), d, 1)


tex("Warning_Labels", "warning_flammable", P, warn("DANGER", ["FLAMMABLE", "NO SPARKS", "NO SMOKING"], "flame")); tex("Warning_Labels", "warning_hot_surface", P, warn("CAUTION", ["HOT SURFACE", "LET IT COOL", "THEN TOUCH"], "!")); tex("Warning_Labels", "warning_high_voltage", P, warn("HIGH VOLTAGE", ["DO NOT OPEN", "PIT CREW ONLY"], "bolt")); tex("Warning_Labels", "warning_slippery", P, warn("CAUTION", ["SLIPPERY", "WHEN SPILLED", "WIPE IT UP"], "!"))
tex("Warning_Labels", "warning_stripes", Q, lambda h, w: hazard(h, w, 4), True); tex("Warning_Labels", "warning_stripes_red_white", Q, lambda h, w: hazard(h, w, 4, ("red", .50), ("white", .80)), True)


def concrete(h, w):
    n = fbm(h, w, (6, 6), 3, 5, True); m = vnoise(h, w, (h // 4, w // 4), 8, True); return ramp("concrete", .42 + .34 * (n - .5) + .10 * (m - .5))


def peg(h, w):
    im = painted(h, w, "graphite", .50, 0, .01); f, g = grid(h, w); d = np.hypot((f * 8) % 1 - .5, (g * 8) % 1 - .5); over(im, im * .18, np.clip((.15 - d) * 18, 0, 1)); over(im, np.clip(im * 1.6, 0, 1), np.clip((.19 - d) * 18, 0, 1) * np.clip((d - .15) * 18, 0, 1) * (((g * 8) % 1) > .5) * .7); return im


def gaugetex(h, w): c = Cv(None, None, .2, .2, lambda h, w: brushed(h, w, "graphite", .40), ppm=w / .2); gauge(c, .1, .1, .088, "PSI"); return c.img
def laurel(h, w): c = Cv(None, None, .2, .2, lambda h, w: painted(h, w, "black", .34, 0, .01), ppm=w / .2); c.up(ic_laurel(c, .1, .1, .18), "gold", .60, .002); c.up(ic_star(c, .1, .155, .035), "gold", .66, .002); c.logo(.1, .095, .085, .04, "decal", "gold", .72, mark="ccr"); return c.img
def neon(h, w):
    c = Cv(None, None, .2, .1, lambda h, w: ramp("black", np.full((h, w), .16)), ppm=w / .2); m = np.maximum(c.line([(.02, .03), (.18, .03)], .006), c.line([(.02, .07), (.18, .07)], .006)); g = blur(m, .010 * c.p); c.img[:] = np.clip(c.img + g[..., None] * np.array((1, .15, .55)) * 1.3, 0, 1); c.fill(m, "magenta", .80); return c.img


tex("Decorative_Details", "garage_concrete", Q, concrete, True); tex("Decorative_Details", "garage_pegboard", Q, peg, True); tex("Decorative_Details", "checkered_flag", Q, lambda h, w: checker(h, w, 8, 8), True); tex("Decorative_Details", "pressure_gauge", Q, gaugetex); tex("Decorative_Details", "gold_laurel_ccr", Q, laurel); tex("Decorative_Details", "neon_tube_pink", P, neon); tex("Decorative_Details", "walnut_wood", Q, lambda h, w: wood(h, w, "walnut", 3))
DECAL = [("ccr", "ccr_wordmark", P), ("stack", "ccr_gear_garage_stacked", P), ("wide", "ccr_gear_garage_wide", P), ("badge", "ccr_gear_garage_badge", Q), ("name", "gear_garage", L)]
FIN = (("carbon", lambda h, w: carbon(h, w, 32), "decal", "white"), ("red_paint", lambda h, w: painted(h, w, "red", .5, 0, .01), "decal", "white"), ("steel_engraved", lambda h, w: brushed(h, w, "alu", .62), "engrave", "black"), ("black_gold_raised", lambda h, w: painted(h, w, "black", .34, 0, .01), "up", "gold"))


def decals():
    """The marks as pictures There can use: see-through PNGs in power-of-two sizes, and on four finishes."""
    out = []
    for k, fn, (w, h) in DECAL:
        for mono in ("", "_mono"):
            im = Image.open(os.path.join(BRAND, "Logos", fn + mono + ".png")).convert("RGBA"); im = im.crop(im.getchannel("A").getbbox()); e = min((w - 8) / im.width, (h - 8) / im.height); q = im.resize((int(im.width * e), int(im.height * e)), Image.LANCZOS); c = Image.new("RGBA", (w, h), (0, 0, 0, 0) if not mono else (255, 255, 255, 0)); c.paste(q, ((w - q.width) // 2, (h - q.height) // 2)); out.append((f"decal_{fn}{mono}", c, False, "see-through"))
    for n, base, fin, rp in FIN:
        c = Cv(None, None, .2, .1, base, ppm=N / .2); c.logo(.1, .05, .17, .075, fin, rp, .92 if rp == "white" else .62, mark="stack" if fin != "engrave" else "ccr"); out.append((f"decal_ccr_on_{n}", Image.fromarray((np.clip(c.img, 0, 1) * 255).astype(np.uint8)).resize(P, Image.LANCZOS), False, ""))
    return out


def seam(a):
    """How far opposite edges are apart, compared with neighbouring rows inside the picture: about 1 = no visible seam."""
    a = np.asarray(a.convert("RGB"), np.float32); j = lambda p, q: np.abs(p - q).mean(); v = np.mean([j(a[i], a[i + 1]) for i in range(0, a.shape[0] - 1)]) + .5; h = np.mean([j(a[:, i], a[:, i + 1]) for i in range(0, a.shape[1] - 1)]) + .5; mv = max(j(a[i], a[i + 1]) for i in range(a.shape[0] - 1)) + .5; mh = max(j(a[:, i], a[:, i + 1]) for i in range(a.shape[1] - 1)) + .5; return max(j(a[0], a[-1]) / mv, j(a[:, 0], a[:, -1]) / mh)


if __name__ == "__main__":
    F = {"CCR_Logos_and_Decals": decals()}; bad = []
    for fo, L_ in LIB.items():
        F[fo] = []
        for n, (w, h), fn, tl, note in L_:
            a = np.clip(fn(int(N * h / w), N), 0, 1); im = Image.fromarray((a * 255 + .5).astype(np.uint8)).resize((w, h), Image.LANCZOS); F[fo].append((n, im, tl, note))
            if tl and seam(im) > 1.25: bad.append((n, round(seam(im), 2)))
    md = ["# Texture library", "", "Original textures for CCR Gear Garage items, painted by `tools/gpaint.py`. No pictures from other creators are used.", "", "- All are PNG with power-of-two sides, as There needs.", "- \"Repeats\" means it can be laid edge to edge without a seam.", "- There shows no shine of its own, so the light is painted in. The pictures in `Metallic_Finishes` are small studio reflections: the part a surface shows depends on the direction it faces.", "- A Shop Config 3C item may use 98,304 texture pixels in all, so place small pieces of these together in one 256 x 256 picture instead of using them whole.", "- `python tools/gtextures.py` rebuilds everything here. New textures are one line each in that file.", "", "| Folder | File | Size | Repeats | Note |", "|---|---|---|---|---|"]
    from glabel import font, INK, PAPER, DIM
    T, C = 190, 8; rows = sum(1 + (len(v) + C - 1) // C for v in F.values()); W = C * (T + 14) + 14; im = Image.new("RGB", (W, 20 + sum(44 + ((len(v) + C - 1) // C) * (T + 34) for v in F.values())), INK); d = ImageDraw.Draw(im); y = 14
    for fo, L_ in F.items():
        os.makedirs(os.path.join(OUT, fo), exist_ok=True); d.text((14, y + 4), fo.replace("_", " "), font=font(26), fill=PAPER); y += 44
        for i, (n, q, tl, note) in enumerate(L_):
            q.save(os.path.join(OUT, fo, n + ".png"), optimize=True); x, yy = 14 + (i % C) * (T + 14), y + (i // C) * (T + 34); t = Image.new("RGB", (T, T), (70, 74, 84)); e = T / max(q.size); r = q.resize((int(q.width * e), int(q.height * e)), Image.LANCZOS).convert("RGBA"); t.paste(r, ((T - r.width) // 2, (T - r.height) // 2), r); im.paste(t, (x, yy)); s = n.split("_", 1)[1].replace("_", " "); f = font(15, "Regular")
            while f.getlength(s) > T: s = s[:-1]
            d.text((x, yy + T + 4), s, font=f, fill=DIM); md.append(f"| {fo} | {n}.png | {q.width} x {q.height} | {'yes' if tl else ''} | {note} |")
        y += ((len(L_) + C - 1) // C) * (T + 34)
    im.save(os.path.join(OUT, "texture_library.png"), optimize=True); open(os.path.join(OUT, "README.md"), "w", encoding="utf-8", newline="\n").write("\n".join(md) + "\n"); print(sum(len(v) for v in F.values()), "textures in", len(F), "folders; seams to look at:", bad)
