"""CCR-042 New Year 2027 Countdown Sign (Limited Edition): a black and gold marquee board for the wall. 2027 spelled out in glowing bulbs with a soft
gold glow round it, HAPPY NEW YEAR in light, a row of five race start lights counting down to green, bulb rows, checkered flags and the CCR Gear Garage logo."""
from items.common import *

PLACE = "wall"
SHOT = dict(az=-18, el=6)
CLOSE = (-8, 4, .45, (0, -.05, .34))
LAYOUT = dict(tex=[tex("NewYearBoard", (256, 128), reg=dict(board=(0, 0, 192, 128), flag=(194, 0, 256, 40), env_gold=(194, 42, 256, 52), env_black=(194, 54, 256, 64), env_chrome=(194, 66, 256, 76))),
                   tex("NewYearLights", (256, 128), "glow", reg=dict(digits=(0, 0, 256, 80), happy=(0, 82, 192, 104), lred=(194, 82, 214, 102), lamber=(216, 82, 236, 102), lgreen=(236, 82, 256, 102),
                                                                     bulbs=(0, 106, 256, 128))),
                   tex("NewYearGlow", (128, 64), "halo", reg=dict(halo=(0, 0, 128, 64)))])
BW, BH, BD = 1.00, .62, .04                                                   # board
DX0, DX1, DZ0, DZ1 = -.35, .35, .22, .46                                      # the 2027 panel
HX0, HX1, HZ0, HZ1 = -.35, .35, .49, .56                                      # HAPPY NEW YEAR
LIGHTS = [(-.20, "lred"), (-.10, "lred"), (0, "lred"), (.10, "lamber"), (.20, "lgreen")]
LZ, LR = .12, .035


def rounded(w, h, r, n=3):
    pts = []
    for cx, cz, a0 in ((w / 2 - r, h - r, 0), (-w / 2 + r, h - r, 90), (-w / 2 + r, r, 180), (w / 2 - r, r, 270)):
        pts += [(cx + r * math.cos(math.radians(a0 + 90 * i / n)), cz + r * math.sin(math.radians(a0 + 90 * i / n))) for i in range(n + 1)]
    return pts


def paint(A):
    a, g, hl = A
    fill_std(A, dict(env_gold=("env", "gold", .75, .64), env_black=("env", "black", 1, .30), env_chrome=("env", "chrome")))
    c = Cv(a, "board", BW, BH, lambda h, w: painted(h, w, "black", .14, .05, .01), key="newyear"); rng = np.random.default_rng(27)
    for _ in range(70):                                                       # confetti
        x, z = rng.uniform(.03, BW - .03), rng.uniform(.03, BH - .03)
        if DX0 + BW / 2 - .04 < x < DX1 + BW / 2 + .04 and DZ0 - .03 < z < HZ1 + .03: continue
        s = rng.uniform(.004, .009); c.fill(c.rect(x - s, z - s * .5, x + s, z + s * .5, .001), ("gold", "red", "white", "cyan")[rng.integers(4)], .7)
    c.fill(c.frame(.045, .045, BW - .045, BH - .045, .004, .02), "gold", .72)
    c.logo(.15, .135, .17, .095, "print", mark="stack", name="New Year board")
    c.text("COUNTDOWN", BW - .15, .150, .024, "gold", .74, fnt="race", spacing=.06, maxw=.20); c.text("TO MIDNIGHT", BW - .15, .118, .016, "white", .9, fnt="din", spacing=.3, maxw=.20)
    c.text("CCR GEAR GARAGE  NEW YEAR 2027", BW / 2, .064, .016, "white", .88, fnt="din", spacing=.3, maxw=.60); c.done()
    c = Cv(a, "flag", .20, .13, lambda h, w: checker(h, w, 6, 4)); c.done()
    # 2027 in bulbs
    c = Cv(g, "digits", DX1 - DX0, DZ1 - DZ0, None); c.img[:] = np.array([.05, .02, .02], np.float32)
    tm = c.text_m("2027", c.W / 2, c.H / 2, .19, fnt="race", spacing=.10, maxw=c.W - .04)
    c.fill(tm, "amber", .30)
    dots = ((c.X % .016) - .008) ** 2 + ((c.Z % .016) - .008) ** 2 < .0055 ** 2
    on = (dots & (tm > .5)).astype(np.float32); c.img[:] = c.img * (1 - on[..., None]) + np.array([1.0, .93, .70], np.float32) * on[..., None]
    c.fill(c.frame(.006, .006, c.W - .006, c.H - .006, .004), "red", .55); c.done()
    c = Cv(g, "happy", HX1 - HX0, HZ1 - HZ0, None); c.img[:] = np.array([.02, .02, .04], np.float32)
    c.text("HAPPY NEW YEAR", c.W / 2, c.H / 2, .040, "gold", .92, fnt="race", spacing=.12, maxw=c.W - .04); c.done()
    for reg, col in (("lred", (1.0, .16, .10)), ("lamber", (1.0, .62, .08)), ("lgreen", (.25, 1.0, .30))):
        c = Cv(g, reg, .07, .07, None); r = np.hypot(c.X - .035, c.Z - .035)[..., None] / .035; c.img[:] = np.clip(np.array(col, np.float32) * (1.15 - .45 * r) + .25 * np.clip(.5 - r, 0, 1), 0, 1); c.done()
    c = Cv(g, "bulbs", BW - .10, .022, None); c.img[:] = np.array([.03, .02, .02], np.float32)
    for i in range(30): x = (i + .5) * (BW - .10) / 30; c.fill(c.disc(x, .011, .0075), "gold" if i % 2 else "white", .95)
    c.done()
    # the gold glow round the bulbs (added over them)
    h, w = hl.dim("halo"); yy, xx = np.mgrid[0:h, 0:w]; u = (xx + .5) / w * 1.0 - .5; v = (yy + .5) / h * .5 - .25
    out = np.hypot(np.maximum(np.abs(u) - .38, 0), np.maximum(np.abs(v) - .12, 0)); al = np.clip(1 - out / .10, 0, 1) ** 2 * .55 + .10 * (out == 0)
    hl.put("halo", np.concatenate([np.ones((h, w, 3), np.float32) * np.array([1.0, .78, .38], np.float32), al[..., None].astype(np.float32)], -1))


