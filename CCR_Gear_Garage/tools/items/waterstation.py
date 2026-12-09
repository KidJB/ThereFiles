"""CCR-086 Pit Crew Water Station: a red CCR PIT HYDRATION water cooler with a clear blue water jug wearing a CCR label, blue and red taps over a black
drip tray, a chrome cup dispenser on its side, and a red CCR WATER crate of six capped bottles on the floor beside it."""
from items.common import *

PLACE = "floor"
SHOT = dict(az=-26, el=12)
CLOSE = (-14, 8, .48, (.08, -.15, .80))
LAYOUT = dict(tex=[tex("WaterStation", (256, 128), reg=dict(cabinetF=(0, 0, 44, 128), jugl=(46, 0, 174, 28), crate=(46, 30, 110, 68), bottle=(112, 30, 136, 60), tray=(138, 30, 170, 46),
                                                         env_black=(176, 0, 256, 6), env_chrome=(176, 8, 256, 14), redpaint=(176, 16, 256, 22), bluepaint=(176, 24, 256, 30), whiteplastic=(176, 32, 256, 38))),
                   tex("WaterStationJug", (64, 64), "glass", reg=dict(jug=(0, 0, 64, 64)))])                 # glass last, so it draws over what is inside
CW, CHT, JR = .16, .95, .142                                                   # cabinet half width, height, jug radius
JUG = [(.001, 1.46), (.08, 1.455), (.13, 1.43), (JR, 1.38), (JR, 1.12), (.13, 1.07), (.06, 1.02), (.035, 1.0), (.035, .96)]
BOT = [(x, y) for x in (.37, .46, .55) for y in (-.13, -.04)]


def paint(A):
    a, gl = A
    fill_std(A[:1], dict(env_black=("env", "black", 1, .30), env_chrome=("env", "chrome"), redpaint=("painted", "red", .46, .06, .01), bluepaint=("painted", "blue", .50, .06, .01),
                         whiteplastic=("plastic", "white", .92)))
    c = Cv(a, "cabinetF", 2 * CW, CHT, lambda h, w: painted(h, w, "red", .46, .06, .01), key="waterstation")
    c.fill(c.rect(.04, .54, .28, .84, .02), "black", .06); c.fill(c.rect(-1, .90, 9, 9), "black", .08)
    c.text("CCR", CW, .33, .095, "white", .95, fnt="race", spacing=.06, maxw=.25); c.text("PIT HYDRATION", CW, .245, .024, "white", .95, fnt="race", spacing=.12, maxw=.27)
    c.text("STAY COOL", CW, .13, .022, "black", .08, fnt="din", spacing=.3, maxw=.24); c.done()
    W = math.pi * (JR + .004); c = Cv(a, "jugl", W, .10, lambda h, w: flatc(h, w, "white", .92))
    c.fill(c.rect(-1, .072, 9, .088), "blue", .50); c.fill(c.rect(-1, .012, 9, .028), "blue", .50)
    c.text("CCR", W / 2 - .09, .050, .034, "red", .46, fnt="race", spacing=.06, maxw=.10); c.text("PURE WATER", W / 2 + .07, .050, .020, "blue", .45, fnt="race", spacing=.12, maxw=.17); c.done()
    c = Cv(a, "crate", .32, .20, lambda h, w: plastic(h, w, "red", .46)); c.fill(c.rect(.03, .13, .29, .17, .01), "black", .1)
    c.text("CCR WATER", .16, .075, .040, "white", .95, fnt="race", spacing=.1, maxw=.26); c.done()
    c = Cv(a, "bottle", .10, .23, lambda h, w: flatc(h, w, "cyan", .80)); c.fill(c.rect(-1, .07, 9, .15), "white", .92); c.text("CCR", .05, .11, .026, "blue", .45, fnt="race", maxw=.08); c.done()
    c = Cv(a, "tray", .22, .06, lambda h, w: env(h, w, "black", 1, .30))
    for k in range(9): c.fill(c.rect(.015 + k * .022, .010, .025 + k * .022, .050), "graphite", .40)
    c.done()
    hh, ww = gl.dim("jug"); col, op = glass(hh, ww, base=.34, rim=.18); col = np.clip(col * .45 + np.array([.30, .58, .95], np.float32) * .55, 0, 1); gl.put("jug", col, np.clip(op + .10, 0, .85))


def build(m):
    d = m.lod; sg = m.q(16, 12, 8)
    m.box((-CW, -CW, 0), (CW, CW, CHT), "redpaint", regs=dict(y="cabinetF"), bevel=m.q(.010, 0, 0), skip="z")
    cyl(m, (0, 0, CHT), (0, 0, 1.0), .09, sg, "env_black", "env_black", "b", up=Z)
    for x, reg in ((-.06, "bluepaint"), (.06, "redpaint")):
        m.box((x - .016, -CW - .04, .72), (x + .016, -CW, .755), "env_chrome")
        if d < 2: m.box((x - .014, -CW - .046, .755), (x + .014, -CW - .026, .79), reg)
    m.box((-.11, -CW - .06, .55), (.11, -CW, .58), "env_black", regs=dict(Z="tray"))
    if d < 2:
        m.box((CW, -.07, .80), (CW + .03, -.03, .84), "env_chrome")
        cyl(m, (CW + .07, -.05, .57), (CW + .07, -.05, .90), .04, m.q(10, 8), "env_chrome", "env_chrome", "b", up=Z)
        cyl(m, (CW + .07, -.05, .53), (CW + .07, -.05, .57), .036, m.q(10, 8), "whiteplastic", "whiteplastic", "a", up=Z)
    m.box((.30, -.18, 0), (.62, .03, .20), "redpaint", regs=dict(y="crate", Y="crate"), skip="Zz")
    m.box((.31, -.17, .18), (.61, .02, .19), "env_black", skip="z")
    for i, (x, y) in enumerate(BOT):
        if d > 0 and i % 2: continue
        cyl(m, (x, y, .02), (x, y, .25), .034, m.q(8, 6, 5), "bottle", "bluepaint" if d else "bottle", "b" if d else "", up=Z, angle=50)
        if d == 0: cyl(m, (x, y, .25), (x, y, .31), .034, 8, "bottle", "bluepaint", "b", r2=.015, up=Z, angle=50)
    wrap(m, [(JR + .004, 1.30), (JR + .004, 1.20)], sg, "jugl", per=sg // 2, turn=-90, angle=50)
    m.lathe(JUG if d < 2 else [JUG[i] for i in (0, 2, 4, 5, 7, 8)], sg, "jug", angle=55, ao=False)
    m.col_box((-CW, -CW, 0), (CW, CW, 1.46)); m.col_box((.30, -.18, 0), (.62, .03, .25))
