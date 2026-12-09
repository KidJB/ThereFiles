"""CCR-004 Low-Rider Floor Jack: an aluminium quick-lift race jack, arm up, with the long handle and a foam guard."""
from items.common import *

PLACE = "floor"
SHOT = dict(az=-28, el=15)
CLOSE = (-30, 22, .40, (-.28, -.05, .30))
LAYOUT = dict(tex=[tex("FloorJack", (256, 256), reg=dict(
    plate=(0, 0, 254, 60), plate2=(0, 62, 254, 122), arm=(0, 124, 124, 168), deck=(126, 124, 190, 168), env_alu=(192, 124, 254, 152), env_yellow=(192, 154, 254, 182), env_graph=(0, 170, 62, 198), env_chrome=(64, 170, 126, 198), env_red=(128, 170, 190, 198), pad=(0, 200, 56, 255), hub=(58, 200, 104, 246), foam=(106, 200, 190, 228), grip=(106, 230, 190, 255), unit=(192, 184, 254, 236), dark=(192, 238, 254, 255)))])
X0, W, H = -.530, 1.020, .240
PL = [(-.520, .060), (-.490, .032), (.330, .032), (.470, .085), (.482, .200), (.440, .232), (.300, .232), (.120, .190), (-.300, .142), (-.490, .118)]
P0, P1 = (.215, .160), (-.405, .430)                                         # arm: pivot and saddle end (x, z)


