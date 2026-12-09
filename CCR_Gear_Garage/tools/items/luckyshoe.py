"""CCR-062 Lucky Lap Horseshoe 2027 (Limited Edition, St. Patrick's Day): a gold horseshoe hung open end up for luck around a raised four-leaf clover
with a CCR badge at its heart, on a dark green round plaque ringed in glowing green neon, gold coins and a LUCKY LAP 2027 ribbon below."""
from items.common import *

PLACE = "wall"
SHOT = dict(az=-18, el=6)
CLOSE = (-8, 4, .45, (0, -.05, .45))
GREEN = [(2, 30, 12), (8, 80, 34), (30, 150, 70), (130, 220, 150), (240, 255, 244)]
LAYOUT = dict(tex=[tex("LuckyShoe", (256, 256), reg=dict(plaque=(0, 0, 128, 128), shoe=(130, 0, 256, 128), leaf=(0, 130, 64, 194), badge=(66, 130, 130, 194), ribbon=(0, 196, 256, 236),
                                                       env_gold=(132, 130, 256, 140), greenpaint=(132, 142, 256, 152), env_chrome=(132, 154, 256, 164), env_black=(132, 166, 256, 176))),
                   tex("LuckyNeon", (16, 16), "glow", reg=dict(neon=(0, 0, 16, 16))),
                   tex("LuckyHalo", (128, 128), "halo", reg=dict(halo=(0, 0, 128, 128)))])
R_, PT, ZC = .40, .02, .44                                                     # plaque radius, thickness, centre height
RO, RI = .29, .205                                                             # horseshoe outer and inner radius
GAP = 36                                                                       # half the opening at the top, degrees


def shoe(n):
    o = [(RO * math.cos(math.radians(90 + GAP + k * (360 - 2 * GAP) / n)), ZC + RO * math.sin(math.radians(90 + GAP + k * (360 - 2 * GAP) / n))) for k in range(n + 1)]
    i = [(RI * math.cos(math.radians(90 + GAP + k * (360 - 2 * GAP) / n)), ZC + RI * math.sin(math.radians(90 + GAP + k * (360 - 2 * GAP) / n))) for k in range(n + 1)]
    return o + i[::-1]


def leaf(n, k, L=.12):
    """One heart-shaped clover leaf, its tip at the clover's centre, pointing out at 45 + 90k degrees."""
    pts = []
    for j in range(n):
        t = TAU * j / n; x = 16 * math.sin(t) ** 3; z = 13 * math.cos(t) - 5 * math.cos(2 * t) - 2 * math.cos(3 * t) - math.cos(4 * t); pts.append((x * L / 30, (z + 17) * L / 30))
    a = math.radians(45 + 90 * k - 90); ca, sa = math.cos(a), math.sin(a)
    return [(px * ca - pz * sa, ZC + .01 + px * sa + pz * ca) for px, pz in pts]


