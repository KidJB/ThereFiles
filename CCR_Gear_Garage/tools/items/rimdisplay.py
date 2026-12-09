"""CCR-050 Chrome Spinner Rim Display: a ten-spoke chrome wheel on a low-profile CCR tire, mounted on a black wall plate inside a glowing red neon ring,
with a drilled brake rotor and red CCR caliper behind the spokes, a red CCR centre cap, and a CCR SPINNERS header and plaque."""
from items.common import *

PLACE = "wall"
SHOT = dict(az=-24, el=6)
CLOSE = (-12, 4, .46, (.0, -.20, .56))
LAYOUT = dict(tex=[tex("RimDisplay", (256, 256), reg=dict(plate=(0, 0, 128, 128), sidewall=(128, 0, 256, 128), rotor=(0, 130, 128, 256), cap=(130, 130, 194, 194), plaque=(130, 196, 256, 226),
                                                        env_chrome=(196, 130, 256, 140), rubber=(196, 142, 256, 152), env_black=(196, 154, 256, 164), env_gold=(196, 166, 256, 176), steel=(196, 178, 256, 188), spoke=(196, 190, 256, 200))),
                   tex("RimNeon", (64, 16), "glow", reg=dict(neon=(0, 0, 64, 16))),
                   tex("RimHalo", (128, 128), "halo", reg=dict(halo=(0, 0, 128, 128)))])
PW, PH, PT = .84, 1.04, .02                                                   # wall plate
ZC = .56                                                                       # wheel centre height
TIRE = [(.247, .214), (.290, .226), (.326, .200), (.336, .130), (.326, .055), (.290, .032)]   # (radius, distance out from the plate)
NR = .380                                                                      # neon ring radius


def rounded(w, h, r, n=3):
    pts = []
    for cx, cz, a0 in ((w / 2 - r, h - r, 0), (-w / 2 + r, h - r, 90), (-w / 2 + r, r, 180), (w / 2 - r, r, 270)):
        pts += [(cx + r * math.cos(math.radians(a0 + 90 * i / n)), cz + r * math.sin(math.radians(a0 + 90 * i / n))) for i in range(n + 1)]
    return pts


def paint(A):
    a, ng, hl = A
    fill_std(A[:1], dict(env_chrome=("env", "chrome"), rubber=("rubber", .13), env_black=("env", "black", 1, .30), env_gold=("env", "gold", .75, .64), steel=("brushed", "steel", .50), spoke=("env", "chrome", .55, .74)))
    c = Cv(a, "plate", PW, PH, lambda h, w: brushed(h, w, "graphite", .16), key="rimdisplay")
    c.fill(c.frame(.020, .020, PW - .020, PH - .020, .005, .06), "red", .48)
    c.text("CCR SPINNERS", PW / 2, .965, .046, "white", .94, fnt="race", spacing=.10, maxw=.60); c.done()
    S = .60; c = Cv(a, "sidewall", S, S, lambda h, w: rubber(h, w, .13)); r = np.hypot(c.X - S / 2, c.Z - S / 2)
    for i, ang in enumerate(range(-90, 270, 60)):
        x, z = S / 2 + .272 * math.cos(math.radians(ang)), S / 2 + .272 * math.sin(math.radians(ang))
        if i % 2 == 0: c.text("CCR", x, z, .030, "gold", .74, fnt="race", spacing=.05, rot=ang + 90)
        else: c.text("SPINNERS", x, z, .018, "white", .88, fnt="din", spacing=.2, rot=ang + 90, maxw=.17)
    c.done()
    R_ = .24; c = Cv(a, "rotor", 2 * R_, 2 * R_, lambda h, w: flatc(h, w, "black", .06)); r = np.hypot(c.X - R_, c.Z - R_); an = np.arctan2(c.Z - R_, c.X - R_)
    disc_ = ((r > .065) & (r < .205)).astype(np.float32); c.fill(disc_, "steel", .52)
    for k in range(3): c.down(((np.abs(r - (.10 + .035 * k)) < .0015)).astype(np.float32), .7, .001)
    for k in range(24):
        q = TAU * k / 24 + (k % 2) * .13; rr = .12 + .05 * (k % 2); c.dark(c.disc(R_ + rr * math.cos(q), R_ + rr * math.sin(q), .006), .2)
    c.fill(((r < .065)).astype(np.float32), "chrome", .7)
    cal = ((r > .135) & (r < .222) & (np.abs(an - .15) < .42)).astype(np.float32); c.fill(cal, "red", .48); c.down(cal, .6, .003)
    c.text("CCR", R_ + .178 * math.cos(.15), R_ + .178 * math.sin(.15), .024, "white", .95, fnt="race", spacing=.05, rot=math.degrees(.15) - 90); c.done()
    c = Cv(a, "cap", .11, .11, lambda h, w: env(h, w, "chrome")); c.fill(c.disc(.055, .055, .044), "red", .46); c.logo(.055, .055, .072, .042, "print", mark="ccr", name="Cap"); c.done()
    c = Cv(a, "plaque", .36, .07, lambda h, w: env(h, w, "gold", .75, .64)); c.fill(c.frame(.006, .006, .354, .064, .003, .006), "black", .2)
    c.text("CCR GEAR GARAGE", .18, .035, .028, "black", .14, fnt="race", spacing=.08, maxw=.32); c.done()
    h, w = ng.dim("neon"); ng.put("neon", np.ones((h, w, 3), np.float32) * np.array([1.0, .22, .16], np.float32))
    h, w = hl.dim("halo"); yy, xx = np.mgrid[0:h, 0:w]; rr = np.hypot((xx + .5) / w - .5, (yy + .5) / h - .5) * 2 * .50   # metres from the centre
    al = np.exp(-((rr - NR) / .040) ** 2) * .75
    hl.put("halo", np.concatenate([np.ones((h, w, 3), np.float32) * np.array([1.0, .25, .18], np.float32), al[..., None].astype(np.float32)], -1))


