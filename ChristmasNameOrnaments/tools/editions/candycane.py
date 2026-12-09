"""Candy Cane Christmas: a giant wrapped peppermint with gold pinstripes, pleated wrapper above and below, and a candy-cane hook."""
from oshared import *
KEY, FOLDER, TITLE = "candycane", "7_Candy_Cane_Christmas", "Candy Cane Christmas"
NAME = dict(font="auto", metal_="gold", edge="5a0410", sep="candy", lift=.20, face="candyred", rim=.016)
REP = 5
TEX = tex(rep=REP, turn=60)
EXTRA = dict(gloss=(128, 64))
BAKE = dict(sky=.72, shade=dict(body=(.82, .98, 1.04), trim=(.82, 1.10, 1.22)))


def stripes(w, h, n, lean, gold=.10, curve=0.0, round_=.35):
    """Red and white with a gold pinstripe at every change; n pairs across, leaning by `lean` pairs from top to bottom."""
    W, H = w, h; y, x = np.mgrid[0:H, 0:W].astype(np.float32); v = (y + .5) / H; p = ((x + .5) / W * n + lean * (v + curve * v * v)) % 1; d = np.minimum(np.abs((p + .25) % .5 - .25), 1); red = p < .5
    e = np.abs(np.where(red, p - .25, p - .75)) * 4; lum = 1 - round_ * e ** 3; a = np.where(red[..., None], ramp(.20 + .40 * lum, "candyred"), ramp(.40 + .52 * lum, [(0, (150, 96, 90)), (.5, (236, 214, 206)), (.8, (255, 248, 242)), (1, (255, 255, 255))]))
    if gold:
        t = np.clip(d / (gold * .5), 0, 1); L = .42 + .58 * np.cos(np.clip(np.where(p < .25, p, np.where(p < .75, p - .5, p - 1)) / (gold * .5), -1, 1) * 1.3 - .5); a = mix(a * (1 - .45 * np.exp(-np.clip(d - gold * .5, 0, 1) / .018))[..., None], ramp(L, "gold"), (t < 1).astype(np.float32))
    return a


def wrapper(w, h):
    """Pleated wrapper: striped foil with a gold edge and soft folds."""
    W, H = w * Q, h * Q; a = stripes(W, H, 4, 0, .12, 0, .5); x = (np.arange(W) + .5) / W; v = np.linspace(0, 1, H)[:, None]; a = a * ((1 - .22 * (.5 + .5 * np.cos(x * TAU * 16)))[None, :] * (.80 + .20 * sstep(1, .5, v)))[..., None] ** np.array([.7, 1.1, 1.25])
    k = (v < .13).astype(np.float32) * np.ones((1, W)); t = np.clip(v / .13, 0, 1) * 2 - 1; g = ramp(np.broadcast_to(.62 + .34 * np.cos(t * 1.4 + .5), (H, W)) - .12 * np.cos(x * TAU * 16)[None], "gold"); return mix(a, g, k).astype(np.float32)


def paint():
    b = stripes(768, 1536, 1, .85, .085, .25, .42); H, W = b.shape[:2]; b = np.clip(b + (noise(H, W, 60, 3, 2) - .5)[..., None] * .035, 0, 1)
    yy = np.linspace(-1, 1, 20 * Q)[:, None]; cord = stripes(128 * Q, 20 * Q, 4, .9, .0, 0, .3) * (.60 + .46 * np.sqrt(np.clip(1 - (yy + .25) ** 2 * .62, 0, 1)))[..., None]; cord = np.clip(cord + .5 * np.exp(-((yy + .42) / .12) ** 2)[..., None], 0, 1)
    t = trim(STRIPS, (128, 128), dict(metal=panorama(128, 40, "gold"), rail=rope(128, 26, 7, "gold", .26), band=enamel(128, 18, [(0, (96, 60, 44)), (.3, (196, 160, 132)), (.55, (250, 236, 214)), (1, (255, 254, 248))], .66), cap=wrapper(128, 24), cord=cord.astype(np.float32)))
    return dict(body=down(b, 128, 256), trim=t, spark=spark((1, .95, .84)), gloss=gloss(power=1.0, dark=(.16, 0, .02), horizon=.24, low=(1, .86, .78)))


def build(m):
    s, a, b = globe(m, REP, a0=11, a1=169, seg=(18, 12, 10)); m.band(GR, s, a, b); m.name_ring(.990, seg=20); n = m.q(14, 10, 6); U = lambda a, g, j: m.strip("cap", a * 2, .02 + .96 * g)
    for sg in (1, -1):                                                                                       # the twisted ends of the wrapper
        pr = [(.385, 1.290), (.215, 1.150), (.092, 1.035), (.245, .918)] if m.lod == 0 else [(.385, 1.290), (.092, 1.035), (.245, .918)] if m.lod == 1 else [(.385, 1.290), (.11, .93)]; od = lambda a: round(a / math.tau * n) % 2; nk = max(1, len(pr) - 2)
        w = lambda r, z, a, j: (r * ((1.10 if od(a) else .84) if j == 0 else (1.08 if od(a) else .90) if j < nk else 1.0 if j == nk else (1.10 if od(a) else .92)), sg * (z + ((.034 if od(a) else -.022) if j == 0 else 0)))
        g_ = [0, .42, .80, 1.0] if m.lod == 0 else [0, .80, 1.0] if m.lod == 1 else [0, 1]
        m.lathe(pr, n, "trim", lambda a, g, j: m.strip("cap", a * 2, .02 + .96 * g_[j]), wob=w, angle=50, ao=False, light=False, tint=lambda p, sg=sg: (1.0 if sg > 0 else .86) * (1 - .24 * math.exp(-((abs(p.z) - 1.035) / .055) ** 2)))
        if m.lod < 2:
            m.lathe([(.118, sg * 1.035 + .034), (.118, sg * 1.035 - .034)], m.q(8, 5), "trim", lambda a, g, j: m.strip("rail", a, g), angle=100, ao=False)
    P = [(.0, 1.05), (.0, 1.30), (.0, 1.56), (.025, 1.74), (.115, 1.875), (.25, 1.905), (.365, 1.825), (.395, 1.69)]; P = P if m.lod == 0 else [P[0], P[2], P[3], P[5], P[7]] if m.lod == 1 else [P[0], P[2], P[5], P[7]]          # candy-cane hook
    m.tube([(x - .0, 0, z) for x, z in P], .044, m.q(4, 4, 3), "trim", uv=lambda t, v: m.strip("cord", t * 1.9, abs(v * 2 - 1)), up=(0, 1, 0), angle=100, ao=False)
    x, z = P[-1]
    if m.lod == 0:
        m.add([(x + .044 * math.cos(math.tau * i / 4), .044 * math.sin(math.tau * i / 4), z) for i in range(4)] + [(x + .004, 0, z - .03)], [(i, (i + 1) % 4, 4) for i in range(4)], [tuple(m.strip("cord", .2, .5) for _ in range(3))] * 4, "trim", orient=(0, 0, -1), angle=100, ao=False, tint=.8)
    m.sparkles(places(6, 17), tints=((1, .96, .86), (1, 1, 1))); m.hull_rings([(.36, 1.27), (1.0, .4), (1.0, -.4), (.36, -1.27)])
