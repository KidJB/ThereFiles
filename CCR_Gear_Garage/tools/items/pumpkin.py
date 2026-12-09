"""CCR-092 Halloween 2027 Pumpkin Racer (Limited Edition, Halloween): a big ribbed jack-o'-lantern carved with a grinning face that glows at night,
seated in a CCR racing slick lettered CCR HALLOWEEN 2027 round its sidewall, a glowing purple HALLOWEEN 2027 band round the tread, a curly stem, and
a checkered CCR flag on a stick."""
from items.common import *

PLACE = "floor"
SHOT = dict(az=-24, el=12)
CLOSE = (-8, 6, .50, (0, -.25, .60))
LAYOUT = dict(tex=[tex("Pumpkin", (256, 256), reg=dict(skin=(0, 0, 160, 134), sidewall=(162, 0, 256, 94), stem=(162, 96, 194, 128), flag=(196, 96, 256, 128), tread=(0, 136, 256, 178),
                                                     flagB=(0, 180, 64, 212), env_black=(66, 180, 256, 186), rubber=(66, 188, 256, 194), stick=(66, 196, 256, 202))),
                   tex("PumpkinBand", (256, 32), "glow", reg=dict(band=(0, 0, 256, 32))),
                   tex("PumpkinGlow", (128, 128), "halo", reg=dict(halo=(0, 0, 128, 128)))])
PC, PR, PV = .58, .42, .34                                                     # pumpkin centre height, radius, vertical half height
PROF = [(.001, PC + PV - .05), (.12, PC + PV - .01)] + [(PR * math.sin(math.radians(t)), PC + PV * math.cos(math.radians(t))) for t in (30, 55, 80, 105, 130, 155)] + [(.001, PC - PV)]
TO, TI, TH = .50, .31, .26                                                     # tire outer and inner radius, height
FA, G0, G1 = 50, .22, .80                                                      # glowing face patch: half angle, profile span


def wob(r, z, a, g):
    return r * (1 + .05 * math.cos(10 * a)), z


def plen():
    L = [0.0]
    for p0, p1 in zip(PROF, PROF[1:]): L.append(L[-1] + math.hypot(p1[0] - p0[0], p1[1] - p0[1]))
    return L


def prof_at(g):
    L = plen(); s = g * L[-1]
    for i in range(len(PROF) - 1):
        if s <= L[i + 1] or i == len(PROF) - 2:
            f = (s - L[i]) / max(L[i + 1] - L[i], 1e-9); return (PROF[i][0] + (PROF[i + 1][0] - PROF[i][0]) * f, PROF[i][1] + (PROF[i + 1][1] - PROF[i][1]) * f)


def face(aa, g):
    """Carved face mask: aa = degrees from the front (both sides), g = 0 at the top of the pumpkin profile, 1 at the bottom."""
    eye = (g > .32) & (g < .43) & (np.abs(aa - 22) < 9 * (g - .32) / .11)
    nose = (g > .45) & (g < .52) & (aa < 4.5 * (g - .45) / .07)
    gt = .60 - .06 * (aa / 42) ** 2; gb = .66 + .06 * (1 - (aa / 42) ** 2)
    mouth = (aa < 42) & (g > gt) & (g < gb)
    teeth = (((aa > 6) & (aa < 12)) | ((aa > 24) & (aa < 30))) & (g < gt + .035) | ((aa > 14) & (aa < 22) & (g > gb - .035))
    return eye | nose | (mouth & ~teeth)


