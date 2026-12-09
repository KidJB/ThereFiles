"""CCR-060 Muscle Car Tail Sofa: the back end of a red CCR muscle car made into a sofa: tufted black leather seat and back in the trunk, the quarter
panels as armrests with white racing stripes, four round tail lights glowing red, a chrome bumper, twin exhaust tips, a CCR 060 plate, the rear
wheels at the sides and a ducktail spoiler across the top."""
from items.common import *

PLACE = "floor"
SHOT = dict(az=-24, el=12)
CLOSE = (-14, 10, .45, (-.30, -.40, .40))
LAYOUT = dict(tex=[tex("TailSofa", (256, 256), reg=dict(tailpanel=(0, 0, 256, 64), side=(0, 66, 128, 130), cushion=(130, 66, 256, 130), backrest=(0, 132, 128, 196), plate=(130, 132, 194, 164),
                                                      rim=(196, 132, 256, 192), redpaint=(0, 198, 128, 208), env_chrome=(0, 210, 128, 220), env_black=(0, 222, 128, 232), rubber=(0, 234, 128, 244),
                                                      leather=(130, 166, 194, 192), stripe=(130, 196, 256, 206))),
                   tex("TailLights", (32, 32), "glow", reg=dict(taillight=(0, 0, 32, 32)))])
W2, FY, BY_ = .85, -.45, .45                                                   # half width, front (the car's tail) and back
PZ0, PZ1, SZ = .14, .44, .48                                                   # tail panel bottom and top, seat top
AX = .70                                                                       # inner edge of the armrests (quarter panels)


def tufts(c, nx, nz, x0, z0, x1, z1):
    for i in range(nx):
        for j in range(nz):
            x, z = x0 + (i + .5) * (x1 - x0) / nx, z0 + (j + .5) * (z1 - z0) / nz; c.down(c.disc(x, z, .012), .45, .006)
    for i in range(nx + 1): c.down(c.rect(x0 + i * (x1 - x0) / nx - .002, z0, x0 + i * (x1 - x0) / nx + .002, z1), .75, .002)


def paint(A):
    a, g = A
    fill_std(A[:1], dict(redpaint=("painted", "red", .48, .08, .01), env_chrome=("env", "chrome"), env_black=("env", "black", 1, .30), rubber=("rubber", .14), leather=("flat", "black", .14),
                         stripe=("painted", "white", .88, .04, .01)))
    c = Cv(a, "tailpanel", 2 * AX + .30, PZ1 - PZ0, lambda h, w: painted(h, w, "red", .48, .08, .01), key="trunksofa")
    c.fill(c.rect(-1, .02, 9, .25, .0), "black", .10); c.fill(c.rect(.03, .03, c.W - .03, .24, .02), "red", .44)
    for x in (.12, .30, c.W - .30, c.W - .12): c.fill(c.disc(x, .135, .085), "black", .06)
    c.logo(c.W / 2, .215, .16, .060, "print", mark="ccr", name="Tail emblem"); c.text("GEAR GARAGE", c.W / 2, .050, .020, "white", .9, fnt="race", spacing=.25, maxw=.40); c.done()
    c = Cv(a, "side", BY_ - FY, .62, lambda h, w: painted(h, w, "red", .48, .08, .01))
    for z in (.42, .46): c.fill(c.rect(-1, z, 9, z + .022), "white", .9)
    c.done()
    c = Cv(a, "cushion", 2 * AX, BY_ - FY - .30, lambda h, w: flatc(h, w, "black", .14)); tufts(c, 8, 2, .0, .02, c.W, c.H - .02); c.fill(c.rect(-1, -1, 9, .015), "red", .46); c.done()
    c = Cv(a, "backrest", 2 * AX, .50, lambda h, w: flatc(h, w, "black", .14)); tufts(c, 8, 3, .0, .02, c.W, c.H - .02)
    c.fill(c.disc(AX, .25, .075), "red", .46); c.logo(AX, .25, .11, .06, "print", mark="ccr", name="Backrest"); c.done()
    c = Cv(a, "plate", .30, .15, lambda h, w: flatc(h, w, "white", .92)); c.fill(c.frame(.005, .005, .295, .145, .004, .01), "black", .2)
    c.text("CCR 060", .15, .080, .060, "red", .46, fnt="race", spacing=.05, maxw=.27); c.text("GEAR GARAGE", .15, .025, .016, "black", .2, fnt="din", spacing=.3); c.done()
    c = Cv(a, "rim", .40, .40, lambda h, w: rubber(h, w, .13)); r = np.hypot(c.X - .2, c.Z - .2); an = np.arctan2(c.Z - .2, c.X - .2)
    c.fill(((r < .13)).astype(np.float32), "chrome", .80)
    for k in range(5): q = TAU * k / 5; c.dark(c.disc(.2 + .075 * math.cos(q), .2 + .075 * math.sin(q), .028), .25)
    c.fill(c.disc(.2, .2, .03), "red", .46); c.done()
    h, w = g.dim("taillight"); yy, xx = np.mgrid[0:h, 0:w]; r = np.hypot((xx + .5) / w - .5, (yy + .5) / h - .5) * 2
    g.put("taillight", np.clip(np.array([1.0, .10, .06], np.float32) * (1.1 - .4 * r[..., None]) + np.array([0, .25, .2], np.float32) * (np.abs(r - .55) < .08)[..., None], 0, 1))


