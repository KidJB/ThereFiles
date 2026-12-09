"""CCR-020 Winter Rally Snow Globe: a red CCR rally car on a snowy track under a checkered CCR arch, pines and drifts, inside a glass globe with snowflakes, on a black and gold base."""
from items.common import *

PLACE = "table"
SHOT = dict(az=-24, el=16)
CLOSE = (-18, 18, .34, (0, -.02, .26))
LAYOUT = dict(tex=[
    tex("SnowGlobe", (256, 256), reg=dict(ground=(0, 0, 128, 128), plaque=(130, 0, 256, 40), carL=(130, 42, 194, 74), carR=(196, 42, 256, 74), banner=(130, 76, 256, 100), pine=(130, 102, 192, 128), snow=(194, 102, 256, 128),
                                          basebody=(0, 130, 256, 162), env_red=(0, 164, 64, 190), env_black=(66, 164, 128, 190), env_gold=(130, 164, 192, 190), env_chrome=(194, 164, 256, 190), tire=(0, 192, 64, 218), trunk=(66, 192, 128, 218))),
    tex("SnowGlobeGlass", (128, 128), "glass", reg=dict(glass=(0, 0, 128, 128)))])               # glass last, so it draws over what is inside
RG, ZG, ZS = .20, .308, .172                                                 # globe radius and centre height, snow level
CAR = [(-.068, .010), (.068, .010), (.070, .032), (.052, .037), (.034, .058), (-.006, .059), (-.026, .040), (-.066, .034)]
TRACK, CARPOS, CARYAW = .060, (.036, -.048), 37
TREES = [(-.085, .055, .130), (.090, .045, .110), (-.030, .098, .095)]
DRIFTS = [(.060, .080), (-.100, -.030), (.100, -.045)]


def paint(A):
    a, gl = A
    RAMP["pine"] = [(6, 26, 14), (14, 50, 28), (28, 82, 44), (60, 120, 74), (226, 236, 240)]
    fill_std(A, dict(env_red=("env", "red", .95), env_black=("env", "black", 1, .34), env_gold=("env", "gold", .8, .64), env_chrome=("env", "chrome"), tire=("flat", "rubber", .25), trunk=("flat", "walnut", .30)))
    h, w = a.dim("snow"); f, g = grid(h, w); a.put("snow", ramp("white", .86 + .05 * np.sin(f * 17) * np.sin(g * 11)) * np.array([.96, .98, 1.0], np.float32))
    h, w = a.dim("pine"); f, g = grid(h, w); fr = np.sin(f * TAU * 8 + g * 5); a.put("pine", ramp("pine", np.clip(.34 + .14 * fr + .10 * (1 - g) + .62 * (g > .80) * (fr > -.4) + .55 * (g < .07), 0, 1)))
    # the snowy ground, seen from above: a loop of icy track with kerbs, the finish line under the arch, CCR in the snow
    c = Cv(a, "ground", .28, .28, lambda h, w: flatc(h, w, "white", .88), key="snowglobe"); o = .14; r = np.hypot(c.X - o, c.Z - o); q = np.arctan2(c.X - o, c.Z - o)
    c.img[:] *= (1 - .10 * np.clip((r - .10) / .04, 0, 1))[..., None] * np.array([1, 1, 1.02], np.float32)
    c.fill((np.abs(r - TRACK) < .014).astype(np.float32), "glass", .70)
    for e in (-.007, .007): c.fill((np.abs(r - TRACK - e) < .0018).astype(np.float32), "glass", .50)
    for rr in (TRACK - .016, TRACK + .016):
        k = (np.abs(r - rr) < .0025).astype(np.float32); c.fill(k, "white", .95); c.fill(k * (np.floor(q * 18 / math.pi) % 2 == 0), "red", .5)
    fl = (np.abs(c.X - o) < .004) * (np.abs(r - TRACK) < .014) * (c.Z > o); c.img[:] = mix(c.img, checker(c.h, c.w, 70, 70), fl[..., None].astype(np.float32))
    c.logo(o, o - .004, .060, .026, "print", mark="ccr", name="In the snow, middle of the track"); c.done()
    # the car's sides: the left as seen from the left, the right as seen from the right (front towards the right of the picture)
    for reg, X_ in (("carL", lambda x: x + .072), ("carR", lambda x: .072 - x)):
        c = Cv(a, reg, .144, .054, lambda h, w: painted(h, w, "red", .50, .06), key="snowglobe"); Z_ = lambda z: z - .008
        c.fill(c.rect(-1, Z_(.012), 9, Z_(.016)), "white", .92)
        c.fill(c.poly([(X_(-.020), Z_(.040)), (X_(-.004), Z_(.055)), (X_(.030), Z_(.055)), (X_(.046), Z_(.040))]), "smoke", .20); c.fill(c.rect(X_(.011) - .0015, Z_(.040), X_(.011) + .0015, Z_(.056)), "red", .45)
        for x in (-.045, .045): c.fill(c.disc(X_(x), Z_(.010), .016), "black", .08)
        c.fill(c.disc(X_(.010), Z_(.026), .0105), "white", .95); c.text("20", X_(.010), Z_(.026), .011, "black", .1, fnt="din")
        c.logo(X_(-.044) if reg == "carL" else X_(-.044), Z_(.024), .026, .011, "print", mark="ccr", name="Rally car sides, front"); c.text("WINTER RALLY", X_(.048), Z_(.024), .0042, "white", .95, fnt="din", maxw=.026)
        c.done()
    c = Cv(a, "banner", .16, .022, key="snowglobe"); c.img[:] = checker(c.h, c.w, 22, 3); c.fill(c.rect(.040, .002, .120, .020, .002), "white", .95); c.logo(.080, .011, .070, .016, "print", mark="ccr", name="Finish arch banner"); c.done()
    c = Cv(a, "basebody", 1.05, .115, lambda h, w: painted(h, w, "black", .30, .05), key="snowglobe")
    for z in (.008, .106): c.fill(c.rect(-1, z - .002, 9, z + .002), "gold", .66)
    for k in range(8):                                                       # gold snowflakes all round
        x = (k + .5) * 1.05 / 8
        for an in (0, 60, 120): s, co = math.sin(math.radians(an)), math.cos(math.radians(an)); c.fill(c.line([(x - .022 * s, .057 - .022 * co), (x + .022 * s, .057 + .022 * co)], .003), "gold", .66)
        c.fill(c.disc(x, .057, .005), "gold", .70)
    c.done()
    c = Cv(a, "plaque", .15, .07, lambda h, w: brushed(h, w, "gold", .62), key="snowglobe"); c.down(c.frame(.003, .003, .147, .067, .0012, .003), .6, .0012)
    c.logo(.034, .035, .050, .048, "engrave", mark="stack", name="Plaque on the base, left")
    c.text("WINTER RALLY 2026", .107, .050, .0100, "black", .1, "engrave", fnt="din", maxw=.074); c.text("LIMITED EDITION", .107, .033, .0080, "black", .1, "engrave", fnt="din", spacing=.1, maxw=.074)
    c.text("No. 020", .107, .017, .0080, "black", .1, "engrave", fnt="din", spacing=.1); c.done()
    # glass: highlights and snowflakes in the opacity
    hh, ww = gl.dim("glass"); col, op = glass(hh, ww, base=.05, rim=.12); rng = np.random.default_rng(20); yy, xx = np.mgrid[0:hh, 0:ww].astype(np.float32); fl = np.zeros((hh, ww), np.float32)
    for _ in range(240):
        x0, y0, rr = rng.random() * ww, (.04 + rng.random() * .80) * hh, (.5 + rng.random() * 1.0) * hh / 128
        dx = np.abs(xx - x0); dx = np.minimum(dx, ww - dx); fl = np.maximum(fl, np.clip(1.6 - np.hypot(dx, yy - y0) / rr, 0, 1))
    gl.put("glass", np.clip(col * (1 - fl[..., None]) + fl[..., None], 0, 1), np.clip(np.maximum(op, .92 * fl), 0, .95))


