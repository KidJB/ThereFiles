"""CCR-044 Motor Oil Wall Shelf: a two-tier black steel wall shelf under a CCR MOTOR OIL header, stocked with red and black quarts of CCR race oil,
a gallon jug, two CCR oil filters and a yellow funnel."""
from items.common import *

PLACE = "wall"
SHOT = dict(az=-22, el=10)
CLOSE = (-10, 6, .48, (-.10, -.12, .46))
LAYOUT = dict(tex=[tex("OilShelf", (256, 256), reg=dict(header=(0, 0, 256, 64), board=(0, 66, 128, 194), filter=(130, 66, 256, 130), lip=(0, 196, 256, 212),
                                                       env_black=(130, 132, 256, 142), env_chrome=(130, 144, 256, 154), redplastic=(130, 156, 256, 166), blackplastic=(130, 168, 256, 178),
                                                       yellowplastic=(130, 180, 256, 190), steel=(0, 214, 128, 224))),
                   tex("OilLabels", (256, 128), reg=dict(labelA=(0, 0, 64, 128), labelB=(64, 0, 128, 128), jug=(128, 0, 224, 128)))])
SW, SD, BT = .80, .21, .012                                                   # shelf width and depth, board thickness
Z1, Z2 = .07, .36                                                              # the two shelves' undersides
QW, QD, QH = .084, .056, .165                                                  # quart bottle
GW, GD, GH = .150, .100, .235                                                  # gallon jug
FR_ = .044                                                                     # filter radius


def label(c, top, grade, rp, lv, txt, tlv):
    c.logo(c.W / 2, c.H - .040, c.W * .86, .052, "print", mark="ccr", name="Oil label")
    c.text("MOTOR OIL", c.W / 2, c.H - .085, .011, txt, tlv, fnt="race", spacing=.06, maxw=c.W * .9)
    c.fill(c.rect(-1, .040, 9, .072), rp, lv); c.text(grade, c.W / 2, .056, .019, "white", .92, fnt="race", spacing=.02, maxw=c.W * .86)
    c.text(top, c.W / 2, .020, .008, txt, tlv, fnt="din", spacing=.25, maxw=c.W * .9)


def paint(A):
    a, b = A
    fill_std(A, dict(env_black=("env", "black", 1, .30), env_chrome=("env", "chrome"), redplastic=("plastic", "red", .44), blackplastic=("plastic", "black", .16),
                     yellowplastic=("plastic", "yellow", .62), steel=("painted", "black", .18, .05, .02)))
    c = Cv(a, "header", SW, .17, lambda h, w: painted(h, w, "black", .14, .05, .01), key="oilshelf")
    c.fill(c.frame(.012, .012, SW - .012, .158, .004, .01), "red", .48)
    c.logo(.15, .085, .21, .115, "print", mark="stack", name="Oil header")
    c.text("MOTOR OIL", .55, .105, .058, "white", .92, fnt="race", spacing=.06, maxw=.42); c.text("RACE LUBE BAR  |  CHANGE IT OFTEN", .55, .042, .016, "red", .5, fnt="din", spacing=.22, maxw=.42); c.done()
    c = Cv(a, "board", SW, .58, lambda h, w: painted(h, w, "black", .22, .04, .03))
    for i in range(16):
        for j in range(11): c.dark(c.disc(.025 + i * .05, .03 + j * .052, .0055), .25)
    c.done()
    c = Cv(a, "filter", math.pi * FR_, .12, lambda h, w: painted(h, w, "red", .46, .05, .01)); c.fill(c.rect(-1, -1, 9, .012), "black", .2); c.fill(c.rect(-1, .108, 9, 9), "black", .2)
    c.logo(c.W / 2, .072, c.W * .70, .050, "print", mark="ccr", name="Filter"); c.text("OIL FILTER", c.W / 2, .030, .012, "white", .9, fnt="race", spacing=.08, maxw=c.W * .8); c.done()
    c = Cv(a, "lip", SW, .03, lambda h, w: painted(h, w, "red", .46, .04, .01)); c.done()
    c = Cv(b, "labelA", QW, QH, lambda h, w: plastic(h, w, "red", .44), key="oillabel")
    c.fill(c.rect(.006, .010, QW - .006, QH - .012, .004), "white", .92); label(c, "RACE SYNTHETIC", "10W-40", "black", .14, "black", .14); c.done()
    c = Cv(b, "labelB", QW, QH, lambda h, w: plastic(h, w, "black", .16))
    c.fill(c.rect(.006, .010, QW - .006, QH - .012, .004), "black", .10); c.fill(c.frame(.006, .010, QW - .006, QH - .012, .002, .004), "gold", .7)
    label(c, "FULL SYNTHETIC", "5W-30", "red", .46, "gold", .74); c.done()
    c = Cv(b, "jug", GW, GH, lambda h, w: plastic(h, w, "red", .44))
    c.fill(c.rect(.010, .015, GW - .010, GH - .045, .006), "white", .92)
    c.logo(GW / 2, GH - .085, GW * .80, .075, "print", mark="stack", name="Jug label")
    c.text("RACE OIL", GW / 2, .090, .022, "black", .14, fnt="race", spacing=.06, maxw=GW * .84); c.fill(c.rect(.010, .040, GW - .010, .066), "red", .46)
    c.text("20W-50  1 GALLON", GW / 2, .053, .012, "white", .92, fnt="din", spacing=.2, maxw=GW * .84); c.text("GEAR GARAGE", GW / 2, .025, .009, "black", .2, fnt="din", spacing=.3); c.done()


