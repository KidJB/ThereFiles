"""CCR Gear Garage - draws the CCR marks into CCR_Branding/Logos (system Python: numpy + Pillow).

  python gbrand.py

The letters are drawn here from scratch, not typed in a font: slanted blocks with cut corners, CC (car club) in white and
R (racing) in red. Five marks, each in full colour and in one colour (_mono, for engraving, raised metal, neon and stitching):

  ccr_wordmark            the three letters
  ccr_gear_garage_stacked the letters over a GEAR GARAGE bar
  ccr_gear_garage_wide    letters and name side by side
  ccr_gear_garage_badge   round badge
  gear_garage             the name alone
"""
import math, os
from PIL import Image, ImageDraw, ImageFont, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(os.path.dirname(HERE), "CCR_Branding", "Logos")
U, SS, SL = 400, 3, 0.20                                                     # pixels per letter height, supersampling, slant
WHITE, RED, BLACK, GREY = (255, 255, 255), (214, 22, 24), (14, 15, 18), (120, 126, 136)

C = [(.15, 0), (.67, 0), (.80, .13), (.80, .36), (.545, .36), (.545, .25), (.33, .25), (.255, .325), (.255, .675), (.33, .75), (.545, .75), (.545, .64), (.80, .64), (.80, .87), (.67, 1), (.15, 1), (0, .85), (0, .15)]
R = [(0, 0), (.255, 0), (.255, .30), (.375, .30), (.545, 0), (.840, 0), (.640, .345), (.80, .475), (.80, .87), (.67, 1), (0, 1)]
R_HOLE = [(.255, .525), (.505, .525), (.545, .565), (.545, .735), (.505, .775), (.255, .775)]
ADV, WCCR = .895, 2 * .895 + .840                                            # step from letter to letter, width of the word


