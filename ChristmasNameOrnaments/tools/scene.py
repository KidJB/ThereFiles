"""JBD Name Ornaments - the setting for the presentation pictures: pine branches, fairy lights, a soft glow. All painted here."""
import math, os
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont
from opaint import rgb, mix, sstep, HERE
TAU = 2 * math.pi


def bezier(P, n):
    P = [np.array(p, float) for p in P]; out = []
    for i in range(n):
        t = i / (n - 1); q = P
        while len(q) > 1:
            q = [a * (1 - t) + b * t for a, b in zip(q, q[1:])]
        out.append(q[0])
    return np.array(out)


class Layer:
    def __init__(s, w, h, q=2):
        s.w, s.h, s.q = w, h, q; s.c = np.zeros((h * q, w * q, 3), np.float32); s.a = np.zeros((h * q, w * q), np.uint8); s.im = np.zeros((h * q, w * q, 3), np.uint8)

    def line(s, a, b, t, col):
        p = lambda v: (int(round(v[0] * s.q * 16)), int(round(v[1] * s.q * 16))); t = max(1, int(round(t * s.q))); cv2.line(s.im, p(a), p(b), [int(255 * x) for x in col], t, cv2.LINE_AA, 4); cv2.line(s.a, p(a), p(b), 255, t, cv2.LINE_AA, 4)

    def out(s, blur=0):
        c = s.im.astype(np.float32) / 255; a = s.a.astype(np.float32) / 255
        if blur:
            c, a = cv2.GaussianBlur(c, (0, 0), blur * s.q), cv2.GaussianBlur(a, (0, 0), blur * s.q)
        return cv2.resize(c, (s.w, s.h), interpolation=cv2.INTER_AREA), cv2.resize(a, (s.w, s.h), interpolation=cv2.INTER_AREA)


def twig(L, P, size, r, light=1.0, hue=0, stem=True, dens=1.0, only=None):
    """One sprig: needles all round a curved twig, the ones underneath first, the lit ones on top."""
    n = len(P); seg = np.linalg.norm(np.diff(P, axis=0), axis=1); tot = seg.sum(); cum = np.concatenate([[0], np.cumsum(seg)]); m = int(tot / size * 30 * dens); G = []
    for k in range(m):
        d = r.random() * tot; i = min(n - 2, int(np.searchsorted(cum, d)) - 1 if d > 0 else 0); i = max(0, i); f = (d - cum[i]) / max(seg[i], 1e-6); p = P[i] * (1 - f) + P[i + 1] * f; t = (P[i + 1] - P[i]) / max(seg[i], 1e-6); e = d / tot
        a = math.atan2(t[1], t[0]); roll = r.uniform(-1, 1); an = a + roll * math.radians(62) * (1 - .45 * e ** 3) + r.normal(0, .07); ln = size * (.62 + .45 * r.random()) * (1 - .42 * e ** 2.5) * (.78 + .22 * abs(roll)); q = p + ln * np.array([math.cos(an), math.sin(an)]) + [0, .10 * ln]; G.append((r.random(), p, q, an))
    G.sort(key=lambda g: g[0])
    if stem:
        for a, b, i in zip(P, P[1:], range(n)):
            L.line(a, b, size * .10 * (1 - .6 * i / n), np.array([.20, .13, .08]) * light)
    for z, p, q, an in G:
        up = .5 - .5 * math.sin(an); v = (.16 + .50 * z * (.35 + .65 * up)) * light * r.uniform(.8, 1.15); c = np.array([.30 + .22 * z + hue, .72, .36 - .04 * z]) * v
        L.line(p, q, size * .034, c); mid = p * .45 + q * .55
        if z > .55:
            L.line(mid, p * .12 + q * .88, size * .014, np.clip(c * 1.6 + .03, 0, 1))


