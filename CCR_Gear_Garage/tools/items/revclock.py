"""CCR-011 Rev Counter Wall Clock: a wall clock built like a race tachometer: chrome bezel, redline, needle hands at 10:10 and a shift-light pod."""
from items.common import *

PLACE = "wall"
SHOT = dict(az=-18, el=4)
CLOSE = (-14, 6, .46, (0, -.06, .30))
R0, ZC, K = .200, .255, 1.3                                                         # face radius, centre height
LAYOUT = dict(tex=[tex("RevClock", (256, 256), reg=dict(
    face=(0, 0, 192, 192), env_chrome=(194, 0, 256, 62), env_black=(194, 64, 256, 126), hand_r=(194, 128, 224, 190), hand_w=(226, 128, 256, 190),
    cap=(0, 194, 62, 256), shift=(64, 194, 192, 256), env_red=(194, 192, 256, 256)))])


def paint(A):
    a = A[0]
    fill_std(A, dict(env_chrome=("env", "chrome"), env_black=("env", "black", 1, .36), env_red=("env", "red", .95)))
    o = R0; c = Cv(a, "face", 2 * R0, 2 * R0, lambda h, w: flatc(h, w, "graphite", .2), key="revclock")
    d = np.hypot(c.X - o, c.Z - o); q = np.arctan2(c.X - o, c.Z - o); t60 = (q / TAU * 60) % 60          # 0 = twelve o'clock, clockwise
    c.img[:] = ramp("graphite", .10 + .16 * np.clip(1 - d / R0, 0, 1) ** 1.5 + .16 * np.exp(-((c.X - o * .62) ** 2 + (c.Z - o * 1.45) ** 2) / .006))
    c.fill(c.ring(o, o, .193, .006), "black", .05)                                              # shadow under the bezel
    red = (t60 >= 49.6).astype(np.float32); c.fill(c.sdf(np.abs(d - .178) - .011) * red, "red", .50)   # the redline: ten to twelve
    c.fill(c.sdf(np.abs(d - .178) - .0016) * (1 - red) * (d > 0), "white", .55, .6)
    off = np.abs(((t60 + .5) % 1) - .5) * TAU * d / 60; major = (np.round(t60) % 5 == 0)
    tick = c.sdf(off - np.where(major, .0034, .0012)) * ((d > np.where(major, .156, .168)) & (d < .190))
    c.fill(tick * (1 - red), "white", .94); c.fill(tick * red, "white", .98)
    for h in range(1, 13):
        an = TAU * h / 12; x, z = o + .130 * math.sin(an), o + .130 * math.cos(an); M_ = c.text_m(str(h), x, z, .030, "din")
        c.fill(np.clip(blur(M_, .003 * c.p) * 3, 0, 1), "black", .02, .8); c.fill(M_, "red" if h >= 11 else "white", .58 if h >= 11 else .95)
    c.text("x1000 r/min", o, o - .044, .0105, "white", .70, fnt="din", spacing=.08)
    c.fill(c.rect(o - .072, o + .040, o + .072, o + .098, .006), "black", .05, .7)
    c.logo(o, o + .069, .136, .054, "print", mark="ccr", name="Clock face, above the hands")
    c.logo(o, o - .074, .118, .024, "print", mark="name", name="Clock face, under the hands")
    c.text("SHIFT ON TIME", o, o - .099, .0085, "white", .60, fnt="din", spacing=.14)
    c.img[:] = np.clip(c.img + .07 * np.exp(-((c.X - c.Z * .55 - .05) / .03) ** 2)[..., None] * (d < .19)[..., None], 0, 1)   # a faint glint on the glass
    c.done()
    for reg, rp, lv in (("hand_r", "red", .56), ("hand_w", "white", .92)):
        h, w = a.dim(reg); f, g = grid(h, w); a.put(reg, ramp(rp, lv + .10 * np.cos((f - .5) * math.pi) - .06))
    c = Cv(a, "cap", .040, .040, lambda h, w: flatc(h, w, "black", .3)); c.up(c.disc(.02, .02, .019), "black", .44, .004); c.fill(c.ring(.02, .02, .0135, .0025), "red", .55); c.bolt(.02, .02, .006, "allen"); c.done()
    c = Cv(a, "shift", .110, .036, lambda h, w: flatc(h, w, "black", .30), key="revclock"); c.fill(c.rect(.006, .006, .104, .030, .004), "black", .04)
    for i, (rp, lv) in enumerate((("lime", .62), ("lime", .62), ("amber", .66), ("amber", .66), ("red", .70))):
        x = .019 + i * .018; c.fill(c.disc(x, .018, .0072), rp, .30); c.fill(c.disc(x, .018, .0055), rp, lv); c.fill(c.disc(x - .002, .020, .0018), "white", 1.0, .8)
    c.done()


def build(m):
    """Drawn at 50 cm and shown 1.3 times larger, so it still reads across a garage."""
    with m.at(Sc(K)):
        d = m.lod; n = m.q(32, 20, 12); FC = (0, -.050, ZC)
        with m.at(frame((0, 0, ZC), (0, -1, 0), X)):
            m.lathe([(.236, .0), (.246, .040)], n, "env_black", angle=40)                                         # the case
            prof = [(.198, .050), (.204, .062), (.220, .071), (.238, .068), (.250, .055), (.246, .040)] if d < 1 else [(.198, .050), (.222, .071), (.250, .055), (.246, .040)] if d < 2 else [(.198, .050), (.240, .070), (.246, .040)]
            m.lathe(prof, n, "env_chrome", angle=48)
        disk(m, FC, R0, n, "face", n=FR)
        if d < 2:                                                                                                  # hands at ten past ten, the minute hand a tach needle
            def hand(ang, L, tail, w0, w1, y, reg):
                a_ = math.radians(ang); u = Vector((math.sin(a_), 0, math.cos(a_))); r = Vector((math.cos(a_), 0, -math.sin(a_))); c = Vector((0, y, ZC))
                P = [c - u * tail - r * w0 * .6, c - u * tail + r * w0 * .6, c + r * w0, c + u * L + r * w1, c + u * (L + .008), c + u * L - r * w1, c - r * w0]
                m.flat([tuple(p) for p in P], reg, lambda p: (.5, .5), normal=FR)
            hand(305, .098, .022, .0085, .0042, -.0535, "hand_w"); hand(60, .166, .036, .0060, .0016, -.0560, "hand_r")
            cyl(m, (0, -.050, ZC), (0, -.062, ZC), .017, m.q(12, 8), "env_chrome", "cap", "b")
        # shift-light pod on top
        zt = ZC + .238
        m.box((-.062, -.080, zt), (.062, -.018, zt + .040), "env_black", regs=dict(y="shift"), bevel=m.q(.004, 0, 0), skip="z")
        if d < 1:
            m.box((-.064, -.084, zt + .036), (.064, -.018, zt + .046), "env_red", skip="z")                         # sun visor over the lights
        disk(m, (0, -.0005, ZC), .236, n, "env_black", n=BK)                                                 # closed back
    k = K; m.col_box((-.25 * k, -.072 * k, (ZC - .25) * k), (.25 * k, 0, (ZC + .25) * k)); m.col_box((-.064 * k, -.084 * k, zt * k), (.064 * k, -.018 * k, (zt + .046) * k))
