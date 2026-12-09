"""JBD Name Ornaments - pictures and settings the editions share."""
from opaint import *

# There's animation settings. Scrolling: a picture passes in 30 / speed seconds; angle 90 = along the ring; loop 1 = to the viewer's left,
# so a name reads in order. All strips: `speed` frames a second.
def scroll(seconds_per_picture, left=True):
    return {"Type": 1, "Loop": 1 if left else 0, "Strip Count": 0, "Frame Count": 0, "Speed": round(30 / seconds_per_picture, 3), "Angle": 90.0, "Inset": 0.0}


def frames(n, strips, fps):
    return {"Type": 3, "Loop": 0, "Strip Count": strips, "Frame Count": n, "Speed": float(fps)}


NAME_TURN = 24.0                                  # seconds for the name to go once round


def tex(body=(128, 256), trim=(128, 128), strips=None, turn=72.0, rep=6, body_kw=None, trim_kw=None, spark=(256, 32)):
    """The usual four surfaces. rep = how often the body picture goes round, turn = seconds for a full turn of the body."""
    return [dict(id="body", name="Body", size=body, **(body_kw if body_kw is not None else dict(over="gloss", anim=scroll(turn / rep, left=False)))),
            dict(id="trim", name="Trim", size=trim, strips=strips or STRIPS, two=True, **(trim_kw or {})),
            dict(id="name", name="Name", size=(512, 128), blend="blend", anim=scroll(NAME_TURN / 2)),
            dict(id="spark", name="Sparkle", size=spark, blend="add", two=True, anim=frames(8, 1, 7))]


STRIPS = dict(metal=(0, 40), rail=(40, 66), band=(66, 84), cap=(84, 108), cord=(108, 128))


def spark(tint=(1, .96, .86), w=256):
    """Eight moments of a twinkle."""
    n, s = 8, w // 8; q = 8; S = s * q; out = np.zeros((S, S * n, 3), np.float32); y, x = np.mgrid[0:S, 0:S].astype(np.float32); x = (x + .5) / S * 2 - 1; y = (y + .5) / S * 2 - 1
    for i, k in enumerate([0, .22, .62, 1, .80, .45, .18, 0]):
        if k == 0:
            continue
        a = .10 * (i - 3); X, Y = x * math.cos(a) - y * math.sin(a), x * math.sin(a) + y * math.cos(a); r = np.hypot(x, y)
        ray = lambda u, v, L, t: np.exp(-np.abs(v) / t) * np.clip(1 - np.abs(u) / L, 0, 1) ** 1.6
        d = ray(X, Y, .95 * k, .020) + ray(Y, X, .95 * k, .020) + .55 * (ray((X + Y) * .707, (X - Y) * .707, .5 * k, .022) + ray((X - Y) * .707, (X + Y) * .707, .5 * k, .022))
        d = d + 1.1 * np.exp(-(r / (.10 * k + .02)) ** 2) + .30 * k * np.exp(-(r / .30) ** 2)
        d *= np.clip((1 - r) * 8, 0, 1) * (.45 + .55 * k); c = np.clip(d, 0, 1.6)[..., None] * np.array(tint, np.float32)
        out[:, i * S:(i + 1) * S] = np.clip(c + np.clip(d - .75, 0, 1)[..., None], 0, 1)
    a = down(out, w, s); return np.dstack([a, np.ones(a.shape[:2], np.float32)])


