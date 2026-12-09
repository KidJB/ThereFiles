"""CCR Gear Garage - painting library (system Python: numpy + Pillow).

There.com shows a texture times the vertex shading and nothing else: no reflections, no bumps, no shine. So every
material here is painted: chrome and lacquer as a small studio panorama looked up by surface direction (regions whose
name starts with "env_"), and carbon fibre, rubber, stitching, bolts, engraving and labels with their own light and shadow.

Cv is the canvas the items use. It works in metres on the finished model, so lettering and logos are never stretched,
whatever the shape of the texture region. Cv.logo() is the only place where the CCR logo is drawn: see CCR_Branding/README.md.
"""
import json, math, os
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from gpaint_base import *
import gpaint_base as _b

HERE = os.path.dirname(os.path.abspath(__file__))
SET = os.path.dirname(HERE)
BRAND = os.path.join(SET, "CCR_Branding")

# ------------------------------------------------------------------ house colours: dark to light, five stops each
RAMP = {
    # the working palette (swap these three to recolour every garage item once CCR has official colours)
    "red": [(40, 2, 4), (112, 6, 10), (186, 14, 18), (226, 46, 40), (255, 150, 132)],
    "black": [(4, 4, 6), (14, 15, 18), (30, 32, 37), (66, 70, 78), (172, 180, 192)],
    "white": [(120, 124, 132), (178, 182, 190), (222, 225, 230), (244, 246, 248), (255, 255, 255)],
    # materials
    "steel": [(34, 37, 43), (84, 90, 99), (142, 149, 159), (196, 202, 210), (250, 252, 255)],
    "chrome": [(8, 10, 15), (58, 66, 80), (140, 152, 170), (212, 222, 234), (255, 255, 255)],
    "alu": [(66, 69, 74), (116, 120, 126), (164, 168, 173), (204, 207, 211), (244, 246, 248)],
    "graphite": [(12, 13, 16), (34, 36, 41), (60, 64, 71), (98, 103, 112), (170, 176, 186)],
    "gold": [(54, 28, 4), (136, 82, 14), (208, 148, 40), (246, 208, 104), (255, 250, 214)],
    "bronze": [(38, 18, 8), (98, 54, 26), (160, 100, 56), (208, 154, 102), (250, 220, 178)],
    "rubber": [(8, 8, 9), (18, 18, 20), (32, 32, 35), (54, 54, 58), (104, 104, 110)],
    "yellow": [(84, 50, 0), (172, 112, 0), (240, 178, 8), (255, 212, 54), (255, 242, 168)],
    "blue": [(2, 8, 34), (8, 26, 84), (18, 54, 146), (52, 106, 208), (156, 200, 255)],
    "orange": [(70, 18, 0), (156, 52, 2), (232, 96, 10), (255, 146, 52), (255, 214, 160)],
    "walnut": [(26, 12, 6), (62, 33, 18), (104, 61, 35), (148, 97, 60), (200, 152, 108)],
    "leather": [(14, 10, 9), (34, 25, 22), (58, 43, 38), (92, 71, 62), (152, 126, 112)],
    "concrete": [(58, 58, 60), (98, 98, 100), (138, 138, 140), (176, 176, 176), (220, 220, 218)],
    "carbon": [(4, 5, 7), (15, 16, 19), (34, 36, 41), (68, 72, 80), (140, 148, 160)],
    "oil": [(30, 12, 0), (90, 44, 4), (164, 94, 12), (220, 150, 44), (255, 214, 130)],
    # light
    "cyan": [(0, 60, 110), (0, 150, 210), (40, 222, 255), (150, 244, 255), (245, 255, 255)],
    "magenta": [(110, 0, 70), (220, 10, 130), (255, 60, 170), (255, 150, 214), (255, 246, 252)],
    "amber": [(130, 40, 0), (236, 104, 0), (255, 168, 40), (255, 214, 130), (255, 252, 236)],
    "lime": [(10, 80, 0), (60, 180, 10), (140, 240, 50), (206, 255, 140), (250, 255, 240)],
    "glass": [(30, 44, 58), (70, 94, 114), (128, 154, 172), (194, 212, 224), (250, 254, 255)],
    "smoke": [(6, 8, 12), (18, 22, 30), (40, 48, 60), (84, 98, 118), (190, 206, 226)],
}


