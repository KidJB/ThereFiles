"""CCR-030 Holiday Tire Wreath: a CCR racing slick with white sidewall lettering hung as a wreath, a pine garland with red and gold ornaments and glowing lights, a red bow, and a CCR tag reading Happy Holidays 2026."""
from items.common import *

PLACE = "wall"
SHOT = dict(az=-16, el=6)
CLOSE = (-10, 4, .50, (0, -.12, .44))
LAYOUT = dict(tex=[
    tex("TireWreath", (256, 256), reg=dict(tire=(0, 0, 256, 80), tag=(0, 82, 96, 140), ribbon=(98, 82, 162, 114), garland=(164, 82, 228, 114), env_gold=(230, 82, 256, 96), env_red=(230, 98, 256, 112),
                                           env_black=(98, 116, 162, 130))),
    tex("WreathPine", (128, 64), "cutout", reg=dict(pine=(0, 0, 128, 64))),
    tex("WreathLights", (64, 64), "halo", reg=dict(hr=(0, 0, 32, 32), hg=(32, 0, 64, 32), hy=(0, 32, 32, 64), hb=(32, 32, 64, 64)))])
ZC, RC, SD, SR = .36, .225, .070, .075                                        # tire centre height, section centre radius, section half depth and half height
YC = -SD                                                                      # the section centre (the back of the tire touches the wall)
RG, YG = .238, -2 * SD - .012                                                 # the garland: radius and depth
GA = 104.0                                                                    # the garland runs from -GA to +GA degrees (0 = the bottom)
TW, TH = 1.414, .52                                                           # the tire's texture: round the tire, and round the section
K = 1.25                                                                      # the whole wreath is built at this scale


def at(phi, r, y): p = math.radians(phi); return (r * math.sin(phi * 0 + p), y, ZC - r * math.cos(p))


