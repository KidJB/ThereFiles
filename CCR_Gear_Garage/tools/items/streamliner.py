"""CCR-080 Land Speed Streamliner: a big display model of a CCR land speed record car, a long white needle-nosed body with a red side stripe, CCR and
number 80 on both sides, a smoked canopy, a tail fin lettered CCR, a red parachute pack, on chrome posts over a black plinth edged in blue light with a
glowing LAND SPEED RECORD 664.2 KM/H plaque."""
from items.common import *

PLACE = "floor"
SHOT = dict(az=-30, el=12)
CLOSE = (-18, 14, .40, (-.10, -.20, .45))
LAYOUT = dict(tex=[tex("Streamliner", (256, 256), reg=dict(body=(0, 0, 128, 256), fin=(130, 0, 194, 48), finB=(196, 0, 256, 48), canopy=(130, 68, 194, 100), env_black=(130, 102, 256, 110),
                                                          env_chrome=(130, 112, 256, 120), rubber=(130, 122, 256, 130), chute=(130, 132, 194, 164), bodyend=(196, 132, 256, 192))),
                   tex("StreamlinerGlow", (128, 64), "glow", reg=dict(plaque=(0, 0, 128, 48), ledblue=(0, 50, 64, 58)))])
ZB = .55                                                                       # body axis height
PROF = [(.005, 1.15), (.05, 1.00), (.10, .75), (.14, .45), (.16, .10), (.16, -.30), (.14, -.70), (.11, -1.05)]
FIN = [(-1.05, ZB + .08), (-.70, ZB + .12), (-.95, ZB + .45), (-1.08, ZB + .45)]


def plen(P):
    return sum(math.hypot(b[0] - a[0], b[1] - a[1]) for a, b in zip(P, P[1:]))


def paint(A):
    a, g = A
    fill_std(A[:1], dict(env_black=("env", "black", 1, .28), env_chrome=("env", "chrome"), rubber=("rubber", .14), canopy=("env", "smoke", 1, .30), chute=("fabric", "red", .46)))
    W, H = TAU * .16, plen(PROF)                                               # one picture all round: top at 0, -y side at W/4, bottom at W/2, +y side at 3W/4; nose at the top
    c = Cv(a, "body", W, H, lambda h, w: painted(h, w, "white", .90, .05, .01), key="streamliner")
    c.fill(c.rect(W * .40, -1, W * .60, 9), "red", .46); c.fill(c.rect(-1, -1, W * .06, 9), "black", .08); c.fill(c.rect(W * .94, -1, 9, 9), "black", .08)
    for u, rot in ((W / 4, 90), (3 * W / 4, -90)):
        s = 1 if rot == 90 else -1
        c.fill(c.rect(u + .045, -1, u + .075, 9), "red", .46)
        c.text("CCR", u - .005, H / 2 - s * .10, .11, "red", .46, fnt="race", spacing=.06, rot=rot, maxw=.40)
        c.text("STREAMLINER", u - .005, H / 2 + s * .32, .040, "black", .08, fnt="race", spacing=.12, rot=rot, maxw=.40)
        c.fill(c.disc(u - .005, H / 2 + s * .70, .055), "black", .06); c.text("80", u - .005, H / 2 + s * .70, .060, "white", .96, fnt="race", rot=rot)
        for i in range(4):
            for j in range(3):
                if (i + j) % 2: c.fill(c.rect(u - .045 + j * .03, H / 2 - s * (.62 + i * .03) - .015, u - .015 + j * .03, H / 2 - s * (.62 + i * .03) + .015), "black", .05)
    c.done()
    for reg in ("fin", "finB"):
        c = Cv(a, reg, .38, .37, lambda h, w: painted(h, w, "red", .46, .06, .01)); c.text("CCR", .17, .20, .085, "white", .95, fnt="race", spacing=.06, maxw=.22)
        c.text("664 KM/H", .17, .10, .030, "white", .9, fnt="din", spacing=.15, maxw=.22)
        if reg == "finB": c.img[:] = c.img[:, ::-1].copy()                    # the far face shows its picture mirrored, so paint it mirrored
        c.done()
    c = Cv(a, "bodyend", .22, .22, lambda h, w: env(h, w, "black", 1, .28)); c.fill(c.ring(.11, .11, .09, .008), "red", .46); c.text("CCR", .11, .11, .040, "white", .95, fnt="race"); c.done()
    c = Cv(g, "plaque", .60, .23, None); c.img[:] = np.array([.02, .03, .07], np.float32); c.fill(c.frame(.008, .008, .592, .222, .006, .01), "cyan", .7)
    c.text("LAND SPEED RECORD", .30, .180, .030, "cyan", .9, fnt="race", spacing=.1, maxw=.52); c.text("664.2 KM/H", .30, .105, .070, "white", .98, fnt="race", spacing=.04, maxw=.50)
    c.text("CCR STREAMLINER 80", .30, .035, .022, "amber", .9, fnt="din", spacing=.25, maxw=.50); c.done()
    h, w = g.dim("ledblue"); g.put("ledblue", np.ones((h, w, 3), np.float32) * np.array([.20, .50, 1.0], np.float32))