def gloss(w=128, h=64, power=1.0, warm=(1, 1, 1), low=(1, .86, .70), dark=(0, 0, 0), horizon=.22, frost=0.0):
    """Reflections that stay where they are while the body turns. One picture covers 120 degrees, top to bottom of the body:
    a small bright window with rounded corners inside a wide soft sheen, a slim strip light, and light from the floor."""
    q = 8; W, H = w * q, h * q; y, x = np.mgrid[0:H, 0:W].astype(np.float32); u, v = (x + .5) / W, (y + .5) / H; e = .010 + .05 * frost
    box = lambda cu, cv, hu, hv, r, bend=0: np.hypot(np.maximum(np.abs(u - cu - .10 * (v - cv)) / 1.0 - hu + r, 0), np.maximum(np.abs(v - bend * (u - cu) ** 2 - cv) * 1.0 - hv + r, 0)) - r
    d = box(.34, .225, .085, .058, .022, 1.2); a = .95 * sstep(e, -e, d) * np.clip(1.10 - 3.4 * (v - .17), .35, 1)
    a *= 1 - (.55 * np.exp(-((u - .345 - .10 * (v - .225)) / .006) ** 2)) * (1 - frost)
    a = np.maximum(a, .34 * np.exp(-((u - .33) / .15) ** 2 - ((v - .24) / .085) ** 2))                   # the sheen round it
    a = np.maximum(a, .62 * sstep(e, -e, box(.74, .235, .012, .075, .012, .8)))
    a = np.maximum(a, .20 * np.exp(-((u - .76) / .07) ** 2 - ((v - .24) / .10) ** 2)); a = np.maximum(a, .16 * np.exp(-((v - .07) / .05) ** 2))
    col = np.ones((H, W, 3), np.float32) * np.array(warm, np.float32); g = .50 * np.exp(-((v - .80) / .035) ** 2) * (.30 + .70 * np.exp(-(((u - .55 + .5) % 1 - .5) / .22) ** 2))
    col = mix(col, np.array(low, np.float32), sstep(.5, .65, v)); a = np.maximum(a, g); k = horizon * np.exp(-((v - .70) / .035) ** 2) + horizon * .5 * sstep(.88, 1, v)
    t = k / np.maximum(a + k, 1e-4); col = mix(col, np.array(dark, np.float32), t); a = np.maximum(a, k); a = blur(a * power, 1.5); pm = np.dstack([col * a[..., None], a]); s_ = down(pm, w, h); al = s_[..., 3:4]
    cc = np.where(al > .004, s_[..., :3] / np.maximum(al, .004), np.array(warm, np.float32)); return np.dstack([np.clip(cc, 0, 1), np.clip(al, 0, 1)])


# ------------------------------------------------------------------ strips of the trim picture (painted at 8x)
Q = 8


def panorama(w, h, name="gold", contrast=1.0):
    """A studio for polished metal, looked up by direction; repeats left to right."""
    W, H = w * Q, h * Q; y, x = np.mgrid[0:H, 0:W].astype(np.float32); u, v = (x + .5) / W, (y + .5) / H
    L = .80 - .26 * sstep(.05, .46, v); L -= .30 * np.exp(-((v - .645) / .055) ** 2); L += .20 * np.exp(-((v - .79) / .08) ** 2); L -= .25 * sstep(.88, 1, v)
    k = sstep(.17, .05, v); L = L * (1 - k) + k * (.44 + .50 * np.abs(np.cos(np.pi * (u - .18))) ** 2.2 + .05 * np.cos(u * TAU * 5))       # turned tops: a bright fan to each side
    for c, r, k in ((.22, .085, .50), (.66, .045, .42)):
        L += k * sstep(r + .02, r - .02, np.abs((u - c + .5) % 1 - .5)) * sstep(.10, .18, v) * sstep(.50, .42, v)
    L -= .16 * np.exp(-(((u - .44 + .5) % 1 - .5) / .06) ** 2) * sstep(.15, .3, v); L += .12 * np.cos(u * TAU * 2 + .6) * np.exp(-((v - .75) / .14) ** 2)
    return ramp(.5 + (L - .5) * contrast, name)


