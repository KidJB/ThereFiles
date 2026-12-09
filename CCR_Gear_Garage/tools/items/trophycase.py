"""CCR-029 Hall Of Fame Trophy Cabinet: a walnut and gold display cabinet with a lit HALL OF FAME header, a lit red velvet back, glass doors and sides, and CCR trophies on velvet shelves: a big gold cup, silver and bronze cups, a gold star, crossed flags, a champions' frame and a medal."""
from items.common import *

PLACE = "floor"
SHOT = dict(az=-24, el=8)
CLOSE = (-10, 4, .85, (0, -.10, 1.10))
LAYOUT = dict(tex=[
    tex("TrophyCase", (256, 128), reg=dict(lower=(0, 0, 128, 68), walnut=(130, 0, 194, 64), velvet=(196, 0, 256, 30), env_gold=(196, 32, 256, 44), env_chrome=(196, 46, 256, 58), env_bronze=(196, 60, 256, 72),
                                           env_black=(196, 74, 256, 86), plaque=(0, 70, 64, 102), flag=(66, 70, 98, 94), photo=(100, 70, 140, 110), medal=(142, 70, 174, 102), env_red=(196, 88, 256, 100))),
    tex("TrophyGlow", (256, 128), "glow", reg=dict(back=(0, 0, 88, 128), header=(90, 0, 256, 34), lamp=(90, 36, 122, 52))),
    tex("TrophyGlass", (128, 64), "glass", reg=dict(gfront=(0, 0, 64, 64), gside=(66, 0, 98, 64)))])
W2, D2 = .45, .21                                                             # half width and depth
ZL, ZC = .48, 1.72                                                            # the display: floor and ceiling
SH = [.900, 1.300]                                                            # shelves (their underside)
CUP = [(.085, .36), (.080, .33), (.066, .27), (.040, .22), (.016, .19), (.014, .14), (.040, .10), (.046, .085)]   # gold cup, top first


def wood(h, w):
    f, g = grid(h, w); base = painted(h, w, "walnut", .40, .06, .015); gr = .5 + .5 * np.sin(f * 90 + 6 * np.sin(g * 9 + f * 3))
    fine = .5 + .5 * np.sin(f * 420 + 3 * np.sin(g * 30))
    return np.clip(base * (.90 + .06 * gr[..., None] + .05 * fine[..., None]), 0, 1)


