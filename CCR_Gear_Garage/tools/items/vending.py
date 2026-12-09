"""CCR-049 Nitro Energy Vending Machine: a red CCR NITRO drink machine with a glowing front showing the three flavours (Red Line, Green Flag, Blue Flag)
under lightning bolts, a lit selection panel with a price display, a pick-up flap, blue light strips up the front edges and a giant NITRO can on top."""
from items.common import *

PLACE = "floor"
SHOT = dict(az=-28, el=8)
CLOSE = (-12, 4, .42, (-.05, -.30, 1.15))
LAYOUT = dict(tex=[tex("Vending", (256, 128), reg=dict(sidelogo=(0, 0, 128, 128), kick=(130, 0, 256, 24), redpaint=(130, 26, 256, 36), env_black=(130, 38, 256, 48), env_chrome=(130, 50, 256, 60),
                                                      slot=(130, 62, 256, 72), env_red=(130, 74, 256, 84))),
                   tex("VendingGlow", (256, 256), "glow", reg=dict(front=(0, 0, 128, 256), buttons=(128, 0, 192, 128), can=(192, 0, 256, 128), header=(128, 128, 256, 176), strip=(128, 178, 256, 186)))])
W2, D2, H_ = .45, .38, 1.86                                                    # half width, half depth, height
FX0, FX1, FZ0, FZ1 = -.42, .14, .42, 1.70                                      # the glowing front
BX0, BX1, BZ0, BZ1 = .18, .41, .95, 1.62                                       # the selection panel
CANR, CANH = .13, .34
FLAV = [("red", "RED LINE", (1.0, .16, .10)), ("lime", "GREEN FLAG", (.40, 1.0, .20)), ("blue", "BLUE FLAG", (.20, .55, 1.0))]


def nitro(c, x, z, w, h, rp, name):
    """One can, drawn upright: silver rims, the flavour colour, a bolt and NITRO."""
    c.fill(c.rect(x - w / 2, z - h / 2, x + w / 2, z + h / 2, w * .12), "chrome", .80)
    c.fill(c.rect(x - w / 2 + .004, z - h / 2 + .022, x + w / 2 - .004, z + h / 2 - .022, .006), rp, .55)
    c.fill(c.poly([(x + .02 * w / .1, z + .30 * h / 2), (x - .25 * w, z - .02), (x - .02, z - .02), (x - .10 * w, z - .30 * h / 2), (x + .28 * w, z + .06), (x + .03, z + .06)]), "yellow", .7)
    M = c.text_m("NITRO", x, z + h * .18, w * .22, "race", skew=-.18, maxw=w * .92); c.fill(M, "white", .97)
    c.text(name, x, z - h * .30, w * .085, "white", .95, fnt="din", spacing=.12, maxw=w * .9)


def paint(A):
    a, g = A
    fill_std(A[:1], dict(redpaint=("painted", "red", .46, .06, .01), env_black=("env", "black", 1, .30), env_chrome=("env", "chrome"), slot=("flat", "black", .04), env_red=("env", "red", .95)))
    c = Cv(a, "sidelogo", 2 * D2, .76, lambda h, w: painted(h, w, "red", .46, .06, .01), key="vending")
    c.logo(D2, .48, .56, .32, "print", mark="stack", name="Vending side")
    M = c.text_m("NITRO", D2, .16, .085, "race", skew=-.18, maxw=.62); c.fill(M, "white", .95); c.done()
    c = Cv(a, "kick", 2 * W2, .10, lambda h, w: painted(h, w, "black", .14, .04, .02)); c.text("CCR GEAR GARAGE  ICE COLD NITRO", W2, .05, .030, "white", .85, fnt="race", spacing=.08, maxw=.80); c.done()
    # the glowing front: three big cans under bolts, NITRO ENERGY and the CCR badge
    c = Cv(g, "front", FX1 - FX0, FZ1 - FZ0, None, key="vendingglow"); W, H = c.W, c.H
    t = np.clip(c.Z / H, 0, 1)[..., None]; c.img[:] = np.array([.25, .01, .01], np.float32) * (1 - t) + np.array([.04, .00, .02], np.float32) * t
    for k in range(9): c.fill(c.line([(-.05 + k * .09, -.1), (.25 + k * .09, H + .1)], .010), "red", .30)
    M = c.text_m("NITRO", W / 2, H - .15, .120, "race", skew=-.18, maxw=W - .06); c.fill(np.clip(blur(M, 4) * 3, 0, 1), "amber", .5, .7); c.fill(M, "white", .98)
    c.text("ENERGY", W / 2, H - .265, .045, "yellow", .8, fnt="race", spacing=.35, maxw=W - .10)
    for i, (rp, name, _) in enumerate(FLAV): nitro(c, .10 + i * .18, .56, .15, .30, rp, name)
    c.logo(W / 2, .20, .26, .15, "print", mark="stack", name="Vending front"); c.text("ICE COLD  |  FULL THROTTLE", W / 2, .075, .022, "white", .9, fnt="din", spacing=.2, maxw=W - .08); c.done()
    c = Cv(g, "buttons", BX1 - BX0, BZ1 - BZ0, None); c.img[:] = np.array([.04, .04, .05], np.float32)
    c.fill(c.rect(.02, .55, c.W - .02, .65, .008), "black", .02); c.text("1.50", c.W / 2, .60, .052, "amber", .9, fnt="race", spacing=.1)
    for i, (rp, name, col) in enumerate(FLAV):
        z = .45 - i * .125; c.fill(c.rect(.02, z - .05, c.W - .02, z + .05, .012), rp, .55); c.text(name, c.W / 2, z, .022, "white", .98, fnt="race", spacing=.04, maxw=c.W - .05)
    c.fill(c.rect(.07, .045, .16, .065, .004), "white", .6); c.fill(c.rect(.10, .052, .13, .058), "black", .05); c.done()
    c = Cv(g, "can", math.pi * CANR, CANH, None); c.img[:] = painted(c.h, c.w, "red", .52, .0, .01, 5, .14); c.fill(c.rect(-1, -1, 9, .025), "chrome", .8); c.fill(c.rect(-1, CANH - .025, 9, 9), "chrome", .8)
    M = c.text_m("NITRO", c.W / 2, .20, .075, "race", skew=-.18, maxw=c.W - .04); c.fill(M, "white", .98)
    c.fill(c.poly([(.27, .15), (.20, .09), (.24, .09), (.21, .04), (.29, .11), (.25, .11)]), "yellow", .7); c.text("RED LINE", c.W / 2, .085, .020, "white", .95, fnt="din", spacing=.2, maxw=.16); c.done()
    c = Cv(g, "header", 2 * W2 - .04, .12, None); c.img[:] = np.array([.03, .03, .04], np.float32)
    c.text("CCR GEAR GARAGE", c.W / 2, .06, .050, "white", .96, fnt="race", spacing=.10, maxw=c.W - .08); c.done()
    h, w = g.dim("strip"); g.put("strip", np.ones((h, w, 3), np.float32) * np.array([.35, .70, 1.0], np.float32))


