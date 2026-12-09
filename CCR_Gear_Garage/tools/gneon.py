"""CCR neon logo - glowing tube letters, pink at the top fading to cyan at the bottom (system Python: numpy + Pillow + OpenCV).

  python gneon.py

Writes into CCR_Branding/Neon (sizes are powers of two, so they can go straight onto a There texture):

  ccr_neon_round        round letters, like the "NEON" text-style picture: CCR over CROSS COUNTRY RACERS   2048 x 1024
  ccr_neon_block        the CCR block letters from gbrand.py, as neon outlines: same layout              2048 x 1024
  ..._ccr               CCR alone                                                                         2048 x 1024
  ..._name              CROSS COUNTRY RACERS alone, as outlined letters                                    2048 x 512
  ..._transparent       each of the above with the glow on a clear background (for laying over other art)

Each letter is drawn as a solid shape, then only its edge is kept as a thin tube; the tube is lit and blurred at several sizes.
"""
import math, os
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(os.path.dirname(HERE), "CCR_Branding", "Neon")
W, H, SS = 2048, 1024, 2                                       # picture size, supersampling for the letter shapes
TOP, MID, BOT = (1.00, 0.22, 0.78), (0.62, 0.30, 1.00), (0.10, 0.86, 1.00)   # pink -> violet -> cyan
BG_IN, BG_OUT = (0.135, 0.105, 0.255), (0.030, 0.025, 0.075)                # dark indigo wall, lighter in the middle
TAGLINE = "CROSS COUNTRY RACERS"


# ---------- shapes (drawn at SS x size, 0/255) ----------

def canvas(): return Image.new("L", (W * SS, H * SS), 0)


def round_ccr(cap, cx, base):
    """Geometric C C R (circle Cs, like the picture), cap high, centred on cx, baseline at base. Returns the solid mask."""
    k = SS; cap *= k; cx *= k; base *= k
    w = 0.125 * cap                                            # letter weight
    gap = 0.20 * cap
    rc = cap / 2; open_deg = 40
    cw = rc + rc * math.cos(math.radians(open_deg))            # width of a C
    rw = 0.60 * cap                                            # width of the R
    total = 2 * cw + rw + 2 * gap
    x = cx - total / 2; top = base - cap
    m = canvas(); d = ImageDraw.Draw(m)
    for _ in range(2):                                         # two Cs
        ox, oy = x + rc, top + rc
        d.pieslice((ox - rc, oy - rc, ox + rc, oy + rc), open_deg, 360 - open_deg, fill=255)
        d.ellipse((ox - rc + w, oy - rc + w, ox + rc - w, oy + rc - w), fill=0)
        x += cw + gap
    # R: stem, bowl (bars + half ring), leg
    bh = 0.56 * cap; rb = bh / 2; bx = x + rw - rb - 0.02 * cap
    d.rectangle((x, top, x + w, base), fill=255)
    d.rectangle((x, top, bx, top + w), fill=255)
    d.rectangle((x, top + bh - w, bx, top + bh), fill=255)
    d.pieslice((bx - rb, top, bx + rb, top + bh), 270, 90, fill=255)
    d.pieslice((bx - rb + w, top + w, bx + rb - w, top + bh - w), 270, 90, fill=0)
    leg = Image.new("L", m.size, 0); ImageDraw.Draw(leg).line(((bx - 0.10 * cap, top + bh - w * 0.6), (x + rw + 0.02 * cap, base + w)), fill=255, width=int(w * 1.06))
    leg = np.array(leg); leg[int(base):] = 0
    return np.maximum(np.array(m), leg)


def block_ccr(cap, cx, base):
    """The CCR block letters from gbrand.py (slanted, cut corners), same placement rules as round_ccr."""
    import gbrand as g
    k = SS; e = cap * k; wd = (g.WCCR + g.SL) * e
    x0 = cx * k - wd / 2; y0 = base * k
    P = lambda pts, i: [(x0 + (a + i * g.ADV + g.SL * b) * e, y0 - b * e) for a, b in pts]
    m = canvas(); d = ImageDraw.Draw(m)
    for i, gl in enumerate((g.C, g.C, g.R)): d.polygon(P(gl, i), fill=255)
    d.polygon(P(g.R_HOLE, 2), fill=0)
    return np.array(m)


def font(cap, weight):
    """Bahnschrift at the given weight, sized so a capital H is cap pixels high (at SS x)."""
    f = ImageFont.truetype("C:/Windows/Fonts/bahnschrift.ttf", 100); f.set_variation_by_name(weight)
    hb = f.getbbox("H"); f = ImageFont.truetype("C:/Windows/Fonts/bahnschrift.ttf", int(cap * SS * 100 / (hb[3] - hb[1])))
    f.set_variation_by_name(weight); return f


