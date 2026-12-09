"""CCR-058 Pit Wall Director Chair: a tall black aluminium director's chair for the pit wall, red canvas seat with the CCR badge, a black canvas back
printed CCR GEAR GARAGE on the front and CREW CHIEF on the back, crossed side braces, armrests and a chrome footrest."""
from items.common import *

PLACE = "floor"
SHOT = dict(az=-32, el=10)
CLOSE = (-24, 12, .45, (0, -.05, .98))
LAYOUT = dict(tex=[tex("DirectorChair", (256, 128), reg=dict(backfront=(0, 0, 128, 48), backrear=(128, 0, 256, 48), seat=(0, 50, 96, 128), alu=(98, 50, 256, 60), env_chrome=(98, 62, 256, 72),
                                                            redfabric=(98, 74, 256, 84), blackfabric=(98, 86, 256, 96), rubber=(98, 98, 256, 108), armwood=(98, 110, 256, 128)))])
HX, FY, BY_, SZ, AZ, TZ = .27, -.22, .22, .74, .98, 1.20                         # half width, front and back, seat, armrest, back top


def paint(A):
    a = A[0]
    fill_std(A, dict(alu=("env", "black", 1, .34), env_chrome=("env", "chrome"), redfabric=("fabric", "red", .46), blackfabric=("fabric", "black", .12), rubber=("rubber", .14)))
    c = Cv(a, "armwood", .5, .05, lambda h, w: flatc(h, w, "walnut", .40)); n = fbm(c.h, c.w, (2, 30), 4, 3); c.img[:] = np.clip(c.img * (.8 + .35 * n[..., None]), 0, 1); c.done()
    c = Cv(a, "backfront", .54, .20, lambda h, w: fabric(h, w, "black", .12), key="directorchair")
    c.fill(c.rect(-1, .010, 9, .020), "red", .46); c.fill(c.rect(-1, .180, 9, .190), "red", .46)
    c.logo(.11, .10, .13, .085, "print", mark="ccr", name="Chair back"); c.text("GEAR GARAGE", .36, .10, .034, "white", .92, fnt="race", spacing=.08, maxw=.29); c.done()
    c = Cv(a, "backrear", .54, .20, lambda h, w: fabric(h, w, "black", .12))
    c.fill(c.rect(-1, .010, 9, .020), "red", .46); c.fill(c.rect(-1, .180, 9, .190), "red", .46)
    c.text("CREW CHIEF", .27, .118, .050, "white", .94, fnt="race", spacing=.08, maxw=.48); c.text("CCR PIT WALL", .27, .055, .020, "red", .5, fnt="din", spacing=.35, maxw=.40); c.done()
    c = Cv(a, "seat", .52, .44, lambda h, w: fabric(h, w, "red", .46))
    c.fill(c.frame(.012, .012, .508, .428, .006, .01), "white", .85); c.logo(.26, .22, .26, .16, "print", mark="stack", name="Seat"); c.done()


def build(m):
    d = m.lod; sd = m.q(4, 4, 3)
    for s in (-1, 1):
        x = s * HX
        rod(m, (x, FY - .02, 0), (x, FY, AZ), .013, "alu", sides=sd)                                    # front leg up to the armrest
        rod(m, (x, BY_ + .02, 0), (x, BY_, TZ), .013, "alu", sides=sd)                                  # back leg up to the back
        rod(m, (x, FY, SZ), (x, BY_, SZ), .012, "alu", sides=sd)                                        # seat rail
        rod(m, (x, FY - .01, .08), (x, BY_ + .01, SZ - .04), .010, "alu", sides=sd); rod(m, (x, BY_ + .01, .08), (x, FY - .01, SZ - .04), .010, "alu", sides=sd)   # crossed braces
        if d < 2: rod(m, (x, FY - .015, .32), (x, BY_ + .015, .32), .009, "alu", sides=4)
        m.box((x - .030, FY - .04, AZ), (x + .030, BY_ + .01, AZ + .028), "armwood", bevel=m.q(.006, 0, 0))
        for y in (FY - .02, BY_ + .02): cyl(m, (x, y, 0), (x, y, .025), .018, m.q(6, 4, 4), "rubber", "rubber", "b")
    rod(m, (-HX, FY - .005, .32), (HX, FY - .005, .32), .012, "env_chrome", sides=m.q(6, 4, 4))           # footrest
    if d < 2: rod(m, (-HX, BY_ + .01, .32), (HX, BY_ + .01, .32), .009, "alu", sides=4)
    # seat canvas, sagging a little, and the back canvas
    sag = lambda u, v: (-HX + .012 + (2 * HX - .024) * u, FY + .01 + (BY_ - FY - .02) * (1 - v), SZ + .005 - .025 * math.sin(math.pi * u))
    m.surf(sag, m.q(4, 2, 1), 1, "seat", orient=UP)
    if d < 2: m.surf(lambda u, v: sag(u, v)[:2] + (sag(u, v)[2] - .004,), m.q(4, 2), 1, "redfabric", orient=DN)
    yb = BY_ + .002
    quad(m, [(-HX, yb - .004, 1.00), (HX, yb - .004, 1.00), (HX, yb - .004, TZ - .01), (-HX, yb - .004, TZ - .01)], "backfront", orient=FR)
    quad(m, [(HX, yb + .004, 1.00), (-HX, yb + .004, 1.00), (-HX, yb + .004, TZ - .01), (HX, yb + .004, TZ - .01)], "backrear", orient=BK)
    if d < 2:
        for x in (-HX, HX): cyl(m, (x, BY_, TZ), (x, BY_, TZ + .02), .016, 6, "env_chrome", "env_chrome", "b")
    m.col_box((-HX - .03, FY - .04, 0), (HX + .03, BY_ + .03, AZ + .03)); m.col_box((-HX, BY_ - .02, AZ), (HX, BY_ + .03, TZ))
