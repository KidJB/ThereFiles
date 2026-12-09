"""CCR-006 Race Helmet Display: a full-face racing helmet with an iridium visor on a carbon pedestal with a lit ring."""
from items.common import *

PLACE = "table"
CLOSE = (-32, 8, .50, (0, -.06, .55))
N_ = 20
LAYOUT = dict(tex=[
    tex("RaceHelmet", (256, 256), reg=dict(shell=(0, 0, 256, 72), crown=(0, 74, 92, 190), plaque=(94, 74, 256, 116), env_white=(94, 118, 174, 146), env_black=(176, 118, 256, 146), env_alu=(94, 148, 174, 176), carbon=(0, 192, 92, 255), base=(94, 182, 166, 254), dark=(168, 182, 190, 204), vent=(168, 206, 208, 254), env_red=(210, 182, 256, 206), pivot=(210, 208, 256, 254))),
    tex("RaceHelmetVisor", (256, 64), reg=dict(visor=(0, 0, 256, 64))),
    tex("RaceHelmetGlow", (32, 16), "glow", reg=dict(ring=(0, 0, 32, 16)))])
#       z     half width  front   back       (metres, helmet standing on z = 0)
SEC = [(.000, .142, -.205, .140), (.030, .172, -.252, .176), (.090, .194, -.272, .214), (.160, .204, -.262, .246), (.235, .205, -.244, .262), (.300, .194, -.214, .256), (.355, .166, -.168, .226), (.400, .114, -.106, .166), (.424, .058, -.050, .090)]
TOP = (0, .022, .430); PER, ZS = 1.420, .300                                 # distance round the shell; up to here the texture wraps round, above it is seen from the top
ZV0, ZV1 = .150, .290                                                        # the visor


def ringpt(a, w, yf, yb, k=1.0):
    """a = degrees from the front, clockwise from above (90 = the helmet's left, +X)."""
    s, c = math.sin(math.radians(a)), math.cos(math.radians(a)); x = w * math.copysign(abs(s) ** .92, s); y = (yf if c > 0 else yb) * abs(c) ** (.95 if c > 0 else 1.0); return x * k, (y if c > 0 else y) * k


def sec(z):
    q = np.array(SEC); return [float(np.interp(z, q[:, 0], q[:, i])) for i in (1, 2, 3)]


