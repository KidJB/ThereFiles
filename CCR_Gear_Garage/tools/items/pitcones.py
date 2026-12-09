"""CCR-043 Pit Lane Cone Stack: a stack of four orange pit cones, one more standing beside it and one knocked over, each with white reflective collars,
the CCR badge and CCR GEAR GARAGE round the cone, on black rubber bases."""
from items.common import *

PLACE = "floor"
SHOT = dict(az=-24, el=14)
CLOSE = (-12, 10, .55, (-.20, -.05, .45))
LAYOUT = dict(tex=[tex("PitCones", (256, 256), reg=dict(cone=(0, 0, 96, 256), collar=(96, 0, 256, 96), base=(96, 98, 192, 194), rubber=(194, 98, 256, 108), env_black=(194, 110, 256, 120), orange=(194, 122, 256, 132)))])
H, R0, R1, BS, BT = .72, .135, .027, .17, .03                                 # cone height, bottom and top radius, base half-size and thickness
PROF = [(0, H + .005), (R1, H), (R0, BT + .004)]
BAND = .48                                                                     # middle of the wide collar, height above the floor
SEG = 12


def r_at(z): return R0 + (R1 - R0) * (z - BT) / (H - BT)


def paint(A):
    a = A[0]
    fill_std(A, dict(rubber=("rubber", .14), env_black=("env", "black", 1, .30), orange=("plastic", "orange", .62)))
    L = math.hypot(R0 - R1, H - BT); W = math.pi * r_at(BAND)                 # canvas: one copy is half way round, measured at the collar
    c = Cv(a, "cone", W, L, lambda h, w: plastic(h, w, "orange", .62), key="pitcones")
    z = lambda h: (h - BT) / (H - BT) * L                                     # height above the floor -> canvas Z
    for z0, z1 in ((BAND - .065, BAND + .065), (.26, .31)): c.fill(c.rect(-1, z(z0), 9, z(z1)), "white", .92); c.down(c.rect(-1, z(z0) - .002, 9, z(z0)), .7, .002)
    c.logo(W / 2, z(BAND), W * .60, .080, "print", mark="ccr", name="Cone collar small")
    c.dark(c.rect(-1, z(H - .03), 9, 9), .8); c.done()
    c = Cv(a, "collar", W, .13, lambda h, w: flatc(h, w, "white", .92)); c.down(c.rect(-1, -1, 9, .003), .7, .002)
    c.logo(W / 2, .065, W * .80, .118, "print", mark="stack", name="Cone collar"); c.done()
    c = Cv(a, "base", .34, .34, lambda h, w: rubber(h, w, .13))
    c.down(c.ring(.17, .17, .150, .008), .5, .004); c.down(c.frame(.012, .012, .328, .328, .004, .03), .6, .003)
    c.text("CCR", .17, .045, .030, "black", .24, fnt="race", spacing=.05); c.text("CCR", .17, .295, .030, "black", .24, fnt="race", spacing=.05, rot=180); c.done()


def cone(m, at=(0, 0, 0), rot=None, base=True):
    d = m.lod
    with m.at(T(*at) @ (rot if rot is not None else Matrix.Identity(4))):
        wrap(m, PROF, m.q(SEG, 10, 8), "cone", per=m.q(SEG, 10, 8) // 2, turn=-90, angle=60)
        if d == 0: wrap(m, [(r_at(BAND + .065) + .0015, BAND + .065), (r_at(BAND - .065) + .0015, BAND - .065)], SEG, "collar", per=SEG // 2, turn=-90, angle=60)
        if base: m.box((-BS, -BS, 0), (BS, BS, BT), "rubber", regs=dict(Z="base"), bevel=m.q(.006, 0, 0), skip="z")


def build(m):
    d = m.lod
    cone(m, (-.22, 0, 0))                                                      # on its own
    for k in range(4 if d < 2 else 2):                                         # the stack: four bases peeking out under each other
        m.box((.20 - BS, -BS, k * .045), (.20 + BS, BS, k * .045 + BT), "rubber", regs=dict(Z="base"), bevel=m.q(.006, 0, 0), skip="z" if k == 0 else "")
        if 0 < k and d == 0:
            with m.at(T(.20, 0, 0)): wrap(m, [(R0 - .010, k * .045), (R0 - .004, (k - 1) * .045 + BT)], SEG, "orange", per=SEG, angle=60)
    cone(m, (.20, 0, 3 * .045 if d < 2 else .045), base=False)
    # one knocked over in front, lying on its side, base towards the viewer's left
    cone(m, (-.34, -.30, .173), R(-22, 'Z') @ R(101, 'Y'), base=d < 2)           # lies on its base rim and its side
    m.col_box((-.22 - BS, -BS, 0), (-.22 + BS, BS, H)); m.col_box((.20 - BS, -BS, 0), (.20 + BS, BS, H + .14)); m.col_box((-.52, -.66, 0), (.40, -.18, .34))
