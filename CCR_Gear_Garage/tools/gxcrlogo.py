"""Cross Country Racers: a clean copy of the flame CCR emblem (system Python: numpy, OpenCV, Pillow).      python gxcrlogo.py

ccr_flame_logo_from_wordmark.png was cut out of the long wordmark, and scraps of the neighbouring letters' shadow came with it: spurs beside the Cs,
a spike on the R, bumps inside the Cs. Here the letters and their coloured sides are kept as they are, and the brown behind them is drawn anew from the
shape of the letters themselves (the thin white line), with the slant, depth and letter spacing of the supplied CCR logo, joined into one piece.

Writes, beside the supplied marks, which are left alone: ccr_flame_logo_clean.png and ccr_flame_logo_clean_outline.json (the shape to cut the emblem from,
as rings in 0..1 of the picture, v down: the outside first, then the holes).
Also ccr_flame_logo_flat.png and ccr_flame_logo_flat_outline.json: only the letters, flat, with a white edge and no brown or coloured sides. The giant trophy
CCR-032 uses these; their outline holds one list of rings per letter.
"""
import json, os
import cv2, numpy as np
from PIL import Image

XCR = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "CCR_Branding", "Cross_Country_Racers")
S = 8                                                                         # working pixels per pixel of the source
SIDE = [(0, 0), (20, 36), (22, 101)]                                          # where the coloured side of a letter runs, from the white line
BACK = (-94, 101)                                                             # and the brown
STEP = (1.01, .99)                                                            # letter spacing, in letter heights, measured on ccr_flame_logo.png
RIM = 20                                                                      # dark edge round the brown
BROWN, DARK = np.array((88, 14, 8), np.float32), np.array((34, 5, 3), np.float32)
el = lambda n: cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (n, n))


def move(m, dx, dy):
    return cv2.warpAffine(m, np.float32([[1, 0, dx], [0, 1, dy]]), (m.shape[1], m.shape[0]))


def sweep(m, path):
    out = m.copy()
    for (x0, y0), (x1, y1) in zip(path, path[1:]):
        n = int(max(abs(x1 - x0), abs(y1 - y0)) / 2)
        for i in range(n + 1): out = np.maximum(out, move(m, x0 + (x1 - x0) * i / n, y0 + (y1 - y0) * i / n))
    return out


def letters(a):
    """The area inside the white line, one mask per letter, left to right."""
    line = ((a[..., :3].min(-1) * (a[..., 3] / 255)) > 105).astype(np.uint8); line = cv2.morphologyEx(line, cv2.MORPH_CLOSE, el(9))
    cs, _ = cv2.findContours(line, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE); cs = sorted(sorted(cs, key=cv2.contourArea)[-3:], key=lambda c: c[:, 0, 0].min()); out = []
    allc, _ = cv2.findContours(line, cv2.RETR_LIST, cv2.CHAIN_APPROX_NONE)
    for i, c in enumerate(cs):
        m = np.zeros(line.shape, np.uint8); cv2.drawContours(m, [c], -1, 255, -1)
        if i == 2:                                                            # the window of the R
            x, y, w, h = cv2.boundingRect(c); q = [d for d in allc if 2000 < cv2.contourArea(d) < cv2.contourArea(c) * .2 and cv2.pointPolygonTest(c, tuple(map(float, d[0, 0])), False) > 0]; q = min(q, key=cv2.contourArea); cv2.drawContours(m, [q], -1, 0, -1)
        out.append(cv2.morphologyEx(m, cv2.MORPH_OPEN, el(15)))
    return out


def holes(m):
    """Contours of a mask: the outside, then the holes from left to right."""
    cs, hi = cv2.findContours(m, cv2.RETR_CCOMP, cv2.CHAIN_APPROX_NONE); o = max((c for c, h in zip(cs, hi[0]) if h[3] < 0), key=cv2.contourArea); return o, sorted((c for c, h in zip(cs, hi[0]) if h[3] >= 0), key=lambda c: c[:, 0, 0].min())