def paint(A):
    a, v_, b = A
    fill_std(A, dict(env_white=("env", "white", .7, .66), env_black=("env", "black", 1, .38), env_alu=("env", "chrome"), env_red=("env", "red", .95), dark=("flat", "black", .10), carbon=("carbon", 16)))
    c = Cv(a, "shell", PER, ZS, lambda h, w: ramp("white", .84 + .06 * vnoise(h, w, (3, 8), 2, True)), key="racehelmet"); cx = PER / 2; P = lambda a_: cx + a_ / 360 * PER   # front of the helmet in the middle, +X to the right
    for s in (-1, 1):
        Q = lambda pts: c.poly([(P(s * u), v) for u, v in pts]); c.fill(Q([(34, -.01), (74, .13), (118, .170), (182, .210), (182, -.01)]), "red", .50); c.fill(Q([(52, -.01), (84, .085), (126, .118), (182, .150), (182, -.01)]), "black", .36); c.fill(Q([(70, .118), (120, .158), (182, .195), (182, .205), (120, .168), (70, .128)]), "white", .9)
        k = checker(c.h, c.w, 64, 13); fade = np.clip((np.abs(c.X - cx) / PER * 360 - 112) / 60, 0, 1) * Q([(52, -.01), (84, .085), (126, .118), (182, .150), (182, -.01)]); c.img[:] = mix(c.img, k, fade[..., None])
        c.fill(Q([(96, .172), (182, .232), (182, .262), (104, .196)]), "black", .36); c.fill(Q([(100, .302), (128, .302), (182, .262), (182, .240)]), "red", .5); c.fill(Q([(88, .302), (96, .302), (182, .232), (182, .222)]), "black", .36)
        x = P(s * 98); c.logo(P(s * 139), .060, .150, .092, "print", name="Both sides, behind the number", mark="stack"); blank = lambda c, x=x, s=s: [(c.fill(np.clip(blur(M_, .004 * c.p) * 4, 0, 1), "black", .2), c.fill(M_, "white", .95)) for M_ in [c.text_m("07", x, .072, .078, "race")]]; blank(c)
    c.fill(c.rect(cx - .030, -.01, cx + .030, .05), "red", .5); c.up(c.rect(cx - .058, .048, cx + .058, .104, .018), "black", .40, .005); [c.fill(c.rect(cx - .048, .056 + .011 * i, cx + .048, .060 + .011 * i), "black", .06) for i in range(4)]
    c.dark(c.rect(-1, -1, 9, .006), .25); c.fill(c.rect(0, .245, .06, .30), "red", .5); c.fill(c.rect(PER - .06, .245, PER, .30), "red", .5); c.dark(1 - np.clip(c.Z * 40, 0, 1), .5); c.done()
    c = Cv(a, "crown", .42, .53, lambda h, w: ramp("white", .88 + .0 * grid(h, w)[0]), key="racehelmet"); o, oy = .21, .250; c.fill(c.rect(o - .060, -.1, o + .060, .7), "red", .50); [c.fill(c.rect(o + s * .078 - .007, -.1, o + s * .078 + .007, .7), "black", .34) for s in (-1, 1)]
    c.img[:] = np.clip(c.img * (1.02 - 1.2 * np.hypot((c.X - o), (c.Z - oy) * .8) ** 2)[..., None], 0, 1); c.logo(o, .262, .116, .190, "decal", "white", .95, mark="ccr", blank=lambda c: c.fill(ic_star(c, o, .235, .090), "white", .92), name="Top of the helmet, on the stripe"); c.done()
    # visor: iridium coating, a dark strip across the top
    c = Cv(v_, "visor", .620, .160, lambda h, w: flatc(h, w, "smoke", .3), key="racehelmet"); t = .52 * c.f + .34 * c.g + .05 * np.sin(c.f * 9); IR = [(26, 10, 60), (22, 40, 130), (10, 110, 150), (190, 120, 30), (200, 40, 40), (70, 12, 70)]; st = np.array(IR, np.float32) / 255; q = np.clip(t * 5, 0, 4.999); i = q.astype(int); c.img[:] = (st[i] * (1 - (q - i))[..., None] + st[i + 1] * (q - i)[..., None]) * (.50 + .5 * np.sin(np.pi * c.f))[..., None]
    hl = np.exp(-((c.Z - .098 - .022 * np.sin(c.f * np.pi)) / .007) ** 2) * (np.abs(((c.f * 5) % 1) - .5) < .42) * np.sin(np.pi * c.f); c.img[:] = np.clip(c.img + .55 * hl[..., None] + .16 * (np.exp(-((c.f - .30 + .12 * c.g) / .05) ** 2) + .6 * np.exp(-((c.f - .40 + .12 * c.g) / .015) ** 2))[..., None], 0, 1)
    c.fill(c.rect(-1, .112, 2, .2), "black", .34); c.fill(c.rect(-1, .109, 2, .113), "red", .55); c.logo(.205, .1355, .120, .036, "decal", "white", .95, name="Strip across the top of the visor", mark="ccr"); c.text("GEAR GARAGE", .378, .1355, .025, "white", .95, fnt="race", spacing=.06, maxw=.205); c.dark(c.rect(-1, -1, 2, .006), .2); c.done()
    c = Cv(a, "plaque", .250, .100, lambda h, w: brushed(h, w, "alu", .64)); c.down(c.frame(.004, .004, .246, .096, .003, .006)); c.logo(.125, .063, .205, .048, "engrave", name="Plaque on the pedestal", mark="wide"); c.text("PRO RACER   No. 006", .125, .022, .0155, "black", .05, fnt="din", maxw=.2); [c.bolt(x, z, .005, "allen") for x in (.013, .237) for z in (.013, .087)]; c.done()
    c = Cv(a, "base", .46, .46, lambda h, w: carbon(h, w, 28)); c.up(c.ring(.23, .23, .165, .012), "alu", .66, .004); c.fill(c.disc(.23, .23, .150), "black", .25); c.img[:] = mix(c.img, checker(c.h, c.w, 18, 18), (c.ring(.23, .23, .195, .030) * .0)[..., None]); c.img[:] = np.clip(c.img + .10 * np.exp(-((c.X + c.Z - .40) / .05) ** 2)[..., None], 0, 1); c.done()
    c = Cv(a, "vent", .10, .12, lambda h, w: flatc(h, w, "black", .42)); c.fill(c.rect(.010, .012, .090, .052, .012), "black", .05); [c.fill(c.rect(.014 + .012 * i, .014, .018 + .012 * i, .050), "graphite", .5) for i in range(7)]; c.fill(c.rect(0, .100, .1, .108), "red", .5); c.done()
    c = Cv(a, "pivot", .09, .09, lambda h, w: flatc(h, w, "black", .36)); c.up(c.disc(.045, .045, .043), "black", .46, .006); c.up(c.disc(.045, .045, .028), "alu", .6, .004); c.bolt(.045, .045, .012, "allen"); c.fill(c.poly([(.045, .084), (.040, .076), (.050, .076)]), "red", .55); c.done()
    h, w = b.dim("ring"); f, g = grid(h, w); b.put("ring", ramp("red", .72 + .26 * np.exp(-((g - .5) / .22) ** 2)) * .5 + .5 * ramp("amber", .60 + .4 * np.exp(-((g - .5) / .16) ** 2)) * np.array([1, .45, .40]))


