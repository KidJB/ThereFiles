"""CCR-027 Drag Start Light Tree: a drag strip "Christmas tree" with lit stage bulbs, three ambers and a green on both lanes, under a lit CCR Dragway sign, on a hazard-striped pole and diamond plate base."""
from items.common import *

PLACE = "floor"
SHOT = dict(az=-24, el=8)
CLOSE = (-14, 4, .70, (0, -.06, 1.62))
LAYOUT = dict(tex=[
    tex("LightTree", (256, 128), reg=dict(basetop=(0, 0, 120, 100), spine=(122, 0, 142, 128), pole=(144, 0, 160, 128), env_chrome=(162, 0, 256, 14), env_black=(162, 16, 256, 30), env_red=(162, 32, 256, 46))),
    tex("TreeGlow", (128, 64), "glow", reg=dict(amber=(0, 0, 32, 32), green=(32, 0, 64, 32), red=(64, 0, 96, 32), stage=(96, 0, 128, 32), sign=(0, 32, 128, 64)))])
LX = .100                                                                     # the two lanes
ROWS = [(1.740, "amber"), (1.600, "amber"), (1.460, "amber"), (1.320, "green"), (1.180, "red")]
STAGE = [(1.925, x) for x in (-.135, -.065, .065, .135)] + [(1.870, x) for x in (-.135, -.065, .065, .135)]
RL, RH = .058, .066                                                           # lens and hood radius


def paint(A):
    a, g = A
    fill_std(A, dict(env_chrome=("env", "chrome"), env_black=("env", "black", 1, .30), env_red=("env", "red", .95)))
    c = Cv(a, "basetop", .60, .50, lambda h, w: diamond(h, w, 10, "steel", .40), key="lighttree")
    c.fill(c.rect(.30 - .21, .045, .30 + .21, .165, .012), "black", .14); c.logo(.30, .105, .38, .095, "print", mark="wide", name="Base plate, in front of the pole")
    for x0 in (.02, .52): c.fill(c.rect(x0, .02, x0 + .06, .48), "yellow", .52); c.fill(((np.mod(c.X + c.Z, .05) < .025) * (c.X > x0) * (c.X < x0 + .06)).astype(np.float32), "black", .3)
    c.done()
    c = Cv(a, "spine", .07, .90, lambda h, w: flatc(h, w, "black", .16), key="lighttree"); c.fill(c.rect(.031, -1, .039, 9), "red", .5)
    c.text("CCR DRAGWAY", .035, .30, .026, "white", .9, fnt="race", rot=90); c.done()
    c = Cv(a, "pole", .22, 1.07, lambda h, w: flatc(h, w, "black", .22)); c.fill(((np.mod(c.X + c.Z, .09) < .045) * (c.Z < .36)).astype(np.float32), "yellow", .55)
    c.fill(c.rect(-1, .36, 9, .38), "black", .12); c.done()
    def lens(reg, rp, lit, hot, hl):
        c = Cv(g, reg, .12, .12, lambda h, w: flatc(h, w, "black", .03)); o = .06; dd = np.hypot(c.X - o, c.Z - o); L = (dd < .052).astype(np.float32)
        c.fill(L, rp, lit); c.fill(np.clip(1 - dd / .050, 0, 1) ** 1.2 * L, rp, hl, .85)
        c.dark(((np.mod(dd, .0085) < .0016) & (dd < .050)).astype(np.float32), .72); c.fill(c.sdf(np.abs(dd - .054) - .002), "chrome", .55)
        c.fill(np.exp(-((c.X - .043) ** 2 + (c.Z - .077) ** 2) / .00006), hot, .98, .55 if lit > .5 else .25); c.done()
    lens("amber", "amber", .58, "yellow", .86); lens("green", "lime", .50, "white", .80); lens("red", "red", .20, "red", .32); lens("stage", "yellow", .72, "white", .92)
    c = Cv(g, "sign", .42, .105, lambda h, w: flatc(h, w, "black", .05), key="lighttree"); c.fill(c.frame(.004, .004, .416, .101, .004), "red", .6)
    c.logo(.115, .0525, .17, .070, "print", mark="wide", name="Tree sign, lit"); c.text("DRAGWAY", .310, .062, .026, "white", .95, fnt="race"); c.text("GEAR GARAGE", .310, .028, .012, "amber", .85, fnt="din", spacing=.2); c.done()


def build(m):
    d = m.lod
    m.box((-.30, -.25, 0), (.30, .25, .050), "env_black", regs=dict(Z="basetop"), bevel=m.q(.010, 0, 0), skip="z")
    cyl(m, (0, 0, .050), (0, 0, 1.12), .035, m.q(8, 6, 5), "pole", "", "")
    m.box((-.035, -.030, 1.10), (.035, .035, 2.00), "env_black", regs=dict(y="spine"))
    m.box((-.215, -.015, 2.00), (.215, .035, 2.11), "env_black", regs=dict(y="sign", Y="sign"))
    if d < 2:
        m.box((-.175, -.004, 1.835), (.175, .030, 1.962), "env_black")
        for z, _ in ROWS: m.box((-.175, -.004, z - .068), (.175, .030, z + .068), "env_black")
    else: m.box((-.175, -.004, 1.11), (.175, .030, 1.962), "env_black", skip="z")
    for z, x in STAGE:
        if d < 2: disk(m, (x, -.006, z), .024, m.q(8, 6), "stage", n=FR, up=Z)
        else: m.card((x, -.006, z), (.05, .05), "stage")
    for z, lr in ROWS:
        for x in (-LX, LX):
            if d == 2: m.card((x, -.006, z), (.125, .125), lr); continue
            cyl(m, (x, -.004, z), (x, -.046, z), RL, m.q(10, 6), "env_black", lr, "b", up=Z)
            if d < 1:
                arc = lambda y: [(x + RH * math.cos(t), y, z + RH * math.sin(t)) for t in np.linspace(-.25, math.pi + .25, 7)]
                loft(m, [arc(-.040), arc(-.088)], "env_black", closed=False, orient=("from", (x, -.064, z)), angle=40)
    m.col_box((-.30, -.25, 0), (.30, .25, .05)); m.col_box((-.04, -.04, .05), (.04, .04, 1.10)); m.col_box((-.215, -.09, 1.10), (.215, .035, 2.11))
