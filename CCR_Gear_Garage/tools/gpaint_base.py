"""CCR Gear Garage - low-level painting helpers (noise, masks, embossing, the texture atlas), from the JBD home decor kit. Used by gpaint.py.

Every item texture is painted at 4x and reduced. A region is (x0, y0, x1, y1) in final pixels, y down.
Ramps are dark-to-light colour stops; the metals are painted as a small "studio reflection" panorama that
gkit looks up by surface normal, so curved chrome and lacquer read as polished.
"""
import math, os
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

S = 4
HERE = os.path.dirname(os.path.abspath(__file__))
F = "C:/Windows/Fonts/"


def C(*c):
    return np.array(c, np.float32) / 255


def ramp(name, t):                               # gpaint.py replaces this with the one that knows the palette
    stops = np.array(name, np.float32) / 255
    t = np.clip(np.asarray(t, np.float32), 0, 1) * (len(stops) - 1)
    i = np.minimum(t.astype(int), len(stops) - 2)
    k = (t - i)[..., None]
    return stops[i] * (1 - k) + stops[i + 1] * k


def mix(a, b, t):
    t = np.asarray(t, np.float32)
    if t.ndim and t.ndim < max(np.ndim(a), np.ndim(b)):
        t = t[..., None]
    return a * (1 - t) + b * t


def sstep(a, b, x):
    t = np.clip((x - a) / (b - a), 0, 1)
    return t * t * (3 - 2 * t)


def blur(a, r):
    """Gaussian blur of a float array (HxW or HxWxC), r in supersampled pixels, via separable numpy convolution."""
    if r <= 0:
        return a
    n = int(r * 3) | 1
    x = np.arange(-n, n + 1); k = np.exp(-(x / r) ** 2 / 2); k /= k.sum()
    two = a.ndim == 2
    a = a[..., None] if two else a
    for ax in (0, 1):
        n2 = min(n, a.shape[ax] - 1)
        kk = k[n - n2:n + n2 + 1]; kk = kk / kk.sum()
        p = np.pad(a, [(n2, n2) if i == ax else (0, 0) for i in range(3)], mode="reflect")
        out = np.zeros_like(a)
        for i, w in enumerate(kk):
            sl = [slice(None)] * 3; sl[ax] = slice(i, i + a.shape[ax])
            out += w * p[tuple(sl)]
        a = out
    return a[..., 0] if two else a


def vnoise(h, w, cells, seed=0, tile=False):
    """Smooth value noise 0..1; cells = (cells down, cells across)."""
    rng = np.random.default_rng(seed)
    ch, cw = (cells, cells) if np.isscalar(cells) else cells
    ch, cw = max(1, int(ch)), max(1, int(cw))
    g = rng.random((ch + 1, cw + 1)).astype(np.float32)
    if tile:
        g[-1] = g[0]; g[:, -1] = g[:, 0]
    y = np.linspace(0, ch, h, endpoint=False); x = np.linspace(0, cw, w, endpoint=False)
    yi, xi = y.astype(int), x.astype(int)
    fy, fx = y - yi, x - xi
    fy = (fy * fy * (3 - 2 * fy))[:, None]; fx = (fx * fx * (3 - 2 * fx))[None]
    a = g[yi][:, xi]; b = g[yi][:, xi + 1]; c = g[yi + 1][:, xi]; d = g[yi + 1][:, xi + 1]
    return (a * (1 - fx) + b * fx) * (1 - fy) + (c * (1 - fx) + d * fx) * fy


def fbm(h, w, cells, seed=0, octv=4, tile=False):
    ch, cw = (cells, cells) if np.isscalar(cells) else cells
    out, amp, tot = 0, 1.0, 0
    for o in range(octv):
        out = out + amp * vnoise(h, w, (ch * 2 ** o, cw * 2 ** o), seed + o * 17, tile)
        tot += amp; amp *= 0.5
    return out / tot


# ------------------------------------------------------------------ shapes
def poly_mask(h, w, pts):
    """Antialiased mask of a polygon in supersampled pixel coordinates (x, y down)."""
    k = 3
    im = Image.new("L", (w * k, h * k), 0)
    ImageDraw.Draw(im).polygon([(float(x) * k, float(y) * k) for x, y in pts], fill=255)
    return np.asarray(im.resize((w, h), Image.LANCZOS), np.float32) / 255


def edt_approx(mask, steps=40):
    """Rough inside distance (pixels) by repeated erosion - enough for soft bevels."""
    m = mask > 0.5
    d = np.zeros(m.shape, np.float32)
    cur = m.copy()
    for i in range(steps):
        d += cur
        p = np.pad(cur, 1)
        if i % 2:
            cur = p[1:-1, 1:-1] & p[:-2, 1:-1] & p[2:, 1:-1] & p[1:-1, :-2] & p[1:-1, 2:]
        else:
            cur = (p[1:-1, 1:-1] & p[:-2, 1:-1] & p[2:, 1:-1] & p[1:-1, :-2] & p[1:-1, 2:]
                   & p[:-2, :-2] & p[2:, 2:] & p[:-2, 2:] & p[2:, :-2])
        if not cur.any():
            break
    return d