def build(m):
    d = m.lod; sg = m.q(20, 14, 10)
    m.prism(rounded(PW, PH, .08, m.q(3, 2, 1)), -PT, 0, "plate", side_reg="env_black", bevel=m.q(.006, 0, 0), back_reg="env_black", angle=40)
    disk(m, (0, -PT - .002, ZC), NR + .010, m.q(24, 16, 12), "neon", n=FR, r0=NR - .010, ao=False)
    quad(m, [(-.50, -PT - .004, ZC - .50), (.50, -PT - .004, ZC - .50), (.50, -PT - .004, ZC + .50), (-.50, -PT - .004, ZC + .50)], "halo", orient=FR, ao=False)
    m.box((-.18, -PT - .008, .07), (.18, -PT, .14), "env_gold", regs=dict(y="plaque"), skip="Y")
    with m.at(T(0, -PT, ZC) @ R(90, 'X')):                                     # the wheel: local Z points out of the wall
        m.lathe(TIRE if d == 0 else [TIRE[i] for i in (0, 2, 3, 5)] if d == 1 else [TIRE[i] for i in (0, 3, 5)], sg, "rubber", angle=40)
        m.lathe([(.252, .208), (.248, .223), (.236, .223), (.229, .204)] if d < 2 else [(.252, .208), (.236, .223), (.229, .204)], sg, "spoke", angle=45)
        if d == 0: m.lathe([(.229, .204), (.229, .040)], sg, "env_black", angle=50)
        if d < 2: disk(m, (0, 0, .2275), .300, sg, "sidewall", n=UP, r0=.256, up=(0, 1, 0))
        disk(m, (0, 0, .040), .229, sg, "rotor", n=UP, up=(0, 1, 0))
        cyl(m, (0, 0, .200), (0, 0, .246), .056, m.q(12, 8, 6), "env_chrome", "cap", "b", up=(0, 1, 0))
        for k in range(10 if d < 2 else 5):                                    # ten spokes, dished in to the hub
            with m.at(R(36 * k + (0 if d < 2 else 18), 'Z')):
                P = [(-.020, .052, .226), (.020, .052, .226), (.010, .232, .212), (-.010, .232, .212)]
                quad(m, [(x, y, z) for x, y, z in P], "spoke", orient=UP)
                if d < 2:
                    for s in (-1, 1): quad(m, [(s * .020, .052, .214), (s * .010, .232, .202), (s * .010, .232, .212), (s * .020, .052, .226)] if s > 0 else
                                           [(s * .010, .232, .202), (s * .020, .052, .214), (s * .020, .052, .226), (s * .010, .232, .212)], "spoke", orient=(s, 0, 0))
    m.col_box((-PW / 2, -.26, 0), (PW / 2, 0, PH))
