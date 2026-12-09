"""CCR-009 Grand Champion Cup: a gold cup with feathered wings, carried by three pistons on a race wheel, over a chequered plinth."""
from items.common import *

PLACE = "floor"
SHOT = dict(az=-22, el=8)
CLOSE = (-20, 6, .48, (0, -.02, .88))
LAYOUT = dict(tex=[
    tex("ChampionCup", (256, 256), reg=dict(bowl=(0, 0, 176, 108), plaque=(0, 110, 176, 168), wheel=(0, 170, 84, 254), env_gold=(178, 0, 256, 40), env_chrome=(178, 42, 256, 76), env_black=(178, 78, 256, 106), feather=(178, 108, 208, 168), env_red=(210, 108, 256, 132), flute=(210, 134, 256, 168), tread=(86, 170, 170, 196), side=(86, 198, 170, 222), knurl=(86, 224, 170, 254), carbon=(172, 170, 256, 222), dark=(172, 224, 190, 254))),
    tex("ChampionCupPlinth", (256, 64), reg=dict(check=(0, 0, 256, 40), trim=(0, 42, 256, 63)))])
RB = .205                                                                    # widest part of the bowl


def paint(A):
    a, b = A
    fill_std(A, dict(env_gold=("env", "gold", 1.05, .50), env_chrome=("env", "chrome"), env_black=("env", "black", 1, .36), env_red=("env", "red", .95), dark=("flat", "black", .10), carbon=("carbon", 20)))
    W, H = math.pi * RB, .300                                                # half of the bowl (the same on the back): polished gold, a laurel round the logo

    def gold(h, w):
        f, g = grid(h, w); s = .54 + .34 * np.exp(-((f - .175) / .030) ** 2) + .14 * np.exp(-((f - .235) / .016) ** 2) - .24 * np.exp(-((f - .10) / .035) ** 2) + .20 * np.exp(-((f - .80) / .045) ** 2) - .24 * np.exp(-((f - .90) / .04) ** 2); return ramp("gold", s - .10 * (g - .2) + .012 * vnoise(h, w, (3, 90), 5))
    c = Cv(a, "bowl", W, H, gold, key="championcup"); x, z = W / 2, .152
    c.up(c.rect(-1, .270, 2, .286), "gold", .66, .006, .7); L = ic_laurel(c, x, z - .010, .272, 8, 30); c.up(L, "gold", .74, .0045, .9, .75)
    c.down(c.rect(x - .106, z - .040, x + .106, z + .040, .008), .62, .003); c.logo(x, z, .196, .066, "up", "white", .92, name="Front and back of the bowl, inside the laurel", edge=.003, mark="ccr")
    c.up(ic_star(c, x, z + .078, .050), "gold", .84, .004, .9, .7); [c.up(ic_star(c, x + s * .044, z + .070, .030), "gold", .80, .003, .9, .7) for s in (-1, 1)]
    for s in (-1, 1): [c.up(ic_star(c, x + s * (.196 + .046 * i), z, .032 - .006 * i), "gold", .74, .003, .8, .6) for i in range(3)]
    c.done()
    c = Cv(a, "plaque", .330, .105, lambda h, w: ramp("gold", .62 + .10 * np.exp(-((grid(h, w)[0] + .4 * grid(h, w)[1] - .55) / .12) ** 2) + .03 * vnoise(h, w, (h, 4), 3)), key="championcup"); c.down(c.frame(.004, .004, .326, .101, .0025, .006))
    c.text("GRAND CHAMPION", .165, .078, .028, "black", .05, fnt="dinc", spacing=.06, maxw=.285); c.logo(.118, .034, .196, .043, "engrave", name="Plaque on the plinth", mark="wide"); c.text("No. 009", .270, .034, .0165, "black", .05, fnt="din"); [c.bolt(u, v, .0050, "allen", "gold", .6) for u in (.014, .316) for v in (.014, .091)]; c.done()
    c = Cv(a, "wheel", .48, .48, lambda h, w: rubber(h, w, .40)); o = .24; c.fill(c.ring(o, o, .212, .010), "red", .52); c.fill(c.disc(o, o, .186), "black", .06); q = np.arctan2(c.X - o, c.Z - o); d = np.hypot(c.X - o, c.Z - o)                  # the race wheel under the cup, from above
    sp = np.clip(1.4 - np.abs(((q / TAU * 10) % 1) - .5) * d * TAU / 10 / .017, 0, 1) * (d < .178) * (d > .03); c.up(sp.astype(np.float32), "gold", .56, .006, .8, .6); c.up(c.ring(o, o, .180, .014), "gold", .66, .005, .8); c.up(c.disc(o, o, .058), "gold", .52, .008, .8); [c.bolt(o + .038 * math.sin(i * TAU / 5), o + .038 * math.cos(i * TAU / 5), .008, "hex") for i in range(5)]; c.done()
    c = Cv(a, "tread", .36, .11, lambda h, w: rubber(h, w, .46)); [c.dark(c.rect(-1, v, 1, v + .006), .35) for v in (.032, .072)]; c.done()
    c = Cv(a, "side", .40, .10, lambda h, w: rubber(h, w, .42)); c.fill(c.rect(-1, .030, 1, .040), "red", .52); c.done()
    c = Cv(a, "knurl", .30, .06, lambda h, w: ramp("steel", .62 + .20 * np.cos(grid(h, w)[0] * TAU * 2))); [c.dark(c.rect(-1, v, 1, v + .004), .25) for v in (.034, .042, .050)]; c.fill(c.rect(-1, .058, 1, .07), "gold", .7); c.done()      # piston rings
    h, w = a.dim("feather"); f, g = grid(h, w); v = np.abs(f - .5); a.put("feather", ramp("gold", .46 + .30 * g + .26 * np.exp(-(v / .05) ** 2) - .20 * (v > .40) + .07 * np.sin((g * 16 + v * 9) * TAU)))
    h, w = a.dim("flute"); f, g = grid(h, w); u = (f * 4) % 1; a.put("flute", ramp("gold", .42 + .34 * np.sin(u * math.pi) - .24 * np.exp(-(np.minimum(u, 1 - u) / .06) ** 2) + .10 * (1 - g)))
    c = Cv(b, "check", .888, .100, lambda h, w: checker(h, w, 44, 5, ("black", .26), ("white", .84))); c.img[:] = c.img * (.86 + .28 * c.g)[..., None]; c.fill(c.rect(-1, .094, 2, .1), "gold", .64); c.fill(c.rect(-1, 0, 2, .006), "gold", .5); c.done()
    c = Cv(b, "trim", 1.010, .075, lambda h, w: carbon(h, w, 96), key="championcup"); c.img[:] = np.clip(c.img * 1.1 + .05 * np.exp(-((c.g - .3) / .12) ** 2)[..., None], 0, 1)
    for i in range(4): c.text("GEAR GARAGE", c.W * (i + .5) / 4, .0375, .030, "gold", .72, fnt="race", maxw=.205)
    c.done()