def emboss(mask, width, light=(-0.6, -0.8), soft=1.0):
    """Shading -1..1 for a raised shape with a rounded edge of `width` pixels."""
    d = np.clip(edt_approx(mask, int(width) + 2) / max(width, 1), 0, 1)
    h = np.sqrt(np.clip(1 - (1 - d) ** 2, 0, 1)) * width
    h = blur(h, soft)
    gy, gx = np.gradient(h)
    return np.clip(gx * light[0] * -1 + gy * light[1] * -1, -1, 1)


def line_mask(h, w, pts, width, closed=False):
    k = 3
    im = Image.new("L", (w * k, h * k), 0)
    d = ImageDraw.Draw(im)
    q = [(float(x) * k, float(y) * k) for x, y in pts]
    if closed:
        q.append(q[0])
    d.line(q, fill=255, width=max(1, int(round(width * k))), joint="curve")
    r = width * k / 2
    for x, y in q:
        d.ellipse([x - r, y - r, x + r, y + r], fill=255)
    return np.asarray(im.resize((w, h), Image.LANCZOS), np.float32) / 255


def disc(h, w, cx, cy, r, soft=1.0):
    y, x = np.mgrid[0:h, 0:w]
    return np.clip((r - np.hypot(x - cx + 0.5, y - cy + 0.5)) / soft + 0.5, 0, 1).astype(np.float32)


def ellipse(h, w, cx, cy, rx, ry, soft=1.0):
    y, x = np.mgrid[0:h, 0:w]
    r = np.hypot((x - cx + 0.5) / rx, (y - cy + 0.5) / ry)
    return np.clip((1 - r) * min(rx, ry) / soft + 0.5, 0, 1).astype(np.float32)


def text_mask(h, w, s, font, size, cx, cy, spacing=0, rot=0, stroke=0):
    """Centred text mask; size in supersampled pixels."""
    fo = ImageFont.truetype(F + font if not os.path.isabs(font) else font, int(size))
    im = Image.new("L", (w, h), 0)
    d = ImageDraw.Draw(im)
    if spacing:
        ws = [d.textlength(c, font=fo) + spacing for c in s]
        x = cx - (sum(ws) - spacing) / 2
        for c, cw in zip(s, ws):
            d.text((x, cy), c, font=fo, fill=255, anchor="lm", stroke_width=stroke); x += cw
    else:
        d.text((cx, cy), s, font=fo, fill=255, anchor="mm", stroke_width=stroke)
    if rot:
        im = im.rotate(rot, Image.BICUBIC, center=(cx, cy))
    return np.asarray(im, np.float32) / 255


def glyph_mask(h, w, s, font, size, box_w=None):
    """Text fitted tightly and centred by its ink box."""
    fo = ImageFont.truetype(F + font, int(size))
    x0, y0, x1, y1 = fo.getbbox(s)
    if box_w and x1 - x0 > box_w:
        fo = ImageFont.truetype(F + font, int(size * box_w / (x1 - x0)))
        x0, y0, x1, y1 = fo.getbbox(s)
    im = Image.new("L", (w, h), 0)
    ImageDraw.Draw(im).text(((w - (x1 - x0)) / 2 - x0, (h - (y1 - y0)) / 2 - y0), s, font=fo, fill=255)
    return np.asarray(im, np.float32) / 255


def resize(a, h, w):
    """Float image resize through PIL (per channel)."""
    if a.ndim == 2:
        return np.asarray(Image.fromarray(a.astype(np.float32), "F").resize((w, h), Image.LANCZOS))
    return np.stack([resize(a[..., i], h, w) for i in range(a.shape[-1])], -1)


# ------------------------------------------------------------------ materials
def marble(h, w, rampname="marble", seed=0, veins=0.5, tile=False, vein_ramp=None):
    n = fbm(h, w, (3, 3), seed, 5, tile)
    n2 = fbm(h, w, (2, 4), seed + 40, 5, tile)
    v = np.abs(n - 0.5) * 2
    v2 = np.abs(n2 - 0.52) * 2
    L = 0.74 + 0.14 * (n2 - 0.5) - veins * 0.55 * np.exp(-(v / 0.035) ** 1.1) - veins * 0.3 * np.exp(-(v2 / 0.02) ** 1.1)
    out = ramp(rampname, L)
    if vein_ramp:
        out = mix(out, ramp(vein_ramp, np.full((h, w), 0.6)), np.clip(veins * np.exp(-(v / 0.018) ** 1.2), 0, 0.8))
    return out


def wood(h, w, rampname="walnut", seed=0, rings=7, level=0.5, along=1):
    """Grain runs across the array (along = 1) or down it (0)."""
    if along == 0:
        return np.transpose(wood(w, h, rampname, seed, rings, level, 1), (1, 0, 2))
    n = fbm(h, w, (rings, 2), seed, 3)
    streak = blur(np.random.default_rng(seed).random((h, w)).astype(np.float32), 0.6)
    k = 25
    streak = np.stack([np.roll(streak, i, 1) for i in range(0, k * 3, 3)]).mean(0)
    L = level + 0.30 * (np.sin(n * 24) * 0.5) * 0.8 + 1.6 * (streak - 0.5)
    return ramp(rampname, L)


