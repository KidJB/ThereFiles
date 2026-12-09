"""CCR-008 Blown V8 Show Engine: a supercharged V8 with a scoop, chrome headers and finned covers, on a lacquered display stand."""
from items.common import *

PLACE = "floor"
CLOSE = (-34, 14, .50, (0, -.10, .92))
BAKE = dict(reach=.28, strength=.85)
LAYOUT = dict(tex=[
    tex("ShowV8", (256, 256), reg=dict(cover=(0, 0, 160, 46), front=(0, 48, 124, 160), blow=(126, 48, 256, 104), hat=(162, 0, 256, 46), hatfront=(126, 106, 200, 150), block=(0, 162, 160, 216), env_chrome=(202, 106, 256, 138), env_blue=(202, 140, 256, 168), belt=(126, 152, 200, 162), pulley=(162, 170, 206, 214), env_black=(208, 170, 256, 192), env_gold=(208, 194, 256, 214), pipe=(0, 218, 100, 236), dark=(102, 218, 120, 236), plaque=(122, 218, 256, 255), rib=(0, 238, 60, 255), wire=(62, 238, 100, 255))),
    tex("ShowV8Stand", (128, 128), reg=dict(top=(0, 0, 76, 64), edge=(78, 0, 128, 14), env_lac=(78, 16, 128, 46), back=(0, 66, 70, 127), pf=(72, 66, 128, 96), pb=(72, 98, 128, 127)))])
Y0, Y1 = -.270, .270                                                         # front and back of the block (the pulleys face the front)
PC, PB, PI = (0, .500, .082), (0, .935, .066), (.118, .700, .034)            # pulleys: x, z, radius (crank, blower, idler)


