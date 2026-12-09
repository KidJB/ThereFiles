"""CCR-046 Checkered Flag Stand: a race control flag holder, a red and black CCR drum on a weighted base, holding five marshal flags fanned out:
the checkered, green, yellow, red and a black CCR Gear Garage flag that reads right from both sides."""
from items.common import *

PLACE = "floor"
SHOT = dict(az=-18, el=8)
CLOSE = (-8, 4, .42, (0, -.05, 1.15))
LAYOUT = dict(tex=[tex("FlagStand", (256, 256), reg=dict(flagchk=(0, 0, 128, 96), flagccr=(128, 0, 256, 96), flaggreen=(0, 98, 48, 134), flagyellow=(50, 98, 98, 134), flagred=(100, 98, 148, 134),
                                                        env_black=(150, 98, 256, 106), env_chrome=(150, 108, 256, 116), env_gold=(150, 118, 256, 126), stick=(150, 128, 256, 134),
                                                        tube=(0, 136, 128, 256), basetop=(130, 136, 250, 256)))])
TR, ZT, BR_ = .070, .52, .21                                                   # drum radius and top, base radius
# flags: lean left/right (degrees), lean back (+) or forward, stick length, which way the flag flies, region, width, height
FLAGS = [(-4, 0, 1.16, 1, "flagchk", .52, .36), (-17, .10, 1.04, -1, "flagccr", .48, .33), (19, .12, .96, 1, "flaggreen", .42, .29),
         (-36, -.06, .68, -1, "flagyellow", .38, .27), (34, -.05, .70, 1, "flagred", .38, .27)]


def cloth(c):
    w = .86 + .14 * np.cos(c.X / c.W * math.pi * 2.6 + .5) ** 2; c.img[:] = np.clip(c.img * w[..., None], 0, 1)


def paint(A):
    a = A[0]
    fill_std(A, dict(env_black=("env", "black", 1, .30), env_chrome=("env", "chrome"), env_gold=("env", "gold", .75, .64), stick=("painted", "black", .2, .04, .01)))
    c = Cv(a, "flagchk", .52, .36, lambda h, w: checker(h, w, 8, 6), key="flagstand"); cloth(c); c.done()
    c = Cv(a, "flagccr", .48, .33, lambda h, w: fabric(h, w, "black", .12))
    c.fill(c.frame(.0, .0, .48, .33, .022), "red", .48); c.logo(.24, .180, .30, .165, "print", mark="stack", name="Flag")
    c.text("RACE CONTROL", .24, .058, .022, "white", .9, fnt="race", spacing=.12, maxw=.36); cloth(c); c.done()
    for reg, col in (("flaggreen", ([(4, 30, 10), (10, 90, 30), (20, 160, 60), (120, 220, 140), (240, 255, 240)], .45)), ("flagyellow", ("yellow", .62)), ("flagred", ("red", .45))):
        c = Cv(a, reg, .42, .29, lambda h, w, col=col: fabric(h, w, col[0], col[1])); cloth(c); c.done()
    c = Cv(a, "tube", math.pi * TR, ZT - .05, lambda h, w: painted(h, w, "black", .16, .05, .01))
    c.fill(c.rect(-1, .40, 9, .45), "red", .46); c.fill(c.rect(-1, .015, 9, .055), "red", .46)
    c.logo(c.W / 2, .29, c.W * .80, .13, "print", mark="stack", name="Drum")
    c.text("RACE CONTROL", c.W / 2, .160, .018, "white", .9, fnt="race", spacing=.12, maxw=c.W * .85); c.text("FLAG STAND", c.W / 2, .118, .014, "red", .5, fnt="din", spacing=.35, maxw=c.W * .8); c.done()
    c = Cv(a, "basetop", 2 * BR_, 2 * BR_, lambda h, w: painted(h, w, "black", .18, .04, .01))
    c.fill(c.ring(BR_, BR_, BR_ - .025, .010), "red", .46); c.fill(c.ring(BR_, BR_, BR_ - .006, .004), "white", .8)
    c.text("CCR GEAR GARAGE", BR_, .075, .020, "white", .9, fnt="race", spacing=.1, maxw=.26); c.done()


def flag(m, th, lean, L, side, reg, FW, FH):
    d = Vector((math.sin(math.radians(th)), lean, math.cos(math.radians(th)))).normalized(); P0 = Vector((0, 0, ZT - .14)); P1 = P0 + d * L
    rod(m, tuple(P0), tuple(P1), .008, "stick", sides=4)
    if m.lod < 2: cyl(m, tuple(P1), tuple(P1 + d * .035), .015, 6, "env_gold", "env_gold", "b", r2=.004)
    A, B = P0 + d * (L - .03 - FH), P0 + d * (L - .03); e = Vector((side, 0, 0)); e = (e - d * e.dot(d)).normalized()
    us = [0, 1 / 3, 2 / 3, 1] if m.lod < 2 else [0, 1]
    off = lambda u: e * FW * u + Vector((0, .035 * math.sin(u * math.pi * 1.4), -.035 * u))
    bot, top = [A + off(u) for u in us], [B + off(u) for u in us]; ff = (lambda u: u) if side > 0 else (lambda u: 1 - u)
    for k in range(len(us) - 1):
        i, j = (k, k + 1) if side > 0 else (k + 1, k)                          # i is the left end as you look from the front
        fi, fj = ff(us[i]), ff(us[j])
        f_, b_ = Vector((0, -.0025, 0)), Vector((0, .0025, 0))                 # the two sides a hair apart, so neither shows through the other
        quad(m, [bot[i] + f_, bot[j] + f_, top[j] + f_, top[i] + f_], reg, uv=((fi, 1), (fj, 1), (fj, 0), (fi, 0)), orient=FR, ao=False)
        quad(m, [bot[j] + b_, bot[i] + b_, top[i] + b_, top[j] + b_], reg, uv=((1 - fj, 1), (1 - fi, 1), (1 - fi, 0), (1 - fj, 0)), orient=BK, ao=False)


def build(m):
    d = m.lod; sg = m.q(14, 10, 8)
    m.lathe([(BR_ - .015, .045), (BR_, .035), (BR_, .0)] if d < 2 else [(BR_, .045), (BR_, 0)], sg, "env_black", angle=50)
    disk(m, (0, 0, .045), BR_ - .015, sg, "basetop", n=UP)
    wrap(m, [(TR, ZT), (TR, .045)], sg, "tube", per=sg // 2, turn=-90, angle=60)
    disk(m, (0, 0, ZT - .02), TR - .006, sg, "env_black", n=UP)
    if d < 2: m.lathe([(TR - .006, ZT - .02), (TR - .006, ZT + .008), (TR + .008, ZT + .008), (TR + .008, ZT - .012)], sg, "env_chrome", angle=50)
    for f in FLAGS: flag(m, *f)
    m.col_box((-BR_, -BR_, 0), (BR_, BR_, ZT)); m.col_box((-.80, -.20, ZT), (.80, .20, 1.70))