def build(m):
    d = m.lod; sg = m.q(16, 10, 8)
    m.box((-1.20, -.30, 0), (1.20, .30, .12), "env_black", bevel=m.q(.010, 0, 0), skip="z")
    if d < 2:
        for s in (-1, 1):
            y = s * .302; quad(m, [(-1.18 * s, y, .04), (1.18 * s, y, .04), (1.18 * s, y, .06), (-1.18 * s, y, .06)], "ledblue", orient=(0, s, 0), ao=False)
    quad(m, [(-.30, -.28, .125), (.30, -.28, .125), (.30, -.18, .24), (-.30, -.18, .24)], "plaque", orient=(0, -.75, .66), ao=False)
    if d < 2: quad(m, [(.30, -.275, .12), (-.30, -.275, .12), (-.30, -.175, .235), (.30, -.175, .235)], "env_black", orient=(0, .75, -.66))
    for x in (-.55, .45):
        rod(m, (x, 0, .12), (x, 0, ZB - .14), .030, "env_chrome", sides=m.q(8, 6, 4))
        if d < 2: m.box((x - .06, -.07, ZB - .17), (x + .06, .07, ZB - .14), "env_chrome")
    with m.at(T(0, 0, ZB) @ R(90, 'Y')):
        P = PROF if d == 0 else [PROF[i] for i in ((0, 2, 4, 5, 7) if d == 1 else (0, 3, 5, 7))]
        wrap(m, P, sg, "body", per=sg, turn=-90)
    disk(m, (-1.05, 0, ZB), .11, sg, "bodyend", n=(-1, 0, 0), up=(0, 0, 1))
    with m.at(T(.25, 0, ZB + .10) @ R(90, 'Y')):
        m.lathe([(.005, .35), (.05, .30), (.085, .15), (.085, 0), (.05, -.06)] if d < 2 else [(.005, .35), (.085, .12), (.05, -.06)], m.q(12, 8, 6), "canopy", angle=50)
    m.prism(FIN, -.012, .012, "fin", side_reg="env_black", back_reg="finB", angle=40)
    if d < 2:
        cyl(m, (-1.05, 0, ZB + .02), (-1.15, 0, ZB + .02), .06, m.q(10, 8), "chute", "chute", "b", up=Z)
        for x in (-.70, .80):
            for s in (-1, 1): cyl(m, (x, s * .13, ZB - .11), (x, s * .155, ZB - .11), .07, m.q(10, 8), "rubber", "rubber", "b", up=Z)
    m.col_box((-1.20, -.30, 0), (1.20, .30, .12)); m.col_box((-1.15, -.16, ZB - .16), (1.15, .16, ZB + .45))
