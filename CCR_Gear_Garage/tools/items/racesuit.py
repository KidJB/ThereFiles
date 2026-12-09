"""CCR-025 Race Suit Display: a red CCR race suit with black side panels, stitched chest badges and a big back logo, on a headless display form with race boots and gloves, on a round CCR base."""
from items.common import *

PLACE = "floor"
SHOT = dict(az=-28, el=8)
CLOSE = (-18, 6, .62, (0, -.10, 1.24))
LAYOUT = dict(tex=[tex("RaceSuit", (256, 256), reg=dict(suit=(0, 0, 256, 152), leg=(0, 154, 56, 256), sleeve=(58, 154, 104, 256), basetop=(106, 154, 206, 254), glove=(208, 154, 256, 180),
                                                         boot=(208, 182, 256, 208), env_chrome=(208, 210, 256, 220), env_black=(208, 222, 256, 232), env_red=(208, 234, 256, 244), collar=(208, 246, 256, 256)))])
TORSO = [(1.475, .130, .110), (1.445, .400, .200), (1.360, .400, .245), (1.240, .360, .240), (1.110, .310, .205), (.990, .330, .215), (.905, .300, .190)]   # z, width, depth (top first)
SW, SH = 1.10, .66                                                            # the suit's texture: round the body, and from the crotch to the collar
LW, LH, AW, AH = .48, .87, .28, .62                                           # legs and sleeves: round, and along
RB = .30                                                                      # base radius


def ring(z, w, d, n, p=.72):
    """Boxy ring from the back round the right, front and left to the back again (n + 1 points)."""
    out = []
    for i in range(n + 1):
        a = -math.pi + TAU * i / n; s, c = math.sin(a), math.cos(a)
        out.append((w / 2 * math.copysign(abs(s) ** p, s), -d / 2 * math.copysign(abs(c) ** p, c), z))
    return out


def arm(s, d): return [(s * .11, 0, 1.425), (s * .18, 0, 1.425), (s * .215, 0, 1.39), (s * .228, .005, 1.29), (s * .238, .010, 1.15), (s * .248, -.025, .925)] if d < 1 else [(s * .11, 0, 1.425), (s * .215, 0, 1.39), (s * .238, .010, 1.15), (s * .248, -.025, .925)] if d < 2 else [(s * .15, 0, 1.42), (s * .228, .005, 1.29), (s * .248, -.025, .925)]


def paint(A):
    a = A[0]
    fill_std(A, dict(env_chrome=("env", "chrome"), env_black=("env", "black", 1, .32), env_red=("env", "red", .95)))
    # the suit body: the back seam at both ends, the figure's right side at a quarter, the front in the middle
    c = Cv(a, "suit", SW, SH, lambda h, w: fabric(h, w, "red", .50, 140), key="racesuit"); F_ = SW / 2
    for x in (SW * .25, SW * .75):
        c.fill(c.rect(x - .050, -1, x + .050, .54), "black", .28)
        for e in (-.054, .054): c.fill(c.rect(x + e - .004, -1, x + e + .004, .54), "white", .9)
    c.fill(c.rect(-1, .545, 9, 9), "black", .28); c.fill(c.rect(-1, .537, 9, .545), "white", .9)
    c.fill(c.rect(-1, .190, 9, .240), "black", .26); c.fill(c.rect(-1, .186, 9, .190), "white", .85); c.fill(c.rect(-1, .240, 9, .244), "white", .85)
    c.logo(F_, .215, .150, .036, "print", mark="name", name="Suit belt, front")
    c.fill(c.line([(F_, .244), (F_, .64)], .0025), "black", .22); c.fill(c.rect(F_ - .005, .60, F_ + .005, .625), "alu", .75)
    c.logo(F_ + .100, .430, .090, .090, "stitch", "white", .92, mark="badge", name="Suit, left chest patch")
    c.logo(F_ - .100, .430, .085, .036, "stitch", "white", .92, mark="ccr", name="Suit, right chest")
    c.text("TEAM CCR", F_, .120, .026, "white", .92, fnt="race", spacing=.08)
    for x_ in (0, SW): c.logo(x_, .390, .240, .150, "print", mark="stack", name="Suit back" if x_ == 0 else None); c.text("GEAR GARAGE PIT CREW", x_, .275, .020, "white", .9, fnt="din", spacing=.12)
    c.stitch([(0, .070), (SW, .070)], .008, .0016, "white", .6); c.done()
    # legs and sleeves: f round (the front in the middle), the hip or shoulder at the top
    c = Cv(a, "leg", LW, LH, lambda h, w: fabric(h, w, "red", .50, 60), key="racesuit")
    for x in (LW * .25, LW * .75):
        c.fill(c.rect(x - .040, -1, x + .040, 9), "black", .28)
        for e in (-.044, .044): c.fill(c.rect(x + e - .004, -1, x + e + .004, 9), "white", .9)
    c.fill(c.rect(-1, -1, 9, .050), "black", .28); c.fill(c.rect(-1, .050, 9, .056), "white", .9); c.text("CCR", LW / 2, .64, .034, "white", .92, fnt="race")
    c.fill(c.rect(LW / 2 - .045, .36, LW / 2 + .045, .46, .02), "black", .30); c.done()
    c = Cv(a, "sleeve", AW, AH, lambda h, w: fabric(h, w, "red", .50, 50), key="racesuit")
    for x in (AW * .25, AW * .75): c.fill(c.rect(x - .007, -1, x + .007, .54), "white", .9); c.logo(x, .575, .070, .030, "stitch", "white", .92, mark="ccr", name="Sleeves, shoulder")
    c.fill(c.rect(-1, -1, 9, .040), "black", .28); c.fill(c.rect(-1, .040, 9, .046), "white", .9); c.done()
    c = Cv(a, "basetop", 2 * RB, 2 * RB, lambda h, w: rubber(h, w, .24), key="racesuit"); o = RB; dd = np.hypot(c.X - o, c.Z - o)
    c.fill(c.sdf(np.abs(dd - .248) - .004), "red", .5); c.fill(c.sdf(np.abs(dd - .292) - .003), "red", .5)
    for i, ch in enumerate("CCR RACING  GEAR GARAGE  PIT CREW  "):
        an = TAU * i / 35; c.fill(c.text_m(ch, o + .270 * math.sin(an), o + .270 * math.cos(an), .020, "din", rot=-math.degrees(an)), "white", .9)
    c.logo(o, o - .190, .180, .050, "print", mark="wide", name="Base, in front of the boots"); c.done()
    c = Cv(a, "glove", .16, .09, lambda h, w: leather(h, w, "black", .34)); c.fill(c.rect(-1, .030, 9, .048), "red", .5); c.stitch([(0, .052), (.16, .052)], .006, .0012, "white", .6); c.done()
    c = Cv(a, "boot", .16, .10, lambda h, w: leather(h, w, "black", .30)); c.fill(c.rect(-1, .058, 9, .076), "red", .5); c.fill(c.rect(-1, -1, 9, .016), "black", .12); c.done()
    c = Cv(a, "collar", .44, .09, lambda h, w: fabric(h, w, "black", .28, 30)); c.fill(c.rect(-1, .070, 9, .082), "white", .9); c.fill(c.rect(-1, .010, 9, .022), "red", .5); c.done()