def ramp(name, t):
    stops = np.array(RAMP[name] if isinstance(name, str) else name, np.float32) / 255
    t = np.clip(np.asarray(t, np.float32), 0, 1) * (len(stops) - 1)
    i = np.minimum(t.astype(int), len(stops) - 2)
    k = (t - i)[..., None]
    return stops[i] * (1 - k) + stops[i + 1] * k


_b.ramp = ramp                                   # the base functions use the palette above


def grid(h, w):
    """(f, g) coordinates 0..1 across and down, at pixel centres."""
    g, f = np.mgrid[0:h, 0:w].astype(np.float32)
    return (f + 0.5) / w, (g + 0.5) / h


def flatc(h, w, rp, t=0.5):
    return ramp(rp, np.full((h, w), t))


# ------------------------------------------------------------------ materials (all return HxWx3, most of them tile)
def env(h, w, rp, contrast=1.0, base=0.46, horizon=0.0):
    """Polished metal or lacquer: a garage with strip lights overhead. Across: 1.5 turns (front in the middle). Down: facing up to facing down."""
    x = (np.linspace(0, 1, w) * 1.5 - 0.75)[None]; y = np.linspace(1, -1, h)[:, None]
    L = base + 0.12 * y + 0.22 * sstep(0.45, 0.95, y) - 0.40 * np.exp(-((y + 0.10 + horizon) / 0.13) ** 2) + 0.20 * np.exp(-((y + 0.55) / 0.22) ** 2) - 0.22 * sstep(0.75, 1.0, -y)
    for az, wd, k in ((-0.10, 0.026, 0.70), (0.17, 0.040, 0.42), (0.38, 0.030, 0.46), (-0.34, 0.040, 0.42), (0.03, 0.022, -0.16), (-0.21, 0.030, -0.24), (0.28, 0.030, -0.24), (0.50, 0.04, -0.2)):
        d = (x - az + 0.5) % 1.0 - 0.5
        L = L + k * np.exp(-(d / wd) ** 2) * sstep(-0.55, 0.0, y) * (1 - 0.45 * sstep(0.5, 1, y))
    L = L + 0.30 * np.exp(-((y - 0.52) / 0.05) ** 2) * (np.abs(((x * 4) % 1) - 0.5) < 0.40)               # ceiling strip lights
    return ramp(rp, np.clip(base + (L - base) * contrast, 0, 1) * np.ones((h, w)))


def carbon(h, w, n=24, rp="carbon", lv=0.44, k=0.30, seed=1):
    """2x2 twill carbon fibre, n tows across (a multiple of 4 tiles)."""
    f, g = grid(h, w); ny = max(4, int(round(n * h / w / 4)) * 4)
    u, v = f * n, g * ny; i, j = np.floor(u).astype(int), np.floor(v).astype(int); warp = ((i + j) % 4) < 2
    along = np.where(warp, (v + (i % 4)) % 4 / 4, (u + (j % 4)) % 4 / 4); acr = np.where(warp, u % 1, v % 1)
    L = np.where(warp, lv + k * 0.75, lv - k * 0.45) + 0.10 * np.sin(acr * math.pi) - 0.05 + 0.05 * np.sin(along * math.pi)
    L = L + 0.10 * (fbm(h, w, (3, 3), seed, 2, True) - 0.5) + 0.02 * np.sin(acr * 18)
    return ramp(rp, L)