def build(m):
    d = m.lod
    m.prism(rounded(BW, BH, .05, m.q(3, 2, 1)), -BD, 0, "board", side_reg="env_gold", bevel=m.q(.008, .008, 0), back_reg="env_black", angle=40)
    Y = -BD - .002
    for reg, (x0, x1, z0, z1) in (("digits", (DX0, DX1, DZ0, DZ1)), ("happy", (HX0, HX1, HZ0, HZ1))): quad(m, [(x0, Y, z0), (x1, Y, z0), (x1, Y, z1), (x0, Y, z1)], reg, orient=FR, ao=False)
    if d < 2:
        for z0, z1 in ((.588, .610), (.012, .034)): quad(m, [(-BW / 2 + .05, Y, z0), (BW / 2 - .05, Y, z0), (BW / 2 - .05, Y, z1), (-BW / 2 + .05, Y, z1)], "bulbs", orient=FR, ao=False)
        # chrome marquee frame round the bulbs
        for x0, z0, x1, z1 in ((DX0 - .02, DZ0 - .02, DX1 + .02, DZ0), (DX0 - .02, DZ1, DX1 + .02, DZ1 + .02), (DX0 - .02, DZ0, DX0, DZ1), (DX1, DZ0, DX1 + .02, DZ1)):
            m.box((x0, -BD - .016, z0), (x1, -BD, z1), "env_chrome", skip="Y")
    quad(m, [(-.43, -BD - .030, .15), (.43, -BD - .030, .15), (.43, -BD - .030, .53), (-.43, -BD - .030, .53)], "halo", orient=FR, ao=False)
    # start lights, counting down to green
    for x, reg in LIGHTS: cyl(m, (x, -BD, LZ), (x, -BD - .032, LZ), LR, m.q(10, 8, 6), "env_black", reg, "b", up=Z, ao=False)
    # checkered flags at the top corners
    if d < 2:
        for s in (-1, 1):
            top = (s * .50, -BD - .02, .74); rod(m, (s * .44, -BD - .02, .57), top, .008, "env_chrome", sides=4)
            P = [top, (s * .58, -BD - .045, .745), (s * .66, -BD - .02, .735), (s * .50, -BD - .02, .64), (s * .58, -BD - .045, .645), (s * .66, -BD - .02, .635)]
            for (i0, i1, j0, j1), (f0, f1) in (((3, 4, 1, 0), (0, .5)), ((4, 5, 2, 1), (.5, 1))):
                Q = [P[i0], P[i1], P[j0], P[j1]] if s > 0 else [P[i1], P[i0], P[j1], P[j0]]
                uv = ((f0, 1), (f1, 1), (f1, 0), (f0, 0)) if s > 0 else ((1 - f0, 1), (1 - f1, 1), (1 - f1, 0), (1 - f0, 0))
                quad(m, Q, "flag", uv=uv, orient=FR); quad(m, Q[::-1] if False else [Q[1], Q[0], Q[3], Q[2]], "flag", uv=(uv[1], uv[0], uv[3], uv[2]), orient=BK)
    m.col_box((-BW / 2, -BD - .035, 0), (BW / 2, 0, BH))
