"""CCR-079 Fuel Tank BBQ Smoker: an offset barbecue smoker built from a red CCR race fuel tank lettered CCR SMOKEHOUSE: a firebox glowing with embers
through its vents, a glowing lid thermometer, a black chimney stack, a chrome lid handle, a wooden side shelf with a CCR spatula, and firewood stacked
on the shelf of its wheeled black frame."""
from items.common import *

PLACE = "floor"
SHOT = dict(az=-28, el=12)
CLOSE = (-18, 10, .42, (.25, -.20, .90))
LAYOUT = dict(tex=[tex("Smoker", (256, 256), reg=dict(tank=(0, 0, 256, 150), tankend=(0, 152, 64, 214), woodshelf=(66, 152, 98, 184), logs=(100, 152, 162, 184), firefront=(164, 152, 226, 202),
                                                     env_black=(0, 216, 128, 224), env_chrome=(0, 226, 128, 234), redpaint=(0, 236, 128, 244), rubber=(0, 246, 128, 254))),
                   tex("SmokerGlow", (64, 64), "glow", reg=dict(embers=(0, 0, 64, 32), therm=(0, 34, 32, 64)))])
TR, TL, TZ = .30, .55, .85                                                     # tank radius, half length, axis height
FX0, FX1 = TL, TL + .40                                                        # firebox from x to x


def paint(A):
    a, g = A
    fill_std(A[:1], dict(env_black=("env", "black", 1, .28), env_chrome=("env", "chrome"), redpaint=("painted", "red", .46, .06, .01), rubber=("rubber", .14)))
    W, H = TAU * TR, 2 * TL                                                    # one picture all round: top at 0, front at W/4, bottom at W/2, back at 3W/4
    c = Cv(a, "tank", W, H, lambda h, w: painted(h, w, "red", .46, .08, .02), key="smoker")
    for u in (W * .16, W * .84): c.fill(c.rect(u, -1, u + .006, 9), "black", .05)                      # lid seams
    for u in (W * .195, W * .805): c.fill(c.rect(u - .022, -1, u + .022, 9), "white", .92)
    for u, rot in ((W / 4, 90), (3 * W / 4, -90)):
        sgn = 1 if rot == 90 else -1
        c.text("CCR", u + .01, H / 2 - sgn * .28, .16, "white", .95, fnt="race", spacing=.06, rot=rot, maxw=.36)
        c.text("SMOKEHOUSE", u + .01, H / 2 + sgn * .20, .070, "white", .95, fnt="race", spacing=.08, rot=rot, maxw=.46)
    c.text("RACE FUEL TANK  100 OCTANE BBQ", W / 4 + .14, H / 2, .026, "black", .06, fnt="din", spacing=.2, rot=90, maxw=.95)
    c.done()
    c = Cv(a, "tankend", .60, .60, lambda h, w: brushed(h, w, "steel", .55, .14)); c.fill(c.ring(.30, .30, .27, .012), "black", .2)
    c.fill(c.disc(.30, .30, .07), "red", .46); c.text("CCR", .30, .30, .040, "white", .95, fnt="race")
    for k in range(8): q = TAU * k / 8; c.fill(c.disc(.30 + .24 * math.cos(q), .30 + .24 * math.sin(q), .012), "chrome", .7)
    c.done()
    c = Cv(a, "woodshelf", .30, .40, lambda h, w: flatc(h, w, "walnut", .55)); n = fbm(c.h, c.w, (2, 20), 4, 3); c.img[:] = np.clip(c.img * (.8 + .3 * n[..., None]), 0, 1)
    for k in range(1, 4): c.fill(c.rect(-1, k * .10 - .005, 9, k * .10 + .005), "black", .08)
    c.done()
    c = Cv(a, "logs", .30, .15, lambda h, w: flatc(h, w, "walnut", .32)); n = fbm(c.h, c.w, (3, 30), 8, 3); c.img[:] = np.clip(c.img * (.7 + .5 * n[..., None]), 0, 1); c.done()
    c = Cv(a, "firefront", .50, .40, lambda h, w: env(h, w, "black", 1, .28)); c.fill(c.frame(.02, .02, .48, .38, .008, .01), "graphite", .35)
    c.fill(c.rect(.38, .17, .46, .23, .01), "chrome", .7); c.text("CCR", .25, .33, .040, "red", .46, fnt="race", spacing=.08); c.done()
    h, w = g.dim("embers"); yy, xx = np.mgrid[0:h, 0:w]; slit = ((yy % 8) < 4) & (xx > 4) & (xx < w - 4)
    n = fbm(h, w, 6, 9, 3); e = np.clip(np.array([1.0, .45, .08]) * (.6 + .6 * n[..., None]), 0, 1)
    g.put("embers", np.where(slit[..., None], e, np.array([.03, .02, .02])).astype(np.float32))
    c = Cv(g, "therm", .10, .10, None); c.img[:] = np.array([.95, .93, .85], np.float32); c.fill(c.ring(.05, .05, .045, .006), "red", .5)
    for k in range(9): q = math.radians(225 - k * 33.75); c.fill(c.line([(.05 + .034 * math.cos(q), .05 + .034 * math.sin(q)), (.05 + .042 * math.cos(q), .05 + .042 * math.sin(q))], .003), "black", .05)
    c.fill(c.line([(.05, .05), (.05 + .032 * math.cos(math.radians(20)), .05 + .032 * math.sin(math.radians(20)))], .004), "red", .5)
    c.text("CCR", .05, .030, .012, "black", .1, fnt="race"); c.done()