def beads(w, h, n=8, name="gold", ground=None, r=.40, lines=True, bead=None):
    """A row of round beads between two fine lines."""
    pen = Pen(w, h, Q); rr = h * r
    for i in range(n):
        pen.dot((i + .5) * w / n, h / 2, min(rr, w / n * .47))
    b = pen.mask(); g = ramp(np.full(b.shape, .20, np.float32), name) if ground is None else np.broadcast_to(rgb(ground), b.shape + (3,)).copy()
    sh = drop(b, 0, 2 * Q * .5, Q * .9); out = g * (1 - .55 * sh)[..., None]
    if lines:
        e = Pen(w, h, Q); e.poly([(0, 0), (w, 0), (w, h * .13), (0, h * .13)]); e.poly([(0, h * .87), (w, h * .87), (w, h), (0, h)]); m = e.mask(); out = mix(out, metal(m, h * .06 * Q, name, 2, lift=.05), m)
    h_ = raised(b, min(rr, w / n * .47) * Q, 1.0); c = ramp(studio(*normals(h_)) + .10, bead or name); return mix(out, c, b)


def rope(w, h, n=8, name="gold", lift=.24):
    """Twisted cord; n turns across the picture."""
    W, H = w * Q, h * Q; y, x = np.mgrid[0:H, 0:W].astype(np.float32); v = (y + .5) / H * 2 - 1
    p = ((x / W * n + .34 * v) % 1) * 2 - 1; nx = p * .75; ny = -v * .85; l = np.sqrt(np.clip(1 - np.clip(nx * nx + ny * ny, 0, .96), 0.04, 1))
    L = studio(nx, ny, l) * (1 - .62 * sstep(.74, 1, np.abs(p))) + lift; return ramp(L, name)


def enamel(w, h, base, lit=.46):
    """Deep smooth enamel between the rails: lighter in the middle, shadowed under the rails, two soft lights round it."""
    W, H = w * Q, h * Q; v = np.linspace(0, 1, H, dtype=np.float32)[:, None]; u = (np.arange(W, dtype=np.float32)[None] + .5) / W
    L = lit * (.26 + .74 * sstep(0, .34, v) * sstep(0, .24, 1 - v)) * (1 + .22 * np.cos(u * TAU) * sstep(.1, .5, v)); return ramp(np.broadcast_to(L, (H, W)), base)


def flutes(w, h, n=8, name="gold"):
    """The crimped skirt of an ornament cap: a rolled rim, upright flutes, a second rim."""
    W, H = w * Q, h * Q; y, x = np.mgrid[0:H, 0:W].astype(np.float32); v = (y + .5) / H; p = (x / W * n) % 1 * 2 - 1; nx = p * .86; nz = np.sqrt(1 - nx * nx); L = studio(nx, np.full_like(nx, .18), nz) + .16 - .30 * sstep(.80, 1, np.abs(p)); L *= 1 - .25 * v
    for c, r in ((.08, .085), (.90, .10)):
        k = np.abs(v - c) < r; t = np.clip((c - v) / r, -1, 1) * .92; rim = studio(np.zeros_like(t), t, np.sqrt(1 - t * t)) + .16 + .05 * np.cos(x / W * TAU * 3); L = np.where(k, rim, L * (1 - .45 * np.exp(-np.abs(np.abs(v - c) - r) / .03)))
    return ramp(L, name)


def over(ground, m, px, name="gold", bevel=.013, k=1.2, lift=.16, shadow=.62, fall=.010):
    """Raised metalwork on a ground, with its shadow."""
    g = ground * (1 - shadow * drop(m, 0, fall * px, fall * .8 * px))[..., None]; g = g * (1 - .35 * sstep(.35, 0, np.abs(blur(m, .004 * px) - .35)))[..., None]
    return mix(g, ramp(studio(*normals(raised(m, bevel * px, .0032 * px, k))) + lift, name), m)


def trim(strips, size, parts):
    out = np.zeros((size[1] * Q, size[0] * Q, 3), np.float32)
    for k, a in parts.items():
        y0, y1 = strips[k]; out[y0 * Q:y1 * Q] = a
    return down(out, *size)