def paint(A):
    a = A[0]
    fill_std(A, dict(env_alu=("env", "alu", .8, .56), env_yellow=("env", "yellow", .8, .50), env_graph=("env", "graphite", 1.0, .40), env_chrome=("env", "chrome"), env_red=("env", "red", .95), dark=("flat", "black", .08)))
    for reg, fl in (("plate", 1), ("plate2", -1)):
        c = Cv(a, reg, W, H, lambda h, w: brushed(h, w, "graphite", .46, .14, 4, 1, .05), key="floorjack"); X_ = lambda x: (x - X0) if fl > 0 else W - (x - X0); Q = [(X_(x), z) for x, z in PL]
        c.fill(c.line(Q, .013, True), "yellow", .56); c.dark(c.line([(X_(-.50 + .0), .075), (X_(.44), .075)], .002), .5)
        for x, z, r in ((-.375, .085, .026), (-.300, .087, .022), (.330, .170, .022), (.390, .150, .020)): c.up(c.disc(X_(x), z, r + .007), "yellow", .50, .003); c.fill(c.disc(X_(x), z, r), "black", .06)
        for x, z in ((-.455, .078), (.215, .160), (.432, .110), (-.240, .060), (.265, .060)): c.bolt(X_(x), z, .011, "allen", "steel", .62)
        x0 = X_(-.105); c.down(c.rect(x0 - .100, .058, x0 + .100, .146, .010), .72, .003); c.logo(x0, .102, .186, .076, "up", "alu", .80, edge=.002, mark="ccr", blank=lambda c: (c.up(ic_wrench(c, x0, .102, .150, .18), "alu", .74, .003)), name="Side plates, laser-etched panel (both sides)")
        x1 = X_(.125); c.text("GEAR GARAGE", x1, .126, .034, "yellow", .60, fnt="race", maxw=.205); c.text("3 TON LOW-RIDER", x1, .080, .022, "white", .80, fnt="din", maxw=.195); c.scuffs(30, 5 + fl, .10, .04, .0014); c.done()
    c = Cv(a, "arm", .68, .24, lambda h, w: painted(h, w, "yellow", .50, .05, .01)); hole = lambda x, z, r: (c.up(c.disc(x, z, r + .006), "yellow", .62, .004), c.fill(c.disc(x, z, r), "black", .07))
    for x, r in ((.135, .036), (.235, .032), (.325, .028), (.405, .024), (.475, .020)): hole(x, .12, r)
    for z in (.022, .218): c.groove([(.02, z), (.66, z)], .003)
    c.text("LIFT", .575, .12, .030, "black", .15, fnt="race", rot=90); c.scuffs(18, 2, .12, .05, .0016); c.done(); h, w = a.dim("deck"); a.put("deck", diamond(h, w, 10, "alu", .52))
    c = Cv(a, "pad", .20, .20, lambda h, w: flatc(h, w, "black", .3)); c.up(c.disc(.1, .1, .098), "rubber", .56, .008); c.down(c.ring(.1, .1, .074, .004)); c.down(c.ring(.1, .1, .050, .004)); [c.dark(c.line([(.1, .1), (.1 + .09 * math.sin(q), .1 + .09 * math.cos(q))], .008), .45) for q in np.arange(0, TAU, TAU / 8)]; c.up(c.disc(.1, .1, .030), "yellow", .50, .005); c.bolt(.1, .1, .014, "allen"); c.done()
    c = Cv(a, "hub", .12, .12, lambda h, w: rubber(h, w, .38)); c.up(c.disc(.06, .06, .040), "alu", .60, .006); [c.fill(c.disc(.06 + .026 * math.sin(q), .06 + .026 * math.cos(q), .006), "black", .1) for q in np.arange(0, TAU, TAU / 5)]; c.bolt(.06, .06, .012, "allen"); c.done()
    h, w = a.dim("foam"); f, g = grid(h, w); a.put("foam", rubber(h, w, .50, 3, .12)); c = Cv(a, "foam", .34, .11, lambda h, w: rubber(h, w, .48, 3, .10)); c.fill(c.rect(0, .0, .018, .11), "yellow", .5); c.fill(c.rect(.322, 0, .34, .11), "yellow", .5); c.text("GEAR GARAGE", .17, .055, .034, "yellow", .56, fnt="race", maxw=.285); c.done()
    h, w = a.dim("grip"); f, g = grid(h, w); u, v = f * 22, g * 8; a.put("grip", ramp("rubber", .34 + .34 * np.abs(np.sin((u + v) * math.pi) * np.sin((u - v) * math.pi))))
    c = Cv(a, "unit", .22, .18, lambda h, w: painted(h, w, "graphite", .46, .05)); c.fill(c.rect(.016, .060, .204, .164, .006), "yellow", .55); c.fill(c.frame(.021, .065, .199, .159, .003, .005), "black", .2); c.text("3000 KG MAX", .11, .140, .018, "black", .14, fnt="heavy", maxw=.16)
    for i, t in enumerate(("USE JACK STANDS", "NEVER CRAWL UNDER", "A LIFTED CAR")): c.text(t, .11, .115 - .018 * i, .0115, "black", .14, fnt="din", maxw=.16)
    c.text("No. 004", .11, .030, .018, "white", .7, fnt="din"); c.done()


