"""CCR-032 Cross Country Racers Ceremony Trophy (one-off, giant): the presentation-size version of CCR-031. It stands on the floor at about 2.9 m, taller than an avatar:
a three-tier black and gold base, a gold fire bowl of glowing embers, five tall flames, the flame-style CCR emblem, and a large gold plaque reading CCR CHAMPION.

run.py xcrceremony --name "..." engraves a different name in place of CCR CHAMPION (its own copy in <item>/Named/<Name>).
Like CCR-031 it uses the Cross Country Racers marks (CCR_Branding/Cross_Country_Racers); nothing else in the collection does."""
import json
from items.common import *
import items as _items
from items.xcrtrophy import flame, paste, LOGO, WORD, OUTL

PLACE = "floor"
SHOT = dict(az=-24, el=10)
K = 2.25                                                                      # the whole trophy is built at this scale
CLOSE = (-8, 6, .62, (0, -.20 * K, .23 * K))                                 # distance is a share of the trophy's size; the aim point is in metres
LAYOUT = dict(tex=[
    tex("XCRCeremony", (256, 64), reg=dict(lower=(0, 0, 256, 20), plaque=(0, 22, 160, 64), env_gold=(162, 22, 256, 30), env_black=(162, 32, 256, 40), edge=(162, 42, 256, 50))),
    tex("XCRCeremonyFire", (64, 128), "glow", reg=dict(flame=(0, 0, 64, 96), ember=(0, 96, 64, 128))),
    tex("XCRCeremonyEmblem", (512, 128), "cutout", reg=dict(emblem=(0, 0, 512, 80), emblemback=(0, 80, 512, 128)))])
ZC, ZD = .35, .50                                                             # top of the base; rim of the fire bowl
BOWL = [(.26, ZD), (.25, ZD - .03), (.21, ZD - .08), (.13, ZD - .115), (.06, ZD - .13), (.05, ZC + .05), (.08, ZC + .02), (.15, ZC)]   # gold bowl on a stem, top first
EW = .92                                                                      # emblem width (its height follows the logo)
ZE = ZD + .36                                                                 # emblem centre
EY0, EY1 = -.095, -.040                                                       # emblem front and back
# flames rising out of the bowl: x, y, turn, height, width, sway
FLAMES = [(0, 0, 0, .84, .30, .040), (.10, .02, 22, .62, .23, .07), (-.10, .02, -22, .62, .23, -.07), (.18, .045, 42, .50, .19, .11), (-.18, .045, -42, .50, .19, -.11)]


def name():
    return (_items.plaque_name() or "CCR CHAMPION").upper()


def star(x, z, r):
    return [(x + (r if i % 2 == 0 else r * .42) * math.sin(math.pi * i / 5), z + (r if i % 2 == 0 else r * .42) * math.cos(math.pi * i / 5)) for i in range(10)]


