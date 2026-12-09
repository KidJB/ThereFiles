"""CCR-070 Race Car Bed: a full-size bed built as a CCR race car, number 70: red bodywork sides with a racing stripe, cockpit window and CCR livery, half
wheels on alloy rims, a nose with glowing headlights at the foot, a rear wing over the headboard with glowing tail lights, checkered flag sheets and a CCR
pillow."""
from items.common import *

PLACE = "floor"
SHOT = dict(az=-40, el=18)
CLOSE = (-30, 16, .45, (.25, -.40, .45))
LAYOUT = dict(tex=[tex("CarBed", (256, 256), reg=dict(sideR=(0, 0, 256, 60), sideL=(0, 63, 256, 123), sheet=(0, 125, 72, 227), pillow=(74, 125, 170, 148), rear=(74, 151, 202, 193),
                                                     nose=(74, 196, 202, 212), wing=(74, 215, 202, 224), rim=(204, 125, 256, 166), mattress=(204, 168, 256, 174), redpaint=(204, 176, 256, 182),
                                                     env_black=(204, 184, 256, 190), env_chrome=(204, 192, 256, 198), rubber=(204, 200, 256, 206))),
                   tex("CarBedLights", (32, 16), "glow", reg=dict(headlight=(0, 0, 16, 16), taillight=(16, 0, 32, 16)))])
SIDE = [(-1.10, .10), (1.10, .10), (1.10, .58), (.55, .58), (.38, .75), (-.06, .75), (-.26, .56), (-.95, .42), (-1.10, .30)]   # (y, z) silhouette
L2, PX0, PX1 = 1.10, .52, .58                                                  # half length, side panel inner and outer x


def side(c, mirror):
    cx = (lambda y: L2 - y) if mirror else (lambda y: y + L2)
    zc = lambda z: z - .10
    c.fill(c.rect(-1, zc(.30), 9, zc(.345)), "white", .92); c.fill(c.rect(-1, zc(.355), 9, zc(.37)), "white", .92)
    c.fill(c.poly([(cx(y), zc(z)) for y, z in ((-.20, .58), (.33, .58), (.30, .71), (-.02, .71))]), "black", .06)
    c.fill(c.poly([(cx(y), zc(z)) for y, z in ((-.12, .60), (-.02, .60), (.06, .69), (-.01, .69))]), "white", .55, .5)
    for i in range(4):
        for j in range(5):
            y = -1.02 + i * .04
            if (i + j) % 2: c.fill(c.rect(min(cx(y), cx(y + .04)), zc(.12 + j * .04), max(cx(y), cx(y + .04)), zc(.16 + j * .04)), "white", .92)
            else: c.fill(c.rect(min(cx(y), cx(y + .04)), zc(.12 + j * .04), max(cx(y), cx(y + .04)), zc(.16 + j * .04)), "black", .05)
    c.fill(c.disc(cx(-.50), zc(.45), .085), "white", .94); c.text("70", cx(-.50), zc(.45), .095, "black", .06, fnt="race", maxw=.13)
    c.logo(cx(.80), zc(.46), .34, .17, "print", mark="ccr", name="Side"); c.text("GEAR GARAGE", cx(.80), zc(.22), .040, "white", .92, fnt="race", spacing=.12, maxw=.36)


