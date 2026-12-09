"""Diamond and Crystal: a great round brilliant, cut like the real stone, with the name running round its girdle between rows of pave diamonds."""
from oshared import *
from editions.emerald import drop
KEY, FOLDER, TITLE = "diamond", "4_Diamond_Dynasty", "Diamond Dynasty"
NAME = dict(font="auto", metal_="platinum", edge="05060c", sep="gem", lift=.30)
TEX = tex(body=(256, 128), body_kw=dict(over="edges", anim=scroll(18, left=False)))
EXTRA = dict(edges=(128, 64))
BAKE = dict(sky=.66, strength=.5, shade=dict(body=(1.15, 1.0, .85), trim=(1.06, 1.0, .9)))


def pave(w, h):
    p, g = Pen(w, h, Q), Pen(w, h, Q); n = 6; c = w / n
    for i in range(n):
        x = (i + .5) * c; p.dot(x, h / 2, 8.6)
        for k in (-1, 1):
            g.dot(x + c / 2, h / 2 + k * 6.0, 2.2)
    g.poly([(0, 0), (w, 0), (w, 3), (0, 3)]); g.poly([(0, h - 3), (w, h - 3), (w, h), (0, h)]); m = p.mask(); yy, xx = np.mgrid[0:h * Q, 0:w * Q].astype(np.float32); cx = (xx / Q) % c - c / 2; cy = yy / Q - h / 2; a = np.arctan2(cy, cx); r = np.hypot(cx, cy) / 8.6
    L = .60 + .26 * np.sign(np.sin(a * 4 + .4)) * (r > .46) - .12 * (cy > 0) + .32 * (r < .46) * (cy < 2) - .10 * (r < .46) * (cy > 2) - .25 * sstep(.88, 1, r); out = mix(np.broadcast_to(rgb("454a5c"), m.shape + (3,)) * (1 - .4 * drop_(m))[..., None], ramp(L, "diamond"), m)
    k = g.mask(); return mix(out, metal(k, 14, "platinum", 2, lift=.2), k)


def drop_(m):
    import opaint
    return opaint.drop(m, 0, 5, 5)


def paint():
    b = refraction(256, 128, "diamond", 11, 40, fire=.48, tall=1.2, dark=.24, bright=.84, flash=.22, lines=.3)
    t = trim(STRIPS, (128, 128), dict(metal=panorama(128, 40, "platinum"), rail=pave(128, 26), band=enamel(128, 18, [(0, (4, 4, 10)), (.3, (18, 20, 36)), (.6, (44, 50, 82)), (1, (170, 180, 220))], .46), cap=flutes(128, 24, 8, "platinum"), cord=rope(128, 20, 6, "platinum")))
    return dict(body=b, trim=t, spark=spark((.93, .97, 1)), edges=frame_over(edge=(1, 1, 1), deep=(.08, .14, .30), sheen=.40, shade=.30, line=.052))


def build(m):
    import random
    rnd = random.Random(8); k = 0; P = lambda r, i, z: (r * math.sin(math.tau * i / 8), -r * math.cos(math.tau * i / 8), z); G, zt, zc = .884, .835, -1.50

    def f(*p):
        nonlocal k
        k += 1; m.facet(list(p), k, .60, tint=rnd.uniform(.80, 1.0))
    for i in range(8):
        if m.lod == 0:                                                           # crown: star, kite, two upper halves; pavilion: two lower halves, two to the main, as a jeweller cuts it
            a, b = P(.53, i, zt), P(.53, i + 1, zt); s0, s1 = P(.735, i - .5, .665), P(.735, i + .5, .665); g0, gm, g1 = P(G, i, .375), P(G, i + .5, .375), P(G, i + 1, .375)
            f(a, b, s1); f(g0, s1, a, s0); f(g0, gm, s1); f(gm, g1, s1); h0, hm, h1 = P(G, i, -.375), P(G, i + .5, -.375), P(G, i + 1, -.375); q0, q1, d = P(.50, i, -.86), P(.50, i + 1, -.86), P(.235, i + .5, -1.165)
            f(h0, hm, q0); f(hm, h1, q1); f(d, q1, hm, q0); f(q0, d, P(.235, i - .5, -1.165)); f(d, P(.235, i - .5, -1.165), (0, 0, zc))
            f(P(.53, i, zt), P(.53, i + 1, zt), (0, 0, zt + .012))
        else:
            f(P(G, i, .375), P(G, i + 1, .375), P(.53, i + 1, zt), P(.53, i, zt)); f(P(G, i, -.375), P(G, i + 1, -.375), (0, 0, zc))
            if i % 2 == 0:
                f(P(.53, i, zt), P(.53, i + 2, zt), (0, 0, zt + .012))
    sg = m.q(24, 16, 12); m.band(GR, sg, (.845, .372), (.845, -.372), out=.050); m.name_ring(.992, seg=24)
    z = m.cap(zt - .005, .225, .115, ring=False)
    if m.lod < 2:
        m.ring((0, 0, z - .050), .075, .019, m.q(9, 6), 3); m.ring((0, 0, z + .065), .060, .017, m.q(8, 5), 3, axis='X')
    m.cord(z + .12, .74)
    m.sparkles(places(16, 21, size=(.24, .48)), tints=((.95, .98, 1), (1, 1, 1), (.86, .93, 1))); m.hull_rings([(.53, .85), (1.0, .4), (1.0, -.4), (0, zc)])