def build(m):
    V_ = Vector
    for s, reg in ((-1, "plate"), (1, "plate2")):
        y = .180; uv = lambda x, z: ((x - X0) / W, (H - z) / H); ub = lambda x, z: (1 - (x - X0) / W, (H - z) / H)
        with m.at(Matrix() if s < 0 else Matrix.Scale(-1, 4, (0, 1, 0))): m.prism(PL, -y - .022, -y, reg, side_reg="env_yellow", bevel=m.q(.005, 0, 0), uv=uv if s < 0 else ub, back=False, angle=30); m.flat([(x, -y, z) for x, z in PL], "dark", lambda p: (.5, .5), normal=BK) if m.lod < 2 else None
    # front rollers on an axle, rear castors
    k = m.q(12, 8, 6)
    for s in (-1, 1): cyl(m, (-.452, s * .085, .062), (-.452, s * .165, .062), .062, k, "env_graph", "hub", "ab", angle=60)
    cyl(m, (-.452, -.12, .062), (-.452, .12, .062), .022, m.q(6, 4, 3), "env_chrome", caps="") if m.lod < 2 else None
    for s in (-1, 1):
        with m.at(T(.400, s * .105, 0) @ R(-62 + 18 * s)):
            cyl(m, (-.020, .015, .048), (.020, .015, .048), .048, m.q(10, 7, 5), "env_graph", "hub", "ab", angle=60)
            if m.lod < 1:
                for q in (-1, 1): m.part([(q * .027, -.024, .118), (q * .027, .040, .118), (q * .027, .028, .040), (q * .027, .002, .040)], [(0, 1, 2, 3)], [((.3, .3),) * 4], "env_alu", orient=(q, 0, 0))
            if m.lod < 2: m.box((-.034, -.032, .108), (.034, .048, .122), "env_alu", skip="Z")
    # decks between the side plates
    m.part([(-.505, -.18, .118), (-.505, .18, .118), (-.340, .18, .138), (-.340, -.18, .138)], [(0, 1, 2, 3)], [((0, 0), (0, 1), (.6, 1), (.6, 0))], "deck", orient=UP); m.part([(-.505, -.18, .118), (-.505, .18, .118), (-.505, .18, .080), (-.505, -.18, .080)], [(0, 1, 2, 3)], [((0, 0), (1, 0), (1, .3), (0, .3))], "deck", orient=LF)
    m.part([(.295, -.18, .228), (.295, .18, .228), (.465, .18, .228), (.465, -.18, .228)], [(0, 1, 2, 3)], [((0, 0), (0, 1), (.6, 1), (.6, 0))], "deck", orient=UP); m.part([(.478, -.18, .205), (.478, .18, .205), (.468, .18, .085), (.468, -.18, .085)], [(0, 1, 2, 3)], [((0, 0), (1, 0), (1, .4), (0, .4))], "deck", orient=RT)
    m.part([(-.505, -.18, .050), (-.505, .18, .050), (.46, .18, .050), (.46, -.18, .050)], [(0, 1, 2, 3)], [((.5, .5),) * 4], "dark", orient=UP)
    # lift arm: a tapering channel with holes on top, and the link rods that keep the saddle level
    a_, b_ = V_((P0[0], 0, P0[1])), V_((P1[0], 0, P1[1])); d = (b_ - a_).normalized(); n = V_((-d.z, 0, d.x)); n = n if n.z > 0 else -n; w0, w1, h0, h1 = .115, .058, .060, .038
    R0_ = [a_ + n * h0 + V_((0, -w0, 0)), a_ + n * h0 + V_((0, w0, 0)), a_ - n * h0 * .7 + V_((0, w0, 0)), a_ - n * h0 * .7 + V_((0, -w0, 0))]; R1_ = [b_ + n * h1 + V_((0, -w1, 0)), b_ + n * h1 + V_((0, w1, 0)), b_ - n * h1 + V_((0, w1, 0)), b_ - n * h1 + V_((0, -w1, 0))]
    m.part([tuple(p) for p in R0_ + R1_], [(0, 1, 5, 4), (1, 2, 6, 5), (3, 0, 4, 7), (2, 3, 7, 6), (4, 5, 6, 7), (0, 1, 2, 3)], [((0, 0), (0, 1), (1, .74), (1, .26)), ((.02, .1), (.02, .02), (.98, .02), (.98, .1)), ((.02, .02), (.02, .1), (.98, .1), (.98, .02)), ((.5, .5),) * 4, ((.9, .4), (.9, .6), (.95, .6), (.95, .4)), ((.02, .1), (.02, .9), (.06, .9), (.06, .1))], ["arm", "arm", "arm", "dark", "arm", "arm"], orient="vol", angle=25)
    if m.lod < 1: [rod(m, a_ + V_((-.06, s * .135, -.045)), b_ + V_((.010, s * .076, -.060)), .011, "env_chrome", 5) for s in (-1, 1)]
    # pivot bolts
    if m.lod < 1:
        for x, z in ((P0[0], P0[1]), (-.452, .078)): [hexhead(m, (x, s * .202, z), (0, s, 0), .022, .014, "env_chrome") for s in (-1, 1)]
    # saddle: bracket, cup, rubber pad, four lugs
    sx, sz = P1[0] - .010, P1[1] + .030
    if m.lod < 2: m.box((sx - .040, -.066, sz - .075), (sx + .040, .066, sz - .006), "env_graph", skip="z")
    with m.at(T(sx, 0, sz)):
        q = m.q(14, 9, 6); m.lathe([(.088, .046), (.108, .046), (.108, .026), (.070, .004), (.048, -.010)] if m.lod < 1 else [(.105, .046), (.105, .02), (.05, -.01)], q, "env_alu", angle=40); disk(m, (0, 0, .042 if m.lod < 1 else .046), .090 if m.lod < 1 else .105, q, "pad", n=UP)
        if m.lod < 1:
            for i in range(4):
                with m.at(R(45 + 90 * i)): m.box((.084, -.020, .040), (.108, .020, .064), "env_alu", skip="z")
    # hydraulic unit: block, cylinder, ram, twin pump, release knob
    m.box((.235, -.090, .062), (.430, .090, .226), "env_graph", regs=dict(Z="unit"), bevel=0, skip="z")
    cyl(m, (.240, 0, .120), (.000, 0, .112), .046, m.q(10, 6, 4), "env_graph", caps="b", r2=.046); cyl(m, (.0, 0, .112), (-.125, 0, .108), .022, m.q(8, 5, 4), "env_chrome", caps="b") if m.lod < 2 else None
    if m.lod < 2:
        for s in (-1, 1): cyl(m, (.315, s * .050, .222), (.330, s * .050, .282), .022, m.q(8, 5), "env_chrome", caps="b")
        # handle socket
        for s in (-1, 1): m.part([(.360, s * .046, .222), (.452, s * .046, .222), (.470, s * .046, .310), (.420, s * .046, .330)], [(0, 1, 2, 3)], [((.4, .4),) * 4], "env_yellow", orient=(0, s, 0))
    h0_, dr = V_((.405, 0, .235)), V_((.50, 0, .866)); L = lambda t: tuple(h0_ + dr * t); cyl(m, L(0), L(.16), .036, m.q(10, 6, 4), "env_yellow", caps="b") if m.lod < 2 else None
    cyl(m, L(.05), L(1.12), .0215, m.q(8, 5, 3), "env_alu" if m.lod < 2 else "env_yellow", caps="b")
    with m.at(frame(L(.42), dr, Y)): wrap(m, [(.026, .350), (.037, .338), (.037, .012), (.026, 0)] if m.lod < 1 else [(.036, .35), (.036, 0)], m.q(10, 6, 4), "foam", per=m.q(5, 3, 2), uv=lambda f, g: (g, 1 - f), turn=-90, angle=60)
    with m.at(frame(L(.95), dr, Y)): wrap(m, [(.024, .190), (.030, .180), (.030, 0), (.022, -.008)] if m.lod < 1 else [(.030, .19), (.030, 0)], m.q(8, 5, 3), "grip", per=2, angle=60); disk(m, (0, 0, .190), .024 if m.lod < 1 else .030, m.q(8, 5, 3), "grip", n=UP)
    if m.lod < 2: cyl(m, L(1.14), L(1.185), .026, m.q(8, 5), "env_red", caps="b", r2=.030)
    m.col_box((-.53, -.205, 0), (.49, .205, .235)); m.col_pts([tuple(a_ + V_((0, s * .11, 0))) for s in (-1, 1)] + [(sx - .10, s * .10, z) for s in (-1, 1) for z in (sz - .10, sz + .06)] + [(sx + .10, s * .10, sz + .05) for s in (-1, 1)]); m.col_pts([tuple(V_(L(t)) + V_((x, y, 0))) for t in (0, 1.18) for x in (-.04, .04) for y in (-.04, .04)])
