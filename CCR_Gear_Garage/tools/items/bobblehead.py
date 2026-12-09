"""CCR-014 Racer Bobblehead: a little CCR driver with a big helmet on a chrome spring, one fist up with the chequered flag, on a chequered plinth."""
from items.common import *

PLACE = "table"
SHOT = dict(az=-26, el=10)
CLOSE = (-22, 12, .55, (.02, -.03, .38))
LAYOUT = dict(tex=[
    tex("Bobblehead", (256, 256), reg=dict(helmet=(0, 0, 256, 110), suit=(0, 112, 160, 200), visor=(162, 112, 256, 150), basetop=(162, 152, 256, 246), leg=(0, 202, 64, 238),
                                           glove=(66, 202, 106, 238), flag=(108, 202, 160, 238), plate=(0, 240, 96, 256), env_black=(98, 240, 160, 256), env_chrome=(162, 248, 210, 256), env_gold=(212, 248, 256, 256)))])
HC, HR = (0, -.004, .395), (.094, .100, .090)                                 # helmet centre and radii
E0 = -46.0                                                                   # the helmet's lower edge, degrees below its middle
VA, VE = (-68, 68), (-12, 22)                                                # the visor: round the front, and its lower and upper edge
TORSO = [(.286, .060, .050), (.272, .118, .078), (.240, .132, .088), (.196, .118, .082), (.152, .128, .086), (.138, .108, .072)]   # z, width, depth (top first)


def hpt(a, e, k=1.0):
    """Point on the helmet: a = degrees round from the front (+X is 90), e = degrees up from its middle."""
    a, e = math.radians(a), math.radians(e)
    return (HC[0] + HR[0] * k * math.sin(a) * math.cos(e), HC[1] - HR[1] * k * math.cos(a) * math.cos(e), HC[2] + HR[2] * k * math.sin(e))


def ring(z, w, d, n, p=.72):
    """Boxy ring from the back round the left, front and right to the back again (n + 1 points)."""
    out = []
    for i in range(n + 1):
        a = -math.pi + TAU * i / n; s, c = math.sin(a), math.cos(a)
        out.append((w / 2 * math.copysign(abs(s) ** p, s), -d / 2 * math.copysign(abs(c) ** p, c), z))
    return out