def paint(A):
    a, b = A
    fill_std(A, dict(env_chrome=("env", "chrome"), env_blue=("env", "blue", 1, .54), env_black=("env", "black", 1, .38), env_gold=("env", "gold"), dark=("flat", "black", .08), wire=("plastic", "red", .52)))
    W, H = .520, .150; m_ = W / 2; c = Cv(a, "cover", W, H, lambda h, w: ramp("blue", .50 + .08 * vnoise(h, w, (h, 6), 2) + .16 * np.exp(-((grid(h, w)[1] - .25) / .16) ** 2)), key="v8engine")                                      # valve cover, seen from its own side of the engine
    for i in range(6): v = .0175 + i * .023; [c.up(c.rect(x0, v - .0052, x0 + .100, v + .0052, .004), "alu", .70, .0025, .6, .6) for x0 in (.010, W - .110)]
    c.up(c.rect(.118, .010, W - .118, H - .010, .010), "alu", .74, .003); c.fill(c.rect(.124, .016, W - .124, H - .016, .008), "blue", .36); c.logo(m_, H / 2, .262, .100, "decal", "white", .95, name="Both valve covers", mark="ccr"); c.done()
    # front of the engine: timing cover, water pump, bolts, painted behind the real pulleys
    W, H = .620, .560; c = Cv(a, "front", W, H, lambda h, w: ramp("blue", .50 - .12 * grid(h, w)[1] + .03 * vnoise(h, w, (30, 30), 4)), key="v8engine"); x = W / 2
    c.up(c.poly([(x - .105, .060), (x + .105, .060), (x + .120, .190), (x + .070, .300), (x - .070, .300), (x - .120, .190)]), "alu", .62, .008); [c.bolt(x + s * r, z, .008, "hex") for s in (-1, 1) for r, z in ((.092, .075), (.103, .13), (.105, .19), (.065, .275))]
    c.up(c.disc(x, .345, .062), "chrome", .60, .010); c.up(c.disc(x, .345, .030), "alu", .74, .006); [c.up(c.line([(x + s * .05, .350), (x + s * .150, .400)], .040), "alu", .60, .010) for s in (-1, 1)]; [c.bolt(x + .046 * math.sin(i * TAU / 6), .345 + .046 * math.cos(i * TAU / 6), .006, "hex") for i in range(6)]
    for s in (-1, 1): [c.up(c.disc(x + s * (.200 + .030 * i), .290 + .030 * i, .016), "steel", .6, .005) for i in (0, 2)]
    c.done()
    W, H = .500, .150; c = Cv(a, "blow", W, H, lambda h, w: ramp("chrome", .62 + .22 * np.cos((grid(h, w)[1] - .28) * 7)), key="v8engine")                                                                                             # blower side: ribbed case with the name on it
    for i in range(6): z = .014 + i * .0245; c.up(c.rect(.012, z - .006, W - .012, z + .006, .005), "alu", .74, .004, .7, .7)
    c.up(c.rect(.070, .032, .430, .118, .010), "gold", .62, .005); c.fill(c.rect(.077, .039, .423, .111, .006), "blue", .34); c.text("GEAR GARAGE", .250, .075, .042, "white", .95, fnt="race", maxw=.315); c.done()
    W, H = .425, .185; c = Cv(a, "hat", W, H, lambda h, w: ramp("blue", .52 + .26 * np.exp(-((grid(h, w)[1] - .40) / .13) ** 2) - .12 * grid(h, w)[1]), key="v8engine")                                                                 # scoop, seen with its mouth to the left
    c.logo(.150, .078, .240, .108, "print", name="Scoop, both sides", mark="stack")
    for x0, t, rp, lv in ((.278, .022, "white", .88), (.308, .008, "white", .88), (.326, .006, "gold", .62)): c.fill(c.poly([(x0, 0), (x0 + t, 0), (x0 + t + .09, H), (x0 + .09, H)]), rp, lv)
    [c.bolt(u, .010, .005, "allen") for u in (.03, .12, .21, .30, .40)]; c.done()
    W, H = .300, .170; c = Cv(a, "hatfront", W, H, lambda h, w: flatc(h, w, "chrome", .66)); c.fill(c.rect(.012, .012, W - .012, H - .012, .022), "black", .05)                                                                     # its mouth: three butterflies
    for i in range(3): u = .065 + i * .085; c.up(c.ring(u, .080, .038, .007), "chrome", .7, .003); c.fill(c.disc(u, .080, .033), "gold", np.clip(.40 + 3 * (c.Z - .07), 0, 1)); c.fill(c.rect(u - .033, .0775, u + .033, .0825), "steel", .75); c.fill(c.disc(u, .080, .006), "steel", .9)
    c.done()
    W, H = .540, .260; c = Cv(a, "block", W, H, lambda h, w: ramp("blue", .50 - .12 * grid(h, w)[1] + .04 * vnoise(h, w, (40, 100), 4))); [c.down(c.rect(.025 + i * .125, .040, .135 + i * .125, .225, .018), .72, .005) for i in range(4)]; [c.up(c.disc(.080 + i * .125, .130, .030), "gold", .52, .004) for i in range(4)]; [c.bolt(.020 + i * .125, .018, .009, "hex") for i in range(5)]; c.done()
    c = Cv(a, "belt", .30, .05, lambda h, w: rubber(h, w, .50)); [c.dark(c.rect(i * .015, 0, i * .015 + .006, .05), .45) for i in range(20)]; c.done()
    c = Cv(a, "pulley", .20, .20, lambda h, w: flatc(h, w, "chrome", .40)); d = np.hypot(c.X - .1, c.Z - .1); q = np.arctan2(c.X - .1, c.Z - .1); c.img[:] = ramp("chrome", .60 + .26 * np.cos(2 * q - 1.2)); c.up(c.ring(.1, .1, .090, .014), "alu", .72, .004); [c.fill(c.disc(.1 + .060 * math.sin(i * TAU / 6), .1 + .060 * math.cos(i * TAU / 6), .016), "black", .06) for i in range(6)]; c.up(c.disc(.1, .1, .030), "blue", .52, .005); c.bolt(.1, .1, .016, "hex"); c.done()
    h, w = a.dim("pipe"); f, g = grid(h, w); base = ramp("chrome", .56 + .40 * np.cos((g - .22) * TAU)); heat = np.array([(1.12, .86, .52), (.82, .66, 1.06), (.68, .86, 1.20), (1, 1, 1), (1, 1, 1)], np.float32); t = np.clip(f * 4, 0, 3.999); i = t.astype(int); k = (t - i)[..., None]; a.put("pipe", np.clip(base * (heat[i] * (1 - k) + heat[i + 1] * k), 0, 1))     # heat colours near the engine
    h, w = a.dim("rib"); f, g = grid(h, w); a.put("rib", ramp("alu", .50 + .30 * np.sin(g * 5 * TAU)))
    c = Cv(a, "plaque", .380, .105, lambda h, w: brushed(h, w, "gold", .62), key="v8engine"); c.down(c.frame(.004, .004, .376, .101, .003, .006)); c.logo(.190, .066, .300, .052, "engrave", name="Plaque on the stand", mark="wide"); c.text("BLOWN V8   No. 008", .190, .023, .020, "black", .05, fnt="din", spacing=.06, maxw=.32); [c.bolt(u, v, .006, "allen", "gold", .6) for u in (.015, .365) for v in (.015, .090)]; c.done()
    c = Cv(b, "top", .86, .76, lambda h, w: checker(h, w, 10, 9, ("black", .22), ("graphite", .42))); c.img[:] = np.clip(c.img + .10 * np.exp(-((c.X + c.Z * .8 - .75) / .10) ** 2)[..., None], 0, 1); c.up(c.frame(.012, .012, .848, .748, .010), "gold", .6, .004); c.done()
    h, w = b.dim("edge"); f, g = grid(h, w); b.put("edge", ramp("gold", .50 + .32 * np.cos((g - .3) * TAU))); fill_std([b], dict(env_lac=("env", "black", 1.1, .34)))
    W, H = .620, .560; c = Cv(b, "back", W, H, lambda h, w: ramp("blue", .48 - .12 * grid(h, w)[1]), key="v8engine"); x = W / 2; c.up(c.disc(x, .215, .158), "alu", .58, .010); c.fill(c.disc(x, .215, .132), "black", .10); c.up(c.disc(x, .215, .118), "steel", .62, .006); [c.bolt(x + .145 * math.sin(i * TAU / 8 + .4), .215 + .145 * math.cos(i * TAU / 8 + .4), .010, "hex") for i in range(8)]; [c.bolt(x + .040 * math.sin(i * TAU / 6), .215 + .040 * math.cos(i * TAU / 6), .009, "hex") for i in range(6)]; c.dark(c.ring(x, .215, .080, .005), .5); c.done()      # bell housing and flywheel
    for reg in ("pf", "pb"):                                                 # end plates of the blower
        W, H = .324, .175; c = Cv(b, reg, W, H, lambda h, w: ramp("chrome", .44 + .34 * np.cos((grid(h, w)[1] - .16) * 5.2) + .10 * np.sin(grid(h, w)[0] * 9)), key="v8engine"); c.dark(c.frame(.014, .010, W - .014, H - .010, .004, .012), .55); [c.bolt(x, z, .0085, "hex") for x in (.034, .112, .212, .290) for z in (.026, H - .026)]; [c.bolt(x, H / 2, .0085, "hex") for x in (.034, .290)]
        if reg == "pb": c.logo(W / 2, H / 2, .215, .098, "print", name="Back of the supercharger", mark="stack")
        c.done()


