"""CCR-072 Easter 2027 Racing Egg (Limited Edition, Easter): a giant Easter egg painted in CCR racing livery, red with white stripes, a CCR logo, number 27,
pastel zigzags and dots, a glowing pink HAPPY EASTER 2027 band round its middle, sitting in a CCR racing slick as an egg cup with three pastel
checkered mini eggs on the floor."""
from items.common import *

PLACE = "floor"
SHOT = dict(az=-20, el=10)
CLOSE = (-10, 8, .42, (0, -.20, .62))
LAYOUT = dict(tex=[tex("EasterEgg", (256, 256), reg=dict(egg=(0, 0, 128, 136), sidewall=(130, 18, 226, 114), mini0=(0, 138, 64, 170), mini1=(66, 138, 130, 170), mini2=(132, 138, 196, 170),
                                                        rubber=(130, 0, 256, 16), env_black=(198, 138, 256, 146))),
                   tex("EasterBand", (128, 16), "glow", reg=dict(band=(0, 0, 128, 16)))])
ZC, EH, ER = .50, .86, .31                                                     # egg centre, height, radius
MINI = [(-.44, -.30, "mini0", ("yellow", .78), 12), (.04, -.52, "mini1", ("cyan", .72), -8), (.46, -.24, "mini2", ("magenta", .74), 14)]
B0, B1 = .40, .48                                                              # glowing band bottom and top


def egg(n, zc=ZC, h=EH, r=ER):
    return [(max(r * math.sin(math.pi * k / n) * (1 - .15 * math.cos(math.pi * k / n)), .004), zc + h / 2 * math.cos(math.pi * k / n)) for k in range(n + 1)]


def vpos(z, n=200):
    """Distance down the egg's side from its top to height z, the way the egg picture is laid out."""
    P = egg(n); L = 0
    for (r0, z0), (r1, z1) in zip(P, P[1:]):
        if z1 <= z: return L + math.hypot(r1 - r0, z1 - z0) * (z0 - z) / max(z0 - z1, 1e-6)
        L += math.hypot(r1 - r0, z1 - z0)
    return L


def paint(A):
    a, g = A
    fill_std(A[:1], dict(rubber=("rubber", .14), env_black=("env", "black", 1, .30)))
    H = vpos(-9); W = math.pi * ER; v = lambda z: H - vpos(z)
    c = Cv(a, "egg", W, H, lambda h, w: painted(h, w, "red", .46, .06, .01), key="easteregg")
    for x in (W / 2 - .08, W / 2 + .08): c.fill(c.rect(x - .018, -1, x + .018, 9), "white", .92)
    c.fill(c.rect(-1, v(B1) + .004, 9, v(B1) + .040), "white", .92); c.fill(c.rect(-1, v(B0) - .040, 9, v(B0) - .004), "white", .92)
    for i in range(int(W / .036) + 1):
        for z0 in (v(B1) + .004, v(B0) - .040):
            for j in range(2):
                if (i + j) % 2: c.fill(c.rect(i * .036, z0 + j * .018, i * .036 + .036, z0 + j * .018 + .018), "black", .05)
    c.fill(c.line([(x * .05, v(.88) + (.025 if x % 2 else -.025)) for x in range(int(W / .05) + 2)], .014), "yellow", .78)
    for i in range(int(W / .09) + 1): c.fill(c.disc(i * .09 + .045, v(.24), .022), "cyan" if i % 2 else "magenta", .74)
    c.fill(c.disc(W / 2, v(.31), .075), "white", .94); c.text("27", W / 2, v(.31), .085, "black", .06, fnt="race", maxw=.12)
    c.fill(c.rect(W / 2 - .15, v(.70) - .075, W / 2 + .15, v(.70) + .075, .02), "black", .06); c.logo(W / 2, v(.70), .26, .13, "print", mark="ccr", name="Egg"); c.done()
    c = Cv(a, "sidewall", .72, .72, lambda h, w: rubber(h, w, .13))
    for i, ch in enumerate("CCR RACING SLICK  EASTER 2027  "):
        q = math.pi / 2 - TAU * i / 31; c.text(ch, .36 + .29 * math.cos(q), .36 + .29 * math.sin(q), .032, "yellow" if 17 <= i <= 28 else "white", .85, fnt="race", rot=math.degrees(q) - 90)
    c.done()
    for _, _, reg, (rp, lv), _ in MINI:
        c = Cv(a, reg, .24, .12, lambda h, w, rp=rp, lv=lv: painted(h, w, rp, lv, .05, .01))
        for i in range(14):
            for j in range(2):
                if (i + j) % 2: c.fill(c.rect(i * .018, .051 + j * .009, i * .018 + .018, .051 + j * .009 + .009), "black", .05)
                else: c.fill(c.rect(i * .018, .051 + j * .009, i * .018 + .018, .051 + j * .009 + .009), "white", .95)
        c.done()
    c = Cv(g, "band", math.pi * ER, B1 - B0, None); c.img[:] = np.array([1.0, .42, .78], np.float32)
    c.text("HAPPY EASTER 2027", W / 2, (B1 - B0) / 2, .046, "white", .98, fnt="race", spacing=.08, maxw=W - .10)
    c.done()


def build(m):
    d = m.lod; sg = m.q(16, 12, 8)
    # the slick as an egg cup, sidewall up
    prof = [(.33, .18), (.36, .14), (.36, .04), (.33, 0), (.25, 0), (.22, .04), (.22, .14), (.25, .18)] if d == 0 else [(.36, .18), (.36, 0), (.22, 0), (.22, .18)]
    m.lathe(prof, m.q(16, 10, 8), "rubber", angle=50)
    disk(m, (0, 0, .182), .355, m.q(20, 12, 8), "sidewall", n=UP, r0=.225, up=(0, 1, 0))
    # the egg, its glowing band, and three mini eggs
    wrap(m, egg(m.q(10, 7, 5)), sg, "egg", per=sg // 2, turn=-90)
    rb = lambda z: max(r for r, zz in egg(200) if abs(zz - z) < .004) + .004
    wrap(m, [(rb(B1), B1), (rb(B0), B0)], sg, "band", per=sg // 2, turn=-90, ao=False)
    if d < 2:
        for x, y, reg, _, tilt in MINI:
            with m.at(T(x, y, 0) @ R(tilt, 'Y')): m.lathe(egg(m.q(5, 4), .095, .19, .075), m.q(8, 6), reg, angle=50)
    m.col_box((-.36, -.36, 0), (.36, .36, .18)); m.col_box((-ER, -ER, .18), (ER, ER, ZC + EH / 2))
