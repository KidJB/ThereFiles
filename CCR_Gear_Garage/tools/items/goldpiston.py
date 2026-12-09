"""CCR-051 Golden Piston Monument: a giant gold racing piston on its connecting rod, with a chrome wrist pin, dark ring grooves and the CCR logo cut into
the crown, its big end bolted into a gold cradle on a black and gold veined marble pedestal with a warm glowing edge and a gold GOLDEN PISTON plaque."""
from items.common import *

PLACE = "floor"
SHOT = dict(az=-26, el=10)
CLOSE = (-12, 16, .40, (0, -.08, 1.55))
LAYOUT = dict(tex=[tex("GoldPiston", (256, 256), reg=dict(piston=(0, 0, 128, 96), crown=(128, 0, 256, 128), marble=(0, 130, 128, 256), plaque=(130, 130, 256, 194),
                                                        env_gold=(130, 196, 256, 206), env_chrome=(130, 208, 256, 218), env_black=(130, 220, 256, 230), darkgold=(130, 232, 256, 242), marbletop=(0, 98, 128, 128))),
                   tex("PistonGlow", (16, 16), "glow", reg=dict(glow=(0, 0, 16, 16)))])
K, KP = 1.15, 1.5                                                             # whole piece, and the piston on top of the pedestal
PR, P0, P1 = .14, 1.00, 1.25                                                   # piston radius, skirt bottom, crown (before K)
ZP = .63                                                                       # pedestal top
BIG = .71                                                                      # big end centre height
PIN = 1.075                                                                    # wrist pin height


def paint(A):
    a, gw = A
    fill_std(A[:1], dict(env_gold=("env", "gold", .75, .64), env_chrome=("env", "chrome"), env_black=("env", "black", 1, .30), darkgold=("env", "gold", .9, .48)))
    c = Cv(a, "piston", math.pi * PR, P1 - P0, lambda h, w: env(h, w, "gold", .75, .64), key="goldpiston")
    for z in (.205, .180, .155): c.fill(c.rect(-1, z - .005, 9, z + .005), "black", .12); c.down(c.rect(-1, z + .005, 9, z + .008), .6, .002)
    c.text("CCR", c.W / 2, .090, .055, "bronze", .42, fnt="race", spacing=.06)
    c.text("GEAR GARAGE", c.W / 2, .040, .018, "bronze", .42, fnt="din", spacing=.3, maxw=c.W * .7); c.done()
    c = Cv(a, "crown", 2 * PR, 2 * PR, lambda h, w: env(h, w, "gold", .70, .70)); r = np.hypot(c.X - PR, c.Z - PR)
    for x, z, rr in ((PR - .055, PR + .045, .040), (PR + .055, PR + .045, .040), (PR - .060, PR - .050, .036), (PR + .060, PR - .050, .036)):
        c.down(c.disc(x, z, rr), .72, .006)                                     # valve reliefs
    c.fill(c.ring(PR, PR, PR - .006, .006), "bronze", .45)
    M = c.text_m("CCR", PR, PR - .002, .040, "race", spacing=.05); c.fill(M, "bronze", .40); c.done()
    c = Cv(a, "marble", .50, .52, lambda h, w: flatc(h, w, "black", .06))
    n = fbm(c.h, c.w, 4, 11, 4); v = np.abs(np.sin(c.X * 11 + c.Z * 5 + n * 7)); vein = np.clip(1 - v / .035, 0, 1) * (n > .45)
    c.fill(np.clip(np.abs(np.sin(c.X * 6 - c.Z * 9 + n * 5)) < .02, 0, 1).astype(np.float32), "graphite", .35); c.fill(vein.astype(np.float32), "gold", .62); c.done()
    c = Cv(a, "marbletop", .56, .14, lambda h, w: flatc(h, w, "black", .06))
    n = fbm(c.h, c.w, 4, 12, 4); vein = np.clip(1 - np.abs(np.sin(c.X * 13 + n * 7)) / .04, 0, 1) * (n > .45); c.fill(vein.astype(np.float32), "gold", .62); c.done()
    c = Cv(a, "plaque", .34, .17, lambda h, w: env(h, w, "gold", .75, .64)); c.fill(c.frame(.008, .008, .332, .162, .004, .01), "black", .18)
    c.text("GOLDEN PISTON", .17, .125, .028, "black", .14, fnt="race", spacing=.08, maxw=.30); c.logo(.17, .072, .12, .050, "print", mark="stack", name="Plaque")
    c.text("CCR HALL OF POWER  |  LEGENDARY", .17, .028, .011, "black", .2, fnt="din", spacing=.2, maxw=.30); c.done()
    h, w = gw.dim("glow"); gw.put("glow", np.ones((h, w, 3), np.float32) * np.array([1.0, .78, .38], np.float32))


