"""Special Limited Edition: a chunky many-pointed jewelled star with the name on a belt of midnight enamel. The enamel of its
faces slowly changes from gold to emerald, ruby and sapphire and back, while the gold edges stay."""
from oshared import *
KEY, FOLDER, TITLE = "northstar", "8_North_Star_Limited", "North Star"
NAME = dict(font="auto", metal_="gold", edge="020614", sep="star", lift=.26)
TEX = tex(body=(128, 256), body_kw=dict(over="edges", anim=frames(4, 4, 1.6)))
EXTRA = dict(edges=(128, 64))
BAKE = dict(sky=.74, strength=.5, shade=dict(body=(.92, .97, 1.0)))


def paint():
    w, h, q = 32, 64, 8; W, H = w * q, h * q; y, x = np.mgrid[0:H, 0:W].astype(np.float32); u, v = (x + .5) / W, 1 - (y + .5) / H; s = (u - .5) / np.maximum(.06, 1.04 - v)                 # one face of a ray: base below, point above
    L = .50 + .20 * v + np.where(s < 0, .13, -.13) * sstep(0, .03, np.abs(s)) + .10 * np.cos(v * 7.5 + s * 5) - .16 * sstep(.25, 0, v); ap = v < .16 + .9 * np.abs(s) * 0; L = np.where(v < .30 - .60 * np.abs(s), .34 + .5 * v + .10 * (s > 0), L); out = np.zeros((256, 128, 3), np.float32)
    C = [ramp(L + k, n) for n, k in (("gold", .02), ("emerald", .04), ("ruby", .04), ("sapphire", .06))]
    for i in range(16):
        at = (-1, -1, .24, .60)[i % 4]; b = at + .10 * np.abs(s); f = mix(C[i // 4], C[(i // 4 + 1) % 4], sstep(.012, -.012, v - b))                          # the next colour climbs each ray behind a line of light
        f = np.clip(f + np.exp(-((v - b) / .035) ** 2)[..., None] * rgb('ffe2a0') * .85, 0, 1) if at > 0 else f; out[i // 4 * 64:i // 4 * 64 + 64, i % 4 * 32:i % 4 * 32 + 32] = down(f, w, h)
    t = trim(STRIPS, (128, 128), dict(metal=panorama(128, 40, "gold"), rail=beads(128, 26, 6, "gold", r=.34), band=enamel(128, 18, [(0, (2, 4, 20)), (.3, (8, 16, 60)), (.6, (22, 44, 124)), (1, (130, 170, 240))], .46), cap=flutes(128, 24, 8), cord=rope(128, 20, 6)))
    k = 8; W, H = 128 * k, 64 * k; y, x = np.mgrid[0:H, 0:W].astype(np.float32); u, v = (x + .5) / W, 1 - (y + .5) / H; n = math.hypot(1.15, .36); d = np.minimum(((1 - v) * .36 - np.abs(u - .5) * .72) * 1.15 / n, v * 1.15)                   # gold edges, a fine inner line, a star; in widths
    m = np.maximum(sstep(.034, .028, d), sstep(.0085, .0055, np.abs(d - .066))); p = Pen(1, 1, 512); p.poly([(.5, 1 - .56), (.5 + .035, 1 - .37), (.5 + .105, 1 - .30), (.5 + .035, 1 - .23), (.5, 1 - .10), (.5 - .035, 1 - .23), (.5 - .105, 1 - .30), (.5 - .035, 1 - .37)]); st = cv2.resize(p.mask(), (W, H)); m = np.maximum(m, st)
    h_ = raised(m, 14, 2.0, 1.1, wrap=False); g = ramp(studio(*normals(h_, 1, False)) + .24, "gold"); sh = .17 * sstep(.05, 0, np.abs(u + .28 * v - .47) - .045) + .10 * sstep(.02, 0, np.abs(u + .28 * v - .61) - .012); dk = .50 * np.clip(drop(m, 0, 6, 6, False) - m, 0, 1)
    a = np.maximum(m, np.maximum(sh, dk)); c = np.where((dk > sh)[..., None], np.zeros(3), np.ones(3)); c = mix(c, g, m); pm = down(np.dstack([c * a[..., None], a]), 128, 64); al = pm[..., 3:4]; e = np.dstack([np.where(al > .004, pm[..., :3] / np.maximum(al, .004), 1), al])
    return dict(body=out, trim=t, spark=spark((1, .95, .80)), edges=e)


def build(m):
    from mathutils import Vector
    import itertools
    c = 1 + math.sqrt(2); V = sorted({tuple(s * x for s, x in zip(sg, p)) for p in ((1, 1, c), (1, c, 1), (c, 1, 1)) for sg in itertools.product((1, -1), repeat=3)}); k = .790 / c; V = [Vector(v) * k for v in V]; li = Vector((-.45, -.55, .70)).normalized()
    for d in (Vector(d).normalized() for d in itertools.product((-1, 0, 1), repeat=3) if any(d)):                        # the solid inside has 26 faces; the belt hides 8, every other one carries a ray
        if abs(d.z) < .01:
            continue
        mx = max(v.dot(d) for v in V); F = [v for v in V if v.dot(d) > mx - 1e-4]; n = len(F); mid = sum(F, Vector()) / n; e = d.orthogonal().normalized(); g = d.cross(e); F.sort(key=lambda v: math.atan2((v - mid).dot(g), (v - mid).dot(e))); L = 1.36 if d.z > .99 else 1.89 if d.z < -.99 else 1.46 if n == 4 else 1.40
        for i in range(n):
            a, b = F[i], F[(i + 1) % n]; cc = (a + b) / 2 - mid; nn = (b - a).cross(d * L - a).normalized(); nn = nn if nn.dot(cc) > 0 else -nn
            m.add([a, b, d * L], [(0, 1, 2)], [((.06, .03), (.94, .03), (.5, .97))], "body", [((.004, .012), (.996, .012), (.5, .985))], flat=True, orient=cc + d * .2, tint=.66 + .34 * max(0, .45 + .55 * nn.dot(li)), ao=False)
        if m.lod == 0 and abs(d.z) < .9:                                                                                  # a gold bead on every point
            q = d * (L - .010); w = .034; P = [q + e * w, q + g * w, q - e * w, q - g * w, q + d * .045, q - d * .045]; m.add(P, [(i, (i + 1) % 4, 4) for i in range(4)] + [((i + 1) % 4, i, 5) for i in range(4)], None, "trim", env="metal", orient="out", angle=110, ao=False)
    s = m.q(20, 14, 10); e = .384; r = math.sqrt(GR * GR - e * e); m.band(GR, s, (r, e), (r, -e), out=.044); m.name_ring(.990, seg=20)
    if m.lod < 2:
        m.lathe([(.755, .365), (r + .002, e)], s, "trim", lambda a, g, j: m.strip("band", a * 2, .25 + .4 * g), ao=False); m.lathe([(r + .002, -e), (.755, -.365)], s, "trim", lambda a, g, j: m.strip("band", a * 2, .25 + .4 * g), ao=False)
    m.lathe([(0, 1.43), (.075, 1.400), (.090, 1.335), (.112, 1.225)] if m.lod == 0 else [(0, 1.43), (.090, 1.335), (.112, 1.225)], m.q(8, 5, 4), "trim", env="metal", angle=80, ao=False)
    if m.lod < 2:
        m.ring((0, 0, 1.480), .068, .018, m.q(9, 6), 3)
    m.cord(1.54, .74); m.lathe([(.042, -1.77), (.052, -1.85), (0, -1.96)], m.q(6, 4, 3), "trim", env="metal", angle=80, ao=False)
    m.sparkles(places(13, 23, size=(.26, .52)), tints=((1, .95, .82), (1, 1, 1), (.9, .95, 1))); m.hull_rings([(.10, 1.40), (1.05, .9), (1.05, -.9), (0, -1.95)])