def paint(A):
    a, ng, hl = A
    fill_std(A[:1], dict(env_gold=("env", "gold", .75, .64), greenpaint=("painted", GREEN, .40, .05, .01), env_chrome=("env", "chrome"), env_black=("env", "black", 1, .30)))
    c = Cv(a, "plaque", 2 * R_, 2 * R_, lambda h, w: painted(h, w, GREEN, .22, .10, .01), key="luckyshoe"); r = np.hypot(c.X - R_, c.Z - R_)
    c.fill(((np.abs(r - (R_ - .025)) < .006)).astype(np.float32), "gold", .72)
    rng = np.random.default_rng(17)
    for _ in range(26):                                                       # faint shamrocks scattered over the plaque
        x, z, s = rng.uniform(.06, .74), rng.uniform(.06, .74), rng.uniform(.012, .022)
        for q in range(3): c.fill(c.disc(x + s * math.cos(q * TAU / 3 + .5), z + s * math.sin(q * TAU / 3 + .5), s * .8), GREEN, .33)
    for x, z in ((.22, .12), (.27, .10), (.53, .10), (.58, .12), (.25, .155), (.55, .155)):          # gold coins by the ribbon
        c.fill(c.disc(x, z, .028), "gold", .70); c.fill(c.ring(x, z, .021, .003), "bronze", .45)
    c.text("CCR GEAR GARAGE", R_, .735, .022, "gold", .75, fnt="race", spacing=.12, maxw=.30); c.done()
    xs = [p[0] for p in shoe(24)]; zs = [p[1] for p in shoe(24)]; W, H = max(xs) - min(xs), max(zs) - min(zs)
    c = Cv(a, "shoe", W, H, lambda h, w: env(h, w, "gold", .70, .66)); cx, cz = -min(xs), ZC - min(zs); r = np.hypot(c.X - cx, c.Z - cz); an = np.degrees(np.arctan2(c.Z - cz, c.X - cx)) % 360
    c.down(((np.abs(r - (RO + RI) / 2) < .012) & ((an > 90 + GAP + 8) | (an < 90 - GAP - 8))).astype(np.float32), .75, .004)
    for k in range(8):
        q = math.radians(90 + GAP + 18 + k * (360 - 2 * GAP - 36) / 7); c.dark(c.rect(cx + (RO + RI) / 2 * math.cos(q) - .007, cz + (RO + RI) / 2 * math.sin(q) - .011,
                                                                                 cx + (RO + RI) / 2 * math.cos(q) + .007, cz + (RO + RI) / 2 * math.sin(q) + .011, .003), .2)
    c.done()
    P = leaf(30, 0); xs = [p[0] for p in P]; zs = [p[1] for p in P]
    c = Cv(a, "leaf", max(xs) - min(xs), max(zs) - min(zs), lambda h, w: painted(h, w, GREEN, .48, .12, .01)); c.fill(c.line([(0, 0), (c.W * .62, c.H * .62)], .004), GREEN, .70); c.done()
    c = Cv(a, "badge", .10, .10, lambda h, w: env(h, w, "gold", .75, .64)); c.fill(c.disc(.05, .05, .042), "black", .10); c.logo(.05, .05, .072, .042, "print", mark="ccr", name="Clover badge"); c.done()
    c = Cv(a, "ribbon", .66, .10, lambda h, w: painted(h, w, "red", .46, .06, .01)); c.fill(c.rect(-1, .010, 9, .016), "gold", .7); c.fill(c.rect(-1, .084, 9, .090), "gold", .7)
    c.text("LUCKY LAP 2027", .33, .050, .038, "white", .95, fnt="race", spacing=.08, maxw=.48); c.done()
    h, w = ng.dim("neon"); ng.put("neon", np.ones((h, w, 3), np.float32) * np.array([.30, 1.0, .45], np.float32))
    h, w = hl.dim("halo"); yy, xx = np.mgrid[0:h, 0:w]; rr = np.hypot((xx + .5) / w - .5, (yy + .5) / h - .5) * 2 * .52
    al = np.exp(-((rr - R_ - .01) / .040) ** 2) * .70
    hl.put("halo", np.concatenate([np.ones((h, w, 3), np.float32) * np.array([.35, 1.0, .5], np.float32), al[..., None].astype(np.float32)], -1))


def build(m):
    d = m.lod; n = m.q(28, 20, 14)
    circle = [(R_ * math.cos(TAU * k / n), ZC + R_ * math.sin(TAU * k / n)) for k in range(n)]
    m.prism(circle, -PT, 0, "plaque", side_reg="env_gold", back_reg="env_black", bevel=m.q(.006, 0, 0), angle=40)
    if d < 2: disk(m, (0, -PT - .002, ZC), R_ + .012, m.q(28, 20), "neon", n=FR, r0=R_ - .002, ao=False)
    quad(m, [(-.52, -.001, ZC - .52), (.52, -.001, ZC - .52), (.52, -.001, ZC + .52), (-.52, -.001, ZC + .52)], "halo", orient=FR, ao=False)
    m.prism(shoe(m.q(22, 14, 10)), -PT - .040, -PT, "shoe", side_reg="env_gold", bevel=m.q(.008, 0, 0), back=False, angle=40)
    for k in range(4): m.prism(leaf(m.q(16, 12, 6), k), -PT - .028, -PT, "leaf", side_reg="greenpaint", bevel=m.q(.005, 0, 0), back=False, angle=40)
    if d < 2:
        m.tube([(.01, -PT - .012, ZC - .02), (.04, -PT - .012, ZC - .10), (.09, -PT - .012, ZC - .15)], .008, 4, "greenpaint", caps=False, angle=70)
        cyl(m, (0, -PT - .028, ZC + .01), (0, -PT - .036, ZC + .01), .045, m.q(14, 10), "env_gold", "badge", "b", up=Z)
    rib = [(-.33, .07), (.33, .07), (.30, .12), (.33, .17), (-.33, .17), (-.30, .12)]
    m.prism(rib, -PT - .012, -PT, "ribbon", side_reg="greenpaint", back=False, angle=40)
    m.col_box((-R_, -.07, ZC - R_), (R_, 0, ZC + R_))
