"""CCR-091 Crystal Speedometer Trophy: a giant speedometer award: a glowing 0-400 KM/H gauge face with a red zone, the CCR logo and a 400 readout under a
crystal cover in a gold bezel, a gold needle pinned at 400, standing on a crystal pillar with a gold core over a black marble base with a gold
CCR SPEED LEGEND plaque, and a soft gold glow behind."""
from items.common import *

PLACE = "floor"
SHOT = dict(az=-22, el=10)
CLOSE = (-8, 6, .45, (0, -.05, 1.12))
LAYOUT = dict(tex=[tex("CrystalSpeedo", (256, 256), reg=dict(marble=(0, 0, 128, 64), plaque=(130, 0, 256, 24), dialback=(0, 66, 96, 162), env_gold=(130, 26, 256, 32), env_black=(130, 34, 256, 40),
                                                           env_chrome=(130, 42, 256, 48))),
                   tex("CrystalSpeedoFace", (128, 128), "glow", reg=dict(face=(0, 0, 128, 128))),
                   tex("CrystalSpeedoHalo", (64, 64), "halo", reg=dict(halo=(0, 0, 64, 64))),
                   tex("CrystalSpeedoGlass", (64, 64), "glass", reg=dict(glass=(0, 0, 64, 64)))])        # glass last, so it draws over what is inside
ZC, RD = 1.12, .42                                                             # dial centre height and radius
A0, A1, VMAX = 225, -45, 400                                                   # gauge sweep (degrees) and top speed


def ang(v):
    return math.radians(A0 + (A1 - A0) * v / VMAX)


def paint(A):
    a, g, hl, gl = A
    fill_std(A[:1], dict(env_gold=("env", "gold", .75, .64), env_black=("env", "black", 1, .30), env_chrome=("env", "chrome")))
    c = Cv(a, "marble", .80, .40, lambda h, w: flatc(h, w, "black", .10), key="crystalspeedo"); n = fbm(c.h, c.w, (3, 6), 11, 4)
    c.fill((np.abs(n - .5) < .008).astype(np.float32), "white", .50); c.fill((np.abs(n - .60) < .005).astype(np.float32), "gold", .6); c.done()
    c = Cv(a, "plaque", .44, .08, lambda h, w: env(h, w, "gold", .75, .64)); c.fill(c.frame(.004, .004, .436, .076, .003, .004), "bronze", .45)
    c.text("CCR SPEED LEGEND", .22, .050, .026, "black", .08, fnt="race", spacing=.12, maxw=.40); c.text("400 KM/H CLUB  2027", .22, .020, .014, "black", .08, fnt="din", spacing=.25, maxw=.36); c.done()
    c = Cv(a, "dialback", 2 * RD, 2 * RD, lambda h, w: env(h, w, "gold", .72, .62)); c.fill(c.ring(RD, RD, RD - .04, .006), "bronze", .45)
    c.text("CCR", RD, RD + .08, .14, "bronze", .40, fnt="race", spacing=.06, maxw=.40); c.text("GEAR GARAGE", RD, RD - .05, .040, "bronze", .40, fnt="race", spacing=.15, maxw=.46)
    c.text("LEGENDARY", RD, RD - .14, .032, "bronze", .40, fnt="din", spacing=.35, maxw=.40); c.done()
    S = 2 * RD; c = Cv(g, "face", S, S, None); r = np.hypot(c.X - RD, c.Z - RD); q = np.degrees(np.arctan2(c.Z - RD, c.X - RD))
    c.img[:] = (np.array([.02, .03, .10]) + np.array([.06, .08, .20]) * np.clip(1 - r / RD, 0, 1)[..., None]).astype(np.float32)
    qq = (A0 - q) % 360                                                         # degrees swept from the zero mark
    sweep = A0 - A1
    c.fill(((np.abs(r - .355) < .014) & (qq <= sweep) & (qq >= sweep * 340 / VMAX)).astype(np.float32), "red", .65)
    c.fill(((np.abs(r - .385) < .005) & (qq <= sweep)).astype(np.float32), "cyan", .75)
    for v in range(0, VMAX + 1, 10):
        t = ang(v); big = v % 50 == 0; r0, r1 = (.29, .37) if big else (.33, .37)
        c.fill(c.line([(RD + r0 * math.cos(t), RD + r0 * math.sin(t)), (RD + r1 * math.cos(t), RD + r1 * math.sin(t))], .010 if big else .004), "white" if v < 340 else "red", .95 if v < 340 else .7)
        if big: c.text(str(v), RD + .235 * math.cos(t), RD + .235 * math.sin(t), .040, "white", .95, fnt="race", maxw=.10)
    c.logo(RD, RD + .14, .20, .11, "print", mark="ccr", name="Speedo face"); c.text("KM/H", RD, RD + .05, .030, "cyan", .85, fnt="race", spacing=.2, maxw=.12)
    c.fill(c.rect(RD - .09, RD - .22, RD + .09, RD - .13, .01), "black", .03); c.fill(c.frame(RD - .09, RD - .22, RD + .09, RD - .13, .004, .01), "cyan", .7)
    c.text("400", RD, RD - .175, .060, "amber", .9, fnt="race", spacing=.05, maxw=.16); c.text("SPEED LEGEND", RD, RD - .275, .024, "white", .9, fnt="race", spacing=.2, maxw=.30); c.done()
    h, w = hl.dim("halo"); yy, xx = np.mgrid[0:h, 0:w]; rr = np.hypot((xx + .5) / w - .5, (yy + .5) / h - .5) * 2; al = np.clip(1 - rr, 0, 1) ** 1.6 * .55
    hl.put("halo", np.concatenate([np.ones((h, w, 3), np.float32) * np.array([1.0, .80, .38], np.float32), al[..., None].astype(np.float32)], -1))
    hh, ww = gl.dim("glass"); col, op = glass(hh, ww, base=.10, streaks=((.20, .05, .35), (.70, .04, .20)), rim=.25); gl.put("glass", col, op)


