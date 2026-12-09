"""CCR-010 Founders Race Car Display: an original endurance coupe on the finish line, in a glass case with a lit carbon base."""
from items.common import *

PLACE = "floor"
SHOT = dict(az=-30, el=17, rect=(.07, .93, .215, .90))
CLOSE = (-38, 16, .46, (-.22, -.08, .27))
BAKE = dict(reach=.22, strength=.8)
LAYOUT = dict(tex=[
    tex("FoundersCar", (256, 256), reg=dict(sideL=(0, 0, 256, 66), sideR=(0, 68, 256, 134), top=(0, 136, 256, 255))),
    tex("FoundersBase", (128, 128), reg=dict(floor=(0, 0, 128, 52), plaque=(0, 54, 128, 82), carbon=(0, 84, 34, 104), env_gold=(36, 84, 94, 104), wheel=(96, 84, 128, 116), env_black=(0, 106, 46, 127), rear=(48, 106, 94, 127), endp=(96, 118, 128, 127))),
    tex("FoundersWing", (128, 32), reg=dict(wing=(0, 0, 128, 32))),
    tex("FoundersGlow", (64, 32), "glow", reg=dict(led=(0, 0, 64, 12), lamp=(0, 14, 30, 30), tail=(32, 14, 64, 30))),
    tex("FoundersGlass", (32, 32), "glass", reg=dict(pane=(0, 0, 32, 32)))])
LEN, WID, HGT = 1.120, .520, .290; B0 = .120                                  # the car's box; height of the floor it stands on
WX, WR, RW = (-.345, .345), .081, .232                                       # wheels: x, radius, outer face
#  x      then (half width, height) of: sill, side, belt line, deck edge, roof edge, centre
CAR = [(-.552, (.130, .040), (.160, .056), (.160, .078), (.128, .090), (.062, .095), (0, .097)),
       (-.525, (.190, .034), (.214, .056), (.212, .086), (.178, .106), (.090, .108), (0, .108)),
       (-.450, (.206, .032), (.238, .062), (.238, .118), (.202, .150), (.112, .126), (0, .122)),
       (-.345, (.206, .032), (.244, .070), (.244, .140), (.206, .178), (.118, .148), (0, .143)),
       (-.235, (.206, .032), (.234, .070), (.236, .134), (.202, .168), (.124, .160), (0, .158)),
       (-.135, (.206, .032), (.222, .066), (.226, .132), (.200, .167), (.158, .174), (0, .182)),
       (.005, (.206, .032), (.220, .066), (.228, .136), (.204, .171), (.138, .254), (0, .266)),
       (.110, (.206, .032), (.224, .068), (.232, .140), (.206, .175), (.134, .264), (0, .276)),
       (.215, (.206, .032), (.242, .070), (.246, .146), (.212, .186), (.128, .254), (0, .265)),
       (.345, (.206, .032), (.252, .072), (.254, .156), (.216, .202), (.112, .224), (0, .231)),
       (.450, (.206, .040), (.246, .078), (.248, .156), (.212, .200), (.108, .204), (0, .206)),
       (.540, (.196, .060), (.222, .090), (.226, .156), (.200, .190), (.104, .192), (0, .193))]


def body_colour(X):
    """Candy red at the nose, running into black at the tail."""
    t = np.clip((X + .10) / .55, 0, 1) ** 1.5; return ramp("red", np.full_like(t, .56)) * (1 - t)[..., None] + ramp("black", np.full_like(t, .32)) * t[..., None]


