"""CCR-088 Race Team Hauler Model: a big display model of the CCR race team transporter: a red long-nose tractor with chrome stacks, grille and
glowing headlights pulling a white trailer in CCR RACING TEAM livery with a red swoosh, number 88 and a checkered fade, its rear ramp down and a
little CCR race car rolling aboard, on a black plinth with a CCR RACE TEAM TRANSPORTER plaque."""
from items.common import *

PLACE = "floor"
SHOT = dict(az=-32, el=14)
CLOSE = (-40, 10, .40, (-.95, -.15, .30))
LAYOUT = dict(tex=[tex("Hauler", (256, 256), reg=dict(sideA=(0, 0, 256, 72), sideB=(0, 74, 256, 146), cabA=(0, 148, 64, 194), cabB=(66, 148, 130, 194), grille=(132, 148, 168, 180),
                                                    windshield=(170, 148, 206, 180), ramp=(208, 148, 256, 180), minicar=(0, 196, 64, 214), minicarB=(66, 196, 130, 214), plaque=(132, 196, 256, 214),
                                                    redpaint=(0, 216, 128, 222), env_black=(0, 224, 128, 230), env_chrome=(0, 232, 128, 238), rubber=(0, 240, 128, 246), whitepaint=(130, 216, 256, 222))),
                   tex("HaulerLights", (32, 16), "glow", reg=dict(lights=(0, 0, 32, 16)))])
TX0, TX1, TZ0, TZ1, TY = -.95, .42, .17, .57, .13                              # trailer box
CAR = [(-.15, 0), (.15, 0), (.15, .03), (.12, .045), (.04, .05), (0, .075), (-.08, .078), (-.13, .06), (-.15, .05)]
WHEELS = [(-.80, .055), (-.67, .055), (.30, .055), (.40, .055), (.86, .055)]


def side(c, rear_left):
    W, H = c.W, c.H; X = (lambda x: x) if rear_left else (lambda x: W - x)
    c.fill(c.poly([(X(0), .02), (X(W), .02), (X(W), .07), (X(.55), .07), (X(0), .20)]), "red", .46)
    rng = np.random.default_rng(3)
    for i in range(10):
        for j in range(10):
            if (i + j) % 2 == 0 and rng.random() < 1 - i / 10: x = .02 + i * .04; c.fill(c.rect(X(x + .04), .36 - j * .04, X(x), .40 - j * .04) if not rear_left else c.rect(X(x), .36 - j * .04, X(x + .04), .40 - j * .04), "black", .06)
    c.text("CCR", X(.86), .25, .20, "red", .46, fnt="race", spacing=.06, maxw=.56); c.text("RACING TEAM", X(.86), .125, .048, "black", .06, fnt="race", spacing=.15, maxw=.56)
    c.text("GEAR GARAGE", X(1.12), .045, .030, "white", .95, fnt="race", spacing=.15, maxw=.40)
    c.fill(c.disc(X(.44), .25, .050), "black", .06); c.text("88", X(.44), .25, .054, "white", .96, fnt="race")


def cab(c, rear_left):
    W = c.W; X = (lambda x: x) if rear_left else (lambda x: W - x)
    c.fill(c.rect(min(X(.19), X(.32)), .22, max(X(.19), X(.32)), .33, .01), "smoke", .30); c.fill(c.rect(-1, .03, 9, .05), "white", .92)
    c.text("CCR", X(.075), .24, .050, "white", .95, fnt="race", maxw=.12); c.text("88", X(.25), .12, .060, "white", .95, fnt="race")


