"""CCR-057 Titanium Exhaust Wall Art: a heat-blued titanium 4-into-1 header (four tubes running from the engine flange into the collector) and a
titanium muffler etched CCR with a carbon tip glowing hot inside, mounted on chrome standoffs over a carbon fibre plaque with the CCR Gear Garage logo."""
from items.common import *

PLACE = "wall"
SHOT = dict(az=-22, el=8)
CLOSE = (-10, 6, .46, (.05, -.08, .36))
LAYOUT = dict(tex=[tex("ExhaustArt", (256, 256), reg=dict(plaque=(0, 0, 192, 128), flange=(194, 0, 256, 64), tubes=(0, 130, 128, 146), muffler=(130, 130, 256, 194), carbontip=(0, 148, 128, 158),
                                                        goldplate=(0, 160, 128, 192), env_chrome=(0, 194, 128, 204), env_black=(0, 206, 128, 216), titan=(130, 196, 256, 206))),
                   tex("ExhaustHeat", (32, 32), "glow", reg=dict(heat=(0, 0, 32, 32)))])
PW, PH, PT = 1.10, .62, .02
Y = -.085                                                                      # the exhaust's centre plane
PORTS = [.47, .37, .27, .17]
FX, CXS, MX0, MX1, ZM = -.42, -.06, .06, .40, .30                              # flange, collector start, muffler ends, exhaust height
BLUE = [(120, 90, 40), (200, 160, 80), (150, 80, 110), (60, 70, 170), (140, 150, 170)]   # heat colours along the tube


def rounded(w, h, r, n=3):
    pts = []
    for cx, cz, a0 in ((w / 2 - r, h - r, 0), (-w / 2 + r, h - r, 90), (-w / 2 + r, r, 180), (w / 2 - r, r, 270)):
        pts += [(cx + r * math.cos(math.radians(a0 + 90 * i / n)), cz + r * math.sin(math.radians(a0 + 90 * i / n))) for i in range(n + 1)]
    return pts


def paint(A):
    a, hg = A
    fill_std(A[:1], dict(carbontip=("carbon",), env_chrome=("env", "chrome"), env_black=("env", "black", 1, .30), titan=("brushed", "steel", .60)))
    c = Cv(a, "plaque", PW, PH, lambda h, w: carbon(h, w, 40), key="exhaustart"); c.fill(c.frame(.02, .02, PW - .02, PH - .02, .005, .05), "red", .46)
    c.logo(PW - .16, PH - .085, .20, .11, "print", mark="stack", name="Exhaust plaque")
    c.text("TITANIUM HEADERS", PW - .25, .070, .032, "white", .9, fnt="race", spacing=.10, maxw=.38); c.done()
    c = Cv(a, "tubes", 1.0, .05, None); t = np.clip(c.X / c.W, 0, 1); c.img[:] = ramp(BLUE, np.clip(.05 + .95 * t, 0, 1)) * (.85 + .25 * np.cos(c.Z / c.H * math.pi * 2)[..., None] ** 2); c.done()
    c = Cv(a, "flange", .08, .44, lambda h, w: brushed(h, w, "steel", .55))
    for z in PORTS: c.fill(c.disc(.04, z - .03, .026), "black", .08)
    c.done()
    c = Cv(a, "muffler", math.pi * .075, MX1 - MX0, lambda h, w: brushed(h, w, "steel", .62, along=0))
    t = np.clip(c.Z / c.H, 0, 1); c.img[:] = np.clip(c.img * (1 - .25 * t[..., None]) + ramp(BLUE, .6 + .3 * t)[..., :] * .25 * t[..., None], 0, 1)
    c.text("CCR", c.W / 2, c.H * .70, .056, "graphite", .25, fnt="race", spacing=.06, rot=90, maxw=.15); c.text("GEAR GARAGE", c.W / 2, c.H * .25, .016, "graphite", .25, fnt="din", spacing=.25, rot=90, maxw=.13); c.done()
    c = Cv(a, "goldplate", .24, .06, lambda h, w: env(h, w, "gold", .75, .64)); c.text("4-INTO-1  |  CCR", .12, .030, .020, "black", .14, fnt="race", spacing=.08, maxw=.21); c.done()
    h, w = hg.dim("heat"); yy, xx = np.mgrid[0:h, 0:w]; r = np.hypot((xx + .5) / w - .5, (yy + .5) / h - .5) * 2
    hg.put("heat", np.clip(np.array([1.0, .55, .12], np.float32) * (1.25 - r[..., None]) + np.array([0, .3, .3], np.float32) * np.clip(.4 - r, 0, 1)[..., None], 0, 1))


def build(m):
    d = m.lod
    m.prism(rounded(PW, PH, .06, m.q(3, 2, 1)), -PT, 0, "plaque", side_reg="env_black", back_reg="env_black", bevel=m.q(.006, 0, 0), angle=40)
    m.box((-.36, -PT - .006, .030), (-.12, -PT, .090), "goldplate", regs=dict(y="goldplate"), skip="Y")
    m.box((FX - .04, Y - .012, .10), (FX + .04, Y + .012, .54), "titan", regs=dict(y="flange"), bevel=m.q(.004, 0, 0))
    n = m.q(10, 6, 4)
    for i, z in enumerate(PORTS):                                              # four tubes sweeping round into the collector
        k = (z - ZM) / .15
        pts = [(FX + .04, Y, z - .03), (FX + .13, Y - .02 * k, z - .03 + .04), (FX + .23, Y - .01 * k, ZM + k * .10), (CXS - .05, Y, ZM + k * .03), (CXS + .01, Y, ZM + k * .012)]
        m.tube([tuple(p) for p in curve(pts, n)], .021, m.q(6, 5, 3), "tubes", caps=False, angle=60)
    with m.at(T(0, Y, ZM) @ R(90, 'Y')):                                       # local Z runs along the exhaust (+X)
        m.lathe([(.050, MX0 + .005), (.062, CXS)], m.q(10, 8, 6), "titan", angle=50)
        wrap(m, [(.075, MX1), (.075, MX0)], m.q(12, 8, 6), "muffler", per=m.q(12, 8, 6) // 2, turn=-90, angle=60)
        m.lathe([(.060, MX0 + .004), (.075, MX0)], m.q(12, 8, 6), "titan", angle=50)
        m.lathe([(.068, MX1 + .10), (.080, MX1 + .10), (.075, MX1)] if d < 2 else [(.075, MX1 + .10), (.075, MX1)], m.q(12, 8, 6), "carbontip", angle=50)
        disk(m, (0, 0, MX1 + .08), .066, m.q(12, 8, 6), "heat", n=UP, ao=False)
    if d < 2:
        for x, z in ((FX, .54), (FX, .10), (.15, ZM - .075), (.32, ZM - .075)): rod(m, (x, -PT, z), (x, Y + .01, z), .007, "env_chrome", sides=4)
    m.col_box((-PW / 2, -.17, 0), (PW / 2, 0, PH))
