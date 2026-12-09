"""CCR-063 Pit Lane Speed Limit Sign: a portable pit lane sign on a weighted hazard-striped base: a round 60 km/h limit sign over a PIT LANE plate with
the CCR logo, the end-of-limit sign and PIT EXIT on the back, and two amber warning lamps glowing at the sides."""
from items.common import *

PLACE = "floor"
SHOT = dict(az=-24, el=8)
CLOSE = (-10, 4, .45, (0, -.05, 1.45))
LAYOUT = dict(tex=[tex("PitSpeed", (256, 256), reg=dict(signF=(0, 0, 128, 128), signB=(128, 0, 256, 128), plateF=(0, 130, 128, 178), plateB=(128, 130, 256, 178),
                                                       basetop=(0, 180, 64, 244), basesides=(66, 180, 256, 196), env_chrome=(66, 198, 256, 208), env_black=(66, 210, 256, 220),
                                                       rubber=(66, 222, 256, 232), redpaint=(66, 234, 256, 244))),
                   tex("PitSpeedLamp", (32, 32), "glow", reg=dict(lamp=(0, 0, 32, 32)))])
SR, SZ = .26, 1.60                                                             # round sign radius and centre
PW, PZ0, PZ1 = .26, 1.08, 1.28                                                 # plate half width, bottom and top


def paint(A):
    a, g = A
    fill_std(A[:1], dict(env_chrome=("env", "chrome"), env_black=("env", "black", 1, .30), rubber=("rubber", .14), redpaint=("painted", "red", .46, .06, .01)))
    c = Cv(a, "signF", 2 * SR, 2 * SR, lambda h, w: flatc(h, w, "white", .92), key="pitspeed")
    c.fill(c.ring(SR, SR, SR - .040, .060), "red", .46); c.text("60", SR, SR + .025, .17, "black", .06, fnt="race", spacing=.02, maxw=.30)
    c.text("km/h", SR, SR - .105, .036, "black", .1, fnt="din", spacing=.1); c.done()
    c = Cv(a, "signB", 2 * SR, 2 * SR, lambda h, w: flatc(h, w, "white", .92))
    c.fill(c.ring(SR, SR, SR - .020, .012), "black", .3); c.text("60", SR, SR, .17, "smoke", .55, fnt="race", spacing=.02, maxw=.30)
    for k in range(5):
        o = (k - 2) * .028; c.fill(c.line([(SR + .17 + o, SR + .17 - o), (SR - .17 + o, SR - .17 - o)], .010), "black", .08)
    c.done()
    for reg, word in (("plateF", "PIT LANE"), ("plateB", "PIT EXIT")):
        c = Cv(a, reg, 2 * PW, PZ1 - PZ0, lambda h, w: painted(h, w, "black", .12, .05, .01))
        c.fill(c.frame(.008, .008, 2 * PW - .008, PZ1 - PZ0 - .008, .010, .015), "white", .9); c.fill(c.rect(.020, .020, .150, .180, .010), "red", .46)
        c.logo(.085, .100, .11, .09, "print", mark="stack", name=reg); c.text(word, .335, .118, .060, "white", .95, fnt="race", spacing=.06, maxw=.32)
        c.text("CCR GEAR GARAGE", .335, .052, .022, "red", .55, fnt="din", spacing=.25, maxw=.30); c.done()
    c = Cv(a, "basetop", .50, .50, lambda h, w: hazard(h, w, 6)); c.fill(c.disc(.25, .25, .07), "black", .3); c.done()
    c = Cv(a, "basesides", 2.0, .06, lambda h, w: hazard(h, w, 24)); c.done()
    h, w = g.dim("lamp"); yy, xx = np.mgrid[0:h, 0:w]; r = np.hypot((xx + .5) / w - .5, (yy + .5) / h - .5) * 2
    g.put("lamp", np.clip(np.array([1.0, .62, .10], np.float32) * (1.15 - .35 * r[..., None]), 0, 1))


def build(m):
    d = m.lod
    m.box((-.25, -.25, 0), (.25, .25, .07), "rubber", regs=dict(Z="basetop", x="basesides", X="basesides", y="basesides", Y="basesides"), bevel=m.q(.012, 0, 0), skip="z")
    cyl(m, (0, 0, .07), (0, 0, .16), .07, m.q(10, 6, 6), "env_black", None, "", angle=50)
    cyl(m, (0, 0, .16), (0, 0, PZ0), .022, m.q(8, 6, 4), "env_chrome", None, "", angle=50)
    cyl(m, (0, 0, PZ1), (0, 0, SZ - SR + .01), .018, m.q(8, 6, 4), "env_chrome", None, "", angle=50)
    # round sign: front and back faces a little apart, a red rim between them
    disk(m, (0, -.003, SZ), SR, m.q(28, 18, 12), "signF", n=FR, ao=False)
    disk(m, (0, .003, SZ), SR, m.q(28, 18, 12), "signB", n=BK, ao=False)
    if d < 2: cyl(m, (0, -.004, SZ), (0, .004, SZ), SR + .004, m.q(28, 18), "redpaint", None, "", up=Z, angle=20)
    # the plate, two-sided, with a thin black box between
    m.box((-PW - .006, -.002, PZ0 - .006), (PW + .006, .002, PZ1 + .006), "env_black", skip="yY")
    quad(m, [(-PW, -.003, PZ0), (PW, -.003, PZ0), (PW, -.003, PZ1), (-PW, -.003, PZ1)], "plateF", orient=FR, ao=False)
    quad(m, [(PW, .003, PZ0), (-PW, .003, PZ0), (-PW, .003, PZ1), (PW, .003, PZ1)], "plateB", orient=BK, ao=False)
    # amber lamps on short arms either side of the round sign
    for s in (-1, 1):
        x = s * (SR + .07)
        if d < 2: rod(m, (s * (SR - .01), 0, SZ - .05), (x, 0, SZ - .05), .010, "env_black", sides=4)
        cyl(m, (x, 0, SZ - .09), (x, 0, SZ - .02), .045, m.q(10, 8, 6), "env_black", "env_black", "a")
        cyl(m, (x, 0, SZ - .02), (x, 0, SZ + .05), .040, m.q(10, 8, 6), "lamp", "lamp", "b", r2=.036, ao=False)
    m.col_box((-.25, -.25, 0), (.25, .25, .16)); m.col_box((-.03, -.03, .16), (.03, .03, PZ0)); m.col_box((-SR - .12, -.05, PZ0), (SR + .12, .05, SZ + SR))