def over(dst, col, mask, a=1.0):
    """Composite colour (constant or array) over dst through mask, in place."""
    m = np.clip(mask * a, 0, 1)[..., None]
    dst[:] = dst * (1 - m) + col * m


def raised(dst, mask, rampname, width, level=0.55, k=0.5, shadow=0.45, off=(3, 4), soft=3):
    """A raised, rounded, softly shadowed shape in a ramp's colours."""
    sh = blur(np.roll(np.roll(mask, off[1], 0), off[0], 1), soft)
    over(dst, dst * 0.35, np.clip(sh - mask, 0, 1), shadow * 1.6)
    e = emboss(mask, width)
    over(dst, ramp(rampname, level + k * e), mask)


def glow_sprite(h, w, col, core=0.10, power=2.2, fade=1.0):
    """Round halo for the Additive draw mode: black edge, coloured centre (RGBA, alpha = brightness)."""
    y, x = np.mgrid[0:h, 0:w]
    r = np.hypot((x + 0.5) / w * 2 - 1, (y + 0.5) / h * 2 - 1)
    v = np.clip(1 - r, 0, 1) ** power * fade
    c = np.array(col, np.float32) / 255
    rgb = v[..., None] * c
    return np.concatenate([rgb, np.clip(v * 1.0, 0, 1)[..., None]], -1)


def glass(h, w, rampname="glass", base=0.10, streaks=((0.18, 0.030, 0.75), (0.25, 0.012, 0.45), (0.72, 0.05, 0.28)), rim=0.35, tint=None):
    """(colour, opacity) for a lathe of glass: f = half a turn, g = top to bottom."""
    f, g = ((np.arange(w) + 0.5) / w)[None], ((np.arange(h) + 0.5) / h)[:, None]
    o = np.full((h, w), base, np.float32)
    for c, wd, k in streaks:
        o = o + k * np.exp(-((f - c - 0.03 * np.sin(g * 3)) / wd) ** 2) * sstep(0.03, 0.22, g) * (1 - sstep(0.62, 0.92, g))
    o = o + rim * np.exp(-(g / 0.05) ** 2) + rim * np.exp(-((1 - g) / 0.04) ** 2)
    col = ramp(rampname, 0.82 + 0.18 * np.clip(o * 1.5, 0, 1))
    if tint is not None:
        col = mix(col, np.array(tint, np.float32) / 255 * np.ones((h, w, 3), np.float32), 0.35 * (1 - np.clip(o * 2, 0, 1)))
    return np.clip(col, 0, 1), np.clip(o, 0, 0.95)


# ------------------------------------------------------------------ atlas
class Atlas:
    def __init__(self, tex):
        self.tex = tex
        w, h = tex["size"]
        ch = 4 if tex["kind"] in ("halo", "cutout") else 3
        self.a = np.zeros((h * S, w * S, ch), np.float32)
        self.op = np.ones((h * S, w * S), np.float32) if tex["kind"] == "glass" else None

    def box(self, name):
        x0, y0, x1, y1 = self.tex["reg"][name]
        return slice(int(y0 * S), int(y1 * S)), slice(int(x0 * S), int(x1 * S))

    def dim(self, name):
        x0, y0, x1, y1 = self.tex["reg"][name]
        return int((y1 - y0) * S), int((x1 - x0) * S)

    def put(self, name, img, opacity=None):
        ys, xs = self.box(name)
        c = self.a.shape[2]
        if img.shape[-1] < c:
            img = np.concatenate([img, np.ones((*img.shape[:2], 1), np.float32)], -1)
        self.a[ys, xs] = img[..., :c]
        if opacity is not None and self.op is not None:
            self.op[ys, xs] = opacity

    def view(self, name):
        ys, xs = self.box(name)
        return self.a[ys, xs]

    def save(self, path):
        w, h = self.tex["size"]
        a = np.clip(self.a, 0, 1)
        if a.shape[2] == 4 and self.tex["kind"] == "cutout":      # no dark fringe: bleed colour outward under the alpha
            al = a[..., 3:]
            bl, ba = blur(a[..., :3] * al, 6), blur(al, 6)
            fill = np.where(ba > 1e-3, bl / np.maximum(ba, 1e-3), a[..., :3])
            a = np.concatenate([np.where(al > 0.5, a[..., :3], fill), al], -1)
        im = Image.fromarray((a * 255 + 0.5).astype(np.uint8), "RGBA" if a.shape[2] == 4 else "RGB")
        im = im.resize((w, h), Image.LANCZOS)
        if a.shape[2] == 3:
            im = im.filter(ImageFilter.UnsharpMask(0.6, 45, 0))
        if path.lower().endswith(".jpg"):
            im.convert("RGB").save(path, quality=95, subsampling=0)
        else:
            im.save(path)
        if self.op is not None:
            o = Image.fromarray((np.clip(self.op, 0, 1) * 255 + 0.5).astype(np.uint8), "L").resize((w, h), Image.LANCZOS)
            return o
        return None