def paint(A):
    a, g = A
    fill_std(A[:1], dict(mattress=("fabric", "white", .86), redpaint=("painted", "red", .46, .06, .01), env_black=("env", "black", 1, .30), env_chrome=("env", "chrome"), rubber=("rubber", .14)))
    for reg, mir in (("sideR", False), ("sideL", True)):
        c = Cv(a, reg, 2 * L2, .65, lambda h, w: painted(h, w, "red", .46, .06, .01), key="carbed" if not mir else None); side(c, mir); c.done()
    c = Cv(a, "sheet", 1.0, 1.8, lambda h, w: fabric(h, w, "white", .88))
    for i in range(10):
        for j in range(6):
            if (i + j) % 2: c.fill(c.rect(i * .10, j * .10, i * .10 + .10, j * .10 + .10), "black", .08)
    c.fill(c.rect(-1, .60, 9, .63), "red", .46); c.logo(.50, 1.00, .50, .28, "print", mark="stack", name="Sheet"); c.done()
    c = Cv(a, "pillow", .80, .25, lambda h, w: fabric(h, w, "black", .12)); c.fill(c.frame(.012, .012, .788, .238, .008, .03), "red", .46)
    c.text("CCR", .40, .125, .11, "white", .95, fnt="race", spacing=.08, maxw=.40); c.done()
    c = Cv(a, "rear", 1.16, .48, lambda h, w: painted(h, w, "black", .14, .05, .01)); c.fill(c.rect(-1, .20, 9, .27), "red", .46)
    c.text("CCR 070", .58, .235, .055, "white", .95, fnt="race", spacing=.06, maxw=.40); c.text("SWEET DREAMS  FAST LAPS", .58, .12, .030, "white", .85, fnt="din", spacing=.25, maxw=.80); c.done()
    c = Cv(a, "nose", 1.16, .20, lambda h, w: painted(h, w, "red", .46, .06, .01)); c.fill(c.rect(.40, .03, .76, .15, .02), "black", .06)
    for k in range(6): c.fill(c.rect(.42 + k * .057, .045, .42 + k * .057 + .03, .135, .006), "graphite", .3)
    c.fill(c.rect(.47, .155, .69, .195, .006), "white", .92); c.text("CCR 070", .58, .175, .028, "black", .06, fnt="race", spacing=.05); c.done()
    c = Cv(a, "wing", 1.24, .12, lambda h, w: painted(h, w, "black", .12, .04, .01)); c.text("CCR GEAR GARAGE", .62, .060, .065, "white", .95, fnt="race", spacing=.12, maxw=1.0); c.done()
    c = Cv(a, "rim", .48, .48, lambda h, w: rubber(h, w, .13)); r = np.hypot(c.X - .24, c.Z - .24)
    c.fill((r < .15).astype(np.float32), "chrome", .75)
    for k in range(5): q = TAU * k / 5; c.dark(c.disc(.24 + .09 * math.cos(q), .24 + .09 * math.sin(q), .035), .3)
    c.fill(c.disc(.24, .24, .04), "red", .46); c.done()
    for reg, col in (("headlight", (1.0, .96, .82)), ("taillight", (1.0, .12, .08))):
        h, w = g.dim(reg); yy, xx = np.mgrid[0:h, 0:w]; r = np.hypot((xx + .5) / w - .5, (yy + .5) / h - .5) * 2
        g.put(reg, np.clip(np.array(col, np.float32) * (1.15 - .35 * r[..., None]), 0, 1))


def build(m):
    d = m.lod; ws = m.q(14, 10, 6)
    with m.at(R(90, 'Z')): m.prism(SIDE, -PX1, -PX0, "sideR", side_reg="redpaint", back_reg="redpaint", angle=40)
    with m.at(R(-90, 'Z')): m.prism([(-y, z) for y, z in SIDE], -PX1, -PX0, "sideL", side_reg="redpaint", back_reg="redpaint", angle=40)
    m.box((-PX0, -L2 + .05, .08), (PX0, L2 - .05, .20), "env_black", skip="z")
    m.box((-.50, -.95, .20), (.50, .85, .42), "mattress", regs=dict(Z="sheet"), bevel=m.q(.02, .012, 0), skip="z")
    m.box((-.40, .56, .42), (.40, .81, .52), "mattress", regs=dict(Z="pillow"), bevel=m.q(.03, .015, 0), skip="z")
    # foot: the nose with headlights; head: the rear panel, tail lights and the wing
    m.box((-PX1, -L2 - .12, .10), (PX1, -L2, .30), "redpaint", regs=dict(y="nose"), skip="z")
    for s in (-1, 1): disk(m, (s * .38, -L2 - .123, .20), .065, m.q(12, 8, 6), "headlight", n=FR, ao=False)
    m.box((-PX0, L2 - .06, .10), (PX0, L2, .58), "env_black", regs=dict(Y="rear"), skip="z")
    for s in (-1, 1) if d < 2 else (): disk(m, (s * .40, L2 + .003, .46), .055, m.q(12, 8), "taillight", n=BK, ao=False)
    for s in (-1, 1):
        m.box((s * .35 - .025, L2 - .07, .58), (s * .35 + .025, L2 - .02, .88), "env_black", skip="zZ")
        if d < 2: m.box((min(s * .62, s * .64), L2 - .18, .78), (max(s * .62, s * .64), L2 + .04, 1.04), "redpaint")
    m.box((-.62, L2 - .16, .88), (.62, L2 - .02, 1.00), "env_black", regs=dict(y="wing"))
    # half wheels on the sides
    for s in (-1, 1):
        for y in (-.70, .70): cyl(m, (s * PX1, y, .24), (s * (PX1 + .08), y, .24), .24, ws, "rubber", "rim", "b", up=Z, angle=50)
    m.col_box((-PX1 - .08, -L2 - .12, 0), (PX1 + .08, L2, .42)); m.col_box((-.64, L2 - .18, .42), (.64, L2 + .04, 1.04))
