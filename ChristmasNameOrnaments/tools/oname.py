"""JBD Name Ornaments - the name that travels round the ornament.

One picture, 512 x 128 with transparency, is wrapped twice round the ring. It holds the name once (or twice if it is
short) and a small ornament between, so that it joins up with itself. There scrolls the picture along the ring.
"""
import math, os
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont
from opaint import *

FONTS = dict(script="great-vibes-latin-400-normal", swing="dancing-script-latin-700-normal", roman="cinzel-decorative-latin-700-normal",
             storybook="mountains-of-christmas-latin-700-normal", italic="playfair-display-latin-700-italic")
#            cap height in m, extra weight in m (thin hairlines vanish at a distance)
FIT = dict(script=(.50, .014), swing=(.50, .009), roman=(.40, .006), storybook=(.45, .007), italic=(.42, .004), logo=(.60, .009))
W_M, H_M, PX = math.pi, .68, 640                # metres per picture on the big size: half the ring, and the ring's height
W_PX, H_PX = 512, 128
LOGO = os.path.join(HERE, "art", "jaybeh_lettering.png")


def text_mask(name, font):
    """The name as a large mask, cropped, plus its height in metres."""
    cap, bold = FIT[font]
    if font == "logo":
        m = np.asarray(Image.open(LOGO).convert("L"), np.float32) / 255
        s = cap * PX / m.shape[0]
        m = cv2.resize(m, None, fx=s, fy=s, interpolation=cv2.INTER_AREA if s < 1 else cv2.INTER_CUBIC)
    else:
        f = ImageFont.truetype(os.path.join(HERE, "fonts", FONTS[font] + ".woff2"), 600)
        ref = f.getbbox("H"); size = 600 * cap * PX / (ref[3] - ref[1])
        f = ImageFont.truetype(os.path.join(HERE, "fonts", FONTS[font] + ".woff2"), int(size))
        x0, y0, x1, y1 = f.getbbox(name); p = 60
        im = Image.new("L", (x1 - x0 + 2 * p, y1 - y0 + 2 * p), 0)
        ImageDraw.Draw(im).text((p - x0, p - y0), name, font=f, fill=255)
        m = np.asarray(im, np.float32) / 255
    b = int(round(bold * PX))
    m = np.pad(m, 40)
    if b > 0:
        d = cv2.distanceTransform((m < .5).astype(np.uint8), cv2.DIST_L2, 5)
        m = np.clip(b + .5 - d, 0, 1).astype(np.float32)
    ys, xs = np.where(m > .5)
    return m[ys.min():ys.max() + 1, xs.min():xs.max() + 1]


def pick_font(name, font):
    """The supplied Jaybeh lettering for Jaybeh; a plainer script for names with capitals inside, whose A reads better."""
    if name.strip().lower() == "jaybeh" and font in ("script", "swing", "italic", "auto"):
        return "logo"
    if font in ("script", "auto"):
        return "swing" if any(c.isupper() or c.isdigit() or c in "_-." for c in name[1:]) else "script"
    return font


def spacer(pen, x, kind, s=1.0):
    """The small ornament between two names; s = size."""
    y = H_M / 2
    if kind == "star":
        pen.poly(star_pts(x, y, .125 * s, 4, .30)); pen.poly(star_pts(x, y, .070 * s, 4, .42, -45))
        for q in (-1, 1):
            pen.dot(x + q * .165 * s, y, .022 * s)
    elif kind == "flake":
        flake(pen, x, y, .135 * s, .024 * s, 0)
    elif kind == "gem":
        pen.poly([(x, y - .12 * s), (x + .07 * s, y), (x, y + .12 * s), (x - .07 * s, y)])
        for q in (-1, 1):
            pen.poly([(x + q * .12 * s, y - .045 * s), (x + q * .155 * s, y), (x + q * .12 * s, y + .045 * s), (x + q * .085 * s, y)])
    elif kind == "flower":
        for i in range(6):
            pen.leafshape(x, y, 60 * i - 90, .135 * s, .075 * s)
        pen.dot(x, y, .028 * s)
    elif kind == "candy":
        pen.dot(x, y, .085 * s)
        for q in (-1, 1):
            pen.poly([(x + q * .07 * s, y), (x + q * .17 * s, y - .075 * s), (x + q * .145 * s, y), (x + q * .17 * s, y + .075 * s)])
    elif kind == "deco":
        pen.poly([(x, y - .14 * s), (x + .035 * s, y), (x, y + .14 * s), (x - .035 * s, y)])
        for q in (-1, 1):
            pen.poly([(x + q * .065 * s, y - .085 * s), (x + q * .09 * s, y), (x + q * .065 * s, y + .085 * s), (x + q * .04 * s, y)])


def flourish(pen, x0, x1, side):
    """A tapering vine that fills spare room between a short name and the ornament."""
    L = x1 - x0
    if L < .16:
        return
    y = H_M / 2; q = 1 if side > 0 else -1
    a, b = (x0, x1) if side > 0 else (x1, x0)
    n = 24; P = [(a + (b - a) * i / n, y + .035 * math.sin(i / n * TAU) * min(1, L / .35)) for i in range(n + 1)]
    pen.taper(P, .006, .022, .020)
    if L > .30:
        pen.curl(b - q * .10, y - .055, .052, 90, .8, .015, -q); pen.curl(b - q * .15, y + .055, .045, -90, .8, .013, q)


