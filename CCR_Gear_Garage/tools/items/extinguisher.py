"""CCR-036 Pit Fire Extinguisher Station: a red CCR FIRE POINT wall board with hazard stripes, holding a red extinguisher in a strap on a ledge,
with a pressure gauge, chrome levers, a black hose clipped down the side and a yellow CCR PIT CREW inspection tag."""
from items.common import *

PLACE = "wall"
SHOT = dict(az=-22, el=8)
CLOSE = (-10, 4, .50, (0, -.14, .50))
LAYOUT = dict(tex=[tex("PitExtinguisher", (256, 256), reg=dict(board=(0, 0, 128, 256), label=(130, 0, 256, 128), gauge=(130, 130, 162, 162), tag=(164, 130, 188, 162),
                                                             env_red=(130, 164, 256, 174), env_chrome=(130, 176, 256, 186), env_black=(130, 188, 256, 198), rubber=(130, 200, 256, 210)))])
BW, BH, BD = .38, .88, .015                                                   # wall board width, height, thickness
CY, R = -.095, .075                                                           # extinguisher axis (front to back) and radius
Z0, Z1 = .12, .52                                                             # the straight part of the extinguisher
DOME = [(.026, .578), (.050, .568), (.068, .548), (R, Z1)]
FOOT = [(R, Z0), (.072, .104), (.060, .100)]


def paint(A):
    a = A[0]
    fill_std(A, dict(env_red=("env", "red", .95), env_chrome=("env", "chrome"), env_black=("env", "black", 1, .32), rubber=("rubber", .14)))
    c = Cv(a, "board", BW, BH, lambda h, w: painted(h, w, "red", .44, .06, .01), key="extinguisher")
    c.fill(c.frame(.012, .012, BW - .012, BH - .012, .006), "white", .9)
    stripes = ((c.X + c.Z) / .05 % 1 < .5) & (c.Z > .02) & (c.Z < .075) & (c.X > .02) & (c.X < BW - .02)
    c.fill(c.rect(.02, .02, BW - .02, .075), "yellow", .72); c.fill(stripes.astype(np.float32), "black", .14)
    c.logo(BW / 2, .806, .20, .100, "print", mark="stack", name="Fire point board")
    c.fill(c.rect(.035, .688, BW - .035, .742, .006), "white", .9); c.text("FIRE POINT", BW / 2, .715, .034, "red", .44, fnt="race", spacing=.08, maxw=.29); c.done()
    c = Cv(a, "label", math.pi * R, Z1 - Z0, lambda h, w: painted(h, w, "red", .46, .10, .01)); x = c.W / 2
    c.fill(c.rect(x - .066, .050, x + .066, .282, .008), "white", .9)
    c.logo(x, .246, .095, .052, "print", mark="ccr", name="Extinguisher label")
    c.text("FIRE", x, .194, .030, "red", .44, fnt="race", spacing=.06); c.text("EXTINGUISHER", x, .170, .012, "black", .12, fnt="din", spacing=.2, maxw=.12)
    for i, (t, col) in enumerate((("A", "lime"), ("B", "red"), ("C", "blue"))):
        c.fill(c.rect(x - .052 + i * .036, .102, x - .020 + i * .036, .142, .004), col, .45); c.text(t, x - .036 + i * .036, .122, .024, "white", .95, fnt="race")
    c.text("PULL  AIM  SQUEEZE  SWEEP", x, .076, .0075, "black", .15, fnt="din", spacing=.15, maxw=.12)
    c.fill(c.rect(-1, .362, 9, .369), "white", .9); c.done()
    c = Cv(a, "gauge", .03, .03, lambda h, w: flatc(h, w, "black", .1)); gauge(c, .015, .015, .014, "PSI"); c.done()
    c = Cv(a, "tag", .045, .07, lambda h, w: flatc(h, w, "yellow", .78)); c.dark(c.disc(.0225, .062, .004), .2)
    c.text("INSPECTED", .0225, .049, .0065, "black", .12, fnt="din", spacing=.1, maxw=.04); c.text("CCR", .0225, .033, .013, "red", .44, fnt="race")
    c.text("PIT CREW", .0225, .019, .0055, "black", .12, fnt="din", spacing=.15, maxw=.04)
    for i in range(4): c.fill(c.frame(.006 + i * .0085, .004, .0125 + i * .0085, .0105, .0008), "black", .15)
    c.done()


def build(m):
    d = m.lod; sg = m.q(16, 12, 8)
    m.box((-BW / 2, -BD, 0), (BW / 2, 0, BH), "env_red", regs=dict(y="board"))
    # the extinguisher: lettered body (the label covers the front half), domed top, rounded foot
    with m.at(T(0, CY, 0)):
        wrap(m, [(R, Z1), (R, Z0)], sg, "label", per=sg // 2, turn=-90, angle=60)
        m.lathe(DOME if d < 2 else [DOME[0], DOME[-1]], sg, "env_red", angle=60)
        if d < 2: m.lathe(FOOT, sg, "env_red", angle=60)
        cyl(m, (0, 0, DOME[0][1] - .003), (0, 0, .600), .020, m.q(8, 6, 4), "env_chrome", caps="")
        m.box((-.028, -.030, .600), (.028, .030, .640), "env_black", skip="z")
        m.box((-.110, -.013, .640), (.020, .013, .652), "env_chrome")
        if d < 2: m.box((-.100, -.011, .612), (-.028, .011, .622), "env_chrome", skip="x" if d else "")
        if d < 2: disk(m, (0, -.0305, .620), .013, m.q(8, 6), "gauge", n=FR)
        # the strap and the ledge it stands on
        cyl(m, (0, 0, .432), (0, 0, .457), R + .004, sg, "env_black", caps="")
        if d < 2: m.box((-.015, -R - .008, .430), (.015, -R - .001, .459), "env_chrome", skip="Y")
    m.box((-.10, -.185, .085), (.10, -BD, .100), "env_black", skip="Y")
    # hose from the valve down the right side to the nozzle in its clip
    if d < 2:
        path = [(.026, CY, .620), (.065, CY - .006, .612), (.098, CY - .018, .560), (.104, CY - .030, .420), (.100, CY - .038, .260)]
        m.tube(path if d == 0 else [path[0], path[2], path[4]], .009, m.q(5, 4), "rubber", caps=False, angle=60)
        cyl(m, (.100, CY - .038, .262), (.100, CY - .038, .190), .013, m.q(8, 5), "env_black", "env_black", "b", r2=.008)
        m.box((.086, CY - .052, .300), (.114, CY - .024, .316), "env_chrome")
    # the inspection tag on its string
    if d == 0: rod(m, (-.03, CY - .02, .612), (-.034, -.172, .548), .0015, "env_black", sides=3)
    if d < 2: quad(m, [(-.056, -.1715, .474), (-.011, -.1715, .474), (-.011, -.1715, .548), (-.056, -.1715, .548)], "tag", orient=FR)
    m.col_box((-BW / 2, -BD, 0), (BW / 2, 0, BH)); m.col_box((-.11, -.19, .085), (.12, -BD, .66))
