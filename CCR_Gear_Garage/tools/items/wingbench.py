"""CCR-087 Rear Wing Bench: a bench built from a giant carbon GT rear wing: the main plane is the seat under a red stitched CCR cushion, the upper flap is
the backrest with a CCR GEAR GARAGE pad, two big carbon end plates lettered CCR and 87 are the legs, with a red gurney flap, chrome swan-neck struts,
rubber skids and a glowing red LED strip along the leading edge."""
from items.common import *

PLACE = "floor"
SHOT = dict(az=-30, el=12)
CLOSE = (-34, 8, .42, (.70, -.10, .55))
LAYOUT = dict(tex=[tex("WingBench", (256, 256), reg=dict(endR=(0, 0, 100, 116), endL=(102, 0, 202, 116), cushion=(0, 118, 128, 146), backpad=(0, 148, 128, 170),
                                                       carbonfill=(130, 118, 256, 124), redpaint=(130, 126, 256, 132), rubber=(130, 134, 256, 140), env_chrome=(130, 142, 256, 148),
                                                       cushionred=(130, 150, 256, 156), env_black=(130, 158, 256, 164))),
                   tex("WingBenchLED", (64, 8), "glow", reg=dict(led=(0, 0, 64, 8)))])
XL, ZW, YC = .80, .42, .015                                                    # half length between the plates, wing height, wing chord centre
PLATE = [(-.34, .02), (.50, .02), (.54, .08), (.54, .96), (.46, 1.02), (.26, 1.00), (.12, .66), (-.20, .58), (-.34, .52)]
TH = .03                                                                       # end plate thickness


def foil(n, c, t, cam=.012):
    """Airfoil outline round its chord centre: (chord, height), leading edge at -c/2."""
    hs = lambda s: 5 * t * c * (.2969 * math.sqrt(s) - .126 * s - .3516 * s * s + .2843 * s ** 3 - .1015 * s ** 4)
    ss = [(1 - math.cos(math.pi * k / n)) / 2 for k in range(n + 1)]
    up = [(-c / 2 + c * s, cam * math.sin(math.pi * s) + hs(s)) for s in ss[::-1]]
    lo = [(-c / 2 + c * s, cam * math.sin(math.pi * s) - hs(s)) for s in ss[1:-1]]
    return up + lo


def paint(A):
    a, g = A
    fill_std(A[:1], dict(carbonfill=("carbon",), redpaint=("painted", "red", .46, .06, .01), rubber=("rubber", .14), env_chrome=("env", "chrome"), cushionred=("fabric", "red", .40),
                         env_black=("env", "black", 1, .30)))
    W, H = .88, 1.00
    for reg in ("endR", "endL"):
        X = (lambda x: x) if reg == "endR" else (lambda x: W - x)                 # the left plate's picture runs front to back the other way
        c = Cv(a, reg, W, H, lambda h, w: carbon(h, w, 14), key="wingbench" if reg == "endR" else None)
        c.fill(c.line([(X(y + .34), z - .02) for y, z in [(-.31, .05), (.47, .05), (.51, .10), (.51, .94), (.45, .99), (.28, .97), (.15, .63), (-.19, .55), (-.31, .50)]],
                      .010, closed=True), "red", .46)
        c.text("CCR", X(.44), .27, .20, "white", .95, fnt="race", spacing=.06, maxw=.66); c.text("GEAR GARAGE", X(.44), .12, .048, "red", .50, fnt="race", spacing=.12, maxw=.60)
        c.fill(c.disc(X(.72), .78, .085), "red", .46); c.fill(c.ring(X(.72), .78, .085, .008), "white", .92); c.text("87", X(.72), .78, .090, "white", .96, fnt="race")
        c.done()
    c = Cv(a, "cushion", 1.56, .34, lambda h, w: fabric(h, w, "red", .40))
    for k in range(1, 8): c.fill(c.rect(k * .195 - .002, .02, k * .195 + .002, .32), "black", .10)
    c.fill(c.frame(.012, .012, 1.548, .328, .004, .02), "white", .85)
    c.fill(c.rect(.60, .07, .96, .27, .02), "black", .08); c.text("CCR", .78, .17, .13, "white", .95, fnt="race", spacing=.06, maxw=.30); c.done()
    c = Cv(a, "backpad", 1.40, .24, lambda h, w: fabric(h, w, "black", .12)); c.fill(c.frame(.010, .010, 1.39, .23, .004, .02), "red", .46)
    c.text("CCR", .36, .12, .13, "red", .48, fnt="race", spacing=.06, maxw=.30); c.text("GEAR GARAGE", .92, .12, .070, "white", .95, fnt="race", spacing=.12, maxw=.66); c.done()
    h, w = g.dim("led"); g.put("led", np.ones((h, w, 3), np.float32) * np.array([1.0, .10, .08], np.float32))


def build(m):
    d = m.lod
    # main plane (the seat) and the upper flap (the backrest), both between the plates
    with m.at(T(0, YC, ZW) @ R(90, 'Z')): m.prism(foil(m.q(8, 5, 3), .48, .16), -XL, XL, "carbonfill", side_reg="carbonfill", front=False, back=False, angle=35)
    with m.at(T(0, .36, .80) @ R(75, 'X') @ R(90, 'Z')): m.prism(foil(m.q(6, 4, 3), .30, .16), -XL, XL, "carbonfill", side_reg="carbonfill", front=False, back=False, angle=35)
    m.box((-XL + .02, -.17, ZW + .036), (XL - .02, .17, ZW + .085), "cushionred", regs=dict(Z="cushion"), bevel=m.q(.015, .01, 0), skip="z")
    with m.at(T(0, .36, .80) @ R(-15, 'X')):
        m.box((-.70, -.075, -.12), (.70, -.032, .12), "env_black", bevel=m.q(.012, 0, 0), skip="Y")
        quad(m, [(-.70, -.0765, -.12), (.70, -.0765, -.12), (.70, -.0765, .12), (-.70, -.0765, .12)], "backpad", orient=FR, ao=False)
    m.box((-XL, YC + .225, ZW + .01), (XL, YC + .24, ZW + .05), "redpaint")
    if d < 2:
        quad(m, [(-XL, YC - .246, ZW - .012), (XL, YC - .246, ZW - .012), (XL, YC - .246, ZW + .012), (-XL, YC - .246, ZW + .012)], "led", orient=FR, ao=False)
        for x in (-.40, .40): m.tube([(x, .10, ZW + .02), (x, .30, ZW + .10), (x, .42, ZW + .30), (x, .42, .70)], .018, m.q(5, 4), "env_chrome", caps=False)
    # end plates, the right one turned so its picture faces out, the left one mirrored
    for s in (-1, 1):
        P = PLATE if s > 0 else [(-y, z) for y, z in PLATE][::-1]
        with m.at(T(s * (XL + TH / 2), 0, 0) @ R(90 * s, 'Z')):
            m.prism(P, -TH / 2, TH / 2, "endR" if s > 0 else "endL", side_reg="carbonfill", back_reg="carbonfill", bevel=m.q(.006, 0, 0), angle=40)
        m.box((s * (XL + TH / 2) - .03, -.34, 0), (s * (XL + TH / 2) + .03, .50, .022), "rubber", skip="z")
    m.col_box((-XL - TH, -.34, 0), (XL + TH, .54, ZW + .09)); m.col_box((-XL - TH, .20, ZW + .09), (XL + TH, .54, 1.02))