def paint(A):
    a, g = A
    fill_std(A[:1], dict(redpaint=("painted", "red", .46, .06, .01), env_black=("env", "black", 1, .30), env_chrome=("env", "chrome"), rubber=("rubber", .14), whitepaint=("painted", "white", .92, .04, .01),
                         ramp=("env", "steel", 1, .40)))
    for reg, rl in (("sideA", True), ("sideB", False)):
        c = Cv(a, reg, TX1 - TX0, TZ1 - TZ0, lambda h, w: painted(h, w, "white", .92, .04, .01), key="hauler" if rl else None); side(c, rl); c.done()   # a box's far face reads true
    for reg, rl in (("cabA", True), ("cabB", False)):
        c = Cv(a, reg, .34, .36, lambda h, w: painted(h, w, "red", .46, .06, .01)); cab(c, rl); c.done()
    c = Cv(a, "grille", .22, .19, lambda h, w: env(h, w, "chrome"))
    for k in range(8): c.fill(c.rect(.03, .03 + k * .018, .19, .038 + k * .018), "black", .1)
    c.fill(c.disc(.11, .17, .016), "red", .46); c.done()
    c = Cv(a, "windshield", .24, .36, lambda h, w: env(h, w, "smoke", 1, .30)); c.fill(c.rect(-1, .30, 9, 9), "red", .46); c.fill(c.rect(-1, -1, 9, .17), "red", .46); c.done()
    for reg, rl in (("minicar", True), ("minicarB", False)):
        c = Cv(a, reg, .30, .078, lambda h, w: painted(h, w, "red", .46, .06, .01)); X = (lambda x: x) if rl else (lambda x: .30 - x)
        c.fill(c.rect(-1, .018, 9, .026), "white", .92); c.text("CCR", X(.16), .040, .022, "white", .95, fnt="race", maxw=.10)
        if not rl: c.img[:] = c.img[:, ::-1].copy()
        c.done()
    c = Cv(a, "plaque", .60, .085, lambda h, w: env(h, w, "gold", .75, .64)); c.text("CCR RACE TEAM TRANSPORTER", .30, .043, .030, "black", .08, fnt="race", spacing=.1, maxw=.54); c.done()
    h, w = g.dim("lights"); g.put("lights", np.ones((h, w, 3), np.float32) * np.array([1.0, .96, .80], np.float32))


def build(m):
    d = m.lod
    m.box((-1.26, -.25, 0), (1.04, .25, .08), "env_black", bevel=m.q(.008, 0, 0), skip="z")
    quad(m, [(-.30, -.252, .012), (.30, -.252, .012), (.30, -.252, .068), (-.30, -.252, .068)], "plaque", orient=FR, ao=False)
    m.box((TX0, -TY, TZ0), (TX1, TY, TZ1), "whitepaint", regs=dict(y="sideA", Y="sideB", x="env_black", X="redpaint"), bevel=m.q(.006, 0, 0))
    m.box((.24, -.09, .08), (.96, .09, .16), "env_black", skip="z")
    m.box((.44, -.12, .14), (.78, .12, .50), "redpaint", regs=dict(y="cabA", Y="cabB", X="windshield"), bevel=m.q(.008, 0, 0), skip="z")
    m.box((.78, -.11, .14), (.98, .11, .33), "redpaint", regs=dict(X="grille"), bevel=m.q(.008, 0, 0), skip="z")
    m.box((.98, -.12, .10), (1.01, .12, .16), "env_chrome", skip="z")
    if d < 2:
        for s in (-1, 1):
            rod(m, (.46, s * .13, .30), (.46, s * .13, .64), .012, "env_chrome", sides=5)
            y0 = s * .075; quad(m, [(.982, y0 - .025, .20), (.982, y0 + .025, .20), (.982, y0 + .025, .24), (.982, y0 - .025, .24)], "lights", orient=(1, 0, 0), ao=False)
    for i, (x, r) in enumerate(WHEELS):
        if d == 2 and i in (1, 3): continue
        for s in (-1, 1): cyl(m, (x, s * .07, r + .08), (x, s * .135, r + .08), r, m.q(8, 6, 5), "rubber", "env_chrome", "b", up=Z, angle=50)
    quad(m, [(-1.22, -.11, .085), (TX0, -.11, TZ0 + .005), (TX0, .11, TZ0 + .005), (-1.22, .11, .085)], "ramp", orient=(-.32, 0, .95))
    with m.at(T(-1.07, 0, .132) @ R(-18.4, 'Y')):
        m.prism(CAR, -.055, .055, "minicar", side_reg="redpaint", back_reg="minicarB", angle=40)
        if d < 2:
            for x in (-.10, .10):
                for s in (-1, 1): cyl(m, (x, s * .050, .0), (x, s * .066, .0), .022, 6, "rubber", "rubber", "b", up=Z)
    m.col_box((-1.26, -.25, 0), (1.04, .25, .08)); m.col_box((TX0, -TY, .08), (1.01, TY, TZ1))
