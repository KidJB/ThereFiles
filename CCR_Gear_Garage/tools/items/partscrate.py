"""CCR-056 Parts Shipping Crate: an open pine shipping crate stencilled CCR GEAR GARAGE PARTS DEPT, FRAGILE and THIS SIDE UP, its lid leaning against it,
packed with straw and new parts: a drilled brake rotor, a red air filter, a box of CCR spark plugs and a red coil spring."""
from items.common import *

PLACE = "floor"
SHOT = dict(az=-30, el=22)
CLOSE = (-20, 34, .50, (-.05, -.05, .40))
PINE = [(90, 60, 30), (150, 108, 58), (200, 156, 96), (228, 196, 140), (248, 232, 196)]
LAYOUT = dict(tex=[tex("PartsCrate", (256, 256), reg=dict(cratefront=(0, 0, 128, 80), crateend=(130, 0, 218, 80), lid=(130, 82, 218, 210), straw=(0, 82, 128, 170),
                                                        rotor=(220, 0, 256, 36), plugbox=(220, 38, 256, 74), filter=(220, 76, 256, 110), wood=(0, 172, 128, 182), darkwood=(0, 184, 128, 194),
                                                        redpaint=(0, 196, 128, 206), env_chrome=(0, 208, 128, 218), env_black=(0, 220, 128, 230)))])
CX, CY, CZ, WT = .40, .275, .50, .025                                          # crate half length, half width, height, wall thickness


def boards(c, n, horiz=True, seed=1):
    g = fbm(c.h, c.w, (3, 40) if horiz else (40, 3), seed, 3); c.img[:] = np.clip(c.img * (.82 + .30 * g[..., None]), 0, 1)
    step = c.H / n if horiz else c.W / n
    for k in range(1, n): c.down(c.rect(-1, k * step - .003, 9, k * step + .003) if horiz else c.rect(k * step - .003, -1, k * step + .003, 9), .55, .002)


def stencil(c, s, x, z, size, rot=0, maxw=None):
    M = c.text_m(s, x, z, size, "race", spacing=.08, rot=rot, maxw=maxw); n = fbm(c.h, c.w, 30, 7, 2); c.fill(M * np.clip(n * 1.6, .3, 1), "black", .10, .85)


def paint(A):
    a = A[0]
    fill_std(A, dict(wood=("flat", PINE, .55), darkwood=("flat", PINE, .38), redpaint=("painted", "red", .46, .06, .01), env_chrome=("env", "chrome"), env_black=("env", "black", 1, .30)))
    c = Cv(a, "cratefront", 2 * CX, CZ, lambda h, w: flatc(h, w, PINE, .58), key="partscrate"); boards(c, 5)
    stencil(c, "CCR GEAR GARAGE", CX, .34, .070, maxw=.66); stencil(c, "PARTS DEPT", CX, .23, .040, maxw=.40)
    c.fill(c.rect(.08, .07, .30, .14, .004), "red", .46, .85); c.text("FRAGILE", .19, .105, .030, "white", .9, fnt="race", spacing=.08)
    stencil(c, "CCR-056", .62, .105, .030); c.done()
    c = Cv(a, "crateend", 2 * CY, CZ, lambda h, w: flatc(h, w, PINE, .58)); boards(c, 5, seed=2)
    for x in (.18, .37):
        c.fill(c.poly([(x, .40), (x - .045, .33), (x - .016, .33), (x - .016, .25), (x + .016, .25), (x + .016, .33), (x + .045, .33)]), "black", .12, .85)
    stencil(c, "THIS SIDE UP", CY, .17, .030, maxw=.44); stencil(c, "CCR", CY, .08, .045); c.done()
    c = Cv(a, "lid", 2 * CY, .80, lambda h, w: flatc(h, w, PINE, .56)); boards(c, 5, horiz=False, seed=3)
    for z in (.10, .70): c.fill(c.rect(-1, z - .03, 9, z + .03), PINE, .40)
    stencil(c, "CCR", CY, .48, .10, rot=0); stencil(c, "GEAR GARAGE", CY, .36, .040, maxw=.46); stencil(c, "HANDLE WITH CARE", CY, .27, .022, maxw=.46); c.done()
    c = Cv(a, "straw", 2 * CX - .05, 2 * CY - .05, lambda h, w: flatc(h, w, [(80, 60, 10), (150, 120, 40), (210, 180, 80), (236, 214, 130), (250, 240, 200)], .55))
    rng = np.random.default_rng(5)
    for _ in range(260):
        x, z, an, L = rng.uniform(0, c.W), rng.uniform(0, c.H), rng.uniform(0, math.pi), rng.uniform(.03, .08)
        c.fill(c.line([(x, z), (x + L * math.cos(an), z + L * math.sin(an))], .003), [(80, 60, 10), (150, 120, 40), (210, 180, 80), (236, 214, 130), (250, 240, 200)], rng.uniform(.35, .8))
    c.done()
    R_ = .14; c = Cv(a, "rotor", 2 * R_, 2 * R_, lambda h, w: flatc(h, w, "black", .1)); r = np.hypot(c.X - R_, c.Z - R_)
    c.fill(((r > .05) & (r < R_ - .002)).astype(np.float32), "steel", .55); c.fill((r < .05).astype(np.float32), "graphite", .35)
    for k in range(18): q = TAU * k / 18; rr = .08 + .03 * (k % 2); c.dark(c.disc(R_ + rr * math.cos(q), R_ + rr * math.sin(q), .0055), .2)
    for k in range(5): q = TAU * k / 5; c.dark(c.disc(R_ + .030 * math.cos(q), R_ + .030 * math.sin(q), .006), .2)
    c.done()
    c = Cv(a, "plugbox", .18, .12, lambda h, w: flatc(h, w, "red", .46)); c.fill(c.rect(-1, .085, 9, .10), "black", .12)
    c.logo(.09, .055, .10, .055, "print", mark="ccr", name="Plug box"); c.text("SPARK PLUGS  x8", .09, .016, .011, "white", .92, fnt="din", spacing=.15, maxw=.16); c.done()
    c = Cv(a, "filter", math.pi * .09, .10, lambda h, w: flatc(h, w, "red", .42))
    for k in range(18): x = k * c.W / 18; c.down(c.rect(x, .012, x + .004, .088), .55, .002)
    c.fill(c.rect(-1, -1, 9, .012), "black", .12); c.fill(c.rect(-1, .088, 9, 9), "black", .12); c.done()


