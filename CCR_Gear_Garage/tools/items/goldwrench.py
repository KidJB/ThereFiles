"""CCR-071 Golden Wrench Award: two giant gold combination wrenches crossed over a red enamel CCR LEGEND medallion, each engraved CCR, red CCR seals on the
ring ends, standing in gold cradles on a stepped black marble pedestal with a gold GOLDEN WRENCH plaque, a soft gold glow behind."""
from items.common import *

PLACE = "floor"
SHOT = dict(az=-20, el=8)
CLOSE = (-10, 6, .42, (0, -.10, 1.05))
LAYOUT = dict(tex=[tex("GoldWrench", (256, 256), reg=dict(wrench=(0, 0, 256, 58), medal=(0, 60, 96, 156), ringmedal=(98, 60, 162, 124), plaque=(98, 126, 226, 190), marble=(0, 158, 96, 254),
                                                         env_gold=(98, 192, 256, 200), env_black=(98, 202, 256, 210), goldtrim=(98, 212, 256, 220))),
                   tex("GoldWrenchHalo", (128, 128), "halo", reg=dict(halo=(0, 0, 128, 128)))])
ZC, ANG = 1.05, 50                                                             # crossing height, wrench angle from flat
RC, RR, HC, HR, HW = -.48, .11, .48, .12, .035                                # ring end centre and radius, open end centre and radius, handle half width
SLOT, SW = 15, .045                                                            # jaw tilt, jaw half width