def paint(A):
    a, b, wg, g_, gl = A
    for reg, s in (("sideL", 1), ("sideR", -1)):                             # sideL: the side that faces the front, nose to the left; sideR: nose to the right
        c = Cv(a, reg, LEN, HGT, None, key="founderscar"); X, Zz = (c.X - LEN / 2) * s, c.Z; P = lambda x, z: (LEN / 2 + x * s, z); Q = lambda pts: c.poly([P(*p) for p in pts]); c.img[:] = body_colour(X - .35 * (Zz - .1))
        hl = .34 * np.exp(-((Zz - .128 - .02 * np.cos((X - .345) * 9)) / .013) ** 2) - .25 * np.clip((.10 - Zz) / .08, 0, 1); c.img[:] = np.clip(c.img * (1 + hl)[..., None] + .10 * np.clip(hl, 0, 1)[..., None], 0, 1)
        for o, t, rp in ((0, .012, "gold"), (.020, .005, "gold")): c.fill(Q([(-.56, .066 + o), (-.20, .080 + o), (.16, .060 + o), (.56, .122 + o), (.56, .122 + o + t), (.16, .060 + o + t), (-.20, .080 + o + t), (-.56, .066 + o + t)]), rp, .66)                           # two gold lines
        gw = Q([(-.105, .176), (.012, .246), (.112, .256), (.225, .244), (.300, .206), (.205, .188), (.0, .178)]); c.fill(np.clip(blur(gw, .004 * c.p) * 3, 0, 1), "black", .12); c.fill(gw, "smoke", .20); c.fill(gw * (np.abs((X - .6 * Zz + .06) / .035) < 1), "smoke", .72, .4); c.dark(Q([(.102, .17), (.112, .17), (.118, .26), (.108, .26)]) * gw, .2)          # windows
        c.groove([P(-.100, .170), P(-.108, .100), P(-.080, .046), P(.180, .046), P(.205, .110), P(.200, .176)], .0035, .25); x0, x1 = sorted((P(.150, 0)[0], P(.185, 0)[0])); c.fill(c.rect(x0, .152, x1, .159, .003), "black", .1)                                             # door, handle
        for x in WX: c.fill(c.disc(*P(x, WR + .004), WR + .013), "black", .05); c.img[:] = np.clip(c.img + .22 * (c.ring(*P(x, WR + .004), WR + .017, .005) * (Zz > .06))[..., None], 0, 1)                                                                     # wheel arches
        for i in range(3): c.fill(Q([(-.232 + i * .030, .150), (-.216 + i * .030, .150), (-.226 + i * .030, .106), (-.242 + i * .030, .106)]), "black", .06)                                                                                                  # vents
        c.fill(Q([(.210, .150), (.262, .172), (.262, .176), (.205, .176)]), "black", .05); c.fill(c.rect(-1, .0, 3, .030), "carbon", .50)
        c.fill(c.rect(LEN / 2 - .225, .030, LEN / 2 + .225, .064), "black", .22); c.fill(c.rect(LEN / 2 - .225, .064, LEN / 2 + .225, .067), "gold", .66); c.text("GEAR GARAGE", LEN / 2, .047, .024, "white", .97, fnt="race", spacing=.05, maxw=.36)                       # name on the sill
        x, z = P(.135, .118); c.fill(c.disc(x, z, .046), "black", .2); c.fill(c.disc(x, z, .043), "white", .95); c.text("01", x, z, .056, "black", .16, fnt="race", maxw=.074)
        c.logo(*P(-.012, .126), .150, .046, "decal", "white", .97, name="Doors, both sides", mark="ccr"); c.logo(*P(.490, .150), .086, .032, "decal", "white", .97, name="Rear wings, both sides", mark="ccr"); c.done()
    # from above: nose left, windscreen, roof, rear deck
    c = Cv(a, "top", LEN, WID, None, key="founderscar"); X, V = c.X - LEN / 2, c.Z - WID / 2; P = lambda x, y: (LEN / 2 + x, WID / 2 + y); Q = lambda pts: c.poly([P(*p) for p in pts]); c.img[:] = body_colour(X); c.img[:] = np.clip(c.img * (1 + .30 * np.exp(-((np.abs(V) - .165) / .016) ** 2))[..., None], 0, 1)
    c.fill(Q([(-.56, -.056), (.56, -.056), (.56, .056), (-.56, .056)]), "white", .93); [c.fill(Q([(-.56, s * .065), (.56, s * .065), (.56, s * .073), (-.56, s * .073)]), "gold", .64) for s in (-1, 1)]
    ws = Q([(-.128, -.160), (-.140, -.08), (-.144, 0), (-.140, .08), (-.128, .160), (.000, .134), (.010, 0), (.000, -.134)]); c.fill(ws, "smoke", .20); c.fill(ws * (np.abs((X + V * .5 + .09) / .022) < 1), "smoke", .8, .5)
    c.fill(Q([(.232, -.120), (.232, .120), (.330, .100), (.330, -.100)]), "smoke", .22); [c.fill(Q([(.244 + i * .021, -.112), (.252 + i * .021, -.112), (.252 + i * .021, .112), (.244 + i * .021, .112)]), "black", .12) for i in range(4)]
    for s in (-1, 1): c.fill(Q([(-.370, s * .104), (-.270, s * .118), (-.270, s * .084), (-.350, s * .080)]), "black", .06); [c.dark(Q([(x, s * .165), (x + .010, s * .165), (x + .010, s * .205), (x, s * .205)]), .15) for x in (-.365, -.345, -.325)]
    c.groove([P(-.50, -.115), P(-.16, -.150)], .003, .4); c.groove([P(-.50, .115), P(-.16, .150)], .003, .4); c.groove([P(.350, -.19), P(.350, .19)], .003, .4)
    c.fill(c.disc(*P(.107, 0), .070), "black", .2); c.fill(c.disc(*P(.107, 0), .066), "white", .95); c.text("01", *P(.107, 0), .084, "black", .16, fnt="race", maxw=.108)
    c.logo(*P(-.285, 0), .200, .098, "print", name="Bonnet, across the stripe", mark="stack"); c.logo(*P(.420, 0), .120, .090, "print", name="Rear deck, across the stripe", mark="ccr"); c.done()
    c = Cv(wg, "wing", .470, .112, lambda h, w: carbon(h, w, 60), key="founderscar"); c.fill(c.rect(0, 0, .47, .010), "gold", .66); c.logo(.235, .060, .400, .084, "print", name="Rear wing, read from behind", mark="wide"); c.done()
    # base: asphalt, kerbs and the finish line
    c = Cv(b, "floor", 1.300, .620, lambda h, w: ramp("graphite", .40 + .16 * vnoise(h, w, (h // 3, w // 3), 4))); c.img[:] = mix(c.img, checker(c.h, c.w, 25, 12, ("black", .22), ("white", .86)), c.rect(.052, 0, .208, .62)[..., None]); rw = (np.floor(c.X / .10) % 2 == 0)[..., None]; full = lambda n, v: ramp(n, np.full((c.h, c.w), v))
    for z in (0, .572): c.img[:] = mix(c.img, np.where(rw, full("red", .5), full("white", .84)), c.rect(0, z, 1.3, z + .048)[..., None])
    c.dark(c.rect(.40, .155, 1.3, .190), .72); c.dark(c.rect(.40, .430, 1.3, .465), .72); c.dark(blur(c.rect(.12, .10, 1.18, .52, .05), .03 * c.p), .55); c.done()
    c = Cv(b, "plaque", .520, .112, lambda h, w: ramp("gold", .62 + .10 * np.exp(-((grid(h, w)[0] + .4 * grid(h, w)[1] - .55) / .12) ** 2)), key="founderscar"); c.logo(.125, .056, .215, .092, "print", name="Plaque on the base, left end", mark="stack"); c.text("FOUNDERS EDITION", .380, .077, .034, "black", .05, fnt="dinc", spacing=.04, maxw=.255); c.text("SEASON ONE  No. 010", .380, .034, .030, "black", .05, fnt="dinc", maxw=.255); c.done()
    fill_std(A[:2], dict(carbon=("carbon", 16), env_gold=("env", "gold", .75, .64), env_black=("env", "black", 1, .36)))
    c = Cv(b, "wheel", .168, .168, lambda h, w: rubber(h, w, .40)); o = .084; d = np.hypot(c.X - o, c.Z - o); q = np.arctan2(c.X - o, c.Z - o); c.fill(c.ring(o, o, .074, .005), "gold", .7); c.fill(c.disc(o, o, .060), "black", .08)
    c.fill((np.clip(1.5 - np.abs(((q / TAU * 5) % 1) - .5) * d * TAU / 5 / .0085, 0, 1) * (d < .058)).astype(np.float32), "gold", .64); c.fill(c.ring(o, o, .057, .007), "gold", .74); c.fill(c.disc(o, o, .012), "red", .55); c.done()
    c = Cv(b, "rear", .46, .16, lambda h, w: flatc(h, w, "black", .26)); c.fill(c.rect(.04, .0, .42, .050), "carbon", .5); [c.fill(c.rect(.09 + i * .035, 0, .098 + i * .035, .046), "black", .05) for i in range(9)]; c.fill(c.rect(.03, .095, .43, .130, .012), "black", .06); c.done()
    c = Cv(b, "endp", .132, .080, lambda h, w: flatc(h, w, "red", .52)); c.fill(c.rect(0, .056, .2, .08), "white", .92); c.fill(c.rect(0, .048, .2, .056), "gold", .66); c.done()
    h, w = g_.dim("led"); f, g = grid(h, w); g_.put("led", ramp("amber", .46 + .50 * np.exp(-((g - .5) / .26) ** 2))); h, w = g_.dim("lamp"); f, g = grid(h, w); g_.put("lamp", np.clip(ramp("glass", .72 + .40 * np.exp(-(((f - .5) / .35) ** 2 + ((g - .5) / .3) ** 2))), 0, 1)); h, w = g_.dim("tail"); f, g = grid(h, w); g_.put("tail", ramp("red", .55 + .40 * np.exp(-((g - .5) / .22) ** 2)))
    h, w = gl.dim("pane"); f, g = grid(h, w); s = np.exp(-((f + g * .7 - .55) / .07) ** 2) + .7 * np.exp(-((f + g * .7 - .78) / .03) ** 2); gl.put("pane", np.ones((h, w, 3), np.float32) * np.array([.93, .97, 1.0], np.float32), np.clip(.04 + .13 * s, 0, 1))


def build(m):
    d = m.lod; S = [CAR[i] for i in m.q(range(12), (0, 1, 3, 5, 6, 7, 9, 11), (0, 2, 5, 6, 8, 11))]; G = "env_gold"; one = lambda p: (.5, .5)
    # base: lacquer block, a line of light, floor, plaque
    m.box((-.690, -.350, 0), (.690, .350, .070), "env_black", skip="z"); m.box((-.672, -.332, .070), (.672, .332, .090), "led", skip="zZ" if d < 2 else "zZxXY", ao=False); m.box((-.690, -.350, .090), (.690, .350, B0), G, skip="Z")
    O, I = [(-.690, -.350), (.690, -.350), (.690, .350), (-.690, .350)], [(-.650, -.310), (.650, -.310), (.650, .310), (-.650, .310)]; skin(m, [[(x, y, B0) for x, y in O], [(x, y, B0) for x, y in I]], "env_black", one, closed=True, orient=UP); quad(m, [(x, y, B0) for x, y in I], "floor", orient=UP)
    with m.at(T(0, -.352, .004) @ R(-10, 'X')): m.box((-.260, -.018, 0), (.260, -.006, .112), G, regs=dict(y="plaque"), skip="" if d < 1 else "xXYzZ")
    with m.at(T(0, 0, B0)):
        UV = dict(sideL=lambda p: ((p[0] + LEN / 2) / LEN, 1 - p[2] / HGT), sideR=lambda p: ((LEN / 2 - p[0]) / LEN, 1 - p[2] / HGT), top=lambda p: ((p[0] + LEN / 2) / LEN, .5 - p[1] / WID)); cab = lambda i: S[i][0] >= -.14 and S[i + 1][0] <= .35
        for s in (-1, 1):                                                    # -1 = the side that faces the front
            rows = [[(st[0], s * st[1 + j][0], st[1 + j][1]) for st in S] for j in range(6)]; sd = "sideL" if s < 0 else "sideR"; new = skin(m, rows, lambda i, j: sd if j < 3 or (j == 3 and cab(i)) else "top", UV, orient=None, angle=38)
            for f in new:                                                    # turn the faces outwards, judged section by section
                c = sum((m.V[i] for i in f["i"]), Vector()) / len(f["i"])
                if m._nrm(f["i"]).dot(c - Vector((c.x * .9, 0, B0 + .085))) < 0: f["i"].reverse(); f["uv"].reverse()
        for st, reg, n, uv in ((S[0], "env_black", LF, one), (S[-1], "rear", RT, lambda p: (.5 + p[1] / .46, 1 - (p[2] - .045) / .16))): m.flat([(st[0], -p[0], p[1]) for p in st[1:]] + [(st[0], p[0], p[1]) for p in st[5:0:-1]], reg, uv, normal=n)
        for x in WX:
            for s in (-1, 1): cyl(m, (x, s * (RW - .070), WR), (x, s * (RW + .020), WR), WR, m.q(14, 8, 5), "env_black", "wheel", "b", angle=50, up=UP)
        if d < 2:
            quad(m, [(S[-1][0] + .003, y, z) for y, z in ((-.190, .142), (.190, .142), (.190, .170), (-.190, .170))], "tail", orient=RT, ao=False)
            for s in (-1, 1): quad(m, [(x - .004, y, z + .006) for x, y, z in ((-.534, s * .140, .100), (-.534, s * .205, .094), (-.478, s * .222, .135), (-.492, s * .158, .128))], "lamp", orient=(-1, 0, 1), ao=False)
            sp = ((-.588, -.150), (-.565, -.228), (-.440, -.246), (-.440, .246), (-.565, .228), (-.588, .150)); m.part([(x, y, z) for z in (.020, .032) for x, y in sp], [(6, 7, 8, 9, 10, 11), (5, 4, 3, 2, 1, 0), (0, 1, 7, 6), (1, 2, 8, 7), (3, 4, 10, 9), (4, 5, 11, 10), (5, 0, 6, 11)], [((.1, .1), (.3, .1), (.5, .5), (.5, .9), (.3, .9), (.1, .9))] * 2 + [((0, 1), (1, 1), (1, 0), (0, 0))] * 5, "carbon", angle=20)      # splitter
        # rear wing: lettered on top, gold end plates
        wz = .300; Wp = [(.448, wz), (.560, wz + .024), (.556, wz + .010), (.485, wz - .004)] if d < 1 else [(.448, wz), (.56, wz + .024), (.556, wz + .004)]; k = len(Wp); P = [(x, y, z) for y in (-.235, .235) for x, z in Wp]; uv = [((0, 0), (0, 1), (1, 1), (1, 0))] + [((0, 0), (0, 1), (1, 1), (1, 0))] * (k - 1)
        m.part(P, [(i, (i + 1) % k, k + (i + 1) % k, k + i) for i in range(k)], uv, ["wing"] + ["carbon"] * (k - 1), angle=30, orient=("from", (.515, 0, wz + .006)))
        if d < 2:
            for s in (-1, 1):
                m.box((.440, s * .238 - .004, wz - .040), (.572, s * .238 + .004, wz + .040), "env_black", regs=dict(y="endp", Y="endp"), skip="z" if d < 1 else "xXzZ")
                m.part([(x, s * .085 + o, z) for o in (-.004, .004) for x, z in ((.455, .195), (.490, .195), (.535, wz + .010), (.500, wz + .002))], [(0, 1, 2, 3), (7, 6, 5, 4), (1, 5, 6, 2), (4, 0, 3, 7)], [((0, 1), (1, 1), (1, 0), (0, 0))] * 4, "env_black", angle=20)
        if d < 1:
            for s in (-1, 1): m.box((-.075, s * .245 - .020, .192), (-.045, s * .245 + .020, .216), "env_black", bevel=.005); rod(m, (-.055, s * .205, .172), (-.058, s * .235, .200), .005, "env_black", 3); cyl(m, (.52, s * .110, .095), (.562, s * .110, .095), .018, 8, G, "env_black", "b")
    # the case: gold posts and rails, then glass (drawn last)
    zt = B0 + .400; X1, Y1 = .640, .300; t = .008
    if d < 2:
        for x in (-1, 1):
            for y in (-1, 1): m.box((x * X1 - t, y * Y1 - t, B0), (x * X1 + t, y * Y1 + t, zt), G, skip="zZ")
            m.box((x * X1 - t, -Y1 + t, zt), (x * X1 + t, Y1 - t, zt + 2 * t), G, skip="yY")
        for y in (-1, 1): m.box((-X1 - t, y * Y1 - t, zt), (X1 + t, y * Y1 + t, zt + 2 * t), G)
    R4 = [(-X1, -Y1), (X1, -Y1), (X1, Y1), (-X1, Y1)]
    for a, b, n in ((2, 3, BK), (3, 0, LF), (1, 2, RT), (0, 1, FR)): a, b = R4[a], R4[b]; quad(m, [(*a, B0), (*b, B0), (*b, zt), (*a, zt)], "pane", orient=n, ao=False)
    quad(m, [(*p, zt + t) for p in R4], "pane", orient=UP, ao=False); m.col_box((-.69, -.37, 0), (.69, .35, B0)); m.col_box((-X1 - .01, -Y1 - .01, B0), (X1 + .01, Y1 + .01, zt + .016))
