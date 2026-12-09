"""CCR-031 Cross Country Racers Trophy (one-off): the flame-style CCR emblem with real depth, riding on five glowing flames over a gold disc, on a two-tier black base with the CROSS COUNTRY RACERS wordmark and a gold plaque engraved with the winner's name.

The name comes from run.py --name "Speedy Joe" (each name is its own copy in <item>/Named/<Name>); the plain copy reads YOUR NAME HERE.
This is the only item that uses the Cross Country Racers marks (CCR_Branding/Cross_Country_Racers); everything else is CCR Gear Garage."""
import json, os
from items.common import *
import items as _items

PLACE = "table"
SHOT = dict(az=-24, el=10)
CLOSE = (-8, 6, .42, (0, -.12, .10))
LAYOUT = dict(tex=[
    tex("XCRTrophy", (256, 128), reg=dict(lower=(0, 0, 256, 32), plaque=(0, 34, 128, 98), env_gold=(130, 34, 256, 48), env_black=(130, 50, 256, 64), edge=(130, 66, 256, 80), env_chrome=(130, 82, 256, 96))),
    tex("XCRFlame", (128, 128), "glow", reg=dict(flame=(0, 0, 128, 128))),
    tex("XCREmblem", (256, 128), "cutout", reg=dict(emblem=(0, 0, 256, 64), emblemback=(0, 64, 256, 128)))])
XCR = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), "CCR_Branding", "Cross_Country_Racers")
LOGO, WORD, OUTL = (os.path.join(XCR, f) for f in ("ccr_flame_logo_from_wordmark.png", "cross_country_racers_wordmark.png", "ccr_flame_logo_outline.json"))
EW = .46                                                                      # emblem width (its height follows the logo)
ZD = .15                                                                      # top of the gold disc, where the flames start
ZE = ZD + .185                                                                # emblem centre
EY0, EY1 = -.050, -.018                                                       # emblem front and back
# flames: x, y, turn, height, width, sway
FLAMES = [(0, 0, 0, .40, .16, .022), (.085, .014, 26, .29, .12, .040), (-.085, .014, -26, .29, .12, -.040), (.150, .030, 48, .24, .10, .065), (-.150, .030, -48, .24, .10, -.065)]


def name():
    return (_items.plaque_name() or "YOUR NAME HERE").upper()


def flame(h, w, sway, k):
    """A flame tongue in (x, z): wide low down, swelling, then curling to a point."""
    L, R_ = [], []
    for i in range(k + 1):
        t = i / k; hw = w / 2 * (1 - t) ** .75 * (1 + .35 * math.sin(math.pi * t)); xc = sway * math.sin(math.pi * t * .85) * t ** .5
        L.append((xc - hw, h * t)); R_.append((xc + hw, h * t))
    return L[:-1] + [L[-1]] + R_[-2::-1]


def paste(c, path, x, z, w):
    """An RGBA picture laid on the canvas, w metres wide, centred on (x, z)."""
    from PIL import Image
    im = Image.open(path).convert("RGBA"); pw = max(4, int(w * c.p)); ph = max(2, int(pw * im.height / im.width))
    arr = np.asarray(im.resize((pw, ph), Image.LANCZOS), np.float32) / 255; cx, cz = int(x * c.p), int((c.H - z) * c.p)
    y0, x0 = cz - ph // 2, cx - pw // 2; ys, xs = slice(max(0, y0), min(c.h, y0 + ph)), slice(max(0, x0), min(c.w, x0 + pw))
    sub = arr[ys.start - y0: ys.stop - y0, xs.start - x0: xs.stop - x0]; al = sub[..., 3:4]
    c.img[ys, xs] = sub[..., :3] * al + c.img[ys, xs] * (1 - al)