def bough(L, P, size, r, light=1.0, dens=1.0, side=.9, hue=0):
    """A main branch with side sprigs."""
    n = len(P); K = []
    for i in range(3, n - 1, max(1, n // 9)):
        for s in (-1, 1):
            t = P[min(i + 1, n - 1)] - P[i - 1]; a = math.atan2(t[1], t[0]) + s * math.radians(r.uniform(32, 52)); ln = size * r.uniform(1.9, 2.9) * side * (1 - .55 * i / n); e = P[i] + ln * np.array([math.cos(a), math.sin(a)]) + [0, .14 * ln]; K.append(bezier([P[i], P[i] + (e - P[i]) * .5 - [0, .06 * ln], e], 10))
    for k in K:
        twig(L, k, size * .72, r, light * r.uniform(.72, .95), hue, dens=dens)
    twig(L, P, size, r, light, hue, dens=dens * 1.15)


def backdrop(w, h, tint=("0b1a16", "20382c"), seed=3, lights=("ffc878", "ffb050", "ffe2b0"), n=46, boughs=5, glow=.9):
    """Far away tree in the dark with out-of-focus lights."""
    r = np.random.default_rng(seed); s = 2; W, H = w // s, h // s; y, x = np.mgrid[0:H, 0:W].astype(np.float32); u, v = x / W - .5, y / H - .45; g = np.exp(-((u * W / H) ** 2 * 2.2 + v ** 2 * 3.2)); im = rgb(tint[0]) * (1 - g[..., None]) + rgb(tint[1]) * g[..., None]
    L = Layer(W, H, 1)
    for i in range(boughs):
        side = i % 2; x0 = -.06 * W if side else 1.06 * W; y0 = H * (.02 + .98 * (i + .5 * r.random()) / boughs); x1 = W * (.40 if side else .60) + r.normal(0, .05 * W); bough(L, bezier([(x0, y0), ((x0 + x1) / 2, y0 + .02 * H), (x1, y0 + H * .12)], 24), H * .062, r, .55, .55)
    c, a = L.out(H * .0065); im = im * (1 - a[..., None] * .9) + c * .9
    for i in range(n):                                                                    # lights: discs with a bright edge, as a lens draws them
        k = r.random() ** 2; R = H * (.010 + .034 * k); cx, cy = r.random() * W, r.random() * H; co = rgb(lights[int(r.integers(len(lights)))]); d = np.hypot(x - cx, y - cy); e = sstep(R + 1.2, R - 1.2, d) * (.55 + .45 * (d / R) ** 4 * (d < R)); im = im + co * (e * (.16 + .42 * (1 - k) * r.random()))[..., None] * glow + co * (np.exp(-(d / (R * 2.4)) ** 2) * .07 * glow)[..., None]
    im = cv2.resize(np.clip(im, 0, 1).astype(np.float32), (w, h), interpolation=cv2.INTER_CUBIC); return np.clip(im, 0, 1)


def over_(im, L):
    c, a = L; return np.clip(im * (1 - a[..., None]) + c, 0, 1)


def fairy(im, pts, size, col="ffd890", k=1.0):
    """Small lit bulbs."""
    h, w = im.shape[:2]; out = im.copy()
    for x, y in pts:
        R = int(size * 7); x0, x1, y0, y1 = max(0, int(x) - R), min(w, int(x) + R), max(0, int(y) - R), min(h, int(y) + R)
        if x1 <= x0 or y1 <= y0:
            continue
        yy, xx = np.mgrid[y0:y1, x0:x1].astype(np.float32); d = np.hypot(xx - x, yy - y) / size; f = np.clip(1 - d / 7, 0, 1); g = (.85 * np.exp(-(d / 1.0) ** 2) + .34 * np.exp(-d / 1.5)) * f; out[y0:y1, x0:x1] += (rgb(col) * g[..., None] + np.exp(-(d / .7) ** 2)[..., None] * .7) * k
    return np.clip(out, 0, 1)


def grade(im, bloom=.34, vig=.30, seed=1):
    """Glow round the bright places, darker corners, a breath of grain."""
    h, w = im.shape[:2]; b = np.clip(im - .72, 0, 1) * 2.2; s = max(w, h); g = sum(cv2.GaussianBlur(b.astype(np.float32), (0, 0), s * k) * q for k, q in ((.003, .5), (.010, .35), (.030, .30))); im = 1 - (1 - im) * (1 - np.clip(g * bloom, 0, 1))
    y, x = np.mgrid[0:h, 0:w].astype(np.float32); d = np.hypot((x / w - .5) * 1.15, (y / h - .5)); im = im * (1 - vig * sstep(.36, .80, d))[..., None]; return np.clip(im + np.random.default_rng(seed).normal(0, .006, (h, w, 1)), 0, 1).astype(np.float32)


def font(name, size):
    f = {"title": "CinzelDecorative", "script": "GreatVibes", "text": "Playfair"}[name]; p = next(os.path.join(HERE, "fonts", x) for x in sorted(os.listdir(os.path.join(HERE, "fonts"))) if x.replace("-", "").replace("_", "").lower().startswith(f.lower()) and x.lower().endswith((".ttf", ".otf", ".woff2"))); return ImageFont.truetype(p, size)


def text(im, xy, s, f, col="f6dfae", track=0, shadow=.75, anchor="m"):
    """Gold-leaf lettering, centred on xy."""
    h, w = im.shape[:2]; M = Image.new("L", (w, h), 0); d = ImageDraw.Draw(M); L = [d.textlength(c, font=f) for c in s]; tot = sum(L) + track * (len(s) - 1) if track else d.textlength(s, font=f); x = xy[0] - tot / 2 if anchor == "m" else xy[0]
    if track:
        for c, l in zip(s, L):
            d.text((x, xy[1]), c, font=f, fill=255, anchor="ls"); x += l + track
    else:
        d.text((x, xy[1]), s, font=f, fill=255, anchor="ls")
    m = np.asarray(M, np.float32) / 255; sz = f.size; sh = cv2.GaussianBlur(m, (0, 0), sz * .10); sh = np.roll(sh, int(sz * .04), 0); im = im * (1 - shadow * np.clip(sh * 1.5, 0, 1))[..., None]; y = np.arange(h, dtype=np.float32)[:, None]; t = np.clip((xy[1] - y) / (sz * .75), 0, 1); c = rgb(col) * (.80 + .32 * np.sin(t * 2.8))[..., None]
    return np.clip(mix(im, np.broadcast_to(c, im.shape), m), 0, 1)


def read(p):
    return np.asarray(Image.open(p).convert("RGB"), np.float32) / 255


def write(p, im, **kw):
    os.makedirs(os.path.dirname(p), exist_ok=True); Image.fromarray((np.clip(im, 0, 1) * 255 + .5).astype(np.uint8)).save(p, **kw)