def layout(name, font, sep):
    """Mask of the whole strip in metres x PX, and how many times the name is on it."""
    t = text_mask(name, font)
    w, h = t.shape[1] / PX, t.shape[0] / PX
    maxh = H_M - .075
    k = min(1, maxh / h)
    gap, orn = .065, .32
    n = 2 if w * k * 2 + 2 * (orn + 2 * gap) <= W_M * (1.31 if font == 'roman' else 1.09) else 1
    room = W_M / n - orn - 2 * gap
    kx = min(k, room / w)
    ky = max(kx, min(k, kx * 1.28))                                # a long name is narrowed a little before it is made lower
    t = cv2.resize(t, (int(w * kx * PX), int(h * ky * PX)), interpolation=cv2.INTER_AREA)
    pen = Pen(W_M, H_M, PX)
    M = np.zeros((pen.H, pen.W), np.float32)
    for i in range(n):
        cx = W_M * (i + .5) / n
        x, y = int(cx * PX - t.shape[1] / 2), int((pen.H - t.shape[0]) / 2)
        M[y:y + t.shape[0], x:x + t.shape[1]] = np.maximum(M[y:y + t.shape[0], x:x + t.shape[1]], t)
        ox = W_M * i / n
        spacer(pen, ox, sep)
        spare = (W_M / n - t.shape[1] / PX) / 2
        flourish(pen, ox + .22, ox + spare - .07, -1)
        flourish(pen, ox + W_M / n - spare + .07, ox + W_M / n - .22, 1)
    return np.maximum(M, pen.mask()), n


def paint_name(name, font="script", metal_="gold", edge="3a1604", sep="star", glow=None, rim=.020, face=None, lift=.15):
    """The finished strip as an RGBA array 128 x 512."""
    M, n = layout(name, font, sep)
    m = M > .5
    bev = .022 * PX
    col = metal(M, bev, metal_, soft=3.4, k=1.12, lift=lift)
    if face:                                                         # coloured enamel with a metal rim
        d = inside(M); t = sstep(.011 * PX, .015 * PX, d)
        h = raised(M, .05 * PX, 3.0, .8)
        col = mix(col, ramp(.30 + .75 * studio(*normals(h)) ** 1.2, face), t)
    yy = np.linspace(0, 1, M.shape[0])[:, None]
    col = np.clip(col * (1.07 - .20 * yy)[..., None], 0, 1)
    out = cv2.distanceTransform((~np.concatenate([m, m, m], 1)).astype(np.uint8), cv2.DIST_L2, 5)[:, m.shape[1]:2 * m.shape[1]] / PX
    e = rgb(edge)
    a = sstep(rim + .006, rim - .006, out)                           # dark rim: lifts the letters off any background
    col = np.where(m[..., None], col, e)
    col = mix(col, e, sstep(.004, .0, np.where(m, inside(M) / PX, 0)) * .55)
    if glow is not None:                                             # soft halo outside the rim
        g = np.exp(-np.clip(out - rim, 0, None) / .030) * .55 * (out > rim * .9)
        g *= np.clip(np.minimum(np.linspace(0, 1, M.shape[0]), np.linspace(1, 0, M.shape[0])) * 12, 0, 1)[:, None]
        col = np.where((a < .5)[..., None], rgb(glow), col); a = np.maximum(a, g)
    pm = np.dstack([col * a[..., None], a]).astype(np.float32)
    s = down(pm, W_PX, H_PX)
    al = s[..., 3:4]
    c = np.where(al > 1e-3, s[..., :3] / np.maximum(al, 1e-3), e if glow is None else rgb(glow))
    # a little extra crispness after the reduction
    sh = np.clip(c + .12 * (c - cv2.GaussianBlur(c.astype(np.float32), (0, 0), 1.0)), 0, 1)
    out = np.dstack([np.where(al > .5, sh, c), al])
    out[0, :, 3] = out[-1, :, 3] = 0
    return out, n


if __name__ == "__main__":
    import sys
    rows = []
    for nm, f, kw in [("Jaybeh", "logo", {}), ("Justin", "script", {}), ("HoodAvie", "swing", {}), ("BABs", "swing", {}), ("Justin", "roman", dict(sep="deco")),
                      ("HoodAvie", "storybook", dict(face="candyred", sep="candy")), ("BABs", "swing", dict(metal_="silver", edge="0a1e46", sep="flake")), ("Christopher_Williams", "italic", dict(sep="gem"))]:
        a, n = paint_name(nm, f, **kw)
        bg = np.full((128, 512, 3), rgb("5a1020") if len(rows) % 2 == 0 else rgb("8a9c90"), np.float32)
        rows.append(mix(bg, a[..., :3], a[..., 3]))
    im = np.concatenate([np.concatenate(rows[:4], 0), np.concatenate(rows[4:], 0)], 1)
    save(sys.argv[1], cv2.resize(im, None, fx=1.6, fy=1.6, interpolation=cv2.INTER_CUBIC))