def build(m):
    d = m.lod
    m.box((-CX, -CY, 0), (CX, CY, .025), "wood", skip="z")
    for s in (-1, 1):
        ys = (-CY, -CY + WT) if s < 0 else (CY - WT, CY)
        m.box((-CX, ys[0], 0), (CX, ys[1], CZ), "wood", regs=dict(y="cratefront") if s < 0 else dict(Y="cratefront"), skip="z")
        xs = (-CX, -CX + WT) if s < 0 else (CX - WT, CX)
        m.box((xs[0], -CY + WT, 0), (xs[1], CY - WT, CZ), "wood", regs=dict(x="crateend") if s < 0 else dict(X="crateend"), skip="zyY")
        for t in (-1, 1):                                                      # corner battens
            if d < 2: m.box((s * CX - (.035 if s > 0 else 0) - (0 if s > 0 else .006), t * CY - (.035 if t > 0 else 0) - (0 if t > 0 else .006), 0),
                            (s * CX + (.006 if s > 0 else .035), t * CY + (.006 if t > 0 else .035), CZ + .004), "darkwood", skip="z")
    quad(m, [(-CX + WT, -CY + WT, .40), (CX - WT, -CY + WT, .40), (CX - WT, CY - WT, .40), (-CX + WT, CY - WT, .40)], "straw", orient=UP)
    # the parts poking out of the straw
    with m.at(T(-.20, .02, .43) @ R(8, 'Z') @ R(-12, 'X')):
        cyl(m, (0, -.016, 0), (0, .016, 0), .14, m.q(16, 10, 8), "env_chrome", "rotor", "ab", up=Z)
    with m.at(T(.03, -.10, .40) @ R(-18, 'Z') @ R(10, 'X')): m.box((-.09, -.04, 0), (.09, .04, .12), "redpaint", regs=dict(y="plugbox", Y="plugbox"), skip="z")
    with m.at(T(.22, .08, .38)): wrap(m, [(.09, .14), (.09, .04)], m.q(12, 8, 6), "filter", per=m.q(12, 8, 6) // 2, turn=-90, angle=60); disk(m, (0, 0, .14), .09, m.q(12, 8, 6), "env_chrome", n=UP)
    if d < 2:
        n = m.q(30, 18); path = [(.02 + .065 * math.cos(TAU * 3 * i / n), .14 + .065 * math.sin(TAU * 3 * i / n), .36 + .22 * i / n) for i in range(n + 1)]
        m.tube(path, .011, 4, "redpaint", caps=False, angle=70)
    # the lid leaning on the end of the crate
    with m.at(T(.70, 0, 0) @ R(-31, 'Y')): m.box((0, -CY, 0), (WT, CY, .80), "wood", regs=dict(X="lid"), bevel=m.q(.004, 0, 0))
    m.col_box((-CX, -CY, 0), (CX, CY, CZ)); m.col_box((CX, -CY, 0), (.72, CY, .70))