def paint(A):
    a, g, gl = A
    fill_std(A, dict(env_gold=("env", "gold", .75, .64), env_chrome=("env", "chrome"), env_bronze=("env", "bronze", .7, .55), env_black=("env", "black", 1, .30), env_red=("env", "red", .95),
                     velvet=("fabric", "red", .34, 40)))
    h, w = a.dim("walnut"); a.put("walnut", wood(h, w))
    c = Cv(a, "lower", 2 * W2, ZL, wood, key="trophycase"); c.fill(c.rect(-1, -1, 9, .06), "black", .12); c.fill(c.rect(-1, .06, 9, .068), "gold", .7)
    for x0, x1 in ((.03, .44), (.46, .87)): c.fill(c.frame(x0, .10, x1, .44, .005), "gold", .7)
    for x in (.425, .475): c.fill(c.disc(x, .27, .010), "gold", .72)
    c.logo(.235, .27, .32, .24, "print", mark="stack", name="Lower doors, left"); c.text("HALL OF FAME", .665, .30, .034, "gold", .72, fnt="race"); c.text("CCR GEAR GARAGE", .665, .235, .016, "gold", .66, fnt="din", spacing=.2)
    c.done()
    c = Cv(a, "plaque", .14, .07, lambda h, w: brushed(h, w, "gold", .62), key="trophycase"); c.logo(.07, .035, .11, .05, "engrave", mark="wide", name="Trophy plaques"); c.done()
    h, w = a.dim("flag"); a.put("flag", checker(h, w, 6, 4))
    c = Cv(a, "photo", .14, .14, lambda h, w: flatc(h, w, "black", .12), key="trophycase"); c.fill(c.frame(0, 0, .14, .14, .012), "gold", .7)
    c.logo(.07, .085, .10, .05, "print", mark="ccr", name="Champions' frame"); c.text("CHAMPIONS", .07, .045, .013, "gold", .72, fnt="race"); c.text("2026", .07, .027, .011, "white", .85, fnt="din"); c.done()
    c = Cv(a, "medal", .09, .09, lambda h, w: brushed(h, w, "gold", .64), key="trophycase"); c.fill(c.sdf(np.abs(np.hypot(c.X - .045, c.Z - .045) - .040) - .002), "gold", .45)
    c.logo(.045, .045, .062, .062, "engrave", mark="badge", name="Medal"); c.done()
    # lit parts: the velvet back with a pool of light in each bay, the header, the ceiling lamp
    c = Cv(g, "back", 2 * W2 - .04, ZC - ZL, lambda h, w: fabric(h, w, "red", .26, 50), key="trophycase")
    for z0, z1 in ((0, SH[0] - ZL), (SH[0] - ZL + .018, SH[1] - ZL), (SH[1] - ZL + .018, ZC - ZL)):
        zc = z1 - .02; L = np.exp(-(((c.X - c.W / 2) / .34) ** 2 + ((c.Z - zc) / (z1 - z0)) ** 2)) * (c.Z > z0) * (c.Z < z1); c.fill(L.astype(np.float32), "red", .62, .8)
    c.fill(c.frame(.01, .01, c.W - .01, c.H - .01, .004), "gold", .66); c.done()
    c = Cv(g, "header", .84, .16, lambda h, w: flatc(h, w, "black", .10), key="trophycase"); c.fill(c.frame(.008, .008, .832, .152, .006), "gold", .72)
    c.logo(.17, .08, .22, .10, "print", mark="wide", name="Header, lit"); c.text("HALL OF FAME", .52, .088, .052, "gold", .80, fnt="race")
    for x in (.36, .68): c.fill(c.poly([(x + (.012 if j % 2 == 0 else .005) * math.sin(math.pi * j / 5), .040 + (.012 if j % 2 == 0 else .005) * math.cos(math.pi * j / 5)) for j in range(10)]), "gold", .8)
    c.text("CCR GEAR GARAGE", .52, .040, .016, "white", .9, fnt="din", spacing=.25); c.done()
    h, w = g.dim("lamp"); g.put("lamp", np.ones((h, w, 3), np.float32) * np.array([1, .93, .78], np.float32))
    # glass: a faint tint, two highlight streaks, and CCR etched in the low corners of the doors
    for reg, W_, etch in (("gfront", 2 * W2 - .04, True), ("gside", 2 * D2 - .04, False)):
        c = Cv(gl, reg, W_, ZC - ZL, lambda h, w: np.ones((h, w, 3), np.float32) * np.array([.80, .88, .92], np.float32))
        s = c.X + .55 * c.Z; op = .08 + .26 * ((np.abs(np.mod(s, .9) - .30) < .035) | (np.abs(np.mod(s, .9) - .40) < .012))
        if etch:
            for x in (.14, c.W - .14): op = np.maximum(op, .55 * c.text_m("CCR", x, .07, .045, "race"))
        c.al = op.astype(np.float32); c.done()


def cup(m, x, z, k, reg, seg, handles, full=True):
    with m.at(T(x, 0, z) @ Sc(k)):
        m.box((-.062, -.062, 0), (.062, .062, .085), "env_black", regs=dict(y="plaque"), skip="z")
        m.lathe(CUP if full else [CUP[i] for i in (0, 2, 3, 4, 5, 7)], seg, reg, angle=40)
        disk(m, (0, 0, .345), .078, seg, reg, n=UP)
        if handles:
            for s in (-1, 1): m.tube([(s * .074, 0, .315), (s * .125, 0, .305), (s * .120, 0, .235), (s * .050, 0, .215)], .0075, 4, reg, caps=False, angle=70)


