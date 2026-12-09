"""Premium Gold: a polished gold globe in bold raised panels, each with a fleur-de-lis, wearing a jewelled crown."""
from oshared import *
KEY, FOLDER, TITLE = "royalgold", "1_Royal_Gold", "Royal Gold"
NAME = dict(font="auto", metal_="gold", edge="1c0712", sep="star", lift=.24)
REP = 10
TEX = tex(rep=REP, turn=80)
EXTRA = dict(gloss=(128, 64))
BAKE = dict(sky=.60)


def crown_strip():
    """Four crown points to a picture: a jewel in a collar on each, a pearl in every dip and a pearled rim."""
    w, h = 128, 24; p = Pen(w, h, Q); g = Pen(w, h, Q); b = Pen(w, h, Q)
    for i in range(5):
        x = i * 32; g.dot(x, 9.5, 6.2, ry=5.4); p.dot(x, 9.5, 8.6, ry=7.4); b.dot(x + 16, 13.2, 3.4); p.line([(x - 16, 8), (x - 4, -1)], 1.5); p.line([(x + 16, 8), (x + 4, -1)], 1.5)
    p.poly([(0, 17.2), (w, 17.2), (w, 18.6), (0, 18.6)]); p.poly([(0, 23), (w, 23), (w, 24), (0, 24)])
    for i in range(12):
        p.dot((i + .5) * 128 / 12, 20.8, 4.3, ry=2.2)
    y = np.linspace(0, 1, h * Q)[:, None]; x = np.arange(w * Q) / (w * Q); ground = ramp(np.broadcast_to(.60 - .26 * y, (h * Q, w * Q)) + .16 * np.cos(x * TAU * 4)[None], "gold"); m, k, q = p.mask(), g.mask(), b.mask()
    out = over(ground, m, Q * 18, "gold", .10, 1.1, .24, .7, .06); out = over(out, q, Q * 18, "pearl", .14, 1.0, .34, .6, .05); L = .20 + .80 * studio(*normals(raised(k, 42, 3))) ** 1.2
    xr = ((np.arange(w * Q) + 16 * Q) // (32 * Q)) % 2; return mix(out, np.where((xr == 0)[None, :, None], ramp(L, "ruby"), ramp(L, "sapphire")), k)


def paint():
    w, h, px = .60, .80, 1600; f = Pen(w, h, px); c = w / 2
    P = [(c + .285, h), (c + .285, h - .20), (c + .255, h - .36), (c + .15, h - .50), (c + .06, h - .585), (c, h - .67)]               # ogee panel, joined to its neighbours
    for s in (1, -1):
        f.taper([(c + s * (x - c), y) for x, y in P], .026, .014, .026); f.taper([(c + s * (x - c) * .80, h - (h - y) * .84) for x, y in P], .009, .006, .010)
    f.dot(c, h - .685, .026); f.dot(0, h - .30, .026); f.leafshape(0, h - .34, -90, .20, .085); f.leafshape(0, h - .335, -50, .12, .05); f.leafshape(0, h - .335, -130, .12, .05)
    y = h - .235                                                                                                                       # fleur-de-lis
    f.leafshape(c, y + .085, -90, .30, .115)
    for s in (1, -1):
        f.taper([(c + s * .018, y + .07), (c + s * .035, y - .02), (c + s * .105, y - .085), (c + s * .165, y - .045), (c + s * .150, y + .015), (c + s * .115, y + .010)], .020, .022, .050)
        f.leafshape(c + s * .010, y + .085, 90 - s * 28, .080, .034)
    f.line([(c - .075, y + .078), (c + .075, y + .078)], .030); f.leafshape(c, y + .08, 90, .095, .040)
    for i in range(3):
        f.leafshape((i + .5) / 3 * w, -.02, 90, .13, .20)
    f.line([(0, .125), (w, .125)], .012)
    m = f.mask(); H, W = m.shape; v = np.linspace(0, 1, H)[:, None]; g = .56 + .20 * np.exp(-((v - .34) / .20) ** 2) - .22 * sstep(.55, .98, v) - .10 * sstep(.22, 0, v); ground = ramp(np.broadcast_to(g, (H, W)) + .035 * (noise(H, W, 40, 3, 2) - .5), "gold")
    t = trim(STRIPS, (128, 128), dict(metal=panorama(128, 40, "gold"), rail=beads(128, 26, 6, "gold", r=.34), band=enamel(128, 18, [(0, (8, 0, 8)), (.3, (44, 6, 36)), (.6, (96, 16, 74)), (1, (220, 120, 180))], .52), cap=crown_strip(), cord=rope(128, 20, 6)))
    return dict(body=down(over(ground, m, px, "gold", .015, 1.25, .22, .66), 128, 256), trim=t, spark=spark((1, .93, .74)), gloss=gloss(warm=(1, .99, .94), dark=(.14, .06, .01), horizon=.34))


def build(m):
    s, top, low = globe(m, REP); m.band(GR, s, top, low); m.name_ring(.990, seg=20)
    n = m.q(16, 16, 8); z = .910                                                                                # royal crown: eight points, velvet, four beaded arches, an orb
    cr = lambda r, zz, a, j: (r + (.02 if j == 0 and round(a / (math.tau / 16)) % 2 == 0 else 0), zz + ((.085 if round(a / (math.tau / 16)) % 2 == 0 else -.040) if j == 0 else 0))
    m.lathe([(.350, z + .215), (.272, z)], n, "trim", lambda a, g, j: m.strip("cap", a * 2, .01 + .98 * g), wob=cr if m.lod < 2 else None, angle=80, ao=False)
    m.lathe([(0, z + .335), (.225, z + .27), (.285, z + .10)] if m.lod == 0 else [(0, z + .335), (.285, z + .10)], m.q(8, 6, 4), "trim", lambda a, g, j: m.strip("band", a * 2, .18 + .50 * g), angle=90, ao=False)
    if m.lod < 2:
        from omesh import R
        for k in range(4):
            with m.at(R(90 * k + 45)):
                P = [(-.360, .24), (-.330, .375), (-.165, .425), (0, .37)]; P = P if m.lod == 0 else [P[0], P[1], P[3]]; w = .030; V = [(x, y, z + zz) for y, zz in P for x in (-w, w)]
                m.add(V, [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(len(P) - 1)], [tuple(m.strip("rail", u, g) for u, g in ((i * .32, 0), (i * .32, 1), (i * .32 + .32, 1), (i * .32 + .32, 0))) for i in range(len(P) - 1)], "trim", orient=(0, -.5, 1), angle=90, ao=False)
        m.lathe([(0, z + .50), (.072, z + .435), (0, z + .37)], m.q(6, 4), "trim", env="metal", angle=100, ao=False); m.ring((0, 0, z + .545), .062, .017, m.q(7, 5), 3)
    m.cord(z + .60, .74)
    m.lathe([(.19, -.925), (.085, -.985), (.12, -1.05), (0, -1.20)] if m.lod == 0 else [(.19, -.925), (0, -1.18)], m.q(6, 5, 4), "trim", env="metal", angle=75)
    m.sparkles(places(8, 5), tints=((1, .95, .82), (1, 1, 1)))
    m.hull_rings([(.30, 1.35), (1.0, .4), (1.0, -.4), (0, -1.20)])