def quart(m, x, z, kind):
    d = m.lod; y0, y1 = -.135 - QD / 2, -.135 + QD / 2; body = "redplastic" if kind == "A" else "blackplastic"
    m.box((x - QW / 2, y0, z), (x + QW / 2, y1, z + QH), body, regs=dict(y="label" + kind), bevel=m.q(.006, 0, 0), skip="z")
    if d < 2:
        nx, ny = x - .018, -.135 + .010                                        # the neck sits off to one side, like a real quart
        cyl(m, (nx, ny, z + QH), (nx, ny, z + QH + .020), .014, m.q(8, 6), body, None, "")
        cyl(m, (nx, ny, z + QH + .020), (nx, ny, z + QH + .040), .018, m.q(8, 6), "env_black", "env_black", "b")
        if d == 0: m.box((x + .006, ny - .008, z + QH), (x + .036, ny + .008, z + QH + .026), body, skip="z")   # handle hump


def build(m):
    d = m.lod
    m.box((-SW / 2, -BT, 0), (SW / 2, 0, .58), "steel", regs=dict(y="board"), skip="Z")
    m.box((-SW / 2, -BT - .004, .58), (SW / 2, 0, .75), "env_black", regs=dict(y="header"), bevel=m.q(.006, 0, 0))
    for z in (Z1, Z2):                                                         # shelves with a red lip, held by diagonal stays
        m.box((-SW / 2, -SD, z), (SW / 2, -BT, z + .016), "env_black", skip="Y")
        m.box((-SW / 2, -SD - .006, z - .006), (SW / 2, -SD, z + .030), "env_black", regs=dict(y="lip"), skip="Y")
        for x in (-.36, .36): rod(m, (x, -BT, max(z - .14, .008)), (x, -SD + .02, z), .007, "env_black", sides=4)
    for i, x in enumerate((-.30, -.20, -.10, 0, .10)) if d < 2 else enumerate((-.30, -.10, .10)): quart(m, x, Z2 + .016, "AB"[i % 2])
    if d == 0: quart(m, .22, Z2 + .016, "A")
    # lower shelf: a gallon jug, two filters and a funnel
    zl = Z1 + .016
    m.box((-.32, -.135 - GD / 2, zl), (-.32 + GW, -.135 + GD / 2, zl + GH), "redplastic", regs=dict(y="jug"), bevel=m.q(.008, 0, 0), skip="z")
    if d < 2:
        m.box((-.32 + GW - .06, -.135 - .014, zl + GH), (-.32 + GW - .01, -.135 + .014, zl + GH + .040), "redplastic", skip="z")
        cyl(m, (-.32 + .035, -.135, zl + GH), (-.32 + .035, -.135, zl + GH + .028), .019, m.q(8, 6), "env_black", "env_black", "b")
    for x in (.02, .13):
        with m.at(T(x, -.125, 0)): wrap(m, [(FR_, zl + .12), (FR_, zl)], m.q(12, 8, 6), "filter", per=m.q(12, 8, 6) // 2, turn=-90, angle=60)
        if d < 2: disk(m, (x, -.125, zl + .12), FR_ - .006, m.q(10, 6), "env_black", n=UP, ao=False)
    with m.at(T(.28, -.12, zl)): m.lathe([(.075, .17), (.070, .165), (.016, .075), (.010, 0)] if d < 2 else [(.075, .17), (.016, .075), (.010, 0)], m.q(12, 8, 6), "yellowplastic", angle=50)
    m.col_box((-SW / 2, -SD - .006, 0), (SW / 2, 0, .75))
