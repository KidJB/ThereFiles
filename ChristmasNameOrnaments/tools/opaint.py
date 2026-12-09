"""JBD Name Ornaments - painting (numpy, OpenCV, Pillow; runs entirely on this computer).

Everything is painted large and reduced. Raised work (letters, filigree, beads) starts as a black and white shape: its
distance to the edge becomes a height, the height a surface direction, and the direction looks up a studio with a soft
box overhead, so gold reads as gold although There draws no reflections of its own on an unlit surface.
"""
import math, os
import numpy as np
try:                                                # Blender reads this file too, but never paints
    import cv2
    from PIL import Image, ImageDraw, ImageFont
except ImportError:
    cv2 = Image = ImageDraw = ImageFont = None

HERE = os.path.dirname(os.path.abspath(__file__))
TAU = 2 * math.pi

# ------------------------------------------------------------------ colour
RAMP = dict(
    gold=[(0, (30, 14, 5)), (.18, (84, 50, 15)), (.38, (158, 108, 36)), (.55, (212, 164, 72)), (.70, (242, 208, 122)), (.84, (255, 236, 182)), (1, (255, 253, 244))],
    antique=[(0, (20, 10, 5)), (.22, (66, 42, 18)), (.45, (132, 94, 42)), (.68, (196, 156, 88)), (.88, (240, 216, 164)), (1, (255, 248, 230))],
    champagne=[(0, (70, 46, 24)), (.3, (158, 122, 72)), (.55, (214, 184, 132)), (.78, (244, 224, 184)), (1, (255, 251, 240))],
    silver=[(0, (22, 30, 46)), (.25, (82, 98, 124)), (.48, (154, 172, 196)), (.68, (206, 220, 236)), (.85, (238, 246, 255)), (1, (255, 255, 255))],
    platinum=[(0, (30, 30, 38)), (.25, (96, 98, 112)), (.48, (164, 168, 182)), (.68, (214, 218, 228)), (.85, (242, 244, 250)), (1, (255, 255, 255))],
    ruby=[(0, (28, 0, 4)), (.28, (96, 0, 12)), (.52, (176, 6, 26)), (.72, (228, 40, 52)), (.88, (255, 128, 120)), (1, (255, 236, 226))],
    emerald=[(0, (0, 22, 12)), (.28, (0, 70, 38)), (.52, (4, 132, 72)), (.72, (40, 188, 110)), (.88, (138, 240, 178)), (1, (236, 255, 244))],
    sapphire=[(0, (2, 8, 44)), (.28, (8, 34, 112)), (.52, (22, 80, 190)), (.72, (70, 140, 236)), (.88, (160, 208, 255)), (1, (240, 250, 255))],
    onyx=[(0, (2, 2, 6)), (.35, (12, 12, 20)), (.6, (34, 34, 48)), (.8, (92, 92, 116)), (1, (226, 228, 242))],
    ice=[(0, (22, 56, 104)), (.28, (70, 124, 178)), (.52, (138, 188, 226)), (.72, (192, 226, 246)), (.88, (230, 246, 255)), (1, (255, 255, 255))],
    pearl=[(0, (120, 96, 92)), (.3, (190, 168, 160)), (.55, (232, 220, 212)), (.8, (252, 246, 240)), (1, (255, 255, 255))],
    candyred=[(0, (70, 0, 6)), (.3, (150, 2, 18)), (.55, (214, 14, 34)), (.78, (246, 64, 70)), (.92, (255, 160, 150)), (1, (255, 240, 236))],
    diamond=[(0, (34, 58, 104)), (.22, (92, 130, 182)), (.45, (160, 196, 230)), (.66, (212, 234, 250)), (.85, (246, 252, 255)), (1, (255, 255, 255))],
)


def ramp(t, name):
    st = RAMP[name] if isinstance(name, str) else name
    xs = [s[0] for s in st]
    t = np.clip(t, 0, 1)
    return np.stack([np.interp(t, xs, [s[1][c] for s in st]) for c in range(3)], -1).astype(np.float32) / 255


def rgb(h):
    return np.array([int(h[i:i + 2], 16) for i in (0, 2, 4)], np.float32) / 255


def sstep(a, b, x):
    t = np.clip((x - a) / (b - a), 0, 1)
    return t * t * (3 - 2 * t)


def mix(a, b, t):
    if np.ndim(t) == 2:
        t = t[..., None]
    return a * (1 - t) + b * t


def blur(a, s, wrap=True):
    """Gaussian blur; wraps left to right so that tiles stay seamless."""
    if s <= 0:
        return a
    if not wrap:
        return cv2.GaussianBlur(a.astype(np.float32), (0, 0), s)
    p = min(a.shape[1], int(s * 4) + 2)
    b = np.concatenate([a[:, -p:], a, a[:, :p]], 1).astype(np.float32)
    return cv2.GaussianBlur(b, (0, 0), s)[:, p:-p]


