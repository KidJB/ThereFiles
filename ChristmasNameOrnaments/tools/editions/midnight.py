"""Luxury Metallic: a black lacquer egg under a gold trellis set with pearls, stepped deco cap and a gold tassel."""
from oshared import *
KEY, FOLDER, TITLE = "midnight", "5_Midnight_Luxe", "Midnight Luxe"
NAME = dict(font="roman", metal_="gold", edge="000000", sep="deco", lift=.28, glow="c8660a")
REP = 12
TEX = tex(rep=REP, turn=96)
EXTRA = dict(gloss=(128, 64))
BAKE = dict(sky=.66)


def paint():
    w, h, px = .50, 1.0, 1600; f, g = Pen(w, h, px), Pen(w, h, px); c = w / 2; rows = 3; dy = h / rows
    for j in range(-1, rows + 1):                                                                                # ogee trellis: two curves that touch and part
        for s in (1, -1):
            P = [(c + s * c * math.cos(math.pi * t / 1.0) , (j + t) * dy) for t in np.linspace(0, 1, 30)]; f.line(P, .017)
    for j in range(rows + 1):
        for x, y in ((0, j * dy), (c, j * dy)):
            f.dot(x, y, .046); g.dot(x, y, .031)
    for j in range(rows):
        for x in (0, c):
            y = (j + .5) * dy; f.poly(star_pts(x if 0 else x, y, 0.001))
        for x in (c / 2, 3 * c / 2):
            pass
        y = (j + .5) * dy
        for x in (c / 2 - c / 2, c):
            f.poly(star_pts(x, y, .060, 4, .30)); f.dot(x, y, .016)
    m, k = f.mask(), g.mask(); H, W = m.shape; yv = np.linspace(0, 1, H)[:, None]; base = ramp(np.broadcast_to(.22 + .10 * np.cos(yv * 5), (H, W)), "onyx"); body = over(base, m, px, "gold", .012, 1.2, .24, .6)
    d = np.clip(inside(k) / (.031 * px), 0, 1); L = .50 + .5 * studio(*normals(raised(k, .030 * px, 1.5, .9))) + .16 * (d > .5); body = mix(body, ramp(L, "pearl"), k)
    W_ = 128; p = Pen(W_, 26, Q)
    for i in range(5):
        x = i * 25.6; p.line([(x + 2, 19), (x + 2, 7.5), (x + 20, 7.5), (x + 20, 15.5), (x + 9, 15.5), (x + 9, 11.6), (x + 14, 11.6)], 2.6); p.line([(x + 2, 19.2), (x + 27, 19.2)], 2.6)
    p.poly([(0, 0), (W_, 0), (W_, 3.4), (0, 3.4)]); p.poly([(0, 22.6), (W_, 22.6), (W_, 26), (0, 26)]); kk = p.mask(); key = over(np.broadcast_to(rgb("0c0806"), kk.shape + (3,)).copy(), kk, 60 * Q, "gold", .022, 1.0, .26, .3)
    x = np.arange(W_ * Q) / (W_ * Q); yy = np.linspace(0, 1, 24 * Q)[:, None]; tas = ramp(.60 + .20 * np.sin(x * TAU * 16)[None] + .08 * np.sin(x * TAU * 7 + 1)[None] - .22 * yy, "gold"); col = flutes(W_, 24, 6); tas = np.where(yy[..., None] < .26, cv2.resize(col[: 7 * Q], (W_ * Q, 24 * Q)), tas)
    t = trim(STRIPS, (128, 128), dict(metal=panorama(W_, 40, "gold", 1.1), rail=key, band=enamel(W_, 18, [(0, (0, 0, 2)), (.3, (10, 9, 16)), (.6, (30, 27, 44)), (1, (150, 140, 190))], .40), cap=tas, cord=rope(W_, 20, 6)))
    return dict(body=down(body, 128, 256), trim=t, spark=spark((1, .92, .70)), gloss=gloss(power=.92, warm=(.94, .95, 1), dark=(0, 0, 0), horizon=.10, low=(1, .74, .40)))


def build(m):
    up = [(.20, 1.21), (.455, 1.075), (.685, .84), (.805, .625), (.874, .384)]; low = [(.874, -.384), (.77, -.63), (.58, -.825), (.34, -.965), (.14, -1.03)]
    if m.lod:
        up, low = [up[0], up[2], up[4]], [low[0], low[2], low[4]]
    s, a, b = globe(m, REP, up=up, low=low); m.band(GR, s, a, b); m.name_ring(.990, seg=20)
    st = [(0, 1.44), (.100, 1.40), (.115, 1.335), (.185, 1.315), (.250, 1.255), (.255, 1.18)] if m.lod == 0 else [(0, 1.43), (.10, 1.40), (.25, 1.18)]
    m.lathe(st, m.q(8, 6, 4), "trim", env="metal", angle=48)
    if m.lod < 2:
        m.ring((0, 0, 1.485), .070, .018, m.q(7, 5), 3)
    m.cord(1.54, .72)
    m.lathe([(.16, -1.015), (.06, -1.13)], m.q(8, 5, 4), "trim", env="metal", angle=75)
    m.lathe([(.05, -1.115), (.105, -1.19), (.145, -1.60)] if m.lod < 2 else [(.06, -1.115), (.145, -1.60)], m.q(8, 6, 4), "trim", lambda a, g, j: m.strip("cap", a * 2, g), angle=85, ao=False)
    m.sparkles(places(8, 31), tints=((1, .92, .72), (1, 1, 1))); m.hull_rings([(.16, 1.4), (1.0, .42), (1.0, -.42), (0, -1.60)])