def build(m):
    d = m.lod; sg = m.q(18, 12, 8)
    with m.at(T(0, 0, TZ) @ R(90, 'Y')): wrap(m, [(TR, TL), (TR, -TL)], sg, "tank", per=sg, turn=-90)
    for s in (-1, 1): disk(m, (s * TL, 0, TZ), TR, sg, "tankend" if s < 0 else "env_black", n=(s, 0, 0), up=(0, 0, 1))
    # lid handle on standoffs, thermometer on the lid
    hy, hz = -(TR + .07), TZ + .10
    m.tube([(-.30, hy + .05, hz), (-.30, hy, hz), (.30, hy, hz), (.30, hy + .05, hz)], .014, m.q(5, 4, 3), "env_chrome", caps=False)
    nt = Vector((0, -.707, .707)); ct = Vector((0, 0, TZ)) + nt * (TR + .012)
    if d < 2:
        cyl(m, tuple(ct - nt * .015), tuple(ct), .05, m.q(12, 8), "env_chrome", None, "", up=Z)
        disk(m, tuple(ct + nt * .001), .045, m.q(12, 8), "therm", n=tuple(nt), up=(0, .707, .707), ao=False)
    # firebox with glowing vents
    m.box((FX0, -.25, TZ - .30), (FX1, .25, TZ + .10), "env_black", regs=dict(y="firefront"), bevel=m.q(.010, 0, 0))
    quad(m, [(FX0 + .06, -.252, TZ - .26), (FX0 + .30, -.252, TZ - .26), (FX0 + .30, -.252, TZ - .14), (FX0 + .06, -.252, TZ - .14)], "embers", orient=FR, ao=False)
    if d < 2: quad(m, [(FX1 + .002, -.15, TZ - .26), (FX1 + .002, .15, TZ - .26), (FX1 + .002, .15, TZ - .14), (FX1 + .002, -.15, TZ - .14)], "embers", orient=(1, 0, 0), ao=False)
    # chimney
    cyl(m, (-TL + .10, 0, TZ + TR - .03), (-TL + .10, 0, 1.70), .06, m.q(10, 8, 6), "env_black", None, "")
    if d < 2: cyl(m, (-TL + .10, 0, 1.74), (-TL + .10, 0, 1.80), .10, m.q(10, 8), "env_black", "env_black", "a", r2=.02)
    if d < 2:
        rod(m, (-TL + .02, 0, 1.70), (-TL + .18, 0, 1.70), .004, "env_black", sides=3)
        rod(m, (-TL + .10, 0, 1.70), (-TL + .10, 0, 1.74), .004, "env_black", sides=3)
    # frame, wheels, wood shelf and logs
    for x in (-TL + .08, TL - .08):
        for y in (-.20, .20): m.box((x - .02, y - .02, .06 if x < 0 else 0), (x + .02, y + .02, TZ - TR + .02), "env_black", skip="zZ" if x < 0 else "Z")
    m.box((-TL + .06, -.22, .22), (TL - .06, .22, .24), "env_black")
    for s in (-1, 1): cyl(m, (-TL + .08, s * .22, .10), (-TL + .08, s * .29, .10), .10, m.q(12, 8, 6), "rubber", "env_chrome", "ab", up=Z, angle=50)
    if d < 2:
        rod(m, (-TL + .08, -.22, .10), (-TL + .08, .22, .10), .012, "env_chrome", sides=4)
        for i, (y, z) in enumerate(((-.10, .29), (.0, .29), (.10, .29), (-.05, .37), (.05, .37))):
            if d == 1 and i > 2: continue
            cyl(m, (-.40, y, z), (.40, y, z), .045, m.q(7, 5), "logs", "logs", "ab", angle=50)
    m.box((-TL - .32, -.20, TZ - .02), (-TL - .02, .20, TZ + .02), "env_black", regs=dict(Z="woodshelf"))
    if d < 2:
        for y in (-.17, .17): rod(m, (-TL - .28, y, TZ - .02), (-TL - .02, y, TZ - .18), .010, "env_black", sides=3)
        m.box((-TL - .26, -.03, TZ + .02), (-TL - .16, .03, TZ + .025), "env_chrome"); m.box((-TL - .16, -.010, TZ + .02), (-TL - .04, .010, TZ + .035), "redpaint")
    m.col_box((-TL - .32, -.30, 0), (FX1, .30, TZ + TR)); m.col_box((-TL + .03, -.07, TZ + TR), (-TL + .17, .07, 1.80))