def build(m):
    d = m.lod; sg = m.q(20, 14, 10)
    with m.at(Sc(K)):
        # pedestal: plinth, column with the plaque, top slab with a glowing edge
        m.box((-.32, -.32, 0), (.32, .32, .07), "env_black", regs=dict(Z="marbletop"), bevel=m.q(.008, 0, 0), skip="z")
        m.box((-.25, -.25, .07), (.25, .25, ZP - .06), "marble", regs=dict(Z="marble"), skip="zZ")
        m.box((-.28, -.28, ZP - .06), (.28, .28, ZP), "marbletop", regs=dict(Z="marbletop"), bevel=m.q(.006, 0, 0), skip="z")
        m.box((-.17, -.256, .23), (.17, -.25, .40), "env_gold", regs=dict(y="plaque"), skip="Y")
        if d < 2:
            for s in (-1, 1):                                                  # a warm glowing line round the top slab
                quad(m, [(-s * .281, s * .2812, ZP - .052), (s * .281, s * .2812, ZP - .052), (s * .281, s * .2812, ZP - .044), (-s * .281, s * .2812, ZP - .044)], "glow", orient=(0, s, 0), ao=False)
                quad(m, [(s * .2812, s * .281, ZP - .052), (s * .2812, -s * .281, ZP - .052), (s * .2812, -s * .281, ZP - .044), (s * .2812, s * .281, ZP - .044)], "glow", orient=(s, 0, 0), ao=False)
        with m.at(T(0, 0, ZP) @ Sc(KP) @ T(0, 0, -ZP)):                     # the piston and rod, bigger than life
            # gold cradle holding the big end
            for s in (-1, 1): m.box((s * .075 - .025, -.11, ZP), (s * .075 + .025, .11, BIG + .02), "darkgold", bevel=m.q(.006, 0, 0), skip="z")
            cyl(m, (-.05, 0, BIG), (.05, 0, BIG), .105, sg, "env_gold", "env_gold", "ab", angle=50)
            if d < 2:
                cyl(m, (-.10, 0, BIG), (.10, 0, BIG), .035, m.q(10, 6), "env_chrome", "env_chrome", "ab")
                for x in (-.03, .03):
                    for z in (BIG - .075, BIG + .075 if d == 0 else None):
                        if z: hexhead(m, (x, -.104, z), FR, .014, .016, "env_chrome")
            # the connecting rod, an I-beam tapering up to the small end
            rod_ = [(-.050, BIG + .06), (.050, BIG + .06), (.030, PIN - .04), (-.030, PIN - .04)]
            m.prism(rod_, -.030, .030, "env_gold", side_reg="env_gold", bevel=m.q(.006, 0, 0), angle=35)
            cyl(m, (-.035, 0, PIN), (.035, 0, PIN), .050, m.q(12, 8, 6), "env_gold", "env_gold", "ab", angle=50)
            # the piston: skirt with rings, a domed crown, the wrist pin showing at both sides
            wrap(m, [(PR, P1 - .012), (PR, P0)], sg, "piston", per=sg // 2, turn=-90, angle=60)
            m.lathe([(PR - .008, P1), (PR, P1 - .012)], sg, "env_gold", angle=40)
            disk(m, (0, 0, P1), PR - .008, sg, "crown", n=UP)
            if d == 0: m.lathe([(PR - .010, P0), (PR - .010, P0 + .10)], sg, "darkgold", angle=50)
            cyl(m, (-PR - .012, 0, PIN), (PR + .012, 0, PIN), .030, m.q(10, 6, 6), "env_chrome", "env_chrome", "ab")
    m.col_box((-.32 * K, -.32 * K, 0), (.32 * K, .32 * K, ZP * K)); m.col_box((-PR * K * KP, -PR * K * KP, ZP * K), (PR * K * KP, PR * K * KP, (ZP + (P1 + .02 - ZP) * KP) * K))