def build(m):
    d = m.lod; ns = m.q(16, 12, 8)
    # base and stand pole
    m.lathe([(RB, .035), (RB + .010, .025), (RB + .010, 0)] if d < 2 else [(RB, .035), (RB + .01, 0)], ns, "env_black", angle=50)
    disk(m, (0, 0, .035), RB, ns, "basetop", n=UP, up=(0, 1, 0))
    rod(m, (0, .150, .035), (0, .150, .975), .012, "env_chrome", sides=m.q(6, 5, 4))
    if d < 2: rod(m, (0, .150, .975), (0, .080, .975), .012, "env_chrome", sides=m.q(6, 5))
    # boots and legs
    for s in (-1, 1):
        x = s * .095
        m.box((x - .045, -.135, .035), (x + .045, .040, .100 if d < 2 else .190), "boot", bevel=m.q(.012, 0, 0), skip="z")
        if d < 2: cyl(m, (x, .005, .085), (x, .005, .190), .056, m.q(8, 6), "boot", "env_black", "b")
        m.tube([(s * .088, .005, .965), (s * .092, -.008, .56), (s * .096, .005, .165)] if d < 2 else [(s * .088, .005, .965), (s * .096, .005, .165)], lambda t: .090 - .042 * t, m.q(8, 6, 5), "leg", caps=False, up=(0, 1, 0), uv=lambda t, v: (1 - v, t), angle=70)
    # the body
    nt = m.q(12, 10, 8); rows = [ring(z, w, dd, nt) for z, w, dd in (TORSO if d < 1 else [TORSO[i] for i in (0, 1, 2, 4, 5, 6)] if d < 2 else [TORSO[i] for i in (0, 1, 4, 6)])]
    loft(m, rows, "suit", closed=False, orient=("from", (0, 0, 1.20)), angle=70)
    for r_, nn in ((rows[0], UP), (rows[-1], DN)): m.part([p for p in r_[:-1]], [tuple(range(nt))], [tuple((.5, .5) for _ in range(nt))], "env_black" if nn == UP else "suit", orient=nn)
    if d < 1: cyl(m, (0, 0, 1.455), (0, 0, 1.505), .068, 12, "collar", "", "")
    cyl(m, (0, 0, 1.460), (0, 0, 1.565), .048, m.q(10, 8, 6), "env_black", "env_chrome", "b")
    # arms and gloves
    for s in (-1, 1):
        m.tube(arm(s, d), lambda t: .048 - .012 * t, m.q(8, 6, 5), "sleeve", caps=False, up=(0, 1, 0), uv=lambda t, v: (1 - v, t), angle=70)
        g = (s * .252, -.030, .878)
        m.sphere(g, .045, m.q(8, 6), m.q(5, 4), "glove", scale=(.72, .85, 1.25), angle=80) if d < 1 else m.bead(g, .045, "glove", k=(.72, .85, 1.25))
    m.col_pts([pol(45 * i + 22.5, RB + .01, z) for i in range(8) for z in (0, .035)]); m.col_box((-.15, -.14, .035), (.15, .17, .95)); m.col_box((-.30, -.14, .85), (.30, .13, 1.57))