def text_width(text, cap, weight, spacing):
    f = font(cap, weight); return (sum(f.getlength(c) for c in text) + spacing * cap * SS * (len(text) - 1)) / SS


def text_mask(text, cap, cx, cy, slant=0.0, weight="Light", spacing=0.42):
    """A line of capitals, centred on (cx, cy) (cy = half way up the capitals). Returns the 0/255 mask at SS x and its left/right ends."""
    k = SS; f = font(cap, weight)
    sp = spacing * cap * k; ws = [f.getlength(c) for c in text]; tw = sum(ws) + sp * (len(text) - 1)
    m = canvas(); d = ImageDraw.Draw(m); x = cx * k - tw / 2
    for c, wc in zip(text, ws): d.text((x, cy * k), c, font=f, fill=255, anchor="lm"); x += wc + sp
    if slant: m = m.transform(m.size, Image.AFFINE, (1, slant, -slant * cy * k, 0, 1, 0), Image.BICUBIC)
    return np.array(m), (cx - tw / k / 2, cx + tw / k / 2)


def tagline(text, cap, cx, cy, slant=0.0, weight="Light", spacing=0.42):
    """A line of thin capitals: the letters themselves are the tube. Returns a 0..1 mask at 1x."""
    m, ends = text_mask(text, cap, cx, cy, slant, weight, spacing)
    return down(m.astype(np.float32) / 255), ends


# ---------- solid shape -> thin tube ----------

def sdist(mask):
    """Signed distance in pixels: negative inside the shape, positive outside."""
    inside = (mask > 127).astype(np.uint8)
    return cv2.distanceTransform(1 - inside, cv2.DIST_L2, 5) - cv2.distanceTransform(inside, cv2.DIST_L2, 5)


def tube(mask, thick, round_r):
    """Edge of the shape as a tube thick pixels wide (at 1x); corners rounded by round_r, like bent glass."""
    k = SS; sd = sdist(mask)
    if round_r:                                                # round the corners: shrink, grow back, grow, shrink back
        sd = sdist(((sd + round_r * k) < 0).astype(np.uint8) * 255) - round_r * k
        sd = sdist(((sd - round_r * k) < 0).astype(np.uint8) * 255) + round_r * k
    t = np.clip(thick * k / 2 - np.abs(sd) + 0.5, 0, 1)
    return down(t)


def down(a): return cv2.resize(a.astype(np.float32), (W, H), interpolation=cv2.INTER_AREA)


# ---------- light ----------

def blur(a, s): return cv2.GaussianBlur(a, (0, 0), s)


def gradient(y0, y1):
    """Per-pixel tube colour: TOP at y0, MID halfway, BOT at y1 (rows), held beyond."""
    t = np.clip((np.arange(H, dtype=np.float32) - y0) / (y1 - y0), 0, 1)[:, None, None]
    a, b, c = (np.array(v, np.float32) for v in (TOP, MID, BOT))
    col = np.where(t < 0.5, a + (b - a) * (t / 0.5), b + (c - b) * ((t - 0.5) / 0.5))
    return np.broadcast_to(col, (H, W, 3))