def paint(A):
    a = A[0]
    fill_std(A, dict(env_black=("env", "black", 1, .38), env_chrome=("env", "chrome"), env_gold=("env", "gold", .75, .64)))
    # helmet: from the top (Z = H) down to the lower edge; the front in the middle
    Wh, Hh = TAU * HR[0], math.radians(90 - E0) * HR[2]; c = Cv(a, "helmet", Wh, Hh, lambda h, w: ramp("white", .86 + .05 * vnoise(h, w, (3, 8), 2, True)), key="bobblehead")
    el = np.degrees(c.Z / HR[2]) + E0; X = lambda f: f * Wh
    for f0, wd, rp, lv in ((.5, .030, "red", .50), (.5, .040, "black", .34), (.5, .030, "red", .50), (0, .030, "red", .50), (1, .030, "red", .50)):
        band = c.sdf(np.abs(c.X - X(f0)) - wd / 2) * (el > (VE[1] + 4 if f0 == .5 else -8)); c.fill(band, rp, lv)          # narrows to a point at the crown
    for s in (-1, 1):
        c.logo(X(.5 + s * 100 / 360), np.radians(8 - E0) * HR[2], .074, .034, "print", mark="ccr", name="Helmet, both sides")
        c.fill(c.poly([(X(.5 + s * 60 / 360), np.radians(-18 - E0) * HR[2]), (X(.5 + s * 150 / 360), np.radians(-34 - E0) * HR[2]), (X(.5 + s * 150 / 360), np.radians(-26 - E0) * HR[2]), (X(.5 + s * 60 / 360), np.radians(-12 - E0) * HR[2])]), "red", .5)
    c.text("14", X(.5), np.radians(-30 - E0) * HR[2], .022, "black", .25, fnt="race")
    for x_ in (X(0), X(1)): c.text("GEAR GARAGE", x_, np.radians(-22 - E0) * HR[2], .013, "black", .3, fnt="din", spacing=.08)        # across the seam at the back
    c.dark(1 - np.clip((el - E0) / 6, 0, 1), .45); c.done()
    # visor
    c = Cv(a, "visor", math.radians(VA[1] - VA[0]) * HR[0] * 1.03, math.radians(VE[1] - VE[0]) * HR[2] * 1.03, lambda h, w: flatc(h, w, "smoke", .3), key="bobblehead")
    t = .55 * c.f + .35 * c.g; IR = np.array([(26, 10, 60), (22, 40, 130), (10, 110, 150), (190, 120, 30), (200, 40, 40), (70, 12, 70)], np.float32) / 255; q = np.clip(t * 5, 0, 4.999); i = q.astype(int)
    c.img[:] = (IR[i] * (1 - (q - i))[..., None] + IR[i + 1] * (q - i)[..., None]) * (.55 + .45 * np.sin(np.pi * c.f))[..., None]
    c.img[:] = np.clip(c.img + .35 * np.exp(-((c.g - .30 - .06 * np.sin(c.f * np.pi)) / .05) ** 2)[..., None] * np.sin(np.pi * c.f)[..., None], 0, 1)
    c.fill(c.rect(-1, c.H - .008, 9, 9), "black", .3); c.done()
    # race suit: the front in the middle, a CCR patch on the left chest, a GEAR GARAGE belt
    c = Cv(a, "suit", .40, .17, lambda h, w: fabric(h, w, "red", .50, 90), key="bobblehead"); W = .40
    for x in (W * .25, W * .75): c.fill(c.rect(x - .010, -1, x + .010, 1), "white", .9); c.fill(c.rect(x - .004, -1, x + .004, 1), "black", .34)
    c.fill(c.rect(-1, .135, 9, 9), "black", .30); c.fill(c.rect(-1, .036, 9, .056), "black", .30)
    c.logo(W * .5, .046, .080, .016, "print", mark="name", name="Belt, front")
    c.fill(c.line([(W * .5, .056), (W * .5, .135)], .003), "black", .25); c.fill(c.rect(W * .5 - .003, .128, W * .5 + .003, .135), "alu", .7)
    c.logo(W * .585, .106, .050, .050, "stitch", "white", .92, mark="badge", name="Suit, left chest patch")
    c.logo(W * .5 - .055, .106, .040, .018, "stitch", "white", .92, mark="ccr", name="Suit, right chest")
    c.logo(0, .092, .090, .040, "print", mark="ccr", name="Suit, across the back"); c.logo(W, .092, .090, .040, "print", mark="ccr")      # both halves of one logo, across the seam
    c.stitch([(0, .060), (W, .060)], .006, .0012, "white", .7); c.done()
    c = Cv(a, "leg", .16, .07, lambda h, w: fabric(h, w, "red", .50, 40)); [c.fill(c.rect(x - .006, -1, x + .006, 1), "white", .9) for x in (.04, .12)]; c.fill(c.rect(-1, -1, 9, .010), "black", .3); c.done()
    c = Cv(a, "glove", .14, .10, lambda h, w: leather(h, w, "black", .40)); c.fill(c.rect(-1, .040, 9, .058), "red", .5); c.stitch([(0, .062), (.14, .062)], .006, .0012, "white", .6); c.done()
    c = Cv(a, "flag", .10, .070, lambda h, w: checker(h, w, 6, 4)); c.fill(c.frame(0, 0, .10, .070, .004), "red", .5); c.done()
    c = Cv(a, "basetop", .244, .244, lambda h, w: checker(h, w, 12, 12), key="bobblehead"); o = .122; dd = np.hypot(c.X - o, c.Z - o)
    c.fill((dd > .088).astype(np.float32), "black", .24); c.fill(c.sdf(np.abs(dd - .088) - .003), "red", .5)
    for i, ch in enumerate("CCR  GEAR GARAGE  PRO RACER  "):
        an = TAU * i / 29; M_ = c.text_m(ch, o + .104 * math.sin(an), o + .104 * math.cos(an), .013, "din", rot=-math.degrees(an)); c.fill(M_, "white", .92)
    c.done()
    c = Cv(a, "plate", .100, .026, lambda h, w: brushed(h, w, "gold", .60), key="bobblehead"); c.logo(.026, .013, .040, .020, "engrave", mark="ccr", name="Plinth plate, front"); c.text("PRO RACER  No. 014", .066, .013, .0075, "black", .1, "engrave", fnt="din", maxw=.064); c.done()