def build(m):
    d = m.lod
    m.box((-W2, -D2, 0), (W2, D2, ZL), "walnut", regs=dict(y="lower", Z="velvet"), skip="z")
    m.box((-W2 - .02, -D2 - .02, ZC), (W2 + .02, D2 + .02, ZC + .08), "walnut")
    m.box((-W2 + .03, -D2 - .005, ZC + .08), (W2 - .03, D2 - .01, ZC + .24), "walnut", regs=dict(y="header", Y="header"))
    m.box((-W2 + .01, -D2 - .015, ZC + .24), (W2 - .01, D2 + .005, ZC + .265), "walnut", regs=dict(x="env_gold", X="env_gold", y="env_gold", Y="env_gold"), skip="z")
    for x in (-W2, W2 - .02):
        for y in ((-D2, -D2 + .02), (D2 - .02, D2)): m.box((x, y[0], ZL), (x + .02, y[1], ZC), "walnut", skip="zZ")
    if d < 2: m.box((-.010, -D2 - .004, ZL), (.010, -D2 + .012, ZC), "walnut", skip="zZY")
    for z in SH: m.box((-W2 + .02, -D2 + .02, z), (W2 - .02, D2 - .02, z + .018), "walnut", regs=dict(y="env_gold", Z="velvet"), skip="" if d < 1 else "xXY")
    quad(m, [(-W2 + .02, D2 - .02, ZL), (W2 - .02, D2 - .02, ZL), (W2 - .02, D2 - .02, ZC), (-W2 + .02, D2 - .02, ZC)], "back", orient=FR, ao=False)
    quad(m, [(W2, D2, ZL), (-W2, D2, ZL), (-W2, D2, ZC), (W2, D2, ZC)], "walnut", orient=BK)
    quad(m, [(-.40, -.15, ZC - .002), (.40, -.15, ZC - .002), (.40, .15, ZC - .002), (-.40, .15, ZC - .002)], "lamp", orient=DN, ao=False)
    # trophies
    cup(m, 0, ZL, 1.0, "env_gold", m.q(12, 8, 6), d < 1, d < 1)
    z1, z2 = SH[0] + .018, SH[1] + .018
    if d < 2:
        cup(m, -.27, z1, .72, "env_chrome", m.q(8, 6), d < 1, False); cup(m, .27, z1, .62, "env_bronze", m.q(8, 6), d < 1, False)
        m.box((-.045, -.045, z1), (.045, .045, z1 + .05), "env_black", regs=dict(y="plaque"), skip="z"); rod(m, (0, 0, z1 + .05), (0, 0, z1 + .18), .010, "env_gold", sides=m.q(6, 4))
        st = [((.080 if j % 2 == 0 else .034) * math.sin(math.pi * j / 5), z1 + .25 + (.080 if j % 2 == 0 else .034) * math.cos(math.pi * j / 5)) for j in range(10)]
        m.prism(st, -.012, .012, "env_gold", side_reg="env_gold", angle=40)
        # top shelf: crossed flags, the champions' frame, a medal on a stand
    if d < 1:
        m.box((-.33, -.04, z2), (-.19, .04, z2 + .04), "env_black", regs=dict(y="plaque"))
        for s in (-1, 1):
            top = (-.26 + s * .10, -.005 * s, z2 + .30); rod(m, (-.26 - s * .03, 0, z2 + .04), top, .005, "env_chrome", sides=4)
            strip(m, [top, (top[0] + s * .09, top[1], top[2] - .010)], [(top[0], top[1], top[2] - .065), (top[0] + s * .09, top[1], top[2] - .078)], "flag", orient=FR)
    if d < 2:
        with m.at(T(0, .02, z2) @ R(-10, 'X')): m.box((-.085, -.010, 0), (.085, .010, .170), "env_gold", regs=dict(y="photo"))
    if d < 1:
        m.box((.20, -.04, z2), (.34, .04, z2 + .03), "env_black"); rod(m, (.27, .01, z2 + .03), (.27, .01, z2 + .17), .006, "env_chrome", sides=4)
        cyl(m, (.27, .010, z2 + .135), (.27, -.004, z2 + .135), .055, m.q(12, 8), "env_gold", "medal", "b", up=Z)
        strip(m, [(.235, -.006, z2 + .26), (.27, -.006, z2 + .19)], [(.305, -.006, z2 + .26), (.27, -.006, z2 + .19)], "env_red", orient=FR)
    # glass last: the doors and both sides
    quad(m, [(-W2 + .02, -D2 - .001, ZL), (W2 - .02, -D2 - .001, ZL), (W2 - .02, -D2 - .001, ZC), (-W2 + .02, -D2 - .001, ZC)], "gfront", orient=FR, ao=False)
    for s in (-1, 1):
        x = s * (W2 - .005); P = [(x, -D2 + .02, ZL), (x, D2 - .02, ZL), (x, D2 - .02, ZC), (x, -D2 + .02, ZC)]
        quad(m, P if s > 0 else [P[1], P[0], P[3], P[2]], "gside", orient=(s, 0, 0), ao=False)
    m.col_box((-W2 - .02, -D2 - .02, 0), (W2 + .02, D2 + .02, ZC + .265))