def paint(A):
    a, gb, hl = A
    fill_std(A[:1], dict(env_black=("env", "black", 1, .30), rubber=("rubber", .14), stick=("flat", "walnut", .40)))
    W, H = TAU * PR, plen()[-1]                                                # the lathe wraps its picture once round the full turn
    c = Cv(a, "skin", W, H, lambda h, w: painted(h, w, "orange", .55, .10, .02), key="pumpkin")
    a_ = c.X / W * 360; aa = np.minimum(a_, 360 - a_); g = 1 - c.Z / H
    c.img[:] = np.clip(c.img * (.78 + .22 * np.cos(np.radians(10 * a_)))[..., None], 0, 1)
    c.fill(face(aa, g).astype(np.float32), "yellow", .85); c.done()
    c = Cv(a, "sidewall", 2 * TO, 2 * TO, lambda h, w: rubber(h, w, .13))
    for word, q in (("CCR", 90), ("HALLOWEEN 2027", 0), ("CCR", 270), ("RACING SLICK", 180)):
        t = math.radians(q); rr = (TO + TI) / 2
        c.text(word, TO + rr * math.cos(t), TO + rr * math.sin(t), .075 if word == "CCR" else .042, "orange", .60, fnt="race", spacing=.08, rot=q + 90, maxw=.40)
    c.done()
    c = Cv(a, "tread", math.pi * TO, TH - .08, lambda h, w: rubber(h, w, .12))
    for k in range(30): x = k * .055; c.fill(c.rect(x, .02, x + .012, TH - .10), "black", .05)
    c.done()
    c = Cv(a, "stem", .10, .15, lambda h, w: flatc(h, w, "walnut", .35)); n = fbm(c.h, c.w, (2, 6), 5, 3); c.img[:] = np.clip(c.img * (.7 + .5 * n[..., None]), 0, 1); c.done()
    for reg in ("flag", "flagB"):
        c = Cv(a, reg, .40, .24, lambda h, w: flatc(h, w, "white", .92))
        for i in range(10):
            for j in range(6):
                if (i + j) % 2: c.fill(c.rect(i * .04, j * .04, i * .04 + .04, j * .04 + .04), "black", .05)
        c.fill(c.frame(0, 0, .40, .24, .014, 0), "orange", .60); c.fill(c.rect(.12, .08, .28, .16, .01), "orange", .60); c.text("CCR", .20, .12, .050, "black", .05, fnt="race", maxw=.14)
        if reg == "flagB": c.img[:] = c.img[:, ::-1].copy()
        c.done()
    c = Cv(gb, "band", math.pi * (TO + .003), .07, None); c.img[:] = np.array([.25, .04, .40], np.float32)
    c.fill(c.rect(-1, .004, 9, .010), "orange", .70); c.fill(c.rect(-1, .060, 9, .066), "orange", .70)
    for x in (.40, 1.20): c.text("HALLOWEEN 2027", x, .035, .036, "orange", .80, fnt="race", spacing=.12, maxw=.60)
    c.text("CCR", .80, .035, .040, "white", .95, fnt="race", maxw=.14); c.text("CCR", 0, .035, .040, "white", .95, fnt="race", maxw=.14); c.text("CCR", 1.58, .035, .040, "white", .95, fnt="race", maxw=.14)
    c.done()
    h, w = hl.dim("halo"); yy, xx = np.mgrid[0:h, 0:w]; u = (xx + .5) / w; v = (yy + .5) / h
    m_ = face(np.abs(-FA + 2 * FA * u), G0 + (G1 - G0) * v).astype(np.float32); m_ = np.clip(blur(m_, 1.2) * 1.3, 0, 1) * .95
    hl.put("halo", np.concatenate([np.ones((h, w, 3), np.float32) * np.array([1.0, .72, .22], np.float32), m_[..., None]], -1))


def build(m):
    d = m.lod; sg = m.q(20, 20, 10); ts = m.q(20, 12, 10)
    P = PROF if d == 0 else [PROF[i] for i in ((0, 1, 2, 3, 5, 7, 8) if d == 1 else (0, 2, 4, 6, 8))]
    m.lathe(P, sg, "skin", angle=60, wob=wob)
    if d < 2:
        nu = m.q(8, 6); nv = m.q(8, 5)
        def SP(u, v):
            a = math.radians(-FA + 2 * FA * u); r, z = prof_at(G0 + (G1 - G0) * v); r, z = wob(r, z, a, 0); return pol(math.degrees(a), r + .006, z)
        m.surf(SP, nu, nv, "halo", ao=False)
    m.tube([(0, 0, PC + PV - .06), (.02, 0, PC + PV + .06), (.06, 0, PC + PV + .12), (.10, 0, PC + PV + .12)], .035, m.q(5, 4, 3), "stem", angle=60)
    wrap(m, [(TO, TH - .04), (TO, .04)], ts, "tread", per=ts // 2, turn=-90, angle=50)
    if d == 0: m.lathe([(TO - .04, TH), (TO, TH - .04)], ts, "rubber", angle=50); m.lathe([(TO, .04), (TO - .04, 0)], ts, "rubber", angle=50)
    disk(m, (0, 0, TH), TO - .04 if d == 0 else TO, ts, "sidewall", n=UP, r0=TI, up=(0, 1, 0))
    m.lathe([(TI, 0), (TI, TH)], ts, "rubber", angle=50)
    if d < 2: wrap(m, [(TO + .003, .165), (TO + .003, .095)], ts, "band", per=ts // 2, turn=-90, angle=50, ao=False)
    rod(m, (.24, .06, .82), (.30, .09, 1.36), .010, "stick", sides=m.q(5, 4, 3))
    quad(m, [(.30, .09, 1.11), (.70, .09, 1.11), (.70, .09, 1.35), (.30, .09, 1.35)], "flag", orient=FR, ao=False)
    if d < 2: quad(m, [(.70, .093, 1.11), (.30, .093, 1.11), (.30, .093, 1.35), (.70, .093, 1.35)], "flagB", orient=BK, ao=False)
    m.col_box((-TO, -TO, 0), (TO, TO, TH)); m.col_box((-PR, -PR, TH), (PR, PR, PC + PV + .12))
