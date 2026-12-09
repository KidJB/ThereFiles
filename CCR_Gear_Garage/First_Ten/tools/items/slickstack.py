"""CCR-003 Race Slick Stack: three worn-in slicks and a mounted centre-lock wheel leaning on them, marked up by the pit crew."""
from items.common import *

PLACE = "floor"
CLOSE = (-20, 8, .42, (-.06, -.40, .36))
LAYOUT = dict(tex=[
    tex("SlickStack", (256, 256), reg=dict(wall=(0, 0, 150, 150), tread=(0, 152, 254, 192), tread2=(0, 194, 254, 234), env_rim=(152, 0, 254, 40), env_lip=(152, 42, 254, 82), barrel=(152, 84, 254, 108), dark=(152, 110, 180, 148), chock=(182, 110, 254, 148), env_red=(0, 236, 124, 255), cord=(126, 236, 254, 255))),
    tex("SlickSpokes", (128, 128), "cutout", reg=dict(spokes=(0, 0, 128, 128)))])
RT_, RB, WD = .360, .232, .300                                               # tyre radius, bead radius, width


def paint(A):
    a = A[0]
    fill_std(A, dict(env_rim=("env", "graphite", 1.1, .44), env_lip=("env", "yellow", .8, .50), env_red=("env", "red", .95), barrel=("brushed", "graphite", .30, .12), dark=("flat", "black", .06)))
    c = Cv(a, "wall", 2 * RT_, 2 * RT_, lambda h, w: rubber(h, w, .40, 4, .05), key="slickstack"); o = RT_; r = np.hypot(c.X - o, c.Z - o); q = np.arctan2(c.X - o, c.Z - o)
    c.img[:] = np.clip(c.img * (1 + .30 * np.sin((r - RB) / (RT_ - RB) * math.pi) - .25 * np.clip((r - .33) / .03, 0, 1))[..., None], 0, 1)
    for rr in (.246, .252, .330, .335): c.up(c.ring(o, o, rr, .0025), "rubber", .52, .0015, .4, .3)
    c.fill(c.ring(o, o, .3235, .0075), "yellow", .55); c.fill(c.ring(o, o, .2585, .003), "yellow", .50)

    def around(t, rr, size, a0, rp, lv, fnt="race", sp=1.10, flip=False):
        ws = [font(fnt, 100).getlength(ch) / 71 * size * sp for ch in t]; an = a0 - sum(ws) / 2 / rr * (-1 if flip else 1)
        for ch, w_ in zip(t, ws):
            am = an + (w_ / 2 / rr) * (-1 if flip else 1); c.fill(c.text_m(ch, o + rr * math.sin(am), o + rr * math.cos(am), size, fnt, rot=-math.degrees(am) + (180 if flip else 0)) if ch != " " else 0 * r, rp, lv); an += (w_ / rr) * (-1 if flip else 1)
    around("CCR RACING", .2915, .036, 0, "yellow", .58); around("305/680  R18", .2915, .026, math.pi, "white", .80, "din", 1.15, True)
    for s in (-1, 1):                                                        # a logo spot each side
        x = o + s * .2915; blank = lambda c, x=x, s=s: c.fill(np.maximum(c.poly([(x - .016, o - .030), (x + .016, o - .030), (x + .016, o + .012), (x + .032, o + .012), (x, o + .046), (x - .032, o + .012), (x - .016, o + .012)]), 0), "yellow", .55); c.logo(x, o, .056, .100, "decal", "yellow", .58, blank, name="Tyre wall, left and right of the rim")
    c.dark(np.clip((RB + .004 - r) * c.p * .5, 0, 1), .2); c.done()
    for reg, chalk in (("tread", "L F"), ("tread2", "R R")):
        c = Cv(a, reg, math.pi * RT_, WD, lambda h, w: rubber(h, w, .50, 6 if reg == "tread" else 9, .16)); g = c.g; n = fbm(c.h, c.w, (14, 5), 7, 4, True) - .5; c.img[:] = np.clip(c.img * (1 + .7 * n - .35 * np.clip((np.abs(g - .5) - .34) * 8, 0, 1))[..., None], 0, 1)
        for x in np.arange(.06, math.pi * RT_, .125): [c.fill(c.disc(x + (.03 if z > .12 else 0), z, .0065), "rubber", .02) for z in (.075, .150, .225)]   # wear holes
        rng = np.random.default_rng(3); [c.up(c.sdf(np.hypot((c.X - rng.uniform(0, c.W)) / 1.8, c.Z - rng.uniform(.03, .27)) - rng.uniform(.002, .005)), "rubber", .58, .002, .5, .5) for _ in range(34)]   # marbles picked up on track
        for k in (.28, .84): M_ = c.text_m(chalk, c.W * k, .150, .120, "segoepr.ttf"); c.fill(M_ * np.clip(.65 + 1.3 * n, 0, 1), "yellow" if reg == "tread" else "white", .66, .85)
        for z in (.012, .288): c.fill(c.rect(-1, z - .004, 9, z + .004), "yellow", .50, .8)
        c.done()
    h, w = a.dim("chock"); a.put("chock", hazard(h, w, 4)); c = Cv(a, "cord", .4, .06, lambda h, w: fabric(h, w, "yellow", .5, 30)); c.done()
    c = Cv(A[1], "spokes", .46, .46, lambda h, w: flatc(h, w, "graphite", .4)); o = .23; al = np.zeros((c.h, c.w), np.float32); r = np.hypot(c.X - o, c.Z - o); q = np.arctan2(c.X - o, c.Z - o); light = .5 + .30 * np.cos(q + .7)
    for i in range(10):                                                      # ten slim spokes in five pairs
        an = TAU * (i // 2) / 5 + (.17 if i % 2 else -.17); b = TAU * (i // 2) / 5 + (.235 if i % 2 else -.235); P0, P1 = (o + .050 * math.sin(an), o + .050 * math.cos(an)), (o + .226 * math.sin(b), o + .226 * math.cos(b)); M_ = c.line([P0, P1], .027); c.up(M_, "graphite", .62 + .18 * math.cos(b + .7), .008, .7, .5); c.fill(c.line([P0, P1], .004), "yellow", .55, .0); al = np.maximum(al, M_)
    for M_, lv, e in ((c.ring(o, o, .222, .016), .56, .006), (c.disc(o, o, .078), .56, .010)): c.up(M_, "graphite", lv, e, .6, .5); al = np.maximum(al, M_)
    [c.fill(c.disc(o + .063 * math.sin(k), o + .063 * math.cos(k), .0065), "black", .05) for k in np.arange(0, TAU, TAU / 10)]; c.up(c.disc(o, o, .046), "red", .50, .008); c.fill(c.hexa(o, o, .026), "red", .18)
    c.img = np.concatenate([np.clip(c.img, 0, 1), al[..., None]], -1); A[1].put("spokes", np.clip(resize(c.img, 512, 512), 0, 1))


def tyre(m, prof, n, per, tread, wall_top=False, turn=0):
    """Tyre round Z; prof from the top edge to the bottom one. The outermost band is the tread."""
    G = lambda z: min(1, max(0, .5 - z / WD)); wrap(m, prof, n, tread, per=per, turn=turn, gs=[G(z) for _, z in prof], angle=70)


def build(m):
    n = m.q(16, 12, 8); WU = lambda x, y, s=1: (.5 + x / (2 * RT_), .5 - y / (2 * RT_))
    P = [(.300, .152), (.350, .120), (RT_, 0), (.350, -.120), (.300, -.152)] if m.lod < 1 else [(.335, .148), (RT_, .06), (RT_, -.06), (.335, -.148)] if m.lod < 2 else [(.350, .148), (.350, -.148)]
    for i, (x, y, t) in enumerate(((0, .170, 0), (.010, .164, 41), (-.008, .174, 83))):
        with m.at(T(x, y, .150 + .300 * i) @ R(t)):
            tyre(m, P, n, n // 2, "tread2" if i == 1 else "tread", turn=-60)
            if i == 2:
                r1 = P[0][0]; disk(m, (0, 0, .150), r1, n, "wall", n=UP, r0=RB, uv=lambda a, b, r1=r1: WU(a * r1, b * r1), turn=0); m.lathe([(RB, .150), (.262, -.02)], n, "dark", orient=("to", (0, 0, .05)), angle=60) if m.lod < 2 else None
                disk(m, (0, 0, -.02 if m.lod < 2 else .149), .262 if m.lod < 2 else RB, n, "dark", n=UP)
    # the mounted wheel, leaning back on the stack
    k = m.q(20, 12, 10)
    with m.at(T(-.030, -.505, 0) @ R(14) @ R(-14, 'X') @ T(0, 0, RT_) @ R(90, 'X')):
        Q = [(RB + .006, .136), (.292, .152), (.340, .132), (RT_, .075), (RT_, -.075), (.320, -.140)] if m.lod < 1 else [(RB, .138), (.318, .148), (RT_, .08), (RT_, -.08), (.30, -.145)] if m.lod < 2 else [(.345, .140), (RT_, -.12)]
        split = 2 if m.lod < 1 else 1; WU2 = lambda p: WU(p[0], p[1]); rows = [[(r * math.sin(TAU * i / k), r * math.cos(TAU * i / k), z) for i in range(k)] for r, z in Q[:split + 1]] if m.lod < 2 else []
        if m.lod < 2: skin(m, rows, "wall", WU2, closed=True, orient=UP, angle=80); tyre(m, Q[split:], k, k // 2, "tread")
        else: disk(m, (0, 0, .140), .345, k, "wall", n=UP, uv=lambda a, b: WU(a * .345, b * .345)); tyre(m, Q, k, k // 2, "tread")
        if m.lod < 2:
            L_ = [(RB + .008, .138), (RB - .008, .146), (RB - .014, .085)] if m.lod < 1 else [(RB + .01, .142), (RB - .014, .10)]
            m.lathe(L_, k, "env_lip", angle=50, orient=("to", (0, 0, .5))); m.lathe([(RB - .014, .085 if m.lod < 1 else .10), (RB - .030, -.120)], k, "barrel", rep=4, orient=("to", (0, 0, 0)), angle=60)
            disk(m, (0, 0, -.120), RB - .030, k, "dark", n=UP); disk(m, (0, 0, -.139), .321, k, "wall", n=DN, uv=lambda a, b: WU(a * .321, b * .321)) if m.lod < 1 else None
        h_ = m.q(.020, .020, .146); C_ = [(0, 0, h_)] + [((RB - .012) * math.sin(TAU * i / k), (RB - .012) * math.cos(TAU * i / k), m.q(.090, .105, .146)) for i in range(k)]   # dished face with see-through gaps
        u_ = lambda p: (.5 + p[0] / .46, .5 - p[1] / .46); m.part(C_, [(0, 1 + i, 1 + (i + 1) % k) for i in range(k)], [(u_(C_[0]), u_(C_[1 + i]), u_(C_[1 + (i + 1) % k])) for i in range(k)], "spokes", orient=UP, angle=60)
        if m.lod < 1: m.lathe([(0, .088), (.030, .086), (.040, .066), (.044, .028)], 6, "env_red", angle=40, flat=True)
    if m.lod < 2:                                                            # wheel chock
        with m.at(T(.350, -.520, 0) @ R(-32)): m.part([(-.06, -.10, 0), (.06, -.10, 0), (.06, .10, 0), (-.06, .10, 0), (-.06, -.02, .105), (.06, -.02, .105), (-.06, .045, .105), (.06, .045, .105)], [(0, 1, 5, 4), (4, 5, 7, 6), (2, 3, 6, 7), (0, 4, 6, 3), (1, 2, 7, 5)], [((0, 1), (1, 1), (1, 0), (0, 0))] * 5, "chock", orient="vol", angle=20)
    m.col_pts([(.36 * math.sin(a * .785), .17 + .36 * math.cos(a * .785), z) for a in range(8) for z in (0, .90)]); m.col_pts([(-.03 + x, -.50 + y, z) for x in (-.33, .33) for y, z in ((-.17, 0), (.10, 0), (.14, .74), (-.02, .74))])