def outline(n):
    P = []
    a0 = math.degrees(math.asin(HW / RR))
    for k in range(n + 1):                                                     # ring end, round the back
        q = math.radians(a0 + (360 - 2 * a0) * k / n); P.append((RC + RR * math.cos(q), RR * math.sin(q)))
    h0 = math.degrees(math.asin(HW / HR)); j0 = math.degrees(math.asin(SW / HR)); s = math.radians(SLOT)
    for k in range(n // 2 + 1):                                                # open end, bottom arc up to the jaw
        q = math.radians(180 + h0 + (360 + SLOT - j0 - 180 - h0) * k / (n // 2)); P.append((HC + HR * math.cos(q), HR * math.sin(q)))
    for q in range(-90, -271, -45):                                            # into the jaw and round its bottom
        u, v = SW * math.cos(math.radians(q)) - .005, SW * math.sin(math.radians(q))
        P.append((HC + u * math.cos(s) - v * math.sin(s), u * math.sin(s) + v * math.cos(s)))
    for k in range(n // 2 + 1):                                                # top arc back to the handle
        q = math.radians(SLOT + j0 + (180 - h0 - SLOT - j0) * k / (n // 2)); P.append((HC + HR * math.cos(q), HR * math.sin(q)))
    P = P[::-1]
    area = sum(P[i][0] * P[(i + 1) % len(P)][1] - P[(i + 1) % len(P)][0] * P[i][1] for i in range(len(P)))
    return P if area > 0 else P[::-1]


def paint(A):
    a, hl = A
    fill_std(A[:1], dict(env_gold=("env", "gold", .75, .64), env_black=("env", "black", 1, .30), goldtrim=("env", "gold", .9, .55)))
    P = outline(16); xs = [p[0] for p in P]; zs = [p[1] for p in P]; x0, z0 = min(xs), min(zs)
    c = Cv(a, "wrench", max(xs) - x0, max(zs) - z0, lambda h, w: env(h, w, "gold", .72, .66), key="goldwrench")
    for z in (-.022, .022): c.fill(c.rect(-.36 - x0, z - z0 - .002, .34 - x0, z - z0 + .002), "bronze", .40)
    for x in (-.27, .25): c.text("CCR", x - x0, -z0, .040, "bronze", .36, fnt="race", spacing=.08, maxw=.18)
    c.done()
    c = Cv(a, "medal", .30, .30, lambda h, w: env(h, w, "gold", .75, .64)); c.fill(c.disc(.15, .15, .118), "red", .40); c.fill(c.ring(.15, .15, .118, .006), "bronze", .4)
    c.logo(.15, .165, .17, .085, "print", mark="ccr", name="Medal")
    for i, ch in enumerate("LEGEND"):
        q = math.radians(-115 + i * 10); c.text(ch, .15 + .088 * math.cos(q), .15 + .088 * math.sin(q), .020, "gold", .7, fnt="race", rot=math.degrees(q) + 90)
    c.done()
    c = Cv(a, "ringmedal", .14, .14, lambda h, w: env(h, w, "gold", .75, .64)); c.fill(c.disc(.07, .07, .058), "red", .40); c.text("CCR", .07, .07, .030, "white", .92, fnt="race"); c.done()
    c = Cv(a, "plaque", .56, .28, lambda h, w: env(h, w, "gold", .75, .64)); c.fill(c.frame(.012, .012, .548, .268, .006, .02), "bronze", .4)
    c.text("GOLDEN WRENCH", .28, .175, .056, "black", .10, fnt="race", spacing=.08, maxw=.48); c.text("CCR CREW CHIEF HALL OF FAME", .28, .095, .020, "black", .15, fnt="din", spacing=.2, maxw=.48)
    c.logo(.28, .045, .10, .05, "print", mark="ccr", name="Plaque"); c.done()
    c = Cv(a, "marble", .60, .60, lambda h, w: flatc(h, w, "black", .10)); n = fbm(c.h, c.w, 7, 11, 4); v = np.clip(1 - np.abs(n - .5) * 14, 0, 1)
    c.fill(v.astype(np.float32), "white", .55, .45); c.done()
    h, w = hl.dim("halo"); yy, xx = np.mgrid[0:h, 0:w]; X_, Y_ = (xx + .5) / w - .5, (yy + .5) / h - .5; r = np.hypot(X_, Y_) * 2; an = np.arctan2(Y_, X_)
    al = np.clip(1 - r, 0, 1) ** 1.6 * (.55 + .35 * np.clip(np.cos(an * 12), 0, 1) ** 4) * .9
    hl.put("halo", np.concatenate([np.ones((h, w, 3), np.float32) * np.array([1.0, .80, .35], np.float32), al[..., None].astype(np.float32)], -1))


def build(m):
    d = m.lod; P = outline(m.q(16, 8, 4))
    m.box((-.42, -.32, 0), (.42, .32, .10), "env_black", regs=dict(x="marble", X="marble", y="marble", Y="marble", Z="marble"), bevel=m.q(.010, 0, 0), skip="z")
    m.box((-.32, -.22, .10), (.32, .22, .45), "env_black", regs=dict(x="marble", X="marble", y="marble", Y="marble"), skip="zZ")
    m.box((-.36, -.26, .45), (.36, .26, .50), "goldtrim", bevel=m.q(.008, 0, 0))
    quad(m, [(-.28, -.223, .14), (.28, -.223, .14), (.28, -.223, .42), (-.28, -.223, .42)], "plaque", orient=FR)
    for s, y in ((1, -.03), (-1, .03)):                                       # wrench A in front, open end up right; wrench B behind, mirrored
        with m.at(T(0, y, ZC) @ R(-ANG * s, 'Y')):
            Q = P if s > 0 else [(-x, z) for x, z in P[::-1]]
            m.prism(Q, -.025, .025, "wrench", side_reg="env_gold", back_reg="env_gold", angle=40)
            if d < 2: disk(m, (RC * s, -.028, 0), .07, m.q(14, 10), "ringmedal", n=FR, ao=False)
        rx, rz = RC * math.cos(math.radians(ANG)) * s, ZC - abs(RC) * math.sin(math.radians(ANG))
        m.box((rx - .07, -.08, .50), (rx + .07, .08, rz - RR + .02), "goldtrim", bevel=m.q(.006, 0, 0), skip="z")
    cyl(m, (0, -.06, ZC), (0, -.09, ZC), .14, m.q(20, 14, 8), "env_gold", "medal", "b", up=Z, angle=40)
    if d < 2:
        for o, n_ in ((.10, FR), (.105, BK)):
            P4 = [(-.75, o, ZC - .75), (.75, o, ZC - .75), (.75, o, ZC + .75), (-.75, o, ZC + .75)]
            quad(m, P4 if n_ is FR else [P4[1], P4[0], P4[3], P4[2]], "halo", orient=n_, ao=False)
    m.col_box((-.42, -.32, 0), (.42, .32, .50)); m.col_box((-.50, -.10, .50), (.50, .10, ZC + .50))