def brushed(h, w, rp="alu", lv=0.60, k=0.16, seed=2, along=1, sheen=0.12):
    """Brushed metal, the grain running across (along=1) or down (0)."""
    if along == 0: return np.swapaxes(brushed(w, h, rp, lv, k, seed, 1, sheen), 0, 1)
    f, g = grid(h, w); n = vnoise(h, w, (h // 2, 5), seed, True) - 0.5; n2 = vnoise(h, w, (h // 5, 2), seed + 3, True) - 0.5
    return ramp(rp, lv + k * (1.1 * n + 0.8 * n2) + sheen * np.sin(f * TAU + 0.6) * 0.6)


TAU = 2 * math.pi


def painted(h, w, rp="red", lv=0.50, grad=0.10, peel=0.02, seed=3, streak=0.0):
    """Sprayed metal: a soft fall-off of light down the panel, faint orange peel, an optional reflected strip light."""
    f, g = grid(h, w); n = fbm(h, w, (max(3, h // 24), max(3, w // 24)), seed, 3, True) - 0.5
    L = lv + grad * (0.5 - g) * 2 + peel * 2 * n
    if streak: L = L + streak * np.exp(-((f - 0.22 - 0.10 * (g - 0.5)) / 0.05) ** 2) + streak * 0.5 * np.exp(-((f - 0.32 - 0.10 * (g - 0.5)) / 0.02) ** 2)
    return ramp(rp, L)


def rubber(h, w, lv=0.42, seed=4, grain=0.10):
    n = fbm(h, w, (12, 12), seed, 4, True) - 0.5
    return ramp("rubber", lv + grain * 2 * n)


def plastic(h, w, rp="black", lv=0.46, seed=5):
    """Moulded plastic: fine pebble."""
    n = vnoise(h, w, (h // 4, w // 4), seed, True) - 0.5
    return ramp(rp, lv + 0.14 * n)


def leather(h, w, rp="leather", lv=0.46, seed=6):
    n = np.abs(fbm(h, w, (14, 14), seed, 3, True) - 0.5) * 2; m = fbm(h, w, (3, 3), seed + 4, 2, True) - 0.5
    return ramp(rp, lv + 0.12 * m - 0.34 * np.clip(1 - n * 9, 0, 1))


def fabric(h, w, rp="red", lv=0.48, n=64, seed=7):
    """Woven cloth."""
    f, g = grid(h, w); ny = max(2, int(round(n * h / w / 2)) * 2); u, v = f * n, g * ny
    over_ = ((np.floor(u) + np.floor(v)) % 2) == 0
    L = np.where(over_, np.sin((v % 1) * math.pi), np.sin((u % 1) * math.pi))
    return ramp(rp, lv - 0.12 + 0.20 * L + 0.10 * (fbm(h, w, (4, 4), seed, 3, True) - 0.5))


def diamond(h, w, n=8, rp="alu", lv=0.50):
    """Tread plate: raised lozenges in turn. n across; tiles when n and the rows are even."""
    f, g = grid(h, w); ny = max(2, int(round(n * h / w / 2)) * 2); u, v = f * n, g * ny; i, j = np.floor(u), np.floor(v)
    x, y = (u % 1) - 0.5, (v % 1) - 0.5; s = np.where((i + j) % 2 == 0, 1, -1); a = (x + s * y) / math.sqrt(2); b = (x - s * y) / math.sqrt(2)
    d = 1 - np.hypot(a / 0.56, b / 0.15); m = np.clip(d * 5, 0, 1); base = ramp(rp, lv + 0.10 * (fbm(h, w, (8, 8), 2, 3, True) - 0.5))
    over(base, base * 0.55, np.clip(np.roll(np.roll(m, 4, 0), 3, 1) - m, 0, 1), 0.9)
    over(base, ramp(rp, lv + 0.22 + 0.26 * np.clip(-(b * 1.0 * s + 0) * 5 - y * 1.2, -1, 1)), m); return np.clip(base, 0, 1)


def checker(h, w, nx, ny, a=("black", 0.36), b=("white", 0.78), soft=1.2):
    f, g = grid(h, w); u, v = f * nx, g * ny; du, dv = (0.5 - np.abs(u % 1 - 0.5)) * w / nx, (0.5 - np.abs(v % 1 - 0.5)) * h / ny
    q = np.clip(np.where((np.floor(u) + np.floor(v)) % 2 == 0, -1, 1) * np.minimum(du, dv) / soft + 0.5, 0, 1)
    return mix(ramp(a[0], np.full((h, w), a[1])), ramp(b[0], np.full((h, w), b[1])), q)


def hazard(h, w, n=6, a=("yellow", 0.52), b=("black", 0.34), slope=1.0):
    """Warning stripes at 45 degrees (when the region's pixels are square)."""
    f, g = grid(h, w); t = (f * n + g * slope * n * h / w) % 1; q = np.clip((0.25 - np.abs(t - 0.5)) * w / n * 0.9 + 0.5, 0, 1)
    return mix(ramp(a[0], np.full((h, w), a[1])), ramp(b[0], np.full((h, w), b[1])), q)


# ------------------------------------------------------------------ fonts
def font(name, size):
    F_ = "C:/Windows/Fonts/"
    if name.startswith("din"):
        fo = ImageFont.truetype(F_ + "bahnschrift.ttf", int(max(4, size)))
        fo.set_variation_by_name({"din": "Bold", "dinc": "Bold Condensed", "dinsc": "Bold SemiCondensed"}[name]); return fo
    return ImageFont.truetype(F_ + {"black": "ariblk.ttf", "race": "seguibli.ttf", "heavy": "seguibl.ttf", "impact": "impact.ttf", "mono": "consolab.ttf"}.get(name, name), int(max(4, size)))


def _sdf_box(X, Z, x0, z0, x1, z1, r):
    qx = np.abs(X - (x0 + x1) / 2) - (x1 - x0) / 2 + r; qz = np.abs(Z - (z0 + z1) / 2) - (z1 - z0) / 2 + r
    return np.minimum(np.maximum(qx, qz), 0) + np.hypot(np.maximum(qx, 0), np.maximum(qz, 0)) - r


LOGOS = []                                       # every logo spot that was painted, for the placement guide


class Cv:
    """Canvas in metres. (0, 0) is the bottom left corner of the region as it sits on the model; x runs right, z up."""

    def __init__(s, atlas, reg, W, H, base=None, ppm=None, key=""):
        s.at, s.reg, s.W, s.H, s.key = atlas, reg, W, H, key
        rh, rw = atlas.dim(reg) if atlas is not None else (int(H * ppm), int(W * ppm))
        s.p = ppm or max(rh / H, rw / W); s.h, s.w = max(4, int(round(H * s.p))), max(4, int(round(W * s.p)))
        f, g = grid(s.h, s.w); s.f, s.g, s.X, s.Z = f, g, f * W, (1 - g) * H
        s.img = base(s.h, s.w) if callable(base) else (np.zeros((s.h, s.w, 3), np.float32) if base is None else base); s.al = None

    # masks ------------------------------------------------------------
    def sdf(s, d, soft=1.0): return np.clip(0.5 - d * s.p / soft, 0, 1).astype(np.float32)
    def rect(s, x0, z0, x1, z1, r=0.0): return s.sdf(_sdf_box(s.X, s.Z, x0, z0, x1, z1, min(r, (x1 - x0) / 2, (z1 - z0) / 2)))
    def ring(s, x, z, r, t): return s.sdf(np.abs(np.hypot(s.X - x, s.Z - z) - r) - t / 2)
    def disc(s, x, z, r): return s.sdf(np.hypot(s.X - x, s.Z - z) - r)
    def frame(s, x0, z0, x1, z1, t, r=0.0): return s.sdf(np.abs(_sdf_box(s.X, s.Z, x0, z0, x1, z1, r) + t / 2) - t / 2)
    def poly(s, pts): return poly_mask(s.h, s.w, [(x * s.p, (s.H - z) * s.p) for x, z in pts])
    def line(s, pts, t, closed=False): return line_mask(s.h, s.w, [(x * s.p, (s.H - z) * s.p) for x, z in pts], t * s.p, closed)
    def hexa(s, x, z, r, a0=0): return s.poly([(x + r * math.cos(a0 + i * math.pi / 3), z + r * math.sin(a0 + i * math.pi / 3)) for i in range(6)])

    def text_m(s, t, x, z, size, fnt="din", spacing=0.0, skew=0.0, rot=0.0, maxw=None, squeeze=1.0):
        """Text mask centred on (x, z) by its ink. size = height of a capital in metres."""
        k = 100; fo = font(fnt, k); b = fo.getbbox("H"); fs = size * s.p * k / (b[3] - b[1]); fo = font(fnt, fs)
        sp = spacing * size * s.p; ws = [fo.getlength(c) for c in t]; tot = int(sum(ws) + sp * (len(t) - 1) + fs * 2); H_ = int(fs * 2.4)
        im = Image.new("L", (tot, H_), 0); d = ImageDraw.Draw(im); px = fs
        if sp == 0: d.text((px, H_ / 2), t, font=fo, fill=255, anchor="lm")
        else:
            for c, w_ in zip(t, ws): d.text((px, H_ / 2), c, font=fo, fill=255, anchor="lm"); px += w_ + sp
        if skew: im = im.transform(im.size, Image.AFFINE, (1, skew, -skew * H_ / 2, 0, 1, 0), Image.BICUBIC)
        bb = im.getbbox()
        if not bb: return np.zeros((s.h, s.w), np.float32)
        im = im.crop(bb); sx = squeeze
        if maxw and im.width * sx > maxw * s.p: sx = maxw * s.p / im.width
        if sx != 1: im = im.resize((max(1, int(im.width * min(1, sx))), max(1, int(im.height * (sx if maxw else 1)))), Image.LANCZOS)
        if rot: im = im.rotate(rot, Image.BICUBIC, expand=True)
        out = Image.new("L", (s.w, s.h), 0); out.paste(im, (int(round(x * s.p - im.width / 2)), int(round((s.H - z) * s.p - im.height / 2))))
        return np.asarray(out, np.float32) / 255

    # paint ------------------------------------------------------------
    def fill(s, m, rp, lv=0.5, a=1.0):
        over(s.img, rp if isinstance(rp, np.ndarray) else ramp(rp, lv * np.ones((s.h, s.w)) if np.isscalar(lv) else lv), m, a); return s

    def dark(s, m, k=0.5, a=1.0): over(s.img, s.img * k, m, a); return s

    def shadow(s, m, d=0.004, soft=0.004, k=0.45):
        """Soft shadow of a raised shape, down and to the right."""
        n = max(1, int(d * s.p)); sh = blur(np.roll(np.roll(m, n, 0), max(1, n // 2), 1), max(0.8, soft * s.p)); over(s.img, s.img * (1 - k), np.clip(sh - m, 0, 1)); return s

    def up(s, m, rp, lv=0.55, edge=0.004, k=0.5, sh=0.45, fillimg=None):
        """Raised shape with a rounded edge `edge` metres wide."""
        s.shadow(m, edge * 0.8, edge * 0.8, sh); e = emboss(m, max(1.5, edge * s.p))
        over(s.img, (fillimg + k * 0.5 * e[..., None]) if fillimg is not None else ramp(rp, (lv if np.ndim(lv) else lv) + k * e), m); s.img[:] = np.clip(s.img, 0, 1); return s

    def down(s, m, k=0.55, edge=0.003, a=1.0, hi=0.35):
        """Engraved or pressed-in shape: darker, shadowed along its top edge, lit along its bottom edge."""
        e = emboss(m, max(1.5, edge * s.p)); over(s.img, s.img * k, m, a); s.img[:] = np.clip(s.img - hi * np.clip(e, 0, 1)[..., None] * m[..., None] * s.img, 0, 1)
        n = max(1, int(edge * s.p * 0.5)); lip = np.clip(np.roll(m, n, 0) - m, 0, 1); over(s.img, np.clip(s.img * 1.5 + 0.06, 0, 1), lip, 0.7 * a); return s

    def groove(s, pts, t=0.003, k=0.35, closed=False):
        """Panel gap: a dark line with a lit lower lip."""
        m = s.line(pts, t, closed); n = max(1, int(t * s.p * 0.8)); lip = np.clip(np.roll(np.roll(m, n, 0), n, 1) - m, 0, 1)
        over(s.img, np.clip(s.img * 1.35 + 0.03, 0, 1), lip, 0.6); over(s.img, s.img * k, m); return s

    def text(s, t, x, z, size, rp="white", lv=0.9, mode="print", a=1.0, edge=None, **kw):
        m = s.text_m(t, x, z, size, **kw)
        if mode == "print": s.fill(m, rp, lv, a)
        elif mode == "up": s.up(m, rp, lv, edge or size * 0.10)
        elif mode == "engrave": s.down(m, 0.42, edge or size * 0.08, a)
        return s

    def bolt(s, x, z, r, kind="hex", rp="steel", lv=0.60, a=0.3):
        """Screw and bolt heads: hex, allen, phillips, rivet."""
        m = s.hexa(x, z, r, a) if kind == "hex" else s.disc(x, z, r)
        if kind == "hex": s.up(s.disc(x, z, r * 1.28), rp, lv - 0.12, r * 0.2, 0.4, 0.5)
        s.up(m, rp, lv, r * 0.45, 0.55, 0.5)
        if kind == "allen": s.fill(s.hexa(x, z, r * 0.50, a), rp, 0.10)
        if kind == "phillips":
            for q in (a, a + math.pi / 2): s.fill(s.line([(x - r * .6 * math.cos(q), z - r * .6 * math.sin(q)), (x + r * .6 * math.cos(q), z + r * .6 * math.sin(q))], r * 0.28), rp, 0.12)
        return s

    def stitch(s, pts, L=0.010, t=0.0025, rp="white", lv=0.8, closed=False):
        """A row of stitches along a line of points."""
        P = [np.array(p, float) for p in pts] + ([np.array(pts[0], float)] if closed else []); m = np.zeros((s.h, s.w), np.float32)
        for a, b in zip(P, P[1:]):
            n = max(1, int(np.linalg.norm(b - a) / L))
            for i in range(n): m = np.maximum(m, s.line([tuple(a + (b - a) * (i + .18) / n), tuple(a + (b - a) * (i + .78) / n)], t))
        return s.up(m, rp, lv, t * 0.5, 0.3, 0.6)

    def scuffs(s, n=20, seed=1, k=0.10, L=0.05, t=0.0015, lo=-1.0):
        """A few light scratches and dark marks from use."""
        rng = np.random.default_rng(seed)
        for _ in range(n):
            x, z, q, l = rng.uniform(0, s.W), rng.uniform(0, s.H), rng.uniform(-0.5, 0.5), L * rng.uniform(0.3, 1); m = s.line([(x, z), (x + l * math.cos(q), z + l * math.sin(q))], t); c = k if rng.random() < 0.6 else k * lo
            s.img[:] = np.clip(s.img + c * m[..., None], 0, 1)
        return s

    def logo(s, x, z, w, h, finish="print", rp="white", lv=0.88, blank=None, name="", edge=None, mark=None, rot=0):
        """A CCR logo spot, w x h metres round (x, z), filled with one of the marks in CCR_Branding/Logos as large as fits, never stretched.
        mark: ccr, stack, wide, badge or name; by default the one that fills the spot best with GEAR GARAGE still readable at this size.
        finish: print (full colour), decal (one colour), up (raised), engrave (cut in), stitch (embroidered). blank(s) is only used if the logo files are missing.
        CCR_Branding/Official/ccr_logo.png (and ccr_logo_mono.png for the one-colour finishes), if it exists, takes every spot instead."""
        mono = "" if finish == "print" else "_mono"; own = logo_file("Official/ccr_logo" + mono + ".png") or logo_file("Official/ccr_logo.png"); q = s.at.dim(s.reg)[1] / s.w if s.at is not None else 1.0; best = None
        for k, (fn, cap) in MARKS.items() if own is None else {"official": ("", 0)}.items():
            im = own or logo_file("Logos/" + fn + mono + ".png")
            if im is None or (mark and k != mark and own is None) or (not mark and k in ("badge", "name")): continue
            e = min(w * s.p / im.width, h * s.p / im.height); small = cap and im.height * e * cap * q < 5.2
            if (mark or not small) and (best is None or im.width * im.height * e * e > best[0]): best = (im.width * im.height * e * e, k, im, e)
        LOGOS.append(dict(item=s.key, spot=name or s.reg, finish=finish, mark=best[1] if best else "blank", width_cm=round(w * 100, 1), height_cm=round(h * 100, 1), region=s.reg))
        if best is None:
            if blank: blank(s)
            return False
        _, k, src, e = best; im = src.resize((max(1, round(src.width * e)), max(1, round(src.height * e))), Image.LANCZOS)
        if rot: im = im.rotate(rot, Image.BICUBIC, expand=True)
        out = Image.new("RGBA", (s.w, s.h), (0, 0, 0, 0)); out.paste(im, (int(round(x * s.p - im.width / 2)), int(round((s.H - z) * s.p - im.height / 2)))); a = np.asarray(out, np.float32) / 255; m = a[..., 3]
        if finish == "print": over(s.img, a[..., :3], m)
        elif finish == "decal": s.fill(m, rp, lv)
        elif finish == "up": s.up(m, rp, lv, edge or h * 0.05)
        elif finish == "engrave": s.down(m, 0.30, edge or h * 0.03)
        elif finish == "stitch": f = 0.10 * np.sin((s.X + s.Z) / 0.0016); s.up(m, rp, lv + f, h * 0.03)
        return True

    def done(s):
        rh, rw = s.at.dim(s.reg); s.at.put(s.reg, np.clip(resize(np.clip(s.img, 0, 1), rh, rw), 0, 1), None if s.al is None else np.clip(resize(s.al, rh, rw), 0, 1)); return s


_lg = {}
MARKS = dict(ccr=("ccr_wordmark", 0), stack=("ccr_gear_garage_stacked", .155), wide=("ccr_gear_garage_wide", .34), badge=("ccr_gear_garage_badge", .10), name=("gear_garage", .6))   # file, height of the small lettering


def logo_file(n):
    """The logo, cropped to its ink. GEAR_LOGO (an environment variable) points at another folder, for trying a logo out."""
    d = os.environ.get("GEAR_LOGO", BRAND); p = os.path.join(d, n)
    if p not in _lg:
        _lg[p] = None
        if os.path.exists(p): im = Image.open(p).convert("RGBA"); _lg[p] = im.crop(im.getchannel("A").getbbox())
    return _lg[p]


# ------------------------------------------------------------------ whole-region painters for small parts
def fill_std(A, names):
    """{region: (painter, args..., {kwargs})}: env, flat, carbon, brushed, painted, rubber, plastic, leather, fabric, diamond, checker, hazard."""
    fn = dict(env=env, flat=flatc, carbon=carbon, brushed=brushed, painted=painted, rubber=rubber, plastic=plastic, leather=leather, fabric=fabric, diamond=diamond, checker=checker, hazard=hazard, wood=wood)
    for n, (k, *a) in names.items():
        at = next(x for x in A if n in x.tex["reg"]); kw = a.pop() if a and isinstance(a[-1], dict) else {}; h, w = at.dim(n); at.put(n, np.clip(fn[k](h, w, *a, **kw), 0, 1))


def halo(h, w, col, power=2.0, k=1.0):
    return glow_sprite(h, w, col, power=power, fade=k)


def gauge(c, x, z, r, label="PSI", a=0.6, face="white", lv=0.86):
    """A round instrument: bezel, ticks, red zone, needle."""
    c.up(c.disc(x, z, r), "steel", 0.62, r * 0.14); c.fill(c.disc(x, z, r * 0.82), face, lv); q = np.arctan2(c.X - x, c.Z - z); d = np.hypot(c.X - x, c.Z - z); t = (q / math.radians(130) + 1) / 2
    c.fill(c.sdf(np.abs(d - r * 0.68) - r * 0.045) * (t > 0.74) * (t < 1), "red", 0.5); tk = np.abs(((t * 10 + .5) % 1) - .5) / 10 * math.radians(260) * d
    c.fill(c.sdf(tk - r * 0.022) * (np.abs(d - r * 0.66) < r * 0.11) * (t > -0.02) * (t < 1.02), "black", 0.2); an = math.radians(130) * (2 * a - 1)
    c.fill(c.line([(x - .2 * r * math.sin(an), z - .2 * r * math.cos(an)), (x + .62 * r * math.sin(an), z + .62 * r * math.cos(an))], r * 0.07), "red", 0.45); c.fill(c.disc(x, z, r * 0.11), "black", 0.3)
    if label: c.text(label, x, z - r * 0.42, r * 0.20, "black", 0.25)


# ------------------------------------------------------------------ pictograms that finish a logo spot until there is a logo (masks on a Cv)
def ic_flame(c, x, z, s):
    P = [(0, -.50), (.30, -.36), (.38, -.06), (.24, .20), (.20, .06), (.08, .28), (.06, .52), (-.14, .28), (-.22, .02), (-.28, .12), (-.38, -.12), (-.28, -.38)]
    m = c.poly([(x + a * s, z + b * s) for a, b in _sm(P, 60)]); Q = [(0, -.42), (.15, -.34), (.17, -.16), (.05, .02), (.02, .12), (-.12, -.06), (-.17, -.22), (-.12, -.36)]
    return np.clip(m - c.poly([(x + a * s, z + b * s) for a, b in _sm(Q, 40)]), 0, 1)


def _sm(P, n):
    P = np.array(P, float); m = len(P); out = []
    for k in range(n):
        t = k / n * m; i = int(t); f = t - i; a, b, c, d = (P[(i + j) % m] for j in (-1, 0, 1, 2)); out.append(0.5 * (2 * b + (c - a) * f + (2 * a - 5 * b + 4 * c - d) * f * f + (3 * b - a - 3 * c + d) * f ** 3))
    return [tuple(q) for q in out]


def ic_drop(c, x, z, s):
    t = np.linspace(0, TAU, 60, endpoint=False); m = c.poly([(x + s * .36 * math.sin(q) * math.sin(q / 2) ** 1.1, z + s * (.50 * math.cos(q))) for q in t])
    return np.clip(m - c.line([(x - .13 * s, z - .20 * s), (x - .06 * s, z - .30 * s), (x + .04 * s, z - .32 * s)], .05 * s), 0, 1)


def ic_wrench(c, x, z, s, rot=0.785):
    """Open-ended spanner with a ring at the other end, s long."""
    co, si = math.cos(rot), math.sin(rot); P = lambda a, b: (x + (a * co - b * si) * s, z + (a * si + b * co) * s)
    m = np.maximum(c.line([P(-.34, 0), P(.34, 0)], .13 * s), np.maximum(c.disc(*P(-.36, 0), .145 * s), c.disc(*P(.36, 0), .165 * s)))
    return np.clip(m - c.disc(*P(-.36, 0), .075 * s) - c.poly([P(.31, -.065), P(.31, .065), P(.60, .085), P(.60, -.085)]), 0, 1)


def ic_wrenches(c, x, z, s):
    a, b = ic_wrench(c, x, z, s, .785), ic_wrench(c, x, z, s, 2.356); return np.maximum(a, np.clip(b - blur(a, .012 * s * c.p) * 3, 0, 1))


def ic_piston(c, x, z, s):
    m = c.rect(x - .26 * s, z + .10 * s, x + .26 * s, z + .50 * s, .05 * s)
    for k in (.40, .32, .24): m = np.clip(m - c.rect(x - .30 * s, z + (k - .014) * s, x + .30 * s, z + (k + .014) * s), 0, 1)
    rod_ = c.poly([(x - .065 * s, z + .16 * s), (x + .065 * s, z + .16 * s), (x + .10 * s, z - .26 * s), (x - .10 * s, z - .26 * s)]); m = np.maximum(np.clip(m - c.disc(x, z + .15 * s, .10 * s), 0, 1), np.maximum(c.disc(x, z + .15 * s, .075 * s), rod_))
    return np.clip(np.maximum(m, c.disc(x, z - .34 * s, .17 * s)) - c.disc(x, z - .34 * s, .085 * s), 0, 1)


def ic_star(c, x, z, s, n=5, k=.42):
    return c.poly([(x + (s * .5 if i % 2 == 0 else s * .5 * k) * math.sin(i * math.pi / n), z + (s * .5 if i % 2 == 0 else s * .5 * k) * math.cos(i * math.pi / n)) for i in range(2 * n)])


def ic_laurel(c, x, z, s, n=8, gap=34):
    """Two branches of leaves round (x, z), open at the top, s = width."""
    m = np.zeros((c.h, c.w), np.float32)
    for q in (-1, 1):
        for i in range(n):
            a = math.radians(180 - q * (14 + (180 - 14 - gap) * i / (n - 1))); r = .42 * s; px, pz = x + r * math.sin(a), z + r * math.cos(a); t = a - q * math.radians(90)
            for o in (-1, 1) if i else (1,):
                d = t + q * 0 + o * math.radians(34); L_, W_ = .155 * s, .030 * s; ex, ez = px + L_ * math.sin(d), pz + L_ * math.cos(d); nx, nz = math.cos(d), -math.sin(d); mx, mz = (px + ex) / 2, (pz + ez) / 2
                m = np.maximum(m, c.poly(_sm([(px, pz), (mx + nx * W_, mz + nz * W_), (ex, ez), (mx - nx * W_, mz - nz * W_)], 16)))
    return m


def ic_flag(c, x, z, s, nx=6, ny=4):
    """A waving chequered flag on a pole: (ink mask, outline mask)."""
    u = (c.X - x) / s + .40; w_ = .05 * np.sin(u * 7.5); v = ((c.Z - z) / s - w_ + .06) / .50 + .25; ins = c.sdf(np.maximum(np.maximum(-u, u - .86), np.maximum(-v, v - 1) * .5) * s)
    q = ((np.floor(u / .86 * nx) + np.floor(v * ny)) % 2 == 0) * 1.0; pole = c.line([(x - .42 * s, z + .44 * s), (x - .42 * s, z - .52 * s)], .045 * s); return np.maximum(q * ins, pole), np.maximum(ins, pole)


def flammable(c, x, z, s):
    """Hazard diamond with a flame."""
    d = lambda k: c.poly([(x, z + s * k), (x + s * k, z), (x, z - s * k), (x - s * k, z)]); c.fill(d(.5), "white", .9); c.fill(d(.46), "red", .5); c.fill(np.clip(d(.43) - d(.41), 0, 1), "white", .9); c.fill(ic_flame(c, x, z + .05 * s, .40 * s), "white", .95); c.text("3", x, z - .30 * s, .09 * s, "white", .95); return c