def flicker(seed, amount=0.35, scale=90):
    """Slow brightness changes along the tubes, so they don't look stamped out."""
    rng = np.random.default_rng(seed)
    n = rng.random((H // scale + 2, W // scale + 2)).astype(np.float32)
    n = cv2.resize(n, (W, H), interpolation=cv2.INTER_CUBIC)
    return 1 - amount / 2 + amount * np.clip(n, 0, 1)


def light(t, col, gain=1.0, haze=1.0):
    """Light given off by tube t in colour col: white-hot core, tight halo, wide glow, room haze (scaled by haze)."""
    core = t[..., None] * (col * 0.35 + 0.65) * 2.4
    glow = (blur(t, 2.0) * 2.6 + blur(t, 6) * 2.4 + blur(t, 16) * 2.6 + blur(t, 45) * 3.0 + blur(t, 120) * 3.2 * haze)[..., None] * col
    return (core + glow) * gain


def glints(pts, size):
    """Small four-point stars where the light catches (like the flares in the picture)."""
    g = np.zeros((H, W), np.float32)
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    for x, y, s in pts:
        dx, dy = np.abs(xx - x), np.abs(yy - y)
        r = size * s
        g += np.exp(-(dx / r) ** 2 * 60 - (dy / r) ** 2 * 0.9) + np.exp(-(dy / r) ** 2 * 60 - (dx / r) ** 2 * 0.9) * 0.55
        g += np.exp(-((dx ** 2 + dy ** 2) / (r * 0.12) ** 2)) * 2
    return g


def background():
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    r = np.sqrt(((xx - W / 2) / (W * 0.62)) ** 2 + ((yy - H * 0.48) / (H * 0.70)) ** 2)
    t = np.clip(r, 0, 1)[..., None] ** 1.3
    a, b = np.array(BG_IN, np.float32), np.array(BG_OUT, np.float32)
    bg = a + (b - a) * t
    bg += (np.random.default_rng(7).random((H, W, 1)).astype(np.float32) - 0.5) * 0.012   # fine grain, stops banding
    return bg


def finish(bg, lit):
    """Light over the wall: bright light runs to white instead of clipping flat."""
    return 1 - (1 - bg) * np.exp(-lit)


def save(img, name):
    os.makedirs(OUT, exist_ok=True)
    Image.fromarray((np.clip(img, 0, 1) * 255 + 0.5).astype(np.uint8)).save(os.path.join(OUT, name + ".png"))


def save_clear(lit, name):
    """Glow on a clear background: colour from the light, see-through where it is dark."""
    rgb = 1 - np.exp(-lit)
    a = np.clip(rgb.max(axis=2), 0, 1)
    c = np.where(a[..., None] > 1e-4, rgb / np.maximum(a[..., None], 1e-4), 0)
    out = np.dstack([np.clip(c, 0, 1), a])
    Image.fromarray((out * 255 + 0.5).astype(np.uint8), "RGBA").save(os.path.join(OUT, name + "_transparent.png"))


# ---------- the logos ----------

def corner_glints(t):
    """Sparkles on the tube: one at the top-left-most point, a smaller one at the bottom-right-most."""
    ys, xs = np.nonzero(t > 0.6); s = xs + ys
    return [(xs[s.argmin()], ys[s.argmin()], 1.0), (xs[s.argmax()], ys[s.argmax()], 0.7)]


def set_size(w, h):
    global W, H; W, H = w, h


def build(name, solid, cap, base, thick, round_r, tag_slant=None, glint=None, haze=1.0):
    """solid: the letters as a filled 0/255 mask (SS x). Their edge becomes the tube, coloured pink (top, base - cap) to cyan (base).
    tag_slant: None for no tagline, else the slant of CROSS COUNTRY RACERS under the letters. glint: sparkle size (default from cap)."""
    t = tube(solid, thick, round_r)
    glint_pts = corner_glints(t)
    t = t * flicker(3)
    col = gradient(base - cap * 1.02, base + cap * 0.02)
    lit = light(t, col, haze=haze)

    if tag_slant is not None:                                 # tagline: thin pink tube with lines either side
        ty = base + cap * 0.36
        tg, (x0, x1) = tagline(TAGLINE, cap * 0.135, W / 2, ty, slant=tag_slant)
        rule = np.zeros((H, W), np.float32); dd = 0.06 * cap; ln = 0.22 * cap; th = max(2, int(thick * 0.55))
        for a, b in ((x0 - dd - ln, x0 - dd), (x1 + dd, x1 + dd + ln)):
            rule[int(ty - th / 2):int(ty + th / 2) + 1, int(a):int(b)] = 1
        rule = blur(rule, 0.6)
        tcol = np.broadcast_to(np.array(TOP, np.float32), (H, W, 3))
        lit += light(np.maximum(tg, rule) * flicker(11, 0.2), tcol, gain=0.75)

    lit += glints(glint_pts, glint or cap * 0.24)[..., None] * (np.array(col) * 0.3 + 0.7) * 0.8

    save(finish(background(), lit), name)
    save_clear(lit, name)


if __name__ == "__main__":
    import sys; sys.path.insert(0, HERE)
    styles = {"round": dict(letters=round_ccr, round_r=6, slant=0.0, weight="Regular"),
              "block": dict(letters=block_ccr, round_r=10, slant=0.20, weight="Bold")}
    for st, o in styles.items():
        set_size(2048, 1024)                                  # CCR over the name
        cap, base = 420, 600
        build(f"ccr_neon_{st}", o["letters"](cap, W / 2, base), cap, base, thick=9, round_r=o["round_r"], tag_slant=o["slant"])

        cap = 480; base = H / 2 + cap / 2                     # CCR alone
        build(f"ccr_neon_{st}_ccr", o["letters"](cap, W / 2, base), cap, base, thick=10, round_r=o["round_r"])

        set_size(2048, 512)                                   # the name alone, outlined like CCR
        sp = 0.16; cap = 100 * (W - 230) / text_width(TAGLINE, 100, o["weight"], sp); base = H / 2 + cap / 2
        solid, _ = text_mask(TAGLINE, cap, W / 2, H / 2, o["slant"], o["weight"], sp)
        build(f"ccr_neon_{st}_name", solid, cap, base, thick=5, round_r=2, glint=65, haze=0.45)
    print("written to", OUT)