def tidy(m):
    """Only one smooth window in each C stays open; slots, pinholes and the gap beside the R's leg are filled."""
    o = holes(cv2.morphologyEx(m, cv2.MORPH_CLOSE, el(151)))[0]; H = sorted(holes(cv2.morphologyEx(m, cv2.MORPH_CLOSE, el(201)))[1], key=cv2.contourArea)[-2:]; q = np.zeros(m.shape, np.uint8); cv2.drawContours(q, [o], -1, 255, -1); cv2.drawContours(q, H, -1, 0, -1); return q


def ring(c, most):
    """A contour with no more than this many points."""
    e = 3.0
    while len(cv2.approxPolyDP(c, e, True)) > most: e += .5
    return cv2.approxPolyDP(c, e, True)[:, 0].astype(float)


def make():
    src = Image.open(os.path.join(XCR, "ccr_flame_logo_from_wordmark.png")).convert("RGBA"); a = np.asarray(src.resize((src.width * S, src.height * S), Image.LANCZOS), np.float32); pad = 200; a = np.pad(a, ((pad, pad), (pad, pad), (0, 0))); G = letters(a); box = [cv2.boundingRect(g) for g in G]; H = box[0][3]
    x = [box[0][0]]; x += [x[0] + STEP[0] * H]; x += [x[1] + STEP[1] * H]; dx = [x[i] - box[i][0] for i in range(3)]; h, w = a.shape[:2]; img = np.zeros((h, w, 3), np.float32) + DARK; back = np.zeros((h, w), np.uint8); top = []
    for g, d in zip(G, dx):
        L = sweep(g, SIDE); back = np.maximum(back, move(np.maximum(sweep(g, [(0, 0), BACK]), L), d, 0)); top.append((move(L, d, 0), move(a, d, 0)))
    back = tidy(back); x0, y0 = int(x[2]), int(np.nonzero(top[2][0].max(1))[0].max()); back[y0 - 110:y0 + 1, x0:] = cv2.morphologyEx(back[y0 - 110:y0 + 1, x0:], cv2.MORPH_CLOSE, np.ones((1, 301), np.uint8)); back = cv2.morphologyEx(back, cv2.MORPH_OPEN, el(25)); back = (cv2.GaussianBlur(back, (0, 0), 7) > 127).astype(np.uint8) * 255; shape = cv2.dilate(back, el(2 * RIM + 1)); shape = (cv2.GaussianBlur(shape, (0, 0), 6) > 127).astype(np.uint8) * 255
    k = cv2.GaussianBlur(back, (0, 0), 3).astype(np.float32)[..., None] / 255; img = img * (1 - k) + BROWN * k
    for L, p in top:
        s = cv2.GaussianBlur(cv2.dilate(L, el(9)), (0, 0), 14).astype(np.float32)[..., None] / 255 * .45; img = img * (1 - s)          # soft contact shadow round each letter
    for L, p in top:
        k = cv2.GaussianBlur(cv2.erode(L, el(5)), (0, 0), 2).astype(np.float32)[..., None] / 255 * np.clip(p[..., 3:] / 255, 0, 1); img = img * (1 - k) + np.clip(p[..., :3], 0, 255) * k
    X, Y, W, Hh = cv2.boundingRect(shape); cut = lambda m: m[Y:Y + Hh, X:X + W]; img, shape = cut(img), cut(shape); out = dict(size=[W, Hh], letter=H, px=S)
    o, Hs = holes(shape); big = lambda n: holes(cv2.dilate(shape, el(n)))[0]; R = dict(lod0=[ring(o, 50)] + [ring(c, 10) for c in Hs], lod1=[ring(big(13), 28)], lod2=[ring(big(25), 14)])       # far away the windows are just dark
    for n, L in R.items(): out[n] = [[[round(min(1, max(0, float(u) / W)), 4), round(min(1, max(0, float(v) / Hh)), 4)] for u, v in r] for r in L]
    rgba = np.dstack([np.clip(img, 0, 255), cv2.GaussianBlur(shape, (0, 0), 2)]).astype(np.uint8); Image.fromarray(rgba).resize((W // 2, Hh // 2), Image.LANCZOS).save(os.path.join(XCR, "ccr_flame_logo_clean.png"), optimize=True)
    json.dump(out, open(os.path.join(XCR, "ccr_flame_logo_clean_outline.json"), "w")); print("emblem", (W, Hh), "letter height", H, {n: [len(r) for r in out[n]] for n in ("lod0", "lod1", "lod2")}); return out


def flat(edge=31, fstep=(1.04, 1.02)):
    """The letters alone: their own colours and flame licks, without sides or shadow. edge: width of the white border."""
    src = Image.open(os.path.join(XCR, "ccr_flame_logo_from_wordmark.png")).convert("RGBA"); a = np.asarray(src.resize((src.width * S, src.height * S), Image.LANCZOS), np.float32); pad = 200; a = np.pad(a, ((pad, pad), (pad, pad), (0, 0))); G = letters(a); box = [cv2.boundingRect(g) for g in G]; H = box[0][3]
    x = [box[0][0]]; x += [x[0] + fstep[0] * H]; x += [x[1] + fstep[1] * H]; h, w = a.shape[:2]; img = np.full((h, w, 3), 255, np.float32); shape = np.zeros((h, w), np.uint8); M = []; fx, fy = SIDE[1]
    for g, b, x1 in zip(G, box, x):
        g = (cv2.GaussianBlur(g, (0, 0), 15) > 127).astype(np.uint8) * 255; face = np.clip(move(a, -fx, -fy)[..., :3], 0, 255).astype(np.uint8)                 # the coloured face lies a little lower right of the white line: bring it back under it
        cs, _ = cv2.findContours(g, cv2.RETR_LIST, cv2.CHAIN_APPROX_NONE); ln = np.zeros((h, w), np.uint8); cv2.drawContours(ln, cs, -1, 255, 74); bad = np.maximum(move(ln, -fx, -fy), 255 - cv2.erode(g, el(9)))      # the old line, which now crosses the face, is painted over with the colours beside it
        q = (w // 4, h // 4); small = cv2.inpaint(cv2.resize(face, q, interpolation=cv2.INTER_AREA), (cv2.resize(bad, q) > 20).astype(np.uint8) * 255 & cv2.dilate(cv2.resize(g, q), el(9)), 6, cv2.INPAINT_TELEA); fixed = cv2.resize(small, (w, h), interpolation=cv2.INTER_CUBIC).astype(np.float32)
        k = cv2.GaussianBlur(bad, (0, 0), 4).astype(np.float32)[..., None] / 255; face = face * (1 - k) + fixed * k; k = cv2.GaussianBlur(cv2.erode(g, el(2 * edge + 1)), (0, 0), 2).astype(np.float32)[..., None] / 255; d = x1 - b[0]
        one = np.array((255, 250, 240), np.float32) * (1 - k) + face * k; g2 = move(g, d, 0) > 127; img[g2] = move(one, d, 0)[g2]; g2 = g2.astype(np.uint8) * 255; shape = np.maximum(shape, g2); M.append(g2)
    X, Y, W, Hh = cv2.boundingRect(shape); cut = lambda m: m[Y:Y + Hh, X:X + W]; out = dict(size=[W, Hh], letter=H)
    for n, pts in (("lod0", (45, 45, 34, 14)), ("lod1", (20, 20, 14, 4)), ("lod2", (13, 13, 9, 0))):
        out[n] = []
        for i, m in enumerate(M): o, hs = holes(np.pad(cut(m), 2)); hs = [c for c in hs if cv2.contourArea(c) > 3000] if pts[3] and i == 2 else []; out[n].append([[[round(min(1, max(0, (u - 2) / W)), 4), round(min(1, max(0, (v - 2) / Hh)), 4)] for u, v in r_] for r_ in [ring(o, pts[i])] + [ring(c, pts[3]) for c in hs]])
    Image.fromarray(np.dstack([np.clip(cut(img), 0, 255), cv2.GaussianBlur(cut(shape), (0, 0), 2)]).astype(np.uint8)).resize((W // 2, Hh // 2), Image.LANCZOS).save(os.path.join(XCR, "ccr_flame_logo_flat.png"), optimize=True)
    json.dump(out, open(os.path.join(XCR, "ccr_flame_logo_flat_outline.json"), "w")); print("flat", (W, Hh), "letter height", H, {n: [[len(r_) for r_ in L] for L in out[n]] for n in ("lod0", "lod1", "lod2")}); return out


if __name__ == "__main__":
    make(); flat()