def build(m):
    d = m.lod; n = m.q(20, 14, 10); ZB = .290                                 # the helmet's lower edge above the table
    idx = m.q(range(9), (0, 2, 3, 4, 5, 6, 8), (0, 2, 5, 7)); S_ = [SEC[i] for i in idx]
    with m.at(T(0, 0, ZB) @ R(-4, 'X')):
        low = [s for s in S_ if s[0] <= ZS + 1e-6]; up_ = [s for s in S_ if s[0] >= ZS - 1e-6]; A_ = [-180 + 360 * i / n for i in range(n + 1)]
        rows = [[(*ringpt(a, w, yf, yb), z) for a in A_] for z, w, yf, yb in low]; F_ = [i / n for i in range(n + 1)]
        loft(m, rows, "shell", closed=False, fs_=F_, gs=[1 - s[0] / ZS for s in low], orient=("from", (0, 0, .2)), angle=70); CU = lambda p: (.5 + p[0] / .42, .5 - (p[1] - .020) / .53)
        rows = [[(*ringpt(a, w, yf, yb), z) for a in A_[:-1]] for z, w, yf, yb in up_]; skin(m, rows, "crown", CU, closed=True, orient=("from", (0, 0, .1)), angle=70); L_ = rows[-1]; m.part(L_ + [TOP], [(i, (i + 1) % n, n) for i in range(n)], [(CU(L_[i]), CU(L_[(i + 1) % n]), CU(TOP)) for i in range(n)], "crown", orient=UP, angle=70)
        # neck roll and the dark inside
        z, w, yf, yb = SEC[0]; R0_ = [(*ringpt(a, w, yf, yb), z) for a in A_[:-1]]
        if d < 2: R1_ = [(*ringpt(a, w * .94, yf * .94, yb * .94), z - .020) for a in A_[:-1]]; R2_ = [(*ringpt(a, w * .80, yf * .80, yb * .80), z - .012) for a in A_[:-1]]; skin(m, [R0_, R1_, R2_] if d < 1 else [R0_, R2_], "env_black", lambda p: (.5, .5), closed=True, orient=DN, angle=80); m.flat(R2_, "dark", lambda p: (.5, .5), normal=DN)
        # the visor stands off the shell, with a lip round it
        av = [-98 + 196 * i / m.q(12, 8, 5) for i in range(m.q(13, 9, 6))]

        def vis(a, t, o):
            e = min(1, (98 - abs(a)) / 26); z0, z1 = ZV0 + .030 * (1 - e) + .012 * math.cos(math.radians(a)), ZV1 - .026 * (1 - e); z_ = z0 + (z1 - z0) * t; w_, f_, b_ = sec(z_); x, y = ringpt(a, w_ + o, f_ - o, b_ + o); return (x, y, z_)
        T_ = m.q((0, .5, 1), (0, 1), (0, 1)); ov = .010 if d < 2 else .012; rows = [[vis(a, t, ov + (.004 if 0 < t < 1 else 0)) for a in av] for t in T_]; loft(m, rows, "visor", closed=False, gs=[1 - t for t in T_], orient=("from", (0, 0, .2)), angle=80)
        if d < 1:
            for t in (0, 1): strip(m, [vis(a, t, ov) for a in av], [vis(a, t + (-.04 if t == 0 else .04), -.002) for a in av], "env_black", orient=("from", (0, 0, .22)), uv=lambda f, g: (f, g))
        if d < 2:                                                            # pivots
            for s in (-1, 1): w_, f_, b_ = sec(.232); x, y = ringpt(s * 92, w_ + .008, f_, b_); cyl(m, (x - s * .012, y, .232), (x + s * .014, y, .230), .040, m.q(10, 6), "env_black", "pivot", "b", r2=.036)
        if d < 1:                                                            # chin and brow vents, rear wing
            for s in (-1, 1):
                for a_, z_ in ((24, .338),): w_, f_, b_ = sec(z_); x, y = ringpt(s * a_, w_, f_, b_); w2, f2, b2 = sec(z_ + .052); x2, y2 = ringpt(s * a_ * 1.15, w2, f2, b2); P = [(x - .024, y + .006, z_), (x + .024, y + .006, z_), (x + .022, y + .004, z_ + .018), (x - .022, y + .004, z_ + .018), (x2 - .014, y2 + .004, z_ + .050), (x2 + .014, y2 + .004, z_ + .050)]; m.part(P, [(0, 1, 2, 3), (3, 2, 5, 4), (0, 3, 4), (1, 5, 2)], [((0, .9), (1, .9), (1, .55), (0, .55)), ((0, .5), (1, .5), (1, 0), (0, 0)), ((0, .5), (0, .4), (.1, 0)), ((1, .5), (.9, 0), (1, .4))], ["vent", "env_black", "env_black", "env_black"], orient=("from", (0, .05, .25)), angle=30)
            P = []; Qs = (-58, -34, 0, 34, 58)
            for a_ in Qs: w_, f_, b_ = sec(.318); x, y = ringpt(180 - a_, w_, f_, b_); k = math.cos(math.radians(a_ * 1.5)); P += [(x * .97, y - .006, .352), (x * 1.015, y + .040 * k + .004, .336 + .006 * k), (x, y - .002, .296)]
            f_ = [q for i in range(4) for q in ((3 * i, 3 * i + 3, 3 * i + 4, 3 * i + 1), (3 * i + 1, 3 * i + 4, 3 * i + 5, 3 * i + 2))]; m.part(P, f_, [((.5, .5),) * 4] * 8, ["env_red", "env_black"] * 4, orient=("from", (0, .20, .318)), angle=40)
    # pedestal
    q = m.q(8, 8, 4); hb = [pol(22.5 + 45 * i, .232) for i in range(8)] if d < 2 else [pol(45 + 90 * i, .24) for i in range(4)]; UB = lambda p: (.5 + p[0] / .46, .5 - p[1] / .46); ck = len(hb)
    ring_ = lambda k, z: [(x * k, y * k, z) for x, y, _ in hb]
    skin(m, [ring_(1, 0), ring_(1, .030), ring_(.95, .044)] if d < 1 else [ring_(1, 0), ring_(1, .044)], "env_black", UB, closed=True, orient=("from", (0, 0, .02)), angle=25); m.flat(ring_(.95 if d < 1 else 1, .044), "base", UB, normal=UP)
    k = m.q(16, 10, 6); m.lathe([(.152, .060), (.160, .060), (.160, .044)] if d < 1 else [(.155, .06), (.16, .044)], k, "ring", angle=30, ao=False); disk(m, (0, 0, .058 if d < 1 else .060), .153, k, "dark", n=UP)
    col = [pol(45 + 90 * i, 1) for i in range(4)]; Cc = lambda r, z, dy=0: [(x * r, y * r + dy, z) for x, y, _ in col]; skin(m, [Cc(.105, .058), Cc(.066, .200), Cc(.082, .268)] if d < 2 else [Cc(.10, .058), Cc(.07, .27)], "carbon", lambda p: (.5 + (p[0] + p[1]) / .24, 1 - (p[2] - .05) / .23), closed=True, orient=("from", (0, 0, .16)), angle=25)
    m.lathe([(0, .318), (.070, .308), (.108, .276), (.108, .262), (.070, .258)] if d < 2 else [(.08, .30), (.1, .26)], m.q(12, 8, 5), "env_alu", angle=50)
    with m.at(T(0, -.186, .048) @ R(-40, 'X')): m.box((-.105, -.006, -.004), (.105, .006, .080), "env_alu", regs=dict(y="plaque"), skip="" if d < 1 else "xXYzZ")
    m.col_pts([pol(22.5 + 45 * i, .232, z) for i in range(8) for z in (0, .06)]); m.col_box((-.09, -.09, .06), (.09, .09, .28)); m.col_pts([(x, y, z) for x in (-.16, .16) for y in (-.20, .18) for z in (.28, .68)] + [(0, -.26, .45), (0, .26, .52), (.2, 0, .5), (-.2, 0, .5)])
