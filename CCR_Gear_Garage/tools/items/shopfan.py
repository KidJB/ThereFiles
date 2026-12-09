"""CCR-084 Shop Floor Fan: a red industrial drum fan with see-through chrome wire guards front and back, three alu blades round a CCR hub badge, CCR lettering
on the drum, a black motor, a chrome tilt yoke with red knobs on a chrome pole, a speed box on the pole and a weighted black base with a CCR ring."""
from items.common import *

PLACE = "floor"
SHOT = dict(az=-28, el=10)
CLOSE = (-14, 6, .45, (0, -.10, 1.10))
LAYOUT = dict(tex=[tex("ShopFan", (256, 128), reg=dict(ring=(0, 0, 256, 36), badge=(0, 38, 48, 86), basetop=(50, 38, 114, 102), panel=(116, 38, 164, 70), env_black=(166, 38, 256, 44),
                                                    env_chrome=(166, 46, 256, 52), redpaint=(166, 54, 256, 60), rubber=(166, 62, 256, 68), alu=(166, 70, 256, 76))),
                   tex("ShopFanGuard", (128, 128), "cutout", reg=dict(guard=(0, 0, 128, 128)))])
RD, HD, ZC, ZY = .30, .07, 1.10, .74                                            # drum radius, half depth, axis height, yoke bottom


def blade(n, k):
    """One blade in the x-z plane round the axis, pointing out at 90 + 120k degrees."""
    out = []
    for j in range(n):
        t = TAU * j / n; x = .115 * math.sin(t) * (.55 + .45 * math.cos(t)); z = .17 + .105 * math.cos(t)
        out.append((x, z))
    a = math.radians(120 * k); ca, sa = math.cos(a), math.sin(a)
    return [(px * ca - pz * sa, ZC + px * sa + pz * ca) for px, pz in out]


def paint(A):
    a, ct = A
    fill_std(A[:1], dict(env_black=("env", "black", 1, .30), env_chrome=("env", "chrome"), redpaint=("painted", "red", .46, .06, .01), rubber=("rubber", .14), alu=("brushed", "alu", .62, .14)))
    W = math.pi * (RD + .02)
    c = Cv(a, "ring", W, 2 * HD, lambda h, w: painted(h, w, "red", .46, .06, .01), key="shopfan")
    for z0 in (.012, .122): c.fill(c.rect(-1, z0, 9, z0 + .006), "black", .06)
    c.text("CCR", W / 2 - .17, HD, .070, "white", .95, fnt="race", spacing=.06, rot=180, maxw=.20); c.text("SHOP FAN", W / 2 + .14, HD, .036, "white", .95, fnt="race", spacing=.12, rot=180, maxw=.26)
    c.done()
    c = Cv(a, "badge", .12, .12, lambda h, w: env(h, w, "black", 1, .30)); c.fill(c.ring(.06, .06, .054, .006), "red", .46); c.logo(.06, .06, .085, .05, "print", mark="ccr", name="Fan hub"); c.done()
    c = Cv(a, "basetop", .52, .52, lambda h, w: env(h, w, "black", 1, .30)); c.fill(c.ring(.26, .26, .20, .012), "red", .46)
    for k in range(3):
        q = math.radians(90 + 120 * k); c.text("CCR", .26 + .20 * math.cos(q + .6), .26 + .20 * math.sin(q + .6), .030, "white", .95, fnt="race", rot=math.degrees(q + .6) - 90, maxw=.08)
    c.done()
    c = Cv(a, "panel", .08, .05, lambda h, w: painted(h, w, "black", .14, .05, .01))
    for i, x in enumerate((.018, .040, .062)): c.fill(c.disc(x, .022, .007), ("white", "amber", "red")[i], (.9, .7, .5)[i])
    c.text("CCR", .040, .041, .011, "white", .95, fnt="race", maxw=.05); c.done()
    G = 2 * (RD + .012); c = Cv(ct, "guard", G, G, lambda h, w: env(h, w, "chrome")); c.done()
    r = np.hypot(c.X - G / 2, c.Z - G / 2); q = np.arctan2(c.Z - G / 2, c.X - G / 2)
    wire = (np.abs((r / .030) % 1 - .5) > .41) & (r > .07)
    wire |= (np.abs(((q / TAU * 20) % 1) - .5) > .465) & (r > .05)
    wire |= (r < .05) | (np.abs(r - (RD + .004)) < .009)
    ys, xs = ct.box("guard"); ct.a[ys, xs, 3] = (wire & (r < RD + .012)).astype(np.float32)


def build(m):
    d = m.lod; sg = m.q(20, 14, 10)
    with m.at(T(0, 0, ZC) @ R(90, 'X')):                                       # local z = toward the front (-y)
        wrap(m, [(RD + .02, HD), (RD + .02, -HD)], sg, "ring", per=sg // 2, turn=-90, angle=50)
        m.lathe([(RD, -HD), (RD, HD)], sg, "env_black", angle=50)
        if d < 2:
            m.lathe([(RD + .02, HD), (RD, HD)], sg, "redpaint", angle=50); m.lathe([(RD, -HD), (RD + .02, -HD)], sg, "redpaint", angle=50)
        m.lathe([(.001, -HD - .14), (.07, -HD - .14), (.095, -HD - .10), (.095, -HD)], m.q(10, 8, 6), "env_black", angle=50)
    disk(m, (0, -HD - .004, ZC), RD + .012, sg, "guard", n=FR, up=(0, 0, 1), ao=False)
    disk(m, (0, HD + .004, ZC), RD + .012, sg, "guard", n=BK, up=(0, 0, 1), ao=False)
    for k in range(3): m.prism(blade(m.q(10, 8, 6), k), -.012, .004, "alu", side_reg="alu", back=d < 2, angle=40)
    if d == 0: cyl(m, (0, .01, ZC), (0, -.03, ZC), .06, m.q(12, 8, 6), "env_chrome", "env_chrome", "b", up=Z)
    cyl(m, (0, -HD - .004, ZC), (0, -HD - .016, ZC), .055, m.q(12, 8, 6), "env_chrome", "badge", "b", up=Z)
    # tilt yoke, pole, speed box and base
    m.tube([(-(RD + .045), 0, ZC), (-(RD + .045), 0, ZY + .05), (-(RD + .0), 0, ZY), (RD + .0, 0, ZY), (RD + .045, 0, ZY + .05), (RD + .045, 0, ZC)], .014, m.q(5, 4, 3), "env_chrome", caps=False)
    if d < 2:
        for s in (-1, 1): cyl(m, (s * (RD + .02), 0, ZC), (s * (RD + .075), 0, ZC), .03, m.q(10, 8), "redpaint", "redpaint", "b", up=Z)
    rod(m, (0, 0, .05), (0, 0, ZY), .022, "env_chrome", sides=m.q(8, 6, 4))
    if d < 2: m.box((-.04, -.055, .48), (.04, -.022, .53), "env_black", regs=dict(y="panel"))
    cyl(m, (0, 0, 0), (0, 0, .05), .26, m.q(20, 14, 10), "env_black", "basetop", "b", up=Z)
    m.col_box((-.26, -.26, 0), (.26, .26, .70)); m.col_box((-RD - .08, -HD - .02, ZY - .02), (RD + .08, HD + .16, ZC + RD + .03))
