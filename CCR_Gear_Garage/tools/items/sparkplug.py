"""CCR-067 Spark Plug Floor Lamp: a giant racing spark plug standing on its terminal on a black plinth ringed with blue light: a ribbed white ceramic
body printed CCR IRIDIUM RACING, a steel hex and threads, and a blue spark glowing between the electrodes at the top as the lamp."""
from items.common import *

PLACE = "floor"
SHOT = dict(az=-24, el=8)
CLOSE = (-14, 10, .40, (0, 0, 1.15))
LAYOUT = dict(tex=[tex("SparkPlug", (256, 256), reg=dict(ceramic=(0, 0, 128, 256), basetop=(128, 0, 256, 128), thread=(128, 130, 256, 162), hexsteel=(128, 164, 256, 180),
                                                        env_chrome=(128, 182, 256, 190), env_black=(128, 192, 256, 200), steel=(128, 202, 256, 210))),
                   tex("SparkGlow", (64, 32), "glow", reg=dict(spark=(0, 0, 32, 32), ledring=(32, 0, 64, 8))),
                   tex("SparkHalo", (64, 64), "halo", reg=dict(halo=(0, 0, 64, 64)))])
ZH, ZT, ZE = .95, 1.09, 1.32                                                   # hex bottom, thread bottom, thread top
SPARK = (0, 0, 1.415)


def ins(d):
    ribs = (4, 2, 0)[d]
    P = [(.110, ZH), (.100, .90), (.095, .84), (.095, .48)]
    for k in range(ribs):
        z = .46 - k * (.22 / ribs); P += [(.108, z), (.088, z - .11 / ribs)]
    return P + [(.060, .22)]


def paint(A):
    a, g, hl = A
    fill_std(A[:1], dict(env_chrome=("env", "chrome"), env_black=("env", "black", 1, .30), steel=("brushed", "steel", .55, .14), hexsteel=("brushed", "steel", .60, .16)))
    c = Cv(a, "ceramic", math.pi * .10, .80, lambda h, w: flatc(h, w, "white", .90), key="sparkplug")
    c.fill(c.rect(-1, .69, 9, .70), "smoke", .6); c.text("CCR", c.W / 2, .54, .11, "red", .46, fnt="race", spacing=.06, rot=90, maxw=.36)
    c.text("IRIDIUM RACING", c.W / 2 - .07, .54, .026, "black", .1, fnt="din", spacing=.2, rot=90, maxw=.36); c.done()
    c = Cv(a, "basetop", .52, .52, lambda h, w: plastic(h, w, "black", .12)); c.fill(c.ring(.26, .26, .215, .006), "red", .46)
    for i, ch in enumerate("CCR GEAR GARAGE  SPARK LAMP  "):
        q = math.pi / 2 - TAU * i / 29; c.text(ch, .26 + .185 * math.cos(q), .26 + .185 * math.sin(q), .026, "white", .9, fnt="race", rot=math.degrees(q) - 90)
    c.done()
    c = Cv(a, "thread", .40, .23, lambda h, w: brushed(h, w, "steel", .58, .14))
    for k in range(-4, 16): c.dark(c.line([(k * .025, 0), (k * .025 + .06, .23)], .006), .35)
    c.done()
    h, w = g.dim("spark"); yy, xx = np.mgrid[0:h, 0:w]; r = np.hypot((xx + .5) / w - .5, (yy + .5) / h - .5) * 2
    g.put("spark", np.clip(np.array([.55, .80, 1.0], np.float32) * (1.3 - r[..., None]) + .3 * (r[..., None] < .3), 0, 1))
    h, w = g.dim("ledring"); g.put("ledring", np.ones((h, w, 3), np.float32) * np.array([.25, .55, 1.0], np.float32))
    h, w = hl.dim("halo"); yy, xx = np.mgrid[0:h, 0:w]; r = np.hypot((xx + .5) / w - .5, (yy + .5) / h - .5) * 2
    hl.put("halo", np.concatenate([np.ones((h, w, 3), np.float32) * np.array([.45, .70, 1.0], np.float32), (np.clip(1 - r, 0, 1) ** 2 * .85)[..., None].astype(np.float32)], -1))


def build(m):
    d = m.lod; sg = m.q(16, 10, 8)
    cyl(m, (0, 0, 0), (0, 0, .08), .26, m.q(20, 14, 8), "env_black", "basetop", "b", up=Y, angle=50)
    if d < 2: cyl(m, (0, 0, .025), (0, 0, .045), .262, m.q(20, 14), "ledring", None, "", ao=False)
    cyl(m, (0, 0, .08), (0, 0, .16), .055, m.q(10, 6, 6), "env_chrome", None, "")
    if d < 2: cyl(m, (0, 0, .16), (0, 0, .22), .032, m.q(8, 6), "env_chrome", None, "")
    wrap(m, ins(d), sg, "ceramic", per=sg // 2, turn=-90)
    cyl(m, (0, 0, ZH), (0, 0, ZH + .12), .17, 6, "hexsteel", "hexsteel", "ab", angle=20)
    if d < 2: cyl(m, (0, 0, ZH + .12), (0, 0, ZT), .15, m.q(16, 10), "env_chrome", None, "")
    cyl(m, (0, 0, ZT), (0, 0, ZE), .12, sg, "thread", "steel", "b", angle=50)
    cyl(m, (0, 0, ZE), (0, 0, ZE + .05), .055, m.q(10, 6, 6), "env_chrome", "env_chrome", "b", r2=.030)                   # insulator nose
    if d < 2: cyl(m, (0, 0, ZE + .05), (0, 0, 1.392), .012, m.q(6, 4), "env_chrome", "env_chrome", "b")                         # centre electrode
    m.box((.085, -.018, ZE), (.112, .018, 1.455), "steel", skip="z"); m.box((-.025, -.018, 1.432), (.112, .018, 1.458), "steel")   # ground electrode
    # the spark: two crossed glow cards and a soft halo
    for ang in ((0, -1, 0), (1, 0, 0)):
        n = Vector(ang); e = Vector((n.y * -1, n.x, 0)) if abs(n.y) > .5 else Vector((0, 1, 0)); c = Vector(SPARK); s = .035
        P = [c - e * s - Vector((0, 0, s)), c + e * s - Vector((0, 0, s)), c + e * s + Vector((0, 0, s)), c - e * s + Vector((0, 0, s))]
        quad(m, P, "spark", orient=tuple(n), ao=False); quad(m, [P[1], P[0], P[3], P[2]], "spark", orient=tuple(-n), ao=False)
        if d < 2:
            s = .26; P = [c - e * s - Vector((0, 0, s)), c + e * s - Vector((0, 0, s)), c + e * s + Vector((0, 0, s)), c - e * s + Vector((0, 0, s))]
            quad(m, P, "halo", orient=tuple(n), ao=False); quad(m, [P[1], P[0], P[3], P[2]], "halo", orient=tuple(-n), ao=False)
    m.col_box((-.26, -.26, 0), (.26, .26, .08)); m.col_box((-.17, -.17, .08), (.17, .17, 1.46))
