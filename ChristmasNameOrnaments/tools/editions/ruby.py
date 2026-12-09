"""Ruby Red, the classic Christmas bauble grown up: a long drop of red mercury glass, gold poinsettias and a gold bow."""
from oshared import *
KEY, FOLDER, TITLE = "ruby", "3_Ruby_Rhapsody", "Ruby Rhapsody"
NAME = dict(font="auto", metal_="gold", edge="240105", sep="flower", lift=.24)
REP = 8
TEX = tex(rep=REP, turn=80)
EXTRA = dict(gloss=(128, 64))
BAKE = dict(sky=.56, shade=dict(body=(.80, 1.25, 1.25)))
UP = [(.14, 1.16), (.185, 1.00), (.37, .80), (.64, .62), (.874, .384)]; LOW = [(.874, -.384), (.66, -.64), (.38, -.87), (.165, -1.10), (.075, -1.33)]


def paint():
    w, h, px = .72, .92, 1400; f, d = Pen(w, h, px), Pen(w, h, px); x, y = w / 2, h - .255
    for i in range(6):
        f.leafshape(x, y, 60 * i - 90, .215, .120)
    for i in range(6):
        f.leafshape(x, y, 60 * i - 60, .165, .085); a = math.radians(60 * i - 90); d.line([(x + .050 * math.cos(a), y + .050 * math.sin(a)), (x + .165 * math.cos(a), y + .165 * math.sin(a))], .0075)
    for s in (-1, 1):                                                                                           # a vine on each side meets the next flower's
        f.taper([(x + s * .13, y + .13), (x + s * .24, y + .165), (x + s * .325, y + .09), (x + s * .36, y - .05), (x + s * .36, y - .20)], .010, .010, .018); f.leafshape(x + s * .315, y + .095, -150 if s > 0 else -30, .10, .050); f.leafshape(x + s * .352, y - .08, -128 if s > 0 else -52, .105, .048)
    f.leafshape(0, y - .19, -90, .16, .075); f.dot(0, y + .165, .030)
    for k in range(12):
        f.dot((k + .5) / 12 * w, h - .022, .0165)
    f.line([(0, h - .054), (w, h - .054)], .010); f.poly(star_pts(x, y - .33, .050, 4, .34))
    for i in range(3):
        f.leafshape((i + .5) / 3 * w, -.03, 90, .20, .25)
    m = np.clip(f.mask() - d.mask(), 0, 1); H, W = m.shape; yy = np.linspace(0, 1, H)[:, None]; ground = ramp(.44 + .08 * np.cos(yy * 5 + .2) + .07 * (noise(H, W, 30, 5, 3) - .5), "ruby")
    body = over(ground, m, px, "gold", .017, 1.2, .22, .66)
    for i in range(7):
        c = Pen(w, h, px); a = TAU * i / 6; q = .030 if i < 6 else 0; c.dot(x + q * math.cos(a), y + q * math.sin(a), .0155); k = c.mask(); body = mix(body, metal(k, 16, "candyred", 2, lift=.15), k)
    v_ = np.linspace(-1, 1, 20 * Q)[:, None]; u_ = np.linspace(0, 1, 128 * Q)[None]; sat = ramp(np.broadcast_to(.62 + .22 * np.sin(u_ * TAU * 2 + .8) - .10 * v_ - .26 * ((np.abs(v_) > .74) & (np.abs(v_) < .84)), (20 * Q, 128 * Q)), "gold")
    S_ = dict(STRIPS); t = trim(S_, (128, 128), dict(metal=panorama(128, 40, "gold"), rail=rope(128, 26, 7, "gold", .26), band=enamel(128, 18, [(0, (6, 0, 2)), (.3, (40, 0, 8)), (.6, (92, 2, 18)), (1, (200, 60, 70))], .42), cap=np.concatenate([flutes(128, 12, 8), cv2.resize(sat, (128 * Q, 12 * Q))], 0).astype(np.float32), cord=rope(128, 20, 6)))
    return dict(body=down(body, 128, 256), trim=t, spark=spark((1, .92, .74)), gloss=gloss(dark=(.10, 0, .01), horizon=.34, low=(1, .55, .36)))


def build(m):
    from omesh import T, R
    up, low = (UP, LOW) if m.lod == 0 else ([UP[0], UP[2], UP[4]], [LOW[0], LOW[2], LOW[4]]); s, a, b = globe(m, REP, up=up, low=low); m.band(GR, s, a, b, rep=8); m.name_ring(.990, seg=20)
    U = lambda a, g, j: m.strip("cap", a * 2, .02 + .46 * g); n = m.q(8, 6, 4); z = 1.12
    m.lathe([(.150, z + .13), (.165, z)], n, "trim", U, angle=80); m.lathe([(0, z + .185), (.152, z + .127)], n, "trim", env="metal", angle=80)
    if m.lod < 2:
        m.ring((0, 0, z + .235), .070, .018, m.q(7, 5), 3)
    m.cord(z + .295, .76)
    m.lathe([(.088, -1.315), (.115, -1.385), (0, -1.53)], m.q(6, 4, 3), "trim", env="metal", angle=75)
    if m.lod == 2:
        pass
    else:
        sat = lambda t, g: m.strip("cap", t, .54 + .43 * g); fold = lambda P, k: (lambda p: .58 + .42 * min(1, (math.hypot(p.x, p.z - 1.06) / k)))          # satin bow, darker where it gathers
        with m.at(T(0, -.185, 1.06)):
            for sx in (-1, 1):
                L = [(.02, -.04, .00, .030), (.16, -.135, .075, .078), (.315, -.130, .105, .108), (.385, -.065, .085, .100), (.300, .010, .055, .085), (.14, .000, .025, .050), (.02, -.02, .00, .028)]; L = L if m.lod == 0 else L[::2]; V, F, U_ = [], [], []
                for x, y, z_, w in L:
                    V += [(sx * x, y, z_ + w), (sx * x, y, z_ - w)]
                n = len(L) - 1
                for i in range(n):
                    F.append((2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2)); U_.append((sat(i / n, 0), sat(i / n, 1), sat((i + 1) / n, 1), sat((i + 1) / n, 0)))
                m.add(V, F, U_, "trim", angle=110, ao=False, tint=fold(None, .26)); V, F, U_ = [], [], []
                for x, y, z_, w, d in [(.02, -.055, -.02, .030, 0), (.10, -.150, -.17, .062, .02), (.195, -.305, -.345, .072, .035)]:
                    V += [(sx * (x - w), y, z_ - d * .4), (sx * (x + w), y, z_ + d * 1.3)]
                for i in range(2):
                    F.append((2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2)); U_.append((sat(.2 + i * .3, 0), sat(.2 + i * .3, 1), sat(.5 + i * .3, 1), sat(.5 + i * .3, 0)))
                m.add(V, F, U_, "trim", orient=(0, -1, 0), angle=95, ao=False, tint=fold(None, .26))
            m.add([(-.058, -.050, -.052), (.058, -.050, -.052), (.058, -.050, .058), (-.058, -.050, .058), (0, -.120, .0)], [(0, 1, 4), (1, 2, 4), (2, 3, 4), (3, 0, 4)], None, "trim", env="metal", orient=(0, -1, 0), angle=95, ao=False)
    m.sparkles(places(8, 12), tints=((1, .92, .78), (1, .86, .84))); m.hull_rings([(.16, 1.3), (1.0, .42), (1.0, -.42), (0, -1.53)])