def build(m):
    d = m.lod; sg = m.q(14, 10, 8)
    # base: gold ring under the globe, black body with gold snowflakes, gold foot, gold plaque in front
    if d < 2:
        m.lathe([(.146, ZS - .004), (.152, ZS - .012), (.160, .150)], sg, "env_gold", angle=50)
        m.lathe([(.160, .150), (.174, .036)], sg, "basebody", angle=50)
        m.lathe([(.174, .036), (.194, .026), (.194, 0)], sg, "env_gold", angle=50)
        m.box((-.075, -.180, .055), (.075, -.160, .125), "env_gold", regs=dict(y="plaque"), skip="Y")
    else: m.lathe([(.148, ZS - .004), (.174, .036), (.194, 0)], sg, "basebody", angle=50)
    disk(m, (0, 0, ZS), .143, sg, "ground", n=UP)
    # the rally car on the track
    with m.at(T(*CARPOS, ZS) @ R(CARYAW, 'Z') @ Sc(.9)):
        slab(m, CAR, -.028, .028, "carL", "env_red", lambda x, z: ((x + .072) / .144, (.062 - z) / .054), back="carR", angle=40)
        if d < 2:
            for x in (-.045, .045):
                for s in (-1, 1): cyl(m, (x, s * .026, .0145), (x, s * .034, .0145), .0145, m.q(6, 4), "tire", "tire", "b")
            m.box((.050, -.030, .060), (.070, .030, .064), "env_black"); m.box((.056, -.004, .037), (.062, .004, .060), "env_black", skip="zZ")
    # pines and drifts
    for x, y, h in TREES:
        n_ = m.q(6, 4, 4); cyl(m, (x, y, ZS + .012), (x, y, ZS + .60 * h), .042 * h / .12, n_, "pine", caps="", r2=0)
        if d < 2: cyl(m, (x, y, ZS + .40 * h), (x, y, ZS + h), .030 * h / .12, n_, "pine", caps="", r2=0)
        if d < 1: cyl(m, (x, y, ZS), (x, y, ZS + .014), .006, 4, "trunk", caps="")
    if d < 1:
        for x, y in DRIFTS: cyl(m, (x, y, ZS), (x, y, ZS + .014), .030, 6, "snow", "snow", "b", r2=.012)
    # the checkered finish arch across the track
    if d < 2:
        for s in (-1, 1): rod(m, (s * .075, .060, ZS), (s * .075, .060, ZS + .088), .0045, "env_black", sides=4)
        m.box((-.082, .056, ZS + .066), (.082, .064, ZS + .090), "env_black", regs=dict(y="banner", Y="banner"))
    # the globe, drawn last
    m.sphere((0, 0, ZG), RG, m.q(14, 10, 8), m.q(9, 7, 5), "glass", z0=-.70, ao=False)
    m.col_pts([pol(45 * i + 22.5, .194, z) for i in range(8) for z in (0, .03)] + [pol(45 * i, r_, z) for i in range(8) for r_, z in ((RG, ZG), (.14, ZG + .14))] + [(0, 0, ZG + RG)])