def paint(A):
    a, pn, hl = A
    RAMP["pine"] = [(6, 26, 14), (14, 50, 28), (28, 82, 44), (60, 120, 74), (226, 236, 240)]
    fill_std(A, dict(env_gold=("env", "gold", .75, .64), env_red=("env", "red", .95), env_black=("env", "black", 1, .30)))
    # the tire: Z = 0.75 H is the tread, 0.5 H the front sidewall, 0.25 H the inside; X runs round the tire with the top in the middle
    c = Cv(a, "tire", TW, TH, lambda h, w: rubber(h, w, .16), key="tirewreath")
    tz = TH * .75; c.fill(((np.abs(c.Z - tz) < .060) & ((np.mod(c.X, .045) < .010) | (np.abs(c.Z - tz) < .006))).astype(np.float32), "black", .05)
    sz = TH * .5
    for e in (-.058, .058): c.fill(c.rect(-1, sz + e - .004, 9, sz + e + .004), "red", .5)
    c.text("CCR RACING", TW * .5, sz, .036, "white", .9, fnt="race", spacing=.25)
    for x in (TW * .5 - .33, TW * .5 + .33): c.fill(c.poly([(x + (.016 if j % 2 == 0 else .007) * math.sin(math.pi * j / 5), sz + (.016 if j % 2 == 0 else .007) * math.cos(math.pi * j / 5)) for j in range(10)]), "white", .9)
    c.text("HOLIDAY SLICK", TW * .5 - .52, sz, .020, "white", .85, fnt="din", spacing=.2); c.text("SIZE 2026", TW * .5 + .52, sz, .020, "white", .85, fnt="din", spacing=.2); c.done()
    c = Cv(a, "tag", .22, .13, lambda h, w: painted(h, w, "white", .86, .04, .01), key="tirewreath"); c.fill(c.frame(.006, .006, .214, .124, .005), "red", .5)
    c.logo(.11, .086, .16, .055, "print", mark="wide", name="Holiday tag"); c.text("HAPPY HOLIDAYS", .11, .043, .013, "red", .5, fnt="race", spacing=.04, maxw=.18); c.text("2026", .11, .022, .013, "black", .25, fnt="din", spacing=.3)
    for x in (.030, .190): c.fill(c.poly([(x + (.010 if j % 2 == 0 else .004) * math.sin(math.pi * j / 5), .032 + (.010 if j % 2 == 0 else .004) * math.cos(math.pi * j / 5)) for j in range(10)]), "gold", .72)
    c.done()
    c = Cv(a, "ribbon", .12, .06, lambda h, w: painted(h, w, "red", .50, .08)); c.fill(c.rect(-1, .006, 9, .010), "gold", .72); c.fill(c.rect(-1, .050, 9, .054), "gold", .72); c.done()
    c = Cv(a, "garland", .20, .10, lambda h, w: flatc(h, w, "pine", .30)); rng = np.random.default_rng(4)
    for _ in range(160):
        x0, z0 = rng.random() * .2, rng.random() * .1; an = rng.random() * math.pi; L = .010 + .008 * rng.random()
        c.fill(c.line([(x0, z0), (x0 + L * math.cos(an), z0 + L * math.sin(an))], .0012), "pine", .45 + .25 * rng.random())
    c.done()
    # pine bough cut-out: a twig with needles both ways
    c = Cv(pn, "pine", .20, .10, lambda h, w: flatc(h, w, "pine", .30)); M_ = np.zeros((c.h, c.w), np.float32); rng = np.random.default_rng(9)
    tw = c.line([(.005, .05), (.195, .05)], .0022); M_ = np.maximum(M_, tw); c.fill(tw, "walnut", .30)
    for i in range(70):
        x0 = .008 + .185 * i / 70; s = 1 if i % 2 else -1; ln = .030 + .014 * rng.random() - .010 * abs(x0 - .1) / .1
        an = math.radians(s * (50 + 20 * rng.random())); P2 = (x0 + ln * math.cos(an) * .6, .05 + ln * math.sin(an)); nd = c.line([(x0, .05), P2], .0016)
        M_ = np.maximum(M_, nd); c.fill(nd, "pine", .38 + .30 * rng.random())
    c.al = None; c.done(); ys, xs = pn.box("pine"); h, w = pn.dim("pine"); pn.a[ys, xs, 3] = np.clip(resize(M_, h, w), 0, 1)
    # light bulbs: a hot core and a soft glow
    for reg, col in (("hr", (1, .16, .12)), ("hg", (.20, 1, .30)), ("hy", (1, .80, .25)), ("hb", (.30, .55, 1))):
        hh, ww = hl.dim(reg); y_, x_ = np.mgrid[0:hh, 0:ww]; r = np.hypot((x_ + .5) / ww * 2 - 1, (y_ + .5) / hh * 2 - 1)
        gl_ = np.clip(np.exp(-(r / .42) ** 2) * 1.2, 0, 1); core = np.clip(np.exp(-(r / .16) ** 2) * 1.4, 0, 1); cc = np.array(col, np.float32)
        rgb = cc * (1 - core[..., None]) + core[..., None]; hl.put(reg, np.concatenate([rgb.astype(np.float32), gl_[..., None].astype(np.float32)], -1))


def build(m):
    with m.at(Sc(K)): wreath(m)