def build(m):
    d = m.lod; sg = m.q(14, 10, 8)
    # body: tail panel across the front, trunk floor, quarter panels as armrests, the rear deck behind the backrest
    m.box((-W2, FY, PZ0), (W2, FY + .06, PZ1), "redpaint", regs=dict(y="tailpanel"), bevel=m.q(.010, 0, 0))
    m.box((-AX, FY + .06, PZ0), (AX, BY_, SZ - .10), "redpaint", skip="z")
    for s in (-1, 1):
        x0, x1 = (-W2, -AX) if s < 0 else (AX, W2)
        m.box((x0, FY, PZ0), (x1, BY_, .72), "redpaint", regs=dict(x="side") if s < 0 else dict(X="side"), bevel=m.q(.012, 0, 0))
        if d < 2: m.box((x0 + .02, FY - .006, .70), (x1 - .02, BY_, .722), "stripe", skip="z")
        # rear wheel peeking out under each quarter panel
        with m.at(T(s * (W2 - .09), .10, .30)):
            cyl(m, (0, 0, 0), (s * .14, 0, 0), .30, sg, "rubber", "rim", "b", up=Z, angle=50)
    # seat cushion and backrest, tufted leather
    m.box((-AX, FY + .06, SZ - .10), (AX, BY_ - .30, SZ), "leather", regs=dict(Z="cushion"), bevel=m.q(.020, .010, 0))
    with m.at(T(0, BY_ - .30, SZ) @ R(-12, 'X')):
        m.box((-AX, 0, 0), (AX, .18, .52), "leather", regs=dict(y="backrest"), bevel=m.q(.020, .010, 0))
    m.box((-W2, BY_ - .14, SZ - .10), (W2, BY_, .86), "redpaint", bevel=m.q(.012, 0, 0))
    with m.at(T(0, BY_ - .07, .86)):                                           # ducktail spoiler
        m.prism([(-W2 + .02, 0), (W2 - .02, 0), (W2 - .04, .09), (-W2 + .04, .09)], -.09, .07, "redpaint", side_reg="env_black", angle=40)
    # tail lights, bumper, plate, exhaust tips
    for x in (-.70, -.52, .52, .70):
        disk(m, (x, FY - .002, .285), .075, m.q(12, 8, 6), "taillight", n=FR, ao=False)
        if d < 2: disk(m, (x, FY - .006, .285), .088, m.q(12, 8), "env_chrome", n=FR, r0=.075)
    m.box((-W2 - .02, FY - .07, .08), (W2 + .02, FY, .16), "env_chrome", bevel=m.q(.015, .010, 0))
    m.box((-.15, FY - .008, .17), (.15, FY, .32), "env_black", regs=dict(y="plate"), skip="Y")
    if d < 2:
        for x in (-.40, .40): cyl(m, (x, FY + .10, .10), (x, FY - .09, .10), .040, m.q(10, 6), "env_chrome", "env_black", "b")
    m.col_box((-W2, FY - .07, 0), (W2, BY_, SZ)); m.col_box((-W2, FY, SZ), (-AX, BY_, .72)); m.col_box((AX, FY, SZ), (W2, BY_, .72)); m.col_box((-AX, BY_ - .30, SZ), (AX, BY_, .95))