def build(m):
    d = m.lod; n = m.q(16, 8, 6); G = "env_gold"; one = lambda p: (.5, .5)
    # plinth: two steps of eight sides, each lower side with the name on it
    k = m.q(8, 8, 4); o = 22.5 if k == 8 else 45; R_ = lambda r, z: [pol(o - 360 / k + 360 * i / k, r, z) for i in range(k)]

    def side(reg, r, z0, z1, per=4):                                         # `per` sides share one copy of the region, never mirrored
        a, b = R_(r, z1), R_(r, z0); fs = [(i, (i + 1) % k, k + (i + 1) % k, k + i) for i in range(k)]; f0 = lambda i: (i % per) / per
        m.part(a + b, fs, [((f0(i), 0), (f0(i) + 1 / per, 0), (f0(i) + 1 / per, 1), (f0(i), 1)) for i in range(k)], reg, orient=("from", (0, 0, (z0 + z1) / 2)), angle=20)
    side("trim", .330, .000, .075); side("check", .290, .095, .190)
    for r, r1, z0, z1 in ((.330, .318, .075, .095), (.290, .272, .190, .206)):
        if d < 1: skin(m, [R_(r, z0), R_(r1, z1)], G, one, closed=True, orient=UP, angle=20); m.flat(R_(r1, z1), "env_black" if r > .3 else "carbon", lambda p: (.5 + p[0] / .6, .5 - p[1] / .6), normal=UP)
        else: m.flat(R_(r, z1), G, one, normal=UP); side(G, r, z0, z1)
    with m.at(T(0, -.290 * math.cos(math.pi / 8) - .020, .076) @ R(-9, 'X')): m.box((-.165, -.007, .020), (.165, .007, .125), G, regs=dict(y="plaque"), skip="" if d < 1 else "xXYzZ")
    # the wheel lying on it
    zt = .206; P = [(.196, zt + .082), (.236, zt + .062), (.232, zt)]
    m.lathe(P, n, lambda us, vs: ["side"] * (len(us) - 1) + ["tread"] * (len(us) - 1), rep=4, angle=35, uv=None); disk(m, (0, 0, zt + .081), .197, n, "wheel", uv=lambda x, y: (.5 + .40 * x, .5 - .40 * y))
    # three connecting rods with pistons, and a chrome core
    zb = zt + .080; m.lathe([(.028, .540), (.034, zb)], m.q(7, 5, 3), "env_chrome", angle=60)
    for i in range(3) if d < 2 else ():
        with m.at(R(60 + 120 * i)):
            p0, p1 = Vector((0, -.150, zb + .012)), Vector((0, -.084, .520)); L = (p1 - p0).length
            with m.at(frame(p0, p1 - p0, X)):
                if d < 1: cyl(m, (0, -.018, .034), (0, .018, .034), .042, 6, "env_chrome", caps="ab", angle=40)
                m.part([(-.026, -.010, .06), (.026, -.010, .06), (.026, .010, .06), (-.026, .010, .06), (-.016, -.010, L - .06), (.016, -.010, L - .06), (.016, .010, L - .06), (-.016, .010, L - .06)], [(0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)], [((0, 1), (1, 1), (1, 0), (0, 0))] * 4, G, angle=20)
                cyl(m, (0, 0, L - .075), (0, 0, L + .012), .046, m.q(8, 5, 4), "knurl", caps="", rep=2)
    # collar, bowl, lid
    m.lathe([(.052, .566), (.122, .538), (.0, .505)], n, G, angle=45)
    m.lathe([(.106, .645), (.052, .566)], n, "flute", rep=4, angle=80)
    Bp = [(.208, .945), (.209, .860), (.196, .770), (.162, .695), (.106, .645)] if d < 1 else [(.208, .945), (.196, .770), (.106, .645)]; wrap(m, Bp, n, "bowl", per=n // 2, turn=-90, angle=80, orient=("from", (0, 0, .85)))
    m.lathe([(.190, .988), (.227, .976), (.208, .945)], n, G, angle=40)
    m.lathe([(.030, 1.070), (.118, 1.040), (.190, .988)] if d < 1 else [(.03, 1.07), (.19, .988)], n, "flute" if d < 2 else G, rep=4, angle=70, uv=lambda f, g: (f, 1 - g))
    m.lathe([(0, 1.118), (.038, 1.092), (.022, 1.066)] if d < 1 else [(0, 1.11), (.035, 1.07)], m.q(6, 5, 4), "env_red", angle=50)
    cz, t = 1.160, .028; S = [((.100 if i % 2 == 0 else .043) * math.sin(i * math.pi / 5), 0, cz + (.100 if i % 2 == 0 else .043) * math.cos(i * math.pi / 5)) for i in range(10)]                                                          # faceted star on the lid
    m.part(S + [(0, -t, cz), (0, t, cz)], [(i, (i + 1) % 10, 10) for i in range(10)] + [((i + 1) % 10, i, 11) for i in range(10)], [((.5, .5),) * 3] * 20, G, orient=("from", (0, 0, cz)), flat=True, k_env=.8)
    # wings for handles: a curved arm and six feathers on each side
    FE = [(.262, .735, 66, .150), (.286, .768, 54, .185), (.298, .803, 43, .222), (.299, .840, 33, .262), (.290, .875, 24, .305), (.268, .905, 16, .345)]
    for s in (-1, 1):
        arm = [(s * .160, 0, .690), (s * .268, 0, .724), (s * .304, 0, .830), (s * .200, 0, .925)]
        if d < 2: m.tube(arm, lambda t: .018 - .005 * abs(t - .5) * 2, m.q(5, 3), G, caps=False, angle=100, up=(0, 1, 0))
        for j, (x, z, an, L) in enumerate(FE if d < 2 else FE[1::2]):
            q = math.radians(an); u = Vector((s * math.sin(q), 0, math.cos(q))); v = Vector((s * math.cos(q), 0, -math.sin(q))); b0 = Vector((x * s, -.010 + .004 * j, z)) - u * .012; wd = (.030 + .002 * j) * m.q(1, 1, 1.6)
            P = [tuple(p) for p in (b0 - v * wd * .4, b0 + v * wd * .4, b0 + u * L * .62 + v * wd * .62, b0 + u * L - v * .010, b0 + u * L * .62 - v * wd * .50)]; mid = b0 + u * L * .5; uv = [(.15, 0), (.85, 0), (1, .62), (.4, 1), (0, .62), (.5, .5)]
            for sy in (-1, 1): m.part(P + [tuple(mid + Vector((0, sy * .013, 0)))], [(i, (i + 1) % 5, 5) for i in range(5)] if d < 1 else [(0, 1, 2, 3, 4)], [tuple(uv[i] for i in (k_, (k_ + 1) % 5, 5)) for k_ in range(5)] if d < 1 else [tuple(uv[:5])], "feather", orient=(0, sy, 0), angle=70)
    m.col_pts([pol(22.5 + 45 * i, .33, z) for i in range(8) for z in (0, .20)]); m.col_pts([pol(90 * i, .236, z) for i in range(4) for z in (.2, .29)]); m.col_box((-.13, -.13, .29), (.13, .13, .62)); m.col_pts([pol(60 * i, r, z) for i in range(6) for r, z in ((.10, .62), (.22, .98))] + [(0, 0, 1.26)])
    for s in (-1, 1): m.col_box((min(s * .2, s * .46), -.02, .70), (max(s * .2, s * .46), .02, 1.12))