def build(m):
    d = m.lod; ns = m.q(18, 12, 8)
    # plinth
    m.lathe([(.122, .050), (.130, .042), (.130, .010), (.124, 0)] if d < 2 else [(.122, .05), (.13, .03), (.124, 0)], ns, "env_black", angle=50)
    disk(m, (0, 0, .050), .122, ns, "basetop", n=UP, up=(0, 1, 0))
    if d < 2: m.box((-.050, -.137, .013), (.050, -.118, .037), "env_gold", regs=dict(y="plate"), skip="Y")
    # boots and legs
    for s in (-1, 1):
        m.box((s * .034 - .026, -.066, .050), (s * .034 + .026, .024, .088), "env_black", bevel=m.q(.006, 0, 0), skip="z")
        if d < 2: cyl(m, (s * .034, -.006, .086), (s * .034, -.006, .150), .024, m.q(8, 6), "leg", caps="")
    # body
    nt = m.q(12, 8, 6); rows = [ring(z, w, dd, nt) for z, w, dd in (TORSO if d < 1 else [TORSO[i] for i in (0, 1, 3, 5)] if d < 2 else [TORSO[i] for i in (0, 2, 5)])]
    loft(m, rows, "suit", closed=False, orient=("from", (0, 0, .21)), angle=70)
    for r_, nn in ((rows[0], UP), (rows[-1], DN)): m.part([p for p in r_[:-1]], [tuple(range(nt))], [tuple((.5, .5) for _ in range(nt))], "suit" if nn == DN else "env_black", orient=nn)
    # arms: the right fist up with the flag, the left hand on the hip
    for P, g in (([(.050, -.004, .262), (.094, -.012, .292), (.108, -.018, .334)], (.110, -.019, .350)), ([(-.050, -.004, .262), (-.098, -.008, .222), (-.080, -.030, .182)], (-.075, -.035, .176))):
        m.tube(P, .0175, m.q(6, 5, 3), "leg", caps=False, angle=80, uv=lambda t, v: (v, t))
        m.sphere(g, .022, m.q(7, 5), m.q(4, 3), "glove", angle=80) if d < 2 else m.bead(g, .022, "glove")
    rod(m, (.112, -.020, .326), (.112, -.020, .506), .0042, "env_gold", 4)
    if d < 2:
        L = [(.112 + .102 * t, -.020 + .012 * math.sin(t * 5.2), .504 - .004 * t) for t in np.linspace(0, 1, m.q(5, 3))]; strip(m, L, [(x, y, z - .068) for x, y, z in L], "flag", uv=lambda f, g: (f, g), orient=FR)
        m.bead((.112, -.020, .511), .008, "env_gold")
    # the spring
    if d < 1:
        H = [(.016 * math.sin(TAU * t), -.004 - .016 * math.cos(TAU * t), .282 + .044 * t / 3) for t in np.linspace(0, 3, 19)]; m.tube(H, .0038, 3, "env_chrome", caps=False, angle=130)
    else: cyl(m, (0, -.004, .282), (0, -.004, .334), .015, m.q(6, 6, 4), "env_chrome", caps="")
    # the head
    nh, rh = m.q(12, 10, 8), m.q(8, 6, 4)
    with m.at(T(*HC) @ Sc(*HR)):
        e0 = math.radians(E0); prof = [(math.cos(math.pi / 2 - (math.pi / 2 - e0) * i / rh), math.sin(math.pi / 2 - (math.pi / 2 - e0) * i / rh)) for i in range(rh + 1)]; prof[0] = (0.0, 1.0)
        m.lathe(prof, nh, "helmet", arc=(-180, 180), vlen=False, angle=70)
        disk(m, (0, 0, math.sin(e0) + .02), math.cos(e0) * .97, nh, "env_black", n=DN)
    nv = m.q(8, 6, 4); rows = [[hpt(VA[0] + (VA[1] - VA[0]) * i / nv, e, m.q(1.035, 1.045, 1.08)) for i in range(nv + 1)] for e in ((VE[1], (VE[0] + VE[1]) / 2, VE[0]) if d < 2 else (VE[1], VE[0]))]
    loft(m, rows, "visor", closed=False, orient=("from", HC), angle=80)
    m.col_pts([pol(45 * i + 22.5, .13, z) for i in range(8) for z in (0, .05)]); m.col_box((-.07, -.07, .05), (.07, .05, .29)); m.col_box((-.094, -.104, .33), (.094, .096, .485)); m.col_box((.10, -.03, .32), (.22, -.01, .51))
