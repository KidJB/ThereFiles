"""Emerald Green: one great step-cut emerald under six gold ribs, with small emeralds and a long drop swinging below."""
from oshared import *
KEY, FOLDER, TITLE = "emerald", "2_Emerald_Court", "Emerald Court"
NAME = dict(font="auto", metal_="gold", edge="031a0c", sep="gem", lift=.24)
TEX = tex(body=(256, 128), body_kw=dict(over="edges", anim=scroll(20, left=False)))
EXTRA = dict(edges=(128, 64))
BAKE = dict(sky=.52, strength=.7, shade=dict(body=(1.3, .92, 1.1)))
UP = [(.22, .935), (.50, .825), (.735, .620), (.880, .384)]; N = 12


def rib(w, h):
    """A gold rib: rounded, with a beaded line down the middle."""
    p = Pen(w, h, Q)
    for i in range(12):
        p.dot((i + .5) * w / 12, h / 2, h * .17)
    W, H = w * Q, h * Q; v = np.linspace(-1, 1, H, dtype=np.float32)[:, None]; n = np.clip(-v * .9, -.95, .95); L = np.broadcast_to(studio(np.zeros_like(n), n * np.where(np.abs(v) > .62, 1, .25), np.sqrt(1 - (n * np.where(np.abs(v) > .62, 1, .25)) ** 2)) + .12, (H, W)) - .30 * np.exp(-((np.abs(v) - .60) / .06) ** 2)
    return over(ramp(L, "gold"), p.mask(), Q * 18, "gold", .13, 1.0, .25, .5, .06)


def paint():
    b = refraction(256, 128, "emerald", 23, 26, tall=2.1, dark=.26, bright=.66, flash=.05, lines=.35); b = np.clip(b * np.array([.92, 1.04, .98]), 0, 1)
    t = trim(STRIPS, (128, 128), dict(metal=panorama(128, 40, "gold"), rail=beads(128, 26, 6, "gold", r=.34), band=rib(128, 18), cap=flutes(128, 24, 8), cord=rope(128, 20, 6)))
    return dict(body=b, trim=t, spark=spark((.84, 1, .88)), edges=frame_over(edge=(.80, 1, .88), deep=(0, .07, .035), sheen=.30, shade=.42, line=.045))


def drop(m, r, h, n, z, k=0):
    """A faceted drop: short crown above, long point below."""
    a = [(r * math.sin(math.tau * (i + .5) / n), -r * math.cos(math.tau * (i + .5) / n), z - h * .34) for i in range(n)]
    for i in range(n):
        A, B = a[i], a[(i + 1) % n]; c = (A[0] + B[0], A[1] + B[1]); u = .13 * i + .07 * k
        for P, o in (([A, B, (0, 0, z)], .4), ([B, A, (0, 0, z - h)], -.2)):
            m.add(P, [(0, 1, 2)], [((u, .30), (u + .16, .30), (u + .08, .62))], "body", [((.512, .012), (.988, .012), (.75, .976))], flat=True, orient=(c[0], c[1], o * r), tint=1.0 if o > 0 else .9, ao=False)


def gem_globe(m, tint_band, n=N, prof=UP, seed=4, sc=.75):
    import random
    rnd = random.Random(seed); ring = lambda t, i: (t[0] * math.sin(math.tau * (i + .5) / n), -t[0] * math.cos(math.tau * (i + .5) / n), t[1]); k = 0; up = prof if m.lod == 0 else [prof[0], prof[2], prof[3]] if m.lod == 1 else [prof[0], prof[3]]
    T_ = up + ([(GR + .012, 0)] if m.lod < 2 else []) + [(r, -z) for r, z in up[::-1]]
    for a, b in zip(T_, T_[1:]):
        for i in range(n):
            k += 1; bandz = abs(a[1] + b[1]) < .45; m.facet([ring(b, i), ring(b, i + 1), ring(a, i + 1), ring(a, i)], k, sc, tint=rnd.uniform(.78, 1.0) * (tint_band if bandz else 1))


def build(m):
    from omesh import T, R
    RL = lambda z, r, h, n, rep, depth: m.rail(z, r, h, n, rep, depth=depth) if m.lod != 1 else m.lathe([(r - .01, z + h), (r, z - h)] if z > 0 else [(r, z + h), (r - .01, z - h)], n, 'trim', lambda a, g, j: m.strip('rail', a * rep, g))
    gem_globe(m, .42); s = m.q(20, 14, 10); R0 = GR + .012
    RL(.362, math.sqrt(R0 ** 2 - .362 ** 2) + .050, .040, s, 8, depth=.050); RL(-.362, math.sqrt(R0 ** 2 - .362 ** 2) + .050, .040, s, 8, depth=.050); m.name_ring(.998, seg=20)
    for j in range(0, 6, m.q(1, 1, 2)):                                                                                         # ribs along every other edge of the stone
        a = math.tau * (2 * j + .5) / N; d, t = (math.sin(a), -math.cos(a)), (math.cos(a), math.sin(a))
        for sg in (1, -1):
            pts = [(r + .012, z * sg) for r, z in (UP if m.lod == 0 else [UP[0], UP[2], UP[3]] if m.lod == 1 else [UP[0], UP[3]])]; V, F, U, L = [], [], [], [0]
            for p, q in zip(pts, pts[1:]):
                L.append(L[-1] + math.hypot(q[0] - p[0], q[1] - p[1]))
            for r, z in pts:
                w = .020 + .020 * r; V += [(d[0] * r - t[0] * w, d[1] * r - t[1] * w, z), (d[0] * (r + .022), d[1] * (r + .022), z + .012 * sg), (d[0] * r + t[0] * w, d[1] * r + t[1] * w, z)] if m.lod == 0 and sg > 0 else [(d[0] * r - t[0] * w, d[1] * r - t[1] * w, z), (d[0] * r + t[0] * w, d[1] * r + t[1] * w, z)]
            c = 3 if m.lod == 0 and sg > 0 else 2
            for i in range(len(pts) - 1):
                for e in range(c - 1):
                    F.append((c * i + e, c * (i + 1) + e, c * (i + 1) + e + 1, c * i + e + 1)); f = lambda q, g: m.strip("band", L[q] * 1.3, g); g0, g1 = e / (c - 1), (e + 1) / (c - 1); U.append((f(i, g0), f(i + 1, g0), f(i + 1, g1), f(i, g1)))
            m.add(V, F, U, "trim", orient=(d[0], d[1], .4 * sg), angle=95, ao=False)
    if m.lod == 0:
        for j in range(6):
            with m.at(R(60 * j + 15) @ T(0, -.905, 0)):
                drop(m, .056, .23, 3, -.405, j)
    z = m.cap(.915, .235, .12); m.cord(z)
    m.lathe([(.235, -.915), (.085, -1.0), (.105, -1.045), (.05, -1.075)] if m.lod == 0 else [(.235, -.915), (.05, -1.075)], m.q(8, 5, 4), "trim", env="metal", angle=75)
    drop(m, .115, .46, m.q(6, 4, 3), -1.05, 3)
    m.sparkles(places(8, 9), tints=((.85, 1, .88), (1, 1, 1))); m.hull_rings([(.25, 1.1), (1.0, .4), (1.0, -.4), (0, -1.51)])
