"""CCR-085 Two-Post Car Lift: a garage car lift with two red posts lettered CCR over hazard-striped feet and 3500 KG tags, a top beam carrying a black
CCR GEAR GARAGE sign and a hydraulic line, black carriages with four yellow swing arms on rubber pads, an UP / DOWN control box and a power unit."""
from items.common import *

PLACE = "floor"
SHOT = dict(az=-26, el=12)
CLOSE = (-20, 10, .40, (-1.20, -.30, 1.10))
LAYOUT = dict(tex=[tex("CarLift", (256, 256), reg=dict(postF=(0, 0, 24, 256), sign=(26, 0, 154, 32), panel=(26, 34, 58, 82), env_black=(60, 34, 256, 40), env_chrome=(60, 42, 256, 48),
                                                     redpaint=(60, 50, 256, 56), rubber=(60, 58, 256, 64), yellowpaint=(60, 66, 256, 72), steel=(60, 74, 256, 80)))])
PX, PH, PW = 1.50, 2.60, .11                                                   # post centre x, height, half width
ZA = .60                                                                       # swing arm height


def paint(A):
    a = A[0]
    fill_std(A, dict(env_black=("env", "black", 1, .30), env_chrome=("env", "chrome"), redpaint=("painted", "red", .46, .06, .01), rubber=("rubber", .14),
                     yellowpaint=("painted", "yellow", .60, .06, .01), steel=("brushed", "steel", .55, .14)))
    c = Cv(a, "postF", 2 * PW, PH, lambda h, w: painted(h, w, "red", .46, .06, .01), key="carlift")
    m_ = c.rect(-1, .03, 9, .30)[..., None]; c.img[:] = c.img * (1 - m_) + hazard(c.h, c.w, 5) * m_
    c.fill(c.rect(-1, 2.50, 9, 9), "black", .08)
    c.text("CCR", PW, 1.90, .15, "white", .95, fnt="race", spacing=.06, rot=90, maxw=.62); c.text("GEAR GARAGE", PW, 1.38, .050, "white", .95, fnt="race", spacing=.12, rot=90, maxw=.36)
    c.fill(c.rect(.03, .62, .19, .90, .01), "white", .92); c.text("3500 KG", PW, .76, .040, "black", .06, fnt="race", rot=90, maxw=.24); c.done()
    c = Cv(a, "sign", 1.24, .30, lambda h, w: env(h, w, "black", 1, .30)); c.fill(c.frame(.012, .012, 1.228, .288, .008, .01), "red", .46)
    c.text("CCR", .20, .15, .15, "red", .50, fnt="race", spacing=.06, maxw=.27); c.text("GEAR GARAGE", .79, .175, .075, "white", .95, fnt="race", spacing=.10, maxw=.66)
    c.text("SERVICE BAY 1", .79, .075, .036, "yellow", .62, fnt="din", spacing=.25, maxw=.62); c.done()
    c = Cv(a, "panel", .12, .18, lambda h, w: painted(h, w, "black", .14, .05, .01))
    c.fill(c.disc(.06, .125, .026), "lime", .55); c.text("UP", .06, .125, .020, "black", .06, fnt="race"); c.fill(c.disc(.06, .055, .026), "red", .50); c.text("DN", .06, .055, .018, "white", .95, fnt="race")
    c.text("CCR", .06, .165, .014, "white", .95, fnt="race", maxw=.09); c.done()


def build(m):
    d = m.lod
    for s in (-1, 1):
        x = s * PX
        m.box((x - PW, -PW, 0), (x + PW, PW, PH), "redpaint", regs=dict(y="postF"), bevel=m.q(.008, 0, 0), skip="z")
        m.box((x - .22, -.28, 0), (x + .22, .28, .025), "env_black", skip="z")
        xi = x - s * PW
        m.box((min(xi, xi - s * .11), -.14, ZA - .15), (max(xi, xi - s * .11), .14, ZA + .20), "env_black")
        for t in (-1, 1):
            a0 = (x - s * (PW + .08), t * .09, ZA); a1 = (s * .62, t * .80, ZA)
            rod(m, a0, a1, .045, "yellowpaint", sides=4, caps=d < 2)
            cyl(m, (a1[0], a1[1], ZA + .045), (a1[0], a1[1], ZA + .10), .075, m.q(10, 8, 6), "rubber", "rubber", "b", up=Z, angle=50)
    m.box((-PX - PW, -.08, PH), (PX + PW, .08, PH + .16), "redpaint", bevel=m.q(.008, 0, 0))
    m.box((-.62, -.11, PH - .02), (.62, -.08, PH + .28), "env_black", regs=dict(y="sign"))
    if d < 2:
        m.box((-PX - .06, -PW - .045, .95), (-PX + .06, -PW, 1.13), "env_black", regs=dict(y="panel"))
        cyl(m, (-PX - PW - .08, 0, .80), (-PX - PW - .08, 0, 1.10), .07, m.q(10, 8), "env_black", "env_chrome", "b", up=Z)
        m.box((-PX - PW - .16, -.07, .55), (-PX - PW, .07, .80), "redpaint")
        m.tube([(-PX - PW - .08, .05, 1.10), (-PX - PW - .02, .05, 1.30), (-PX - PW - .02, .05, PH + .05), (-PX, .0, PH + .19), (PX, .0, PH + .19), (PX, .0, PH + .16)], .012, m.q(5, 4), "env_black", caps=False)
    for s in (-1, 1): m.col_box((s * PX - .22, -.28, 0), (s * PX + .22, .28, PH + .16))
    m.col_box((-PX, -.11, PH - .02), (PX, .08, PH + .28))