def paint(A):
    from PIL import Image
    a, g, e = A
    fill_std(A, dict(env_gold=("env", "gold", .75, .64), env_black=("env", "black", 1, .34), edge=("painted", "red", .26, .10)))
    # the bottom tier: CROSS COUNTRY RACERS between gold lines, front and back
    c = Cv(a, "lower", .76, .09, lambda h, w: painted(h, w, "black", .16, .05, .01))
    for z in (.010, .080): c.fill(c.rect(-1, z - .002, 9, z + .002), "gold", .72)
    paste(c, WORD, .38, .045, .66); c.done()
    # the plaque
    c = Cv(a, "plaque", .44, .15, lambda h, w: brushed(h, w, "gold", .64)); c.down(c.frame(.006, .006, .434, .144, .0025, .008), .6, .002)
    c.text("CROSS COUNTRY RACERS", .22, .118, .014, "black", .12, "engrave", fnt="din", spacing=.35, maxw=.36)
    c.text(name(), .22, .068, .050, "black", .10, "engrave", fnt="race", spacing=.05, maxw=.40)
    c.text("CHAMPIONSHIP TROPHY", .22, .026, .012, "black", .12, "engrave", fnt="din", spacing=.35, maxw=.24)
    for x in (.075, .365): c.down(c.poly(star(x, .028, .011)), .5, .002)
    c.done()
    # flames: red at the root to yellow at the tip, with lighter licks like the lettering
    c = Cv(g, "flame", .30, .84, None); t = np.clip(c.Z / c.H, 0, 1)[..., None]
    k0, k1, k2 = (np.array(v, np.float32) / 255 for v in ((214, 26, 14), (250, 112, 12), (255, 222, 44)))
    col = np.where(t < .45, k0 + (k1 - k0) * (t / .45), k1 + (k2 - k1) * ((t - .45) / .55))
    lick = (np.sin(c.X * 36 + c.Z * 11 + 2.5 * np.sin(c.Z * 8)) > .55)[..., None]
    c.img[:] = np.clip(np.where(lick, col * 1.18 + .06, col), 0, 1); c.done()
    # embers in the bowl: hot yellow in the middle, deep red at the rim, with dark coals
    c = Cv(g, "ember", .52, .52, None); r = np.hypot(c.X - .26, c.Z - .26)[..., None] / .26
    coal = np.clip((fbm(c.h, c.w, (6, 6), 4, 3, True) - .38) / .30, 0, 1)[..., None]     # soft coals with brighter cracks between them
    c.img[:] = np.clip((k2 + (k0 - k2) * np.clip(r, 0, 1) ** .8) * (1.05 - .40 * coal), 0, 1); c.done()
    # the emblem: the logo cut out, and a dark metal back with the same outline
    im = Image.open(LOGO).convert("RGBA")
    for reg, back in (("emblem", False), ("emblemback", True)):
        h, w = e.dim(reg); arr = np.asarray(im.resize((w, h), Image.LANCZOS), np.float32) / 255
        rgb = arr[..., :3] if not back else np.ones((h, w, 3), np.float32) * np.array([.30, .06, .04], np.float32) * (.8 + .2 * np.asarray(im.convert("L").resize((w, h)), np.float32)[..., None] / 255)
        e.put(reg, rgb.astype(np.float32)); ys, xs = e.box(reg); e.a[ys, xs, 3] = (arr[..., 3] > .5).astype(np.float32)


def build(m):
    with m.at(Sc(K)): trophy(m)
    m.col_box((-.38 * K, -.27 * K, 0), (.38 * K, .27 * K, ZC * K)); m.col_box((-EW / 2 * K, -.27 * K, ZC * K), (EW / 2 * K, .27 * K, (ZD + .84) * K))


def trophy(m):
    d = m.lod
    # three-tier base with gold steps and the plaque
    m.box((-.38, -.27, 0), (.38, .27, .09), "env_black", regs=dict(y="lower", Y="lower"), bevel=m.q(.008, 0, 0), skip="z")
    m.box((-.33, -.23, .09), (.33, .23, .11), "env_gold", skip="z")
    m.box((-.29, -.19, .11), (.29, .19, .33), "env_black", bevel=m.q(.006, 0, 0), skip="z")
    m.box((-.31, -.21, .33), (.31, .21, ZC), "env_gold", skip="z")
    m.box((-.22, -.198, .15), (.22, -.189, .30), "env_gold", regs=dict(y="plaque"), skip="Y")
    # the gold fire bowl, full of embers
    m.lathe(BOWL if d == 0 else [BOWL[i] for i in (0, 2, 3, 5, 7)], m.q(16, 10, 8), "env_gold", angle=45)
    disk(m, (0, 0, ZD - .012), .252, m.q(16, 10, 8), "ember", n=UP, up=(0, 1, 0), ao=False)
    # flames
    k = m.q(7, 5, 3)
    for x, y, turn, h, w, sway in (FLAMES if d < 2 else FLAMES[:3]):
        with m.at(T(x, y, ZD - .04) @ R(turn, 'Z')): m.prism(flame(h, w, sway, k), -.012, .012, "flame", angle=35, ao=False)
    # the emblem: cut-out faces front and back, with real sides traced from the logo
    O = json.load(open(OUTL)); Wp, Hp = O["size"]; EH = EW * Hp / Wp; x0, x1, z0, z1 = -EW / 2, EW / 2, ZE - EH / 2, ZE + EH / 2
    quad(m, [(x0, EY0, z0), (x1, EY0, z0), (x1, EY0, z1), (x0, EY0, z1)], "emblem", orient=FR)
    quad(m, [(x0, EY1, z0), (x1, EY1, z0), (x1, EY1, z1), (x0, EY1, z1)], "emblemback", orient=BK)
    if d < 2:
        for ring in O["lod0" if d == 0 else "lod1"]:
            P = [(x0 + u * EW, z1 - v * EH) for u, v in ring]
            m.prism(P, EY0 + .0008, EY1 - .0008, "edge", front=False, back=False, angle=40)