def noise(h, w, cells, seed=0, octaves=4):
    """Smooth cloud that tiles left to right, 0..1."""
    r = np.random.default_rng(seed); out = np.zeros((h, w), np.float32); amp = tot = 0; a = 1.0
    for o in range(octaves):
        c = cells * 2 ** o; ch = max(2, int(round(c * h / w)) + 1)
        g = r.random((ch, c)).astype(np.float32); g = np.concatenate([g[:, -2:], g, g[:, :2]], 1)
        big = cv2.resize(g, (int(w * (c + 4) / c), h), interpolation=cv2.INTER_CUBIC)
        x = int(w * 2 / c); out += a * big[:, x:x + w]; tot += a; a *= .5
    return np.clip(out / tot, 0, 1)


# ------------------------------------------------------------------ relief
def studio(nx, ny, nz):
    """Brightness 0..1 of a polished surface with direction n (x right, y up, z to the viewer)."""
    rx, ry, rz = 2 * nz * nx, 2 * nz * ny, 2 * nz * nz - 1
    L = .34 + .34 * sstep(-.1, .95, ry)
    L -= .20 * np.exp(-((ry + .18) / .14) ** 2)                                        # the dark horizon
    L += .16 * sstep(.25, .9, -ry)                                                      # light from the floor
    L += .62 * sstep(.18, .42, ry) * sstep(1.02, .72, ry) * sstep(.62, .30, np.abs(rx + .22))   # soft box
    L += .20 * np.exp(-((rx - .75) / .16) ** 2) - .12 * np.exp(-((rx + .9) / .15) ** 2)
    return np.clip(L, 0, 1)


def inside(mask, wrap=True):
    """Distance in pixels to the edge, inside a shape (0..1 mask)."""
    m = (mask > .5).astype(np.uint8)
    if wrap:
        p = m.shape[1] // 3
        d = cv2.distanceTransform(np.concatenate([m[:, -p:], m, m[:, :p]], 1), cv2.DIST_L2, 5)
        return d[:, p:-p]
    return cv2.distanceTransform(m, cv2.DIST_L2, 5)


def normals(h, k=1.0, wrap=True):
    if wrap:
        gx = (np.roll(h, -1, 1) - np.roll(h, 1, 1)) / 2
    else:
        gx = np.gradient(h, axis=1)
    gy = np.gradient(h, axis=0)
    nx, ny = -gx * k, gy * k
    l = 1 / np.sqrt(nx * nx + ny * ny + 1)
    return nx * l, ny * l, l


def raised(mask, bevel, soft=1.0, k=1.0, round_=True, wrap=True):
    """Height of a raised shape: rises over `bevel` px from its edge."""
    d = np.clip(inside(mask, wrap) / bevel, 0, 1)
    h = np.sqrt(np.clip(1 - (1 - d) ** 2, 0, 1)) if round_ else d
    return blur(h * bevel * k, soft, wrap)


def metal(mask, bevel, name="gold", soft=1.2, k=1.0, round_=True, wrap=True, lift=0.0):
    h = raised(mask, bevel, soft, k, round_, wrap)
    return ramp(studio(*normals(h, 1.0, wrap)) + lift, name)


def drop(mask, dx, dy, s, wrap=True):
    """Soft shadow of a shape."""
    m = np.roll(mask, int(dx), 1)
    m = np.roll(m, int(dy), 0); m[:max(0, int(dy))] = 0
    return blur(m.astype(np.float32), s, wrap)


def down(a, w, h):
    return cv2.resize(a.astype(np.float32), (w, h), interpolation=cv2.INTER_AREA)


def save(path, a):
    a = (np.clip(a, 0, 1) * 255 + .5).astype(np.uint8)
    Image.fromarray(a, "RGBA" if a.shape[-1] == 4 else "RGB").save(path, optimize=True)


