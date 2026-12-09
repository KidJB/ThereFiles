"""CCR-059 Giant Gear Shifter Sculpture: a man-high six-speed shifter rising from a stitched leather boot on a carbon console, a chrome lever topped
by a big gloss black knob with the shift pattern glowing red on top, a glowing CCR gate plate in front and red light strips along the console."""
from items.common import *

PLACE = "floor"
SHOT = dict(az=-28, el=12)
CLOSE = (-14, 30, .40, (0, -.02, 1.22))
LAYOUT = dict(tex=[tex("Shifter", (256, 128), reg=dict(consoletop=(0, 0, 128, 96), boot=(130, 0, 256, 64), consolefront=(130, 66, 256, 98), env_chrome=(0, 98, 128, 108), env_black=(0, 110, 128, 120),
                                                      knob=(130, 100, 256, 110), carbon=(130, 112, 256, 122))),
                   tex("ShifterGlow", (128, 64), "glow", reg=dict(knobtop=(0, 0, 64, 64), gate=(64, 0, 128, 48), strip=(64, 50, 128, 58)))])
CW2, CD2, CH = .38, .34, .20                                                   # console half width, half depth, height
BOOT = [(.050, .58), (.062, .54), (.055, .50), (.085, .45), (.075, .40), (.115, .34), (.105, .29), (.150, .24), (.165, CH + .002)]
KZ, KR = 1.25, .115                                                            # knob centre and radius


def paint(A):
    a, g = A
    fill_std(A[:1], dict(env_chrome=("env", "chrome"), env_black=("env", "black", 1, .30), knob=("env", "red", .95), carbon=("carbon",)))
    c = Cv(a, "consoletop", 2 * CW2, 2 * CD2, lambda h, w: carbon(h, w, 30), key="shifter"); r = np.hypot(c.X - CW2, c.Z - CD2)
    c.fill(c.ring(CW2, CD2, .180, .010), "chrome", .8); c.text("CCR GEAR GARAGE", CW2, 2 * CD2 - .06, .030, "white", .85, fnt="race", spacing=.1, maxw=.5); c.fill(c.frame(.015, .015, 2 * CW2 - .015, 2 * CD2 - .015, .006, .03), "red", .46); c.done()
    c = Cv(a, "boot", math.pi * .12, .40, lambda h, w: flatc(h, w, "black", .14)); n = fbm(c.h, c.w, 18, 6, 3); c.img[:] = np.clip(c.img * (.75 + .45 * n[..., None]), 0, 1)
    for x in (c.W * .25, c.W * .75): c.stitch([(x, .0), (x, .40)], .012, .003, "red", .5)
    c.done()
    c = Cv(a, "consolefront", 2 * CW2, CH, lambda h, w: carbon(h, w, 30)); c.logo(.15, .10, .19, .11, "print", mark="stack", name="Console front")
    c.text("6-SPEED", .46, .125, .044, "white", .92, fnt="race", spacing=.1, maxw=.30); c.text("STREET SERIES", .46, .068, .020, "red", .5, fnt="din", spacing=.35, maxw=.30); c.done()
    # glowing shift pattern on the knob, the gate plate, the strips
    c = Cv(g, "knobtop", .20, .20, None); c.img[:] = np.array([.02, .02, .02], np.float32)
    for x in (.055, .100, .145): c.fill(c.line([(x, .065), (x, .135)], .006), "red", .55)
    c.fill(c.line([(.055, .100), (.145, .100)], .006), "red", .55)
    for (x, z), s in zip(((.055, .150), (.100, .150), (.145, .150), (.055, .050), (.100, .050), (.145, .050)), "135246"):
        c.text(s, x, z, .026, "white", .98, fnt="race")
    c.text("CCR", .100, .182, .014, "red", .6, fnt="race", spacing=.05); c.done()
    c = Cv(g, "gate", .30, .14, None); c.img[:] = np.array([.03, .02, .02], np.float32); c.fill(c.frame(.006, .006, .294, .134, .004, .01), "red", .55)
    c.text("CCR", .15, .088, .045, "white", .98, fnt="race", spacing=.06); c.text("SHIFT FAST", .15, .036, .018, "red", .7, fnt="din", spacing=.35); c.done()
    h, w = g.dim("strip"); g.put("strip", np.ones((h, w, 3), np.float32) * np.array([1.0, .15, .10], np.float32))


def build(m):
    d = m.lod; sg = m.q(16, 12, 8)
    m.box((-CW2, -CD2, 0), (CW2, CD2, CH), "carbon", regs=dict(Z="consoletop", y="consolefront"), bevel=m.q(.012, 0, 0))
    m.lathe(BOOT if d == 0 else [BOOT[i] for i in (0, 3, 5, 7, 8)] if d == 1 else [BOOT[i] for i in (0, 4, 8)], sg, "boot", angle=50)
    with m.at(T(0, 0, .58) @ R(-6, 'X')):                                     # the lever leans back a little, like it is in gear
        cyl(m, (0, 0, 0), (0, 0, KZ - .58 - .08), .026, m.q(10, 8, 6), "env_chrome", None, "")
        z0 = KZ - .58
        m.lathe([(0, z0 + KR * .86), (KR * .64, z0 + KR * .86), (KR * .88, z0 + KR * .50), (KR, z0), (KR * .90, z0 - KR * .50), (KR * .55, z0 - KR * .85), (.034, z0 - KR * .98)] if d < 2 else
                [(0, z0 + KR * .86), (KR * .64, z0 + KR * .86), (KR, z0), (KR * .6, z0 - KR * .85), (.034, z0 - KR * .98)], m.q(18, 12, 8), "knob", angle=40)
        disk(m, (0, 0, z0 + KR * .865), KR * .62, m.q(16, 12, 8), "knobtop", n=UP, up=(0, 1, 0), ao=False)
        if d < 2: m.lathe([(.034, z0 - KR * .98), (.040, z0 - KR * 1.05), (.030, z0 - KR * 1.30)], m.q(10, 6), "env_chrome", angle=50)
    quad(m, [(-.15, -CD2 + .025, CH + .002), (.15, -CD2 + .025, CH + .002), (.15, -CD2 + .165, CH + .002), (-.15, -CD2 + .165, CH + .002)], "gate", orient=UP, ao=False)
    if d < 2:
        for s in (-1, 1):
            x = s * (CW2 + .001); quad(m, [(x, -CD2 * s, .03), (x, CD2 * s, .03), (x, CD2 * s, .045), (x, -CD2 * s, .045)], "strip", orient=(s, 0, 0), ao=False)
        quad(m, [(-CW2, -CD2 - .001, .03), (CW2, -CD2 - .001, .03), (CW2, -CD2 - .001, .042), (-CW2, -CD2 - .001, .042)], "strip", orient=FR, ao=False)
    m.col_box((-CW2, -CD2, 0), (CW2, CD2, CH)); m.col_box((-.16, -.16, CH), (.16, .16, .60)); m.col_box((-KR, -KR - .1, .60), (KR, KR, KZ + KR))
