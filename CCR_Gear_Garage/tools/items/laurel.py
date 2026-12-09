"""CCR-026 Victory Laurel Wreath: a gold laurel wreath of folded leaves round a CCR champion's medal, tied with a red and white ribbon bow, on a round black and gold wall plaque with a red velvet centre."""
from items.common import *

PLACE = "wall"
SHOT = dict(az=-16, el=6)
CLOSE = (-10, 4, .34, (0, -.04, .30))
LAYOUT = dict(tex=[tex("Laurel", (256, 256), reg=dict(plaque=(0, 0, 192, 192), medal=(194, 0, 256, 62), leaf=(194, 64, 256, 126), ribbon=(194, 128, 256, 160),
                                                       env_gold=(194, 162, 256, 178), env_black=(194, 180, 256, 196), velvet=(0, 194, 64, 256)))])
ZC, RP, RW = .33, .32, .178                                                   # centre height, plaque radius, wreath radius
YW = -.036                                                                    # the wreath's stems
T0, T1 = 16.0, 160.0                                                          # leaves from near the bottom (0) round to near the top (180), in degrees
ZK = ZC - RW - .004                                                           # the bow's knot


def P(s, th, r=RW): th = math.radians(th); return (s * r * math.sin(th), ZC - r * math.cos(th))


def leaves(m, s, n, fold):
    """One branch: a pair of leaves at each station, then one at the tip. Later leaves lie a little in front of earlier ones."""
    pts, fs, uvs = [], [], []
    def leaf(b, u, L, y):
        W = .40 * L; w = (-u[1], u[0]); at = lambda a, c: (b[0] + u[0] * a * L + w[0] * c * W, b[1] + u[1] * a * L + w[1] * c * W)
        sh = [at(0, 0), at(.35, .5), at(.75, .35), at(1, 0), at(.75, -.35), at(.35, -.5)]; uv = [(.5, 0), (1, .35), (.85, .75), (.5, 1), (.15, .75), (0, .35)]
        k = len(pts); ys = [y - fold, y, y, y - fold, y, y]
        pts.extend((x, yy, z) for (x, z), yy in zip(sh, ys))
        if fold: fs.extend([(k, k + 1, k + 2, k + 3), (k, k + 3, k + 4, k + 5)]); uvs.extend([(uv[0], uv[1], uv[2], uv[3]), (uv[0], uv[3], uv[4], uv[5])])
        else: fs.extend([(k, k + 1, k + 3, k + 5)]); uvs.append((uv[0], uv[1], uv[3], uv[5]))
    for i in range(n + 1):
        th = T0 + (T1 - T0) * i / n; b = P(s, th); r = math.radians(th); tg = (s * math.cos(r), math.sin(r)); no = (s * math.sin(r), -math.cos(r)); L = .074 - .026 * i / n
        y = YW - .003 - .0011 * i
        if i == n: leaf(b, tg, L * .9, y - .002); continue
        for k, a in ((1, 38), (-1, 42)):
            a = math.radians(a); u = (tg[0] * math.cos(a) + k * no[0] * math.sin(a), tg[1] * math.cos(a) + k * no[1] * math.sin(a)); leaf(b, u, L, y - (.0006 if k > 0 else 0))
    m.part(pts, fs, uvs, "leaf", orient=FR, angle=25)