class Art:
    """A picture in letter heights: (0, 0) bottom left, y up."""

    def __init__(s, w, h):
        s.w, s.h, s.k = w, h, U * SS; s.im = Image.new("RGBA", (int(w * s.k), int(h * s.k)), (0, 0, 0, 0)); s.d = ImageDraw.Draw(s.im)

    def P(s, pts, x=0, y=0, e=1.0, sl=0.0): return [((x + (a + sl * b) * e) * s.k, (s.h - y - b * e) * s.k) for a, b in pts]
    def poly(s, pts, col, x=0, y=0, e=1.0, sl=0.0): s.d.polygon(s.P(pts, x, y, e, sl), fill=col)

    def ccr(s, x, y, e, cols):
        """The word with its lower left corner at (x, y), e high."""
        for i, (g, col) in enumerate(zip((C, C, R), cols)): s.poly([(a + i * ADV, b) for a, b in g], col, x, y, e, SL)
        m = Image.new("L", s.im.size, 0); ImageDraw.Draw(m).polygon(s.P([(a + 2 * ADV, b) for a, b in R_HOLE], x, y, e, SL), fill=255); return m

    def text(s, t, cx, cy, cap, col, maxw=None, sp=.06, slant=SL, stretch="Bold"):
        fo = lambda n: (lambda f: (f.set_variation_by_name(stretch), f)[1])(ImageFont.truetype("C:/Windows/Fonts/bahnschrift.ttf", int(n)))
        b = fo(1000).getbbox("H"); n = cap * s.k * 1000 / (b[3] - b[1]); f = fo(n); g = sp * cap * s.k; ws = [f.getlength(c) for c in t]; W = sum(ws) + g * (len(t) - 1)
        if maxw and W > maxw * s.k: return s.text(t, cx, cy, cap * maxw * s.k / W, col, None, sp, slant, stretch)
        pad = int(n); im = Image.new("L", (int(W) + 2 * pad, int(n * 2)), 0); d = ImageDraw.Draw(im); x = pad
        for c, w in zip(t, ws): d.text((x, n), c, font=f, fill=255, anchor="lm"); x += w + g
        if slant: im = im.transform(im.size, Image.AFFINE, (1, slant, -slant * n, 0, 1, 0), Image.BICUBIC)
        im = im.crop(im.getbbox()); s.im.paste(Image.new("RGBA", im.size, col), (int(cx * s.k - im.width / 2), int((s.h - cy) * s.k - im.height / 2)), im); return im.width / s.k

    def checks(s, x, y, w, h, nx, ny, a, b, sl=SL):
        for i in range(nx):
            for j in range(ny): s.poly([(0, 0), (w / nx, 0), (w / nx + sl * h / ny, h / ny), (sl * h / ny, h / ny)], a if (i + j) % 2 else b, x + i * w / nx + sl * j * h / ny, y + j * h / ny)

    def save(s, name, svg=None):
        im = s.im.resize((s.im.width // SS, s.im.height // SS), Image.LANCZOS); bb = im.getchannel("A").getbbox(); im = im.crop(bb); im.save(os.path.join(OUT, name + ".png")); return im


def hole(art, m, col):
    art.im.paste(Image.new("RGBA", art.im.size, col), (0, 0), m)


def plate(w, h, c=.14):
    return [(c, 0), (w - c * .4, 0), (w, c * .6), (w, h - c), (w - c, h), (c * .4, h), (0, h - c * .6), (0, c)]


def marks():
    os.makedirs(OUT, exist_ok=True); p, o = .15, (0, 0, 0, 0)
    # the word: on its own black plate, so it reads on any colour
    W = WCCR + SL; w, h = W + 2 * p + .02, 1 + 2 * p + .15
    for mono in (0, 1):
        a = Art(w, h) if not mono else Art(W + .1, 1.02); sfx = "_mono" if mono else ""; white, red = WHITE, RED if not mono else WHITE
        if not mono: a.poly(plate(w, h), BLACK); a.poly([(0, 0), (w - .60, 0), (w - .60 + SL * .09, .09), (SL * .09, .09)], RED, .13, .10); a.checks(w - .55, .10, .40, .09, 5, 1, WHITE, BLACK); m = a.ccr(p, p + .13, 1, (WHITE, WHITE, RED)); hole(a, m, BLACK)
        else: m = a.ccr(0, .01, 1, (WHITE,) * 3); hole(a, m, o)
        a.save("ccr_wordmark" + sfx)
    # over a GEAR GARAGE bar
    bar = .44
    for mono in (0, 1):
        w, h = W + 2 * p + .02, 1 + 2 * p + bar - .03
        if not mono: a = Art(w, h); a.poly(plate(w, h), BLACK); a.poly([(.14 * .6, .07), (w - .07, .07), (w - .07, bar), (.07, bar), (.07, .07 + .05)], RED); a.text("GEAR GARAGE", w / 2, (bar + .07) / 2, .235, WHITE, w - .34, .10); m = a.ccr(p, bar + p - .03, 1, (WHITE, WHITE, RED)); hole(a, m, BLACK); a.save("ccr_gear_garage_stacked")
        else: a = Art(W + .1, 1.46); m = a.ccr(0, .44, 1, (WHITE,) * 3); hole(a, m, o); a.text("GEAR GARAGE", WCCR / 2 + .02, .155, .285, WHITE, WCCR, .10); a.save("ccr_gear_garage_stacked_mono")
    # side by side
    tw = 2.42
    for mono in (0, 1):
        w, h = W + tw + 2 * p + .22, 1 + 2 * p
        if not mono: a = Art(w, h); a.poly(plate(w, h), BLACK); m = a.ccr(p, p, 1, (WHITE, WHITE, RED)); hole(a, m, BLACK); x0 = p + WCCR + .13; y0 = p
        else: a = Art(w, 1.02); m = a.ccr(0, .01, 1, (WHITE,) * 3); hole(a, m, o); x0 = WCCR + .13; y0 = .01
        a.poly([(0, 0), (.06, 0), (.06 + SL, 1), (SL, 1)], RED if not mono else WHITE, x0, y0); cx = x0 + .20 + tw / 2
        a.text("GEAR", cx - tw / 2 + .815 + SL * .72, y0 + .755, .44, WHITE, None, .10); a.text("GARAGE", cx, y0 + .235, .44, WHITE, tw, .06); a.save("ccr_gear_garage_wide" + ("_mono" if mono else ""))
    # round badge
    for mono in (0, 1):
        D = 3.6; a = Art(D, D); c = D / 2; circ = lambda r, col: a.d.ellipse([(c - r) * a.k, (c - r) * a.k, (c + r) * a.k, (c + r) * a.k], fill=col)
        if not mono:
            circ(1.80, BLACK); circ(1.74, WHITE); n = 40
            for j, (r0, r1) in enumerate(((1.60, 1.74), (1.46, 1.60))):
                for i in range(n):
                    if (i + j) % 2: t0, t1 = math.tau * i / n, math.tau * (i + 1) / n; a.poly([(c + r * math.sin(t), c + r * math.cos(t)) for r, t in ((r0, t0), (r1, t0), (r1, (t0 + t1) / 2), (r1, t1), (r0, t1), (r0, (t0 + t1) / 2))], BLACK)
            circ(1.46, RED); circ(1.40, BLACK)
        else: circ(1.80, WHITE); circ(1.66, o)
        e = .86; W2 = (WCCR + SL) * e; x = c - W2 / 2; m = a.ccr(x, c - e / 2, e, (WHITE, WHITE, RED if not mono else WHITE)); hole(a, m, BLACK if not mono else o)
        a.text("GEAR", c, c + .81, .40, WHITE, None, .12, 0); a.text("GARAGE", c, c - .81, .40, WHITE, 1.72, .06, 0); a.save("ccr_gear_garage_badge" + ("_mono" if mono else ""))
    for mono in (0, 1):
        a = Art(9, 1.1); a.text("GEAR GARAGE", 4.5, .55, .62, WHITE, None, .08); im = a.save("gear_garage_mono") if mono else None
        if not mono:
            w = a.im.getbbox(); wd = (w[2] - w[0]) / a.k; b = Art(wd + .36, 1.0); b.poly(plate(wd + .36, 1.0), RED); b.text("GEAR GARAGE", (wd + .36) / 2, .5, .62, WHITE, None, .08); b.save("gear_garage")
    svg(os.path.join(OUT, "ccr_wordmark.svg"))


def svg(path):
    P = lambda g, i: " ".join(f"{(a + i * ADV + SL * b) * 100 + 15:.1f},{(1 - b) * 100 + 15:.1f}" for a, b in g); D = lambda g, i: "M" + " L".join(P(g, i).split(" ")) + " Z"
    open(path, "w").write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {(WCCR + SL) * 100 + 30:.0f} 130"><title>CCR</title><rect width="100%" height="100%" fill="#0e0f12"/><path fill="#fff" d="{D(C, 0)} {D(C, 1)}"/><path fill="#d61618" fill-rule="evenodd" d="{D(R, 2)} {D(R_HOLE, 2)}"/></svg>\n')


def sheet():
    """One picture with every mark on light, dark and red, for the branding folder."""
    N = ["ccr_wordmark", "ccr_gear_garage_stacked", "ccr_gear_garage_wide", "ccr_gear_garage_badge", "gear_garage"]; im = Image.new("RGB", (2000, 1180), (236, 237, 240)); d = ImageDraw.Draw(im); f = ImageFont.truetype("C:/Windows/Fonts/bahnschrift.ttf", 24); cw = 400
    for r, (bg, sfx) in enumerate((((236, 237, 240), ""), ((214, 22, 24), ""), ((40, 43, 49), "_mono"))):
        d.rectangle([0, r * 380, 2000, r * 380 + 380], fill=bg)
        for i, n in enumerate(N):
            q = Image.open(os.path.join(OUT, n + sfx + ".png")); k = min(340 / q.width, 290 / q.height); q = q.resize((int(q.width * k), int(q.height * k)), Image.LANCZOS); im.paste(q, (i * cw + (cw - q.width) // 2, r * 380 + (380 - q.height) // 2), q)
    for i, n in enumerate(N): d.text((i * cw + cw // 2, 1160), n, font=f, fill=(40, 43, 49), anchor="mm")
    im.save(os.path.join(os.path.dirname(OUT), "logo_sheet.png"))


if __name__ == "__main__":
    marks(); sheet(); print("marks in", OUT)