def wreath(m):
    d = m.lod; ns = m.q(22, 14, 10); sd = m.q(8, 6, 6)
    # the tire: a closed tube with a squared-off section; the top of the tire is in the middle of its picture
    path = [(RC * math.sin(TAU * i / ns), YC, ZC - RC * math.cos(TAU * i / ns)) for i in range(ns)]
    m.tube(path, 1.0, sd, "tire", closed=True, up=(0, -1, 0), shape=lambda v, u: (-SD * np.sign(math.cos(TAU * v)) * abs(math.cos(TAU * v)) ** .55, -SR * np.sign(math.sin(TAU * v)) * abs(math.sin(TAU * v)) ** .55),
           uv=lambda t, v: (1 - t, 1 - v), angle=60)
    # the garland: a needle rope, pine boughs, ornaments and lights
    n = m.q(12, 7, 4); G = [at(-GA + 2 * GA * i / n, RG, YG) for i in range(n + 1)]
    m.tube(G, .030, m.q(5, 4, 3), "garland", caps=False, angle=70)
    if d < 2:
        for i in range(m.q(18, 8)):
            phi = -GA + 2 * GA * (i + .5) / m.q(18, 8); p = Vector(at(phi, RG + (.012 if i % 2 else -.010), YG - .020)); r = math.radians(phi)
            tg = Vector((math.cos(r), 0, math.sin(r))); no = Vector((math.sin(r), 0, -math.cos(r))); tw = math.radians(25 if i % 2 else -20)
            u = tg * math.cos(tw) + no * math.sin(tw); w = Vector((-u.z, 0, u.x)); L, H_ = .085, .044
            quad(m, [tuple(p - u * L - w * H_), tuple(p + u * L - w * H_), tuple(p + u * L + w * H_), tuple(p - u * L + w * H_)], "pine", orient=FR)
            if d < 1:
                v2 = (Vector((0, -1, 0)) * .7 + no * .7).normalized(); q = p + Vector((0, -.010, 0))
                quad(m, [tuple(q - u * L * .8), tuple(q + u * L * .8), tuple(q + u * L * .8 + v2 * H_ * 1.4), tuple(q - u * L * .8 + v2 * H_ * 1.4)], "pine", orient=tuple(v2.cross(u).normalized() * (1 if v2.cross(u).y < 0 else -1)))
        for i, phi in enumerate(np.linspace(-GA + 14, GA - 14, m.q(8, 5))):
            if abs(phi) < 18: continue
            p = at(phi, RG + (.030 if i % 2 else -.028), YG - .040); m.bead(p, .022, "env_red" if i % 2 else "env_gold")
    cols = ["hr", "hg", "hy", "hb"]
    for i, phi in enumerate(np.linspace(-GA + 6, GA - 6, m.q(16, 10, 6))):
        p = at(phi, RG + .028 * math.sin(i * 1.9), YG - .050); m.card(p, (.050, .050), cols[i % 4])
    if d < 2:
        for i, phi in enumerate(np.linspace(GA + 14, 360 - GA - 14, m.q(9, 5))):                 # lights draped round the top of the tread
            p = at(phi, RC + SR + .004, YC - .030 - .015 * math.sin(i * 2.3)); m.card(p, (.042, .042), cols[(i + 2) % 4])
    # the bow at the bottom
    zk, yk = ZC - RG - .004, YG - .056
    for s in (-1, 1):
        if d < 2: m.tube([(0, yk, zk), (s * .045, yk, zk + .018), (s * .090, yk + .002, zk + .028), (s * .125, yk + .004, zk + .012)], lambda t: .014 + .034 * math.sin(math.pi * t) ** .7,
                          m.q(6, 5), "ribbon", caps=True, up=(0, -1, 0), shape=lambda v, u: (.40 * math.cos(TAU * v), math.sin(TAU * v)), angle=60)
        else: m.card((s * .065, yk, zk + .015), (.12, .06), "ribbon")
        nk = m.q(4, 3, 2); e = (s * .100, zk - .165); dv = Vector((e[0] - s * .008, 0, e[1] - (zk - .010))).normalized(); pp = Vector((-dv.z, 0, dv.x)) * .024
        cl = [Vector((s * .008 + (e[0] - s * .008) * j / nk, yk - .002 + .030 * j / nk, zk - .010 + (e[1] - zk + .010) * j / nk)) for j in range(nk + 1)]
        rows = [[tuple(p - pp) for p in cl], [tuple(p - (dv * .022 if j == nk else Vector())) for j, p in enumerate(cl)], [tuple(p + pp) for p in cl]]
        loft(m, rows, "ribbon", closed=False, orient=FR, angle=40)
    m.box((-.020, yk - .014, zk - .022), (.020, yk + .012, zk + .022), "ribbon", bevel=m.q(.005, 0, 0), skip="Y")
    # the CCR tag hanging in the middle on a ribbon, and the hanging loop over the top
    with m.at(T(0, YC - .030, ZC - .015) @ R(-5, 'Y')):
        m.box((-.110, -.005, -.065), (.110, .005, .065), "env_red", regs=dict(y="tag"))
        if d < 2: strip(m, [(-.010, -.006, .065), (-.010, -.006, RC - SR + .03)], [(.010, -.006, .065), (.010, -.006, RC - SR + .03)], "ribbon", orient=FR)
    if d < 2:
        top = ZC + RC + SR; nail = (0, -.006, top + .13)
        for s in (-1, 1): strip(m, [(s * .040, -.016, top - .02), nail], [(s * .040 + s * .024, -.016, top - .02), (s * .012, -.006, top + .13)], "ribbon", orient=FR)
        m.bead((0, -.012, top + .13), .012, "env_gold")
    m.col_box(tuple(K * v for v in (-RC - SR - .03, -.20, ZC - RC - SR - .18)), tuple(K * v for v in (RC + SR + .03, 0, ZC + RC + SR + .14)))   # raw coordinates, so scaled here