# ------------------------------------------------------------------ drawing shapes as masks
class Pen:
    """A mask canvas that repeats left to right. Coordinates in units: x 0..w, y 0..h (down)."""

    def __init__(s, w, h, px):
        s.w, s.h, s.px = w, h, px
        s.W, s.H = int(round(w * px)), int(round(h * px))
        s.a = np.zeros((s.H, s.W * 3), np.uint8)

    def _p(s, pts, o):
        q = (np.array(pts, np.float64) + [s.w * o, 0]) * s.px * 16
        return [np.round(q).astype(np.int32).reshape(-1, 1, 2)]

    def poly(s, pts, v=255):
        for o in (0, 1, 2):
            cv2.fillPoly(s.a, s._p(pts, o), int(v), cv2.LINE_AA, 4)
        return s

    def line(s, pts, t, closed=False, v=255):
        for o in (0, 1, 2):
            cv2.polylines(s.a, s._p(pts, o), closed, int(v), max(1, int(round(t * s.px))), cv2.LINE_AA, 4)
        return s

    def dot(s, x, y, r, v=255, ry=None):
        n = 40; ry = ry or r
        return s.poly([(x + r * math.cos(TAU * i / n), y + ry * math.sin(TAU * i / n)) for i in range(n)], v)

    def taper(s, pts, t0, t1=None, tm=None):
        """A stroke whose width goes t0 -> tm (middle) -> t1."""
        P = smooth(pts, 60); n = len(P); t1 = t0 if t1 is None else t1; tm = tm or max(t0, t1)
        L, R = [], []
        for i in range(n):
            a, b = P[max(0, i - 1)], P[min(n - 1, i + 1)]
            d = np.array(b) - np.array(a); d = d / (np.linalg.norm(d) + 1e-9); f = i / (n - 1)
            t = (t0 + (tm - t0) * math.sin(f * math.pi / 1)) if f < .5 else (t1 + (tm - t1) * math.sin(f * math.pi))
            q = np.array([-d[1], d[0]]) * t / 2
            L.append(np.array(P[i]) + q); R.append(np.array(P[i]) - q)
        return s.poly(L + R[::-1])

    def curl(s, x, y, r, a0, turns, t, flip=1, end=.22, bead=True):
        """A scroll: starts on a circle of radius r round (x, y) at angle a0 (degrees) and winds inwards."""
        P = []
        for i in range(70):
            f = i / 69; a = math.radians(a0) + flip * TAU * turns * f; q = r * (1 - (1 - end) * f ** .85)
            P.append((x + q * math.cos(a), y + q * math.sin(a)))
        s.taper(P, t, t * .55, t * 1.05)
        if bead:
            s.dot(P[-1][0], P[-1][1], t * .95)
        return P[0]

    def leafshape(s, x, y, ang, L, W, v=255):
        a = math.radians(ang); c, q = math.cos(a), math.sin(a); n = 16
        up = [(L * i / n, -W / 2 * math.sin(math.pi * (i / n) ** .8)) for i in range(n + 1)]
        pts = up + [(u, -w) for u, w in up[::-1]]
        return s.poly([(x + u * c - w * q, y + u * q + w * c) for u, w in pts], v)

    def mask(s):
        m = s.a[:, :s.W].astype(np.int32)
        m = np.maximum(np.maximum(m, s.a[:, s.W:2 * s.W]), s.a[:, 2 * s.W:])
        return m.astype(np.float32) / 255


def smooth(pts, n):
    P = [np.array(p, np.float64) for p in pts]; m = len(P); out = []
    if m >= n:
        return [tuple(p) for p in P]
    g = lambda j: P[max(0, min(m - 1, j))]
    for k in range(n):
        t = k / (n - 1) * (m - 1); i = min(int(t), m - 2); f = t - i
        a, b, c, d = g(i - 1), g(i), g(i + 1), g(i + 2)
        out.append(tuple(.5 * (2 * b + (c - a) * f + (2 * a - 5 * b + 4 * c - d) * f * f + (3 * b - a - 3 * c + d) * f ** 3)))
    return out


def star_pts(x, y, r, n=5, k=.45, a0=-90):
    return [(x + (r if i % 2 == 0 else r * k) * math.cos(math.radians(a0) + math.pi * i / n),
             y + (r if i % 2 == 0 else r * k) * math.sin(math.radians(a0) + math.pi * i / n)) for i in range(2 * n)]


def flake(pen, x, y, r, t, seed=0, a0=-90, v=255):
    """One of several six-armed snowflakes."""
    arms = [[(.45, .30), (.68, .24)], [(.35, .22), (.58, .34), (.80, .16)], [(.55, .38), (.78, .20)], [(.30, .18), (.50, .26), (.70, .20), (.86, .10)]][seed % 4]
    for i in range(6):
        a = math.radians(a0 + 60 * i); d = (math.cos(a), math.sin(a))
        pen.line([(x, y), (x + r * d[0], y + r * d[1])], t, v=v)
        for at, L in arms:
            for s in (-1, 1):
                b = a + s * math.radians(58)
                p = (x + r * at * d[0], y + r * at * d[1])
                pen.line([p, (p[0] + r * L * math.cos(b), p[1] + r * L * math.sin(b))], t * .82, v=v)
    if seed % 2:
        pen.line([(x + r * .26 * math.cos(math.radians(a0 + 30 + 60 * i)), y + r * .26 * math.sin(math.radians(a0 + 30 + 60 * i))) for i in range(6)], t * .8, True, v=v)
    pen.dot(x, y, t * 1.3, v)


def facet_band(w, h, n, name, seed=0, rows=1, lo=.15, hi=.95):
    """Cut-gem band: each cell has its own brightness slope."""
    r = np.random.default_rng(seed); out = np.zeros((h, w), np.float32)
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    for j in range(rows):
        for i in range(n):
            x0, x1, y0, y1 = int(w * i / n), int(w * (i + 1) / n), int(h * j / rows), int(h * (j + 1) / rows)
            a, b = r.uniform(lo, hi, 2); t = r.uniform(0, TAU)
            u = (xx[y0:y1, x0:x1] - x0) / (x1 - x0) - .5; v = (yy[y0:y1, x0:x1] - y0) / (y1 - y0) - .5
            out[y0:y1, x0:x1] = a + (b - a) * (u * math.cos(t) + v * math.sin(t) + .5)
    return ramp(out, name)