def frame_over(w=128, h=64, edge=(1, 1, 1), power=1.0, deep=(0, 0, 0), sheen=.30, shade=.30, line=.050):
    """Polished edges for cut faces: left half for four-sided faces, right half for triangles (point up)."""
    q = 8; W, H = w * q // 2, h * q; y, x = np.mgrid[0:H, 0:W].astype(np.float32); u, v = (x + .5) / W, 1 - (y + .5) / H; out = []
    for tri in (0, 1):
        if tri:
            k = math.sqrt(1 + .25); d = np.minimum(np.minimum(v, (2 * u - v) / (2 * k) * 1.0), (2 * (1 - u) - v) / (2 * k) * 1.0); up = v
        else:
            d = np.minimum(np.minimum(u, 1 - u), np.minimum(v, 1 - v)); up = v
        a = .95 * np.exp(-np.clip(d, 0, 9) / line * 1.5) * (.55 + .45 * up) * (d > -.2)
        a = np.maximum(a, sheen * sstep(.10, 0, np.abs(u + .55 * v - .80) - .10) * sstep(0, .1, d))
        dk = shade * sstep(.55, 0, v) * sstep(0, .12, d); t = dk / np.maximum(a + dk, 1e-4)
        c = mix(np.ones((H, W, 3), np.float32) * np.array(edge, np.float32), np.array(deep, np.float32), t); a = np.maximum(a, dk)
        out.append(np.dstack([c * a[..., None], a]))
    s = down(np.concatenate(out, 1) * [1, 1, 1, 1], w, h); al = s[..., 3:4]; c = np.where(al > .004, s[..., :3] / np.maximum(al, .004), np.array(edge, np.float32))
    return np.dstack([np.clip(c, 0, 1), np.clip(al * power, 0, 1)])


def refraction(w, h, name, seed=1, n=70, fire=0.0, tall=1.0, dark=.16, bright=.80, flash=.14, lines=.5):
    """Light inside a cut stone: sharp splinters, most of them deep, some lit, a few flashing. Repeats left to right.
    tall > 1 stretches the splinters upright, as in a step cut."""
    r = np.random.default_rng(seed); q = 6; W, H = w * q, h * q; asp = h / w / tall
    P = []                                                             # points kept apart, on a strip that repeats
    while len(P) < n:
        c = max(((r.random(), r.random() * asp * 1.3 - asp * .15) for _ in range(14)), key=lambda p: min([1] + [math.hypot((p[0] - o[0] + .5) % 1 - .5, p[1] - o[1]) for o in P])); P.append(c)
    sd = cv2.Subdiv2D((-2000, -2000, 8000, 8000)); K = 1000
    for k in (-1, 0, 1, 2):
        for x, y in P:
            sd.insert((float((x + k) * K), float(y * K + 1000)))
    L = np.full((H, W), dark, np.float32); ln = np.zeros((H, W), np.float32); yy, xx = np.mgrid[0:H, 0:W].astype(np.float32); seen = {}
    for t in sd.getTriangleList():
        T_ = [(t[2 * i] / K, (t[2 * i + 1] - 1000) / K) for i in range(3)]
        if min(p[0] for p in T_) < -.9 or max(p[0] for p in T_) > 1.9 or max(abs(p[1]) for p in T_) > 3:
            continue
        c = (sum(p[0] for p in T_) / 3, sum(p[1] for p in T_) / 3); key = (round(c[0] % 1, 3) % 1, round(c[1], 3)); g = np.random.default_rng(abs(hash(key)) % 2 ** 32)
        z = g.random(); v = g.uniform(.96, 1.0) if z < flash else g.uniform(.5, bright) if z < .45 else g.uniform(dark, .42)
        pts = np.array([(p[0] * W, p[1] * tall * W) for p in T_]); lo, hi = np.floor(pts.min(0)).astype(int), np.ceil(pts.max(0)).astype(int); lo = np.maximum(lo, 0); hi = np.minimum(hi, [W, H])
        if (hi <= lo).any():
            continue
        m = np.zeros((hi[1] - lo[1], hi[0] - lo[0]), np.uint8); cv2.fillPoly(m, [np.round((pts - lo) * 16).astype(np.int32)], 255, cv2.LINE_AA, 4); a = g.uniform(0, TAU); sz = max(np.ptp(pts[:, 0]), np.ptp(pts[:, 1]))
        gr = ((xx[lo[1]:hi[1], lo[0]:hi[0]] - c[0] * W) * math.cos(a) + (yy[lo[1]:hi[1], lo[0]:hi[0]] - c[1] * tall * W) * math.sin(a)) / sz
        s_ = (slice(lo[1], hi[1]), slice(lo[0], hi[0])); k = m.astype(np.float32) / 255; L[s_] = L[s_] * (1 - k) + k * np.clip(v + gr * g.uniform(.2, .55), 0, 1)
        if g.random() < lines:
            e = np.zeros_like(m); cv2.polylines(e, [np.round((pts[:2] - lo) * 16).astype(np.int32)], False, 255, 5, cv2.LINE_AA, 4); ln[s_] = np.maximum(ln[s_], e.astype(np.float32) / 255 * g.uniform(.2, .8))
    L = np.clip(L + ln * .55, 0, 1); out = ramp(L, name)
    if fire:                                                           # colours split off at the edges, as in a diamond
        o = int(.012 * W); d = np.dstack([np.roll(L, o, 1), L, np.roll(L, -o, 1)]); d = d - d.mean(-1, keepdims=True); out = np.clip(out + fire * blur(d, 3), 0, 1)
    return down(out, w, h)