def paint(A):
    a = A[0]
    fill_std(A, dict(env_gold=("env", "gold", .75, .64), env_black=("env", "black", 1, .30), velvet=("fabric", "red", .36, 60)))
    c = Cv(a, "plaque", 2 * RP, 2 * RP, lambda h, w: painted(h, w, "black", .20, .05, .01), key="laurel"); o = RP; dd = np.hypot(c.X - o, c.Z - o)
    vel = fabric(c.h, c.w, "red", .36, 120); inner = (dd < .168)[..., None]; c.img[:] = np.where(inner, vel, c.img)
    for r_, k in ((.168, .004), (.288, .003), (.306, .007)): c.fill(c.sdf(np.abs(dd - r_) - k), "gold", .70)
    txt = "CCR GEAR GARAGE CHAMPION"; st = 4.6
    for i, ch in enumerate(txt):
        an = math.radians((i - (len(txt) - 1) / 2) * st); c.fill(c.text_m(ch, o + .262 * math.sin(an), o + .262 * math.cos(an), .019, "din", rot=-math.degrees(an)), "gold", .72)
    for an in (128, 232, 150, 210):
        r = math.radians(an); cx, cz = o + .262 * math.sin(r), o + .262 * math.cos(r); R5 = [(cx + (.011 if j % 2 == 0 else .0045) * math.sin(math.pi * j / 5), cz + (.011 if j % 2 == 0 else .0045) * math.cos(math.pi * j / 5)) for j in range(10)]
        c.fill(c.poly(R5), "gold", .72)
    c.done()
    c = Cv(a, "medal", .16, .16, lambda h, w: brushed(h, w, "gold", .64), key="laurel"); o = .08; dd = np.hypot(c.X - o, c.Z - o)
    c.fill((dd < .066).astype(np.float32), "red", .42); c.fill(c.sdf(np.abs(dd - .066) - .003), "gold", .45); c.logo(o, o + .004, .100, .100, "print", mark="badge", name="Champion's medal"); c.done()
    c = Cv(a, "leaf", .06, .06, lambda h, w: brushed(h, w, "gold", .66)); c.dark(np.clip(np.abs(c.X - .03) / .03, 0, 1) ** 2, .40)
    c.fill(c.line([(.03, 0), (.03, .06)], .0012), "gold", .36)
    for z in (.012, .024, .036, .048): c.fill(c.line([(.03, z), (.012, z + .010)], .0008), "gold", .42); c.fill(c.line([(.03, z), (.048, z + .010)], .0008), "gold", .42)
    c.done()
    c = Cv(a, "ribbon", .12, .06, lambda h, w: painted(h, w, "red", .50, .08)); c.fill(c.rect(-1, .010, 9, .016), "white", .92); c.fill(c.rect(-1, .044, 9, .050), "white", .92)
    c.fill(c.rect(-1, .029, 9, .031), "gold", .70); c.done()


def build(m):
    d = m.lod
    with m.at(T(0, 0, ZC)):
        cyl(m, (0, 0, 0), (0, -.028, 0), RP, m.q(24, 16, 12), "env_gold", "plaque", "b", up=Z)
        cyl(m, (0, -.028, 0), (0, -.044, 0), .080, m.q(16, 12, 8), "env_gold", "medal", "b", up=Z)
    n = m.q(13, 8, 5)
    for s in (-1, 1):
        if d < 2: m.tube([(x, YW, z) for x, z in (P(s, th) for th in np.linspace(-12, T1 + 4, m.q(10, 6)))], .0045, 3, "env_gold", caps=False, angle=80)
        leaves(m, s, n, m.q(.006, 0, 0))
    # the bow: two puffed loops, a knot, and two tails with a V cut
    for s in (-1, 1):
        if d < 2: m.tube([(0, -.056, ZK), (s * .030, -.056, ZK + .012), (s * .060, -.054, ZK + .018), (s * .084, -.052, ZK + .008)], lambda t: .010 + .022 * math.sin(math.pi * t) ** .7,
                          m.q(6, 5), "ribbon", caps=True, up=(0, -1, 0), shape=lambda v, u: (.40 * math.cos(TAU * v), math.sin(TAU * v)), angle=60)
        else: m.card((s * .045, -.056, ZK + .012), (.085, .040), "ribbon")
        nk = m.q(4, 3, 2); e = (s * .072, ZK - .118); dv = Vector((e[0] - s * .006, 0, e[1] - (ZK - .008))).normalized(); pp = Vector((-dv.z, 0, dv.x)) * .017
        cl = [Vector((s * .006 + (e[0] - s * .006) * j / nk, -.058 + .016 * j / nk, ZK - .008 + (e[1] - ZK + .008) * j / nk)) for j in range(nk + 1)]
        rows = [[tuple(p - pp) for p in cl], [tuple(p - (dv * .016 if j == nk else Vector())) for j, p in enumerate(cl)], [tuple(p + pp) for p in cl]]
        loft(m, rows, "ribbon", closed=False, orient=FR, angle=40)
    m.box((-.014, -.068, ZK - .016), (.014, -.050, ZK + .016), "ribbon", bevel=m.q(.004, 0, 0), skip="Y")
    m.col_box((-RP, -.07, ZC - RP), (RP, 0, ZC + RP))