def build(m):
    d = m.lod; Y = -D2 - .002
    m.box((-W2, -D2, .10), (W2, D2, H_), "redpaint", skip="xX", bevel=m.q(.010, 0, 0))
    for s in (-1, 1):                                                          # sides: CCR on the top part, plain red below
        x = s * W2; P = lambda y, z: (x, y, z)
        L, R_ = (D2, -D2) if s < 0 else (-D2, D2)
        quad(m, [P(L, 1.06), P(R_, 1.06), P(R_, 1.82), P(L, 1.82)], "sidelogo", orient=(s, 0, 0))
        quad(m, [P(L, .10), P(R_, .10), P(R_, 1.06), P(L, 1.06)], "redpaint", orient=(s, 0, 0)); quad(m, [P(L, 1.82), P(R_, 1.82), P(R_, H_), P(L, H_)], "redpaint", orient=(s, 0, 0))
    m.box((-W2 + .02, -D2 + .02, 0), (W2 - .02, D2 - .02, .10), "env_black", regs=dict(y="kick"), skip="z")
    quad(m, [(FX0, Y, FZ0), (FX1, Y, FZ0), (FX1, Y, FZ1), (FX0, Y, FZ1)], "front", orient=FR, ao=False)
    quad(m, [(BX0, Y, BZ0), (BX1, Y, BZ0), (BX1, Y, BZ1), (BX0, Y, BZ1)], "buttons", orient=FR, ao=False)
    quad(m, [(-W2 + .02, Y, 1.725), (W2 - .02, Y, 1.725), (W2 - .02, Y, 1.845), (-W2 + .02, Y, 1.845)], "header", orient=FR, ao=False)
    # frames and the pick-up flap
    if d < 2:
        for x0, z0, x1, z1 in ((FX0 - .02, FZ0 - .02, FX1 + .02, FZ0), (FX0 - .02, FZ1, FX1 + .02, FZ1 + .02), (FX0 - .02, FZ0, FX0, FZ1), (FX1, FZ0, FX1 + .02, FZ1)):
            m.box((x0, -D2 - .018, z0), (x1, -D2, z1), "env_chrome", skip="Y")
    m.box((-.34, -D2 - .012, .14), (.08, -D2, .34), "env_chrome", skip="Y")
    quad(m, [(-.32, -D2 - .013, .16), (.06, -D2 - .013, .16), (.06, -D2 - .013, .32), (-.32, -D2 - .013, .32)], "slot", orient=FR)
    if d < 2:
        m.box((.22, -D2 - .020, .72), (.38, -D2, .84), "env_black", skip="Y")                           # bill acceptor
        m.box((.26, -D2 - .022, .30), (.34, -D2, .40), "env_chrome", skip="Y")                          # change cup
        for s in (-1, 1):                                                                               # blue light strips up the front edges
            x = s * (W2 + .001); quad(m, [(x, -D2 - .002, .12), (x, -D2 + .03, .12), (x, -D2 + .03, H_ - .02), (x, -D2 - .002, H_ - .02)], "strip", orient=(s, 0, 0), ao=False)
    # the giant can on top
    sg = m.q(14, 10, 8)
    wrap(m, [(CANR, H_ + CANH - .02), (CANR, H_ + .02)], sg, "can", per=sg // 2, turn=-90, angle=60)
    m.lathe([(CANR * .82, H_ + CANH + .008), (CANR - .006, H_ + CANH), (CANR, H_ + CANH - .02)] if d < 2 else [(CANR * .82, H_ + CANH), (CANR, H_ + CANH - .02)], sg, "env_chrome", angle=50)
    disk(m, (0, 0, H_ + CANH + .008), CANR * .82, sg, "env_chrome", n=UP)
    m.lathe([(CANR, H_ + .02), (CANR * .85, H_)], sg, "env_chrome", angle=50)
    m.col_box((-W2, -D2 - .03, 0), (W2, D2, H_)); m.col_box((-CANR, -CANR, H_), (CANR, CANR, H_ + CANH))
