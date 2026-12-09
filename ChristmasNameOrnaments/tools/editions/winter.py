"""Frosted Winter: an ice-blue frosted globe with silver snowflakes, snow lying on its cap and icicles hanging from the band."""
from oshared import *
KEY, FOLDER, TITLE = "winter", "6_Winter_Wonderland", "Winter Wonderland"
NAME = dict(font="auto", metal_="silver", edge="04133a", sep="flake", lift=.26)
REP = 7
ST = dict(metal=(0, 36), rail=(36, 60), band=(60, 76), cap=(76, 96), snow=(96, 110), cord=(110, 128))
TEX = tex(rep=REP, turn=84, strips=ST)
EXTRA = dict(gloss=(128, 64))
BAKE = dict(sky=.58, shade=dict(body=(1.22, 1.04, .88), trim=(1.12, 1.0, .88)))


def snow_rail(w, h):
    """Silver beads with snow lying along the top."""
    a = beads(w, h, 6, "silver", r=.36); p = Pen(w, h, Q); r = np.random.default_rng(4); P = [(0, -1)]; d = [r.uniform(.18, .52) * h for _ in range(12)]; n = 96
    for i in range(n + 1):
        x = i / n * w; t = i / n * 12; k = int(t) % 12; f = t - int(t); f = f * f * (3 - 2 * f); P.append((x, d[k] * (1 - f) + d[(k + 1) % 12] * f))
    p.poly(P + [(w, -1)]); m = p.mask(); return over(a, m, Q * 20, "ice", .13, .9, .42, .6, .05)


def paint():
    w, h, px = .66, .90, 1500; f = Pen(w, h, px)
    flake(f, .20, h - .225, .185, .021, 1); flake(f, .53, h - .300, .120, .017, 0, -60); flake(f, .50, h - .080, .060, .012, 2); flake(f, .33, h - .500, .085, .013, 3); flake(f, .06, h - .520, .070, .012, 0, -60); flake(f, .56, h - .610, .065, .012, 2)
    r = np.random.default_rng(2)
    for i in range(26):
        x, y = r.uniform(0, w), r.uniform(.12, h - .03)
        if f.mask()[int(y * px) - 12:int(y * px) + 12, max(0, int(x * px) - 12):int(x * px) + 12].max() < .1:
            f.dot(x, y, r.uniform(.006, .012))
    m = f.mask(); H, W = m.shape; v = np.linspace(0, 1, H)[:, None]; n1, n2 = noise(H, W, 5, 3, 5), noise(H, W, 46, 9, 3)
    L = .44 + .18 * (n1 - .5) + .10 * (n2 - .5); fr = sstep(.62, 1.04, v + .34 * (n1 - .5) + .16 * (n2 - .5)); tp = sstep(.34, .02, v + .20 * (n1 - .5)); g = ramp(L, "ice") * rgb("d4ecff"); g = mix(g, ramp(.80 + .30 * (n2 - .5), "ice"), np.clip(.80 * fr + .85 * tp, 0, 1))          # frost creeping in from both ends
    q = (r.random((H // 4, W // 4)) > .985) * r.random((H // 4, W // 4)); g = np.clip(g + cv2.resize(q.astype(np.float32), (W, H))[..., None] * .5, 0, 1); body = over(g, m, px, "silver", .009, 1.1, .34, .55, .008)
    y = np.linspace(0, 1, 14 * Q, dtype=np.float32)[:, None]; x = (np.arange(128 * Q, dtype=np.float32) / (128 * Q))[None]; snow = ramp(1.0 - .42 * y ** 1.6 + .05 * np.cos(x * TAU * 5) + .04 * (noise(14 * Q, 128 * Q, 40, 5, 2) - .5), "ice")
    t = trim(ST, (128, 128), dict(metal=panorama(128, 36, "silver"), rail=snow_rail(128, 24), band=enamel(128, 16, [(0, (2, 6, 26)), (.3, (8, 26, 78)), (.6, (24, 64, 146)), (1, (150, 200, 250))], .50), cap=flutes(128, 20, 8, "silver"), snow=snow, cord=rope(128, 18, 6, "silver")))
    return dict(body=down(body, 128, 256), trim=t, spark=spark((.88, .96, 1)), gloss=gloss(power=.72, warm=(.97, .99, 1), low=(.70, .86, 1), dark=(.04, .14, .34), horizon=.22, frost=.55))


def build(m):
    from omesh import R, T
    import random
    from omesh import arc; e = math.degrees(math.acos(.384 / GR)); s, a, b = globe(m, REP, up=arc(GR, 22, e, 3) if m.lod == 0 else None); m.band(GR, s, a, b, rep=6); m.name_ring(.990, seg=20); sn = lambda u, g: m.strip("snow", u, g); rnd = random.Random(5)
    z = m.cap(.915, .205, .13, seg=8)
    if m.lod < 2:                                                                                            # snow heaped round the foot of the cap
        n = m.q(12, 8); d = [rnd.uniform(.0, .085) for _ in range(n)]
        m.lathe([(.205, .995), (.300, .960), (.385, .868)] if m.lod == 0 else [(.205, .995), (.385, .868)], n, "trim", lambda a, g, j: sn(a * 2, g), wob=lambda r, zz, a, j: (r, zz) if j == 0 else (r + d[round(a / math.tau * n) % n] * (1 if j == 2 or m.lod else .4), zz - d[round(a / math.tau * n) % n] * (.62 if j == 2 or m.lod else .1)), angle=110, ao=False)
    m.cord(z)
    if m.lod < 2:                                                                                            # icicles under the band
        N = m.q(16, 6)
        for j in range(N):
            L = (.34, .17, .26, .13)[j % 4] * rnd.uniform(.85, 1.15); r = .030 + .045 * L
            with m.at(R(360 / N * j + rnd.uniform(-5, 5)) @ T(0, -.905, -.368)):
                V = [(-r, .5 * r, 0), (r, .5 * r, 0), (0, -r, 0), (0, 0, -L)]; m.add(V[:1] + V[2:], [(0, 1, 2)], [(sn(.1 * j, 0), sn(.1 * j + .05, .05), sn(.1 * j, .60))], "trim", orient=(-1, -1, 0), flat=True, ao=False, light=False); m.add(V[1:], [(1, 0, 2)], [(sn(.1 * j + .3, .2), sn(.1 * j + .35, .6), sn(.1 * j + .3, 1))], "trim", orient=(1, -1, 0), flat=True, ao=False, light=False, tint=(.62, .80, .96))
    m.lathe([(.215, -.915), (.10, -1.00)], m.q(8, 5, 4), "trim", env="metal", angle=75)
    for x, y, r, L in [(0, 0, .085, .56), (.07, .02, .045, .30), (-.06, -.03, .050, .36), (.0, .07, .04, .24)][:m.q(4, 2, 1)]:          # a cluster of ice below
        k = m.q(5, 4, 3); V = [(x + r * math.cos(math.tau * i / k), y + r * math.sin(math.tau * i / k), -.985) for i in range(k)] + [(x * 1.5, y * 1.5, -.985 - L)]
        m.add(V, [(i, (i + 1) % k, k) for i in range(k)], [(sn(i * .13, .05 + .12 * (i % 3)), sn(i * .13 + .05, .05 + .12 * (i % 3)), sn(i * .13, .80)) for i in range(k)], "trim", orient="out", flat=True, ao=False)
    m.sparkles(places(8, 14), tints=((.88, .96, 1), (1, 1, 1))); m.hull_rings([(.25, 1.1), (1.0, .4), (1.0, -.4), (0, -1.54)])