def paint(A):
    from PIL import Image as _I
    global Image; Image = _I
    a, g, e = A
    fill_std(A, dict(env_gold=("env", "gold", .75, .64), env_black=("env", "black", 1, .34), env_chrome=("env", "chrome"), edge=("painted", "red", .26, .10)))
    # the lower tier: CROSS COUNTRY RACERS between gold lines, front and back
    c = Cv(a, "lower", .42, .05, lambda h, w: painted(h, w, "black", .16, .05, .01))
    for z in (.006, .044): c.fill(c.rect(-1, z - .0015, 9, z + .0015), "gold", .72)
    paste(c, WORD, .21, .025, .392); c.done()
    # the plaque: the name, as large as fits
    c = Cv(a, "plaque", .26, .060, lambda h, w: brushed(h, w, "gold", .64)); c.down(c.frame(.003, .003, .257, .057, .0012, .003), .6, .0012)
    c.text("AWARDED TO", .13, .049, .0062, "black", .12, "engrave", fnt="din", spacing=.35)
    c.text(name(), .13, .030, .0150, "black", .10, "engrave", fnt="race", spacing=.06, maxw=.236)
    c.text("CROSS COUNTRY RACERS  CHAMPION", .13, .011, .0055, "black", .12, "engrave", fnt="din", spacing=.2, maxw=.236); c.done()
    # flames: red at the root to yellow at the tip, with lighter licks like the lettering
    c = Cv(g, "flame", .16, .40, None); t = np.clip(c.Z / c.H, 0, 1)[..., None]
    k0, k1, k2 = (np.array(v, np.float32) / 255 for v in ((214, 26, 14), (250, 112, 12), (255, 222, 44)))
    col = np.where(t < .45, k0 + (k1 - k0) * (t / .45), k1 + (k2 - k1) * ((t - .45) / .55))
    lick = (np.sin(c.X * 70 + c.Z * 22 + 2.5 * np.sin(c.Z * 16)) > .55)[..., None]
    c.img[:] = np.clip(np.where(lick, col * 1.18 + .06, col), 0, 1); c.done()
    # the emblem: the logo cut out, and a dark metal back with the same outline
    im = Image.open(LOGO).convert("RGBA")
    for reg, back in (("emblem", False), ("emblemback", True)):
        h, w = e.dim(reg); arr = np.asarray(im.resize((w, h), Image.LANCZOS), np.float32) / 255
        rgb = arr[..., :3] if not back else np.ones((h, w, 3), np.float32) * np.array([.30, .06, .04], np.float32) * (.8 + .2 * np.asarray(im.convert("L").resize((w, h)), np.float32)[..., None] / 255)
        e.put(reg, rgb.astype(np.float32)); ys, xs = e.box(reg); e.a[ys, xs, 3] = (arr[..., 3] > .5).astype(np.float32)


def build(m):
    d = m.lod
    # base
    m.box((-.21, -.14, 0), (.21, .14, .05), "env_black", regs=dict(y="lower", Y="lower"), bevel=m.q(.006, 0, 0), skip="z")
    m.box((-.17, -.11, .05), (.17, .11, .13), "env_black", bevel=m.q(.006, 0, 0), skip="z")
    if d < 2: m.box((-.13, -.116, .062), (.13, -.110, .122), "env_gold", regs=dict(y="plaque"), skip="Y")
    if d < 2: cyl(m, (0, 0, .13), (0, 0, ZD), .10, m.q(14, 10), "env_gold", "env_gold", "b")
    # flames
    k = m.q(7, 5, 3)
    for x, y, turn, h, w, sway in (FLAMES if d < 2 else FLAMES[:3]):
        with m.at(T(x, y, ZD - .004) @ R(turn, 'Z')): m.prism(flame(h, w, sway, k), -.010, .010, "flame", angle=35, ao=False)
    # the emblem: cut-out faces front and back, with real sides traced from the logo
    O = json.load(open(OUTL)); Wp, Hp = O["size"]; EH = EW * Hp / Wp; x0, x1, z0, z1 = -EW / 2, EW / 2, ZE - EH / 2, ZE + EH / 2
    quad(m, [(x0, EY0, z0), (x1, EY0, z0), (x1, EY0, z1), (x0, EY0, z1)], "emblem", orient=FR)
    quad(m, [(x0, EY1, z0), (x1, EY1, z0), (x1, EY1, z1), (x0, EY1, z1)], "emblemback", orient=BK)
    if d < 2:
        for ring in O["lod0" if d == 0 else "lod1"]:
            P = [(x0 + u * EW, z1 - v * EH) for u, v in ring]
            m.prism(P, EY0 + .0005, EY1 - .0005, "edge", front=False, back=False, angle=40)
    m.col_box((-.21, -.14, 0), (.21, .14, .13)); m.col_box((-EW / 2, -.06, .13), (EW / 2, .06, ZD + .40))
