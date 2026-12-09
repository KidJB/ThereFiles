"""CCR-066 Pit Crew Locker Bank: four tall steel crew lockers in alternating CCR red and black, vented doors with the stacked CCR logo, chrome handles and
name plates 01 CHIEF, 02 TIRES, 03 FUEL and 04 DRIVER, a CCR kit bag on top and a slatted changing bench in front."""
from items.common import *

PLACE = "floor"
SHOT = dict(az=-24, el=10)
CLOSE = (-12, 6, .40, (-.38, -.25, 1.25))
NAMES = [("01", "CHIEF"), ("02", "TIRES"), ("03", "FUEL"), ("04", "DRIVER")]
LAYOUT = dict(tex=[tex("Lockers", (256, 256), reg=dict(doorR=(0, 0, 96, 256), doorB=(96, 0, 192, 256), n0=(192, 0, 256, 21), n1=(192, 23, 256, 44), n2=(192, 46, 256, 66), n3=(192, 68, 256, 89),
                                                      side=(192, 91, 256, 176), benchtop=(192, 178, 256, 198), env_black=(192, 200, 256, 205), env_chrome=(192, 207, 256, 212), redpaint=(192, 214, 256, 218),
                                                      bag=(192, 220, 256, 256)))])
LW, LD, LZ0, LZ1 = .38, .45, .10, 1.85                                         # one locker's width, depth; door bottom and top
X0 = -2 * LW


def door(c, rp, lv):
    c.fill(c.frame(.004, .004, c.W - .004, c.H - .004, .008, .004), "black", .05)
    for z0 in (c.H - .30, .08):
        for k in range(6): c.dark(c.rect(.07, z0 + k * .032, c.W - .07, z0 + k * .032 + .014, .006), .25)
    c.down(c.frame(.03, .03, c.W - .03, c.H - .03, .006, .01), .7, .004)
    c.fill(c.rect(c.W / 2 - .09, c.H - .43, c.W / 2 + .09, c.H - .37, .006), "black", .1)                 # name plate holder
    c.logo(c.W / 2, .86, .24, .15, "print", mark="stack", name="Door"); c.fill(c.rect(c.W - .07, .74, c.W - .05, .98, .008), "black", .12)


def paint(A):
    a = A[0]
    fill_std(A, dict(env_black=("env", "black", 1, .30), env_chrome=("env", "chrome"), redpaint=("painted", "red", .46, .06, .01)))
    c = Cv(a, "doorR", LW, LZ1 - LZ0, lambda h, w: painted(h, w, "red", .46, .06, .01), key="lockers"); door(c, "red", .46); c.done()
    c = Cv(a, "doorB", LW, LZ1 - LZ0, lambda h, w: painted(h, w, "black", .14, .05, .01)); door(c, "black", .14); c.done()
    for i, (no, nm) in enumerate(NAMES):
        c = Cv(a, f"n{i}", .16, .06, lambda h, w: flatc(h, w, "white", .92)); c.fill(c.rect(-1, -1, .045, 9), "red", .46)
        c.text(no, .0225, .030, .028, "white", .95, fnt="race"); c.text(nm, .102, .030, .026, "black", .08, fnt="race", spacing=.04, maxw=.10); c.done()
    c = Cv(a, "side", LD, LZ1, lambda h, w: painted(h, w, "black", .14, .05, .01)); c.fill(c.rect(.03, -1, .06, 9), "red", .46)
    c.text("CCR PIT CREW", LD / 2 + .02, LZ1 / 2 + .10, .085, "white", .9, fnt="race", spacing=.1, rot=90, maxw=1.1); c.done()
    c = Cv(a, "benchtop", 1.30, .30, lambda h, w: flatc(h, w, "walnut", .55)); n = fbm(c.h, c.w, (2, 30), 3, 3); c.img[:] = np.clip(c.img * (.8 + .3 * n[..., None]), 0, 1)
    for k in range(1, 4): c.fill(c.rect(-1, k * .075 - .006, 9, k * .075 + .006), "black", .08)
    c.done()
    c = Cv(a, "bag", .63, .66, lambda h, w: fabric(h, w, "black", .12))
    for z in (.05, .57): c.fill(c.rect(-1, z, 9, z + .04), "red", .46)
    for k in range(4): c.text("CCR", (k + .5) * c.W / 4, .33, .075, "white", .95, fnt="race", spacing=.06, rot=90, maxw=.30)
    c.done()


def build(m):
    d = m.lod
    m.box((X0, -LD / 2, 0), (-X0, LD / 2, LZ0), "env_black", skip="z")
    m.box((X0, -LD / 2, LZ0), (-X0, LD / 2, LZ1), "env_black", regs=dict(x="side", X="side"), skip="yz")
    m.box((X0 - .01, -LD / 2 - .01, LZ1), (-X0 + .01, LD / 2 + .01, LZ1 + .03), "redpaint", bevel=m.q(.006, 0, 0))
    for i in range(4):
        x0, y = X0 + i * LW, -LD / 2
        quad(m, [(x0, y, LZ0), (x0 + LW, y, LZ0), (x0 + LW, y, LZ1), (x0, y, LZ1)], "doorR" if i % 2 == 0 else "doorB", orient=FR)
        quad(m, [(x0 + LW / 2 - .08, y - .003, LZ0 + 1.32), (x0 + LW / 2 + .08, y - .003, LZ0 + 1.32), (x0 + LW / 2 + .08, y - .003, LZ0 + 1.38), (x0 + LW / 2 - .08, y - .003, LZ0 + 1.38)], f"n{i}",
             orient=FR, ao=False)
        if d < 2: m.box((x0 + LW - .065, y - .022, LZ0 + .76), (x0 + LW - .045, y, LZ0 + .96), "env_chrome", skip="Y")
    if d < 2: quad(m, [(-X0, LD / 2, LZ0), (X0, LD / 2, LZ0), (X0, LD / 2, LZ1), (-X0, LD / 2, LZ1)], "env_black", orient=BK)
    # kit bag lying on top
    with m.at(T(-.28, .02, LZ1 + .03 + .10)):
        cyl(m, (-.33, 0, 0), (.33, 0, 0), .10, m.q(12, 8, 6), "bag", "env_black", "ab", up=Z, angle=50)
        if d < 2: m.tube([(-.10, -.02, .09), (-.06, -.02, .16), (.06, -.02, .16), (.10, -.02, .09)], .010, 4, "env_black", caps=False)
    # changing bench
    m.box((-.66, -.74, .42), (.66, -.44, .46), "env_black", regs=dict(Z="benchtop"), bevel=m.q(.006, 0, 0))
    for x in (-.55, .55): m.box((x - .025, -.71, 0), (x + .025, -.47, .42), "env_black", skip="zZ")
    if d < 2: m.box((-.55, -.60, .10), (.55, -.58, .13), "env_black", skip="xX")
    m.col_box((X0, -LD / 2, 0), (-X0, LD / 2, LZ1 + .25)); m.col_box((-.66, -.74, 0), (.66, -.44, .46))
