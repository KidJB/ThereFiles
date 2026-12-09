"""CCR-047 Race Tire Coffee Table: a racing slick laid flat, its sidewall lettered CCR and GEAR GARAGE in gold and white, a gold five-spoke wheel
with a red CCR centre cap inside, and a round glass top on chrome standoffs, with CCR GEAR GARAGE etched into the glass."""
from items.common import *

PLACE = "floor"
SHOT = dict(az=-24, el=24)
CLOSE = (-14, 38, .55, (0, -.08, .26))
LAYOUT = dict(tex=[tex("TireTable", (256, 256), reg=dict(sidewall=(0, 0, 128, 128), rim=(128, 0, 256, 128), treadtext=(0, 130, 256, 194), tread=(0, 196, 128, 206), env_chrome=(0, 208, 128, 218),
                                                        env_gold=(0, 220, 128, 230), rubber=(0, 232, 128, 242), glassedge=(130, 196, 256, 206), env_black=(130, 208, 256, 218))),
                   tex("TireGlass", (64, 64), "glass", reg=dict(glass=(0, 0, 64, 64)))])
RO, RI, ZB, ZT = .34, .215, .015, .330                                         # tire outer and bead radius, bottom and top of the tire
GR_, GZ = .41, .378                                                            # glass radius and underside height
TOP = [(RI, ZT - .012), (RO - .040, ZT), (RO - .006, ZT - .028), (RO, ZT - .070)]
BOT = [(RO, ZB + .070), (RO - .006, ZB + .028), (RO - .040, ZB), (RI, ZB + .012)]


def paint(A):
    a, gl = A
    fill_std(A[:1], dict(env_chrome=("env", "chrome"), env_gold=("env", "gold", .75, .64), rubber=("rubber", .13), glassedge=("flat", [(40, 70, 70), (80, 130, 126), (150, 200, 190), (210, 240, 230), (250, 255, 252)], .55),
                         env_black=("env", "black", 1, .30)))
    S = 2 * RO; c = Cv(a, "sidewall", S, S, lambda h, w: rubber(h, w, .13), key="tiretable")
    r = np.hypot(c.X - RO, c.Z - RO); c.down(((np.abs(r - (RO - .040)) < .004)).astype(np.float32), .6, .002); c.down(((np.abs(r - (RI + .020)) < .003)).astype(np.float32), .6, .002)
    for i, ang in enumerate(range(-90, 270, 60)):
        x, z = RO + .272 * math.cos(math.radians(ang)), RO + .272 * math.sin(math.radians(ang))
        if i % 2 == 0: c.text("CCR", x, z, .042, "gold", .74, fnt="race", spacing=.05, rot=ang + 90)
        else: c.text("GEAR GARAGE", x, z, .020, "white", .88, fnt="din", spacing=.22, rot=ang + 90, maxw=.21)
    c.done()
    c = Cv(a, "rim", 2 * RI, 2 * RI, lambda h, w: flatc(h, w, "black", .08)); r = np.hypot(c.X - RI, c.Z - RI); an = np.arctan2(c.Z - RI, c.X - RI)
    spoke = (np.abs(((an / TAU * 5) % 1) - .5) < (.15 + .07 * (1 - r / RI))) & (r < RI - .02) & (r > .035)
    c.img[:] = np.where(spoke[..., None], ramp("gold", np.clip(.55 + .35 * np.cos(an * 5 + 1.2) * (r / RI), 0, 1)), c.img)
    c.fill(((r > RI - .022) & (r < RI)).astype(np.float32), "chrome", .82); c.down(((np.abs(r - (RI - .022)) < .003)).astype(np.float32), .5, .002)
    for k in range(5): q = an_ = TAU * (k + .5) / 5; c.fill(c.disc(RI + .055 * math.cos(q), RI + .055 * math.sin(q), .007), "chrome", .8)
    c.fill(c.disc(RI, RI, .042), "red", .46); c.fill(c.ring(RI, RI, .042, .004), "chrome", .8); c.logo(RI, RI, .068, .040, "print", mark="ccr", name="Centre cap"); c.done()
    c = Cv(a, "treadtext", TAU * RO / 4, ZT - ZB - .14, lambda h, w: rubber(h, w, .14))
    for z0 in (.012, c.H - .020): c.fill(c.rect(-1, z0, 9, z0 + .008), "red", .46)
    c.text("CCR RACING SLICK", c.W / 2, c.H / 2, .046, "gold", .74, fnt="race", spacing=.06, maxw=c.W * .86); c.done()
    c = Cv(gl, "glass", 2 * GR_, 2 * GR_, lambda h, w: np.ones((h, w, 3), np.float32) * np.array([.80, .90, .92], np.float32))
    s = c.X + .6 * c.Z; op = .10 + .24 * ((np.abs(np.mod(s, 1.1) - .40) < .040) | (np.abs(np.mod(s, 1.1) - .52) < .014))
    op = np.maximum(op, .55 * c.text_m("CCR GEAR GARAGE", GR_, .085, .026, "race", spacing=.1))
    c.al = op.astype(np.float32); c.done()


def build(m):
    d = m.lod; sg = m.q(24, 16, 12)
    for P in (TOP, BOT): m.lathe(P if d == 0 else [P[0], P[2], P[3]] if P is TOP else [P[0], P[1], P[3]], sg, "tread", angle=40)
    wrap(m, [(RO, ZT - .070), (RO, ZB + .070)], sg, "treadtext", per=sg // 4, turn=-45, angle=40)
    disk(m, (0, 0, ZT + .001), RO - .010, sg, "sidewall", n=UP, r0=RI)
    m.lathe([(RI, ZB + .012), (RI, ZT - .012)], sg, "env_chrome", angle=50)                        # the wheel's barrel, seen from inside
    disk(m, (0, 0, ZT - .035), RI, sg, "rim", n=UP)
    if d < 2: cyl(m, (0, 0, ZT - .035), (0, 0, ZT - .012), .042, m.q(12, 8), "env_chrome", "env_chrome", "", r2=.036)
    # chrome standoffs and the glass top
    for k in range(3 if d < 2 else 0):
        q = math.radians(90 + 120 * k); x, y = .28 * math.cos(q), .28 * math.sin(q)
        cyl(m, (x, y, ZT), (x, y, GZ), .014, m.q(8, 6), "env_chrome", None, "")
    m.lathe([(GR_, GZ + .014), (GR_, GZ)], m.q(32, 20, 12), "glassedge", angle=60)
    disk(m, (0, 0, GZ + .014), GR_, m.q(32, 20, 12), "glass", n=UP)
    m.col_box((-GR_, -GR_, 0), (GR_, GR_, GZ + .014))