def side_quad(m, s, x0, x1, y0, y1, z0, z1, reg, n=None, **kw):
    """A face on the engine's side s (+1 = right, +X): x0 at the bottom, x1 at the top. Lettering reads from that side."""
    P = [(s * x0, y0, z0), (s * x0, y1, z0), (s * x1, y1, z1), (s * x1, y0, z1)]; P = P if s > 0 else [P[1], P[0], P[3], P[2]]; return quad(m, P, reg, orient=n or (s, 0, 0), **kw)


def build(m):
    d = m.lod; C, B = "env_chrome", "env_blue"; one = lambda p: (.5, .5)
    # display stand: lacquer plinth, gold edge, four chrome legs
    m.box((-.430, -.380, 0), (.430, .380, .085), "env_lac", regs=dict(Z="top"), skip="z")
    if d < 2: m.box((-.438, -.388, .058), (.438, .388, .072), "edge", skip="" if d < 1 else "zZ")
    with m.at(T(0, -.390, .012) @ R(-14, 'X')): m.box((-.190, -.016, .0), (.190, -.004, .105), "env_gold", regs=dict(y="plaque"), skip="" if d < 1 else "xXYzZ")
    for x in (-1, 1):
        for y in (-1, 1):
            cyl(m, (x * .300, y * .230, .085), (x * .170, y * .200, .440), .024, m.q(6, 4, 3), C, caps="", r2=.018, angle=125)
            if d < 1: cyl(m, (x * .300, y * .230, .085), (x * .300, y * .230, .100), .044, 6, C, caps="b")
    # sump, crankcase
    q = lambda w, y0, y1, z: [(-w, y0, z), (w, y0, z), (w, y1, z), (-w, y1, z)]; R_ = [q(.175, Y0 + .01, Y1 - .01, .405), q(.165, Y0 + .02, Y1 - .02, .345), q(.110, -.02, Y1 - .04, .255)] if d < 1 else [q(.175, Y0, Y1, .405), q(.12, 0, Y1, .255)]
    skin(m, R_, C, one, closed=True, orient=("from", (0, .05, .36)), angle=25); m.flat(R_[-1], C, one, normal=DN)
    O = [(-.185, .405), (.185, .405), (.205, .500), (.300, .640), (.170, .770), (.075, .690), (-.075, .690), (-.170, .770), (-.300, .640), (-.205, .500)]; m.prism(O, Y0, Y1, "front", side_reg=B, uv=lambda x, z: (.5 + x / .62, 1 - (z - .350) / .56), back_reg=B, angle=25, back=False); m.flat([(x, Y1, z) for x, z in O], "back", lambda p: (.5 - p[0] / .62, 1 - (p[2] - .350) / .56), normal=BK)
    for s in (-1, 1):
        if d < 2: side_quad(m, s, .192, .306, Y0, Y1, .408, .636, "block", n=(s, 0, -.5))
        with m.at(T(s * .235, 0, .705) @ R(s * 45, 'Y')):                     # a cylinder head with its cover; local z = out of the bank
            m.box((-.088, Y0 + .004, -.002), (.088, Y1 - .004, .072), C, skip="z"); m.box((-.080, Y0 + .010, .072), (.080, Y1 - .010, .132), B, skip="zZ"); a_, b_, z, e = Y0 + .010, Y1 - .010, .132, m.q(.012, 0, 0)
            P = [(-.080 + e, a_ + e, z + e), (.080 - e, a_ + e, z + e), (.080 - e, b_ - e, z + e), (-.080 + e, b_ - e, z + e)]; uv = ((0, 0), (0, 1), (1, 1), (1, 0)) if s > 0 else ((1, 1), (1, 0), (0, 0), (0, 1)); m.part(P, [(0, 1, 2, 3)], [uv], "cover", orient=UP)
            if d < 1: skin(m, [[(-.080, a_, z), (.080, a_, z), (.080, b_, z), (-.080, b_, z)], P], C, one, closed=True, orient=UP, angle=20)
        for i in range(4):                                                   # headers: out, round and up, with a dark mouth; plug leads above them
            y = Y0 + .075 + i * .130; yb = y + .120; L = [(s * .275, y, .615), (s * .365, y + .004, .590), (s * .425, y + .040, .640), (s * .455, yb - .010, .760), (s * .485, yb + .040, .905)]; L = [L[0], L[1], (s * .440, y + .075, .690), L[4]] if d < 1 else [L[0], L[2], L[4]] if d < 2 else [L[1], L[4]]
            m.tube(L, (lambda t: .024 + .004 * t) if d < 2 else .030, m.q(5, 4, 3), "pipe" if d < 2 else C, caps=False, angle=m.q(100, 100, 130))
            if d < 2: e = (Vector(L[-1]) - Vector(L[-2])).normalized(); disk(m, Vector(L[-1]) - e * .004, .0275, m.q(5, 4), "dark", n=e)
            if d < 1: m.tube([(s * .128, y + .010, .800), (s * .215, y + .012, .866), (s * .338, y + .016, .720)], .0060, 3, "wire", caps=False, angle=130)
    # manifold, blower, scoop
    m.box((-.130, Y0 + .030, .690), (.130, Y1 - .030, .836), C, skip="zZ"); bw = .150
    Bo = [(-bw, .835), (bw, .835), (bw + .012, .862), (bw + .012, .985), (bw - .020, 1.010), (-bw + .020, 1.010), (-bw - .012, .985), (-bw - .012, .862)] if d < 1 else [(-bw, .835), (bw, .835), (bw, 1.01), (-bw, 1.01)]; m.prism(Bo, -.250, .250, "pf", side_reg=C, uv=lambda x, z: (.5 + x / .324, 1 - (z - .835) / .175), back=False, angle=30); m.flat([(x, .250, z) for x, z in Bo], "pb", lambda p: (.5 - p[0] / .324, 1 - (p[2] - .835) / .175), normal=BK)
    x = bw + (.0135 if d < 1 else .002); [side_quad(m, s, x, x, -.250, .250, .849, .999, "blow") for s in (-1, 1)]
    zc = 1.010; HB = [(-.100, -.150, zc), (.100, -.150, zc), (.100, .200, zc), (-.100, .200, zc)]; HM = [(-.150, -.200, 1.070), (.150, -.200, 1.070), (.125, .225, 1.070), (-.125, .225, 1.070)]; HT = [(-.142, -.200, 1.255), (.142, -.200, 1.255), (.085, .205, 1.140), (-.085, .205, 1.140)]
    skin(m, [HB, HM], C, one, closed=True, orient=("from", (0, 0, 1.15)), angle=20); hu = lambda p: (p[1] + .200) / .425; hv = lambda p: 1 - (p[2] - 1.070) / .185
    for s, I in ((1, (1, 2)), (-1, (3, 0))): F_ = [HM[I[0]], HM[I[1]], HT[I[1]], HT[I[0]]]; m.part(F_, [(0, 1, 2, 3)], [tuple((hu(p) if s > 0 else 1 - hu(p), hv(p)) for p in F_)], "hat" if s > 0 else "hat", orient=(s, 0, 0))
    m.part(HM[2:] + HT, [(0, 1, 5, 4), (2, 3, 4, 5)], [((.5, .5),) * 4] * 2, B, orient=("from", (0, 0, 1.08)), angle=20); F0 = [HM[0], HM[1], HT[1], HT[0]]; quad(m, F0, "hatfront", orient=FR, ao=False, shade=.95)
    if d < 1: k = lambda f, y: [(x * f, y, 1.1625 + (z - 1.1625) * (f + .02)) for x, _, z in F0]; F1, F2 = k(1.06, -.218), k(.93, -.218); skin(m, [F0, F1], C, one, closed=True, orient=("from", (0, -.20, 1.16)), angle=20); skin(m, [F1, F2], C, one, closed=True, orient=FR); skin(m, [F2, k(.90, -.201)], "dark", one, closed=True, orient=("to", (0, -.21, 1.16)), angle=20)
    # pulleys and belt, alternator, oil filter
    ys = Y0 - .075
    for (x, z, r), k in ((PC, (12, 9, 5)), (PB, (12, 8, 0)), (PI, (7, 5, 0))):
        if k[d]: cyl(m, (x, Y0 + (.02 if z > .8 else -.002), z), (x, ys - .006, z), r, k[d], "rib" if d < 1 else C, "pulley", "b", angle=40, up=UP)
    if d < 2:
        Lb = hull_belt([PC, PB, PI], m.q(6, 4)); A_ = [(x, ys, z) for x, z in Lb]; B_ = [(x, ys + .050, z) for x, z in Lb]; band(m, A_, B_, "belt", rep=len(Lb) // 2 * 2, orient=("from", (.03, ys + .025, .72)), angle=40)
        if d < 1: band(m, A_, B_, "belt", rep=len(Lb) // 2 * 2, orient=("to", (.03, ys + .025, .72)), angle=40)
    if d < 1: cyl(m, (-.205, Y0 + .01, .520), (-.205, Y0 - .070, .520), .052, 9, "env_black", "pulley", "b", up=UP); cyl(m, (.150, .10, .395), (.215, .10, .345), .042, 7, "env_gold", caps="b")
    m.col_box((-.44, -.41, 0), (.44, .39, .10)); m.col_box((-.2, -.35, .10), (.2, .28, .60)); m.col_box((-.49, -.27, .58), (.49, .33, .92)); m.col_box((-.17, -.35, .6), (.17, .26, 1.25))


def hull_belt(P, n):
    """Outline (x, z) of a belt round the pulleys: n points on each half turn at the most."""
    pts = sorted({(round(x + (r + .004) * math.sin(TAU * i / (n * 2)), 5), round(z + (r + .004) * math.cos(TAU * i / (n * 2)), 5)) for x, z, r in P for i in range(n * 2)}); cr = lambda o, a, b: (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0]); H = []
    for seq in (pts, pts[::-1]):
        h = []
        for p in seq:
            while len(h) >= 2 and cr(h[-2], h[-1], p) <= 0: h.pop()
            h.append(p)
        H += h[:-1]
    return H