def build(m):
    d = m.lod; sg = m.q(28, 18, 12)
    m.box((-.40, -.30, 0), (.40, .30, .12), "marble", bevel=m.q(.012, 0, 0), skip="z")
    m.box((-.32, -.24, .12), (.32, .24, .22), "marble", bevel=m.q(.010, 0, 0), skip="z")
    m.box((-.33, -.25, .118), (.33, .25, .128), "env_gold", skip="z")
    quad(m, [(-.22, -.242, .135), (.22, -.242, .135), (.22, -.242, .205), (-.22, -.242, .205)], "plaque", orient=FR, ao=False)
    quad(m, [(-.66, .07, ZC - .66), (.66, .07, ZC - .66), (.66, .07, ZC + .66), (-.66, .07, ZC + .66)], "halo", orient=FR, ao=False)
    rod(m, (0, 0, .22), (0, 0, .66), .022, "env_gold", sides=m.q(6, 5, 4))
    cyl(m, (0, 0, .60), (0, 0, ZC - RD + .02), .05, m.q(12, 8, 6), "env_gold", None, "")
    disk(m, (0, -.032, ZC), RD, sg, "face", n=FR, up=(0, 0, 1), ao=False)
    disk(m, (0, .032, ZC), RD, sg, "dialback", n=BK, up=(0, 0, 1))
    with m.at(T(0, 0, ZC) @ R(90, 'X')):                                       # local z = toward the front (-y)
        P = [(RD - .025, .046), (RD + .02, .052), (RD + .048, .02), (RD + .048, -.02), (RD + .02, -.052), (RD - .025, -.046)]
        m.lathe(P if d < 2 else [P[0], P[2], P[3], P[5]], sg, "env_gold", angle=50)
    t = ang(VMAX); u = (math.cos(t), math.sin(t)); p = (-u[1], u[0])
    nd = [(-.07 * u[0] + .012 * p[0], ZC - .07 * u[1] + .012 * p[1]), (-.07 * u[0] - .012 * p[0], ZC - .07 * u[1] - .012 * p[1]), (.34 * u[0], ZC + .34 * u[1])]
    nd = nd if (nd[1][0] - nd[0][0]) * (nd[2][1] - nd[0][1]) - (nd[1][1] - nd[0][1]) * (nd[2][0] - nd[0][0]) > 0 else nd[::-1]
    m.prism(nd, -.046, -.036, "env_gold", side_reg="env_gold", back=False, angle=40)
    cyl(m, (0, -.032, ZC), (0, -.050, ZC), .035, m.q(12, 8, 6), "env_gold", "env_gold", "b", up=Z)
    m.lathe([(.075, .66), (.10, .62), (.10, .26), (.12, .225)], 6, "glass", angle=20, ao=False)
    disk(m, (0, -.054, ZC), RD - .02, sg, "glass", n=FR, up=(0, 0, 1), ao=False)
    m.col_box((-.40, -.30, 0), (.40, .30, .22)); m.col_box((-.12, -.12, .22), (.12, .12, ZC - RD)); m.col_box((-RD - .05, -.06, ZC - RD - .05), (RD + .05, .06, ZC + RD + .05))