# ------------------------------------------------------------------ geometry helpers used by several editions
def places(n, seed, rmin=1.0, rmax=1.12, zlo=-.9, zhi=1.0, size=(.20, .40), avoid=.40):
    """Where the twinkles sit: all round, above and below the name."""
    r = np.random.default_rng(seed); out = []
    for i in range(n):
        z = r.uniform(avoid, zhi) if i % 2 == 0 else r.uniform(zlo, -avoid)
        rr = r.uniform(rmin, rmax) * (math.sqrt(max(.12, 1 - min(1, abs(z)) ** 2)) * .90 + .14); out.append((360 * (i * .618 % 1), float(z), float(rr), float(r.uniform(*size))))
    return out


GR = .955                                                              # radius of the globes; the name runs at .990


def globe(m, rep, R_=GR, a0=12.0, a1=168.0, z=.384, up=None, low=None, seg=(20, 12, 10), over=3):
    """Both halves of a body, its picture right way up above the band and mirrored below. up, low = other outlines than a globe."""
    from omesh import arc
    s = m.q(*seg); q = m.q(4, 2, 2); e = math.degrees(math.acos(z / R_)); up = up or arc(R_, a0, e, q); low = low or arc(R_, 180 - e, a1, q)
    sg = lambda p: [s // 2, s // 2] + [s] * (len(p) - 2) if m.lod == 0 and len(p) > 3 else [s] * len(p); zt, zb = up[0][1], low[-1][1]; t0, t1 = .5 - zt / 2.1, .5 - zb / 2.1
    pol = lambda p: [math.degrees(math.atan2(r, zz)) / 180 for r, zz in p]; pu, pl = pol(up), pol(low)
    m.dome(up, sg(up), "body", lambda a, g, j: (a * rep, 1 - (.004 + .992 * g)), lambda a, g, j: (a * over, 1 - pu[j])); m.dome(low, sg(low)[::-1], "body", lambda a, g, j: (a * rep, .004 + .992 * g), lambda a, g, j: (a * over, 1 - pl[j]))
    return s, up[-1], low[0]
