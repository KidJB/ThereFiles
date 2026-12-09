"""Shared by all items: shapes on the Blender side, painting on the system Python side. Each side only has its own half."""
import math, os, random, sys
import numpy as np
TAU = 2 * math.pi
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
try:
    from gkit import *
except ImportError:          # painting side: no mathutils
    pass
try:
    from gpaint import *
except ImportError:          # Blender side: no Pillow
    pass
UP, DN, FR, BK, LF, RT = (0, 0, 1), (0, 0, -1), (0, -1, 0), (0, 1, 0), (-1, 0, 0), (1, 0, 0)


def tex(name, size, kind="lit", reg=None, **kw):
    """kind: lit, glow (not darkened at night), cutout (see-through by alpha), glass (with an opacity map), halo (additive)."""
    return dict(name=name, size=size, kind=kind, reg=reg, **kw)


def curve(pts, n):
    """Smooth curve through points, n + 1 samples, evenly spaced. Works on both sides."""
    P = np.array(pts, float); m, out = len(P), []; N = max(n * 8, m * 12)
    for k in range(N + 1):
        t = k / N * (m - 1); i = min(int(t), m - 2); f = t - i; a, b, c, d = P[max(0, i - 1)], P[i], P[i + 1], P[min(m - 1, i + 2)]
        out.append(0.5 * (2 * b + (c - a) * f + (2 * a - 5 * b + 4 * c - d) * f * f + (3 * b - a - 3 * c + d) * f ** 3))
    out = np.array(out); L = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(out, axis=0), axis=1))]); s = np.linspace(0, L[-1], n + 1)
    return np.stack([np.interp(s, L, out[:, j]) for j in range(P.shape[1])], 1)


# ------------------------------------------------------------------ model side
def quad(m, P, reg, uv=((0, 1), (1, 1), (1, 0), (0, 0)), orient=None, **kw):
    """One flat face: bottom left, bottom right, top right, top left as you look at it."""
    return m.part([tuple(p) for p in P], [(0, 1, 2, 3)], [tuple(uv)], reg, orient=orient, **kw)


def rod(m, a, b, r, reg, sides=4, caps=False, **kw):
    kw.setdefault("angle", 100); return m.tube([a, b], r, sides, reg, caps=caps, **kw)


def disk(m, c, r, seg, reg, n=UP, uv=None, r0=None, turn=0.0, up=None, **kw):
    """Flat disc (or ring, with r0) at c facing n; the whole region lies square across it, its top towards `up` (default Z, or +Y for a disc that faces up)."""
    n = Vector(n).normalized(); u = Vector(up) if up else (Z if abs(n.z) < 0.9 else Y); u = (u - n * u.dot(n)).normalized(); r_ = u.cross(n); c = Vector(c)
    A = [TAU * (i / seg) + turn for i in range(seg)]; U = uv or (lambda x, y: (0.5 + 0.5 * x, 0.5 - 0.5 * y)); P = [tuple(c + (r_ * math.sin(a) + u * math.cos(a)) * r) for a in A]; q = [U(math.sin(a), math.cos(a)) for a in A]
    if r0 is None: return m.part(P, [tuple(range(seg))], [tuple(q)], reg, orient=n, **kw)
    k = r0 / r; P += [tuple(c + (r_ * math.sin(a) + u * math.cos(a)) * r0) for a in A]; q += [U(k * math.sin(a), k * math.cos(a)) for a in A]
    fs = [(i, (i + 1) % seg, seg + (i + 1) % seg, seg + i) for i in range(seg)]; return m.part(P, fs, [tuple(q[i] for i in f) for f in fs], reg, orient=n, **kw)


def cyl(m, a, b, r, seg, reg, cap=None, caps="b", r2=None, rep=1, cap_uv=None, up=None, **kw):
    """Cylinder or cone from a to b, with caps on the ends named in caps (a, b or ab)."""
    a, b = Vector(a), Vector(b); d = b - a; L = d.length; r2 = r if r2 is None else r2; kw.setdefault("angle", 50)
    with m.at(frame(a, d, X if abs(d.normalized().x) < 0.9 else Z)): m.lathe([(r2, L), (r, 0)], seg, reg, rep=rep, **kw)
    F_ = frame(a, d, X if abs(d.normalized().x) < 0.9 else Z); k = {q: v for q, v in kw.items() if q in ("shade", "tint", "ao")}
    for e, c, rr, n in (("a", a, r, -d), ("b", b, r2, d)):
        if e in caps:
            P = [tuple(F_ @ Vector((rr * math.sin(TAU * i / seg), -rr * math.cos(TAU * i / seg), L if e == "b" else 0))) for i in range(seg)]
            if cap_uv or (cap and not cap.startswith("env_")):
                nn = n.normalized(); u = Vector(up) if up else (Z if abs(nn.z) < 0.9 else Y); u = (u - nn * u.dot(nn)).normalized(); s = u.cross(nn); o = c
                uv = tuple((0.5 + 0.5 * (Vector(p) - o).dot(s) / rr, 0.5 - 0.5 * (Vector(p) - o).dot(u) / rr) for p in P)
            else: uv = tuple((0.5, 0.5) for _ in P)
            m.part(P, [tuple(range(seg))], [uv], cap or reg, orient=n, **k)


def rrect(w, d, r, n=2):
    """Rounded rectangle w x d round the origin, n steps per corner, counter-clockwise from above: 4 * (n + 1) points; the first side is the front."""
    out = []
    for cx, cy, a0 in ((-w / 2 + r, -d / 2 + r, 180), (w / 2 - r, -d / 2 + r, 270), (w / 2 - r, d / 2 - r, 0), (-w / 2 + r, d / 2 - r, 90)):
        for k in range(n + 1): a = math.radians(a0 + 90 * k / n); out.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    return out[n:] + out[:n]


def loft(m, rows, reg, closed=True, rep=1, uv=None, gs=None, fs_=None, **kw):
    """Skin over rows of points (all the same count). f = along the rows (mirror-repeated rep times), g = from the first row to the last."""
    n = len(rows[0]); V_ = [[Vector(p) for p in r] for r in rows]; per = max(range(len(V_)), key=lambda k: sum((V_[k][i] - V_[k][i - 1]).length for i in range(1, n))); L = [0.0]
    for i in range(1, n + (1 if closed else 0)): L.append(L[-1] + (V_[per][i % n] - V_[per][i - 1]).length)
    F_ = fs_ or [mirror_rep(l / L[-1], rep) for l in L]; G = [0.0]
    for a, b in zip(V_, V_[1:]): G.append(G[-1] + sum((p - q).length for p, q in zip(a, b)) / n)
    G = gs or [g / max(G[-1], 1e-9) for g in G]; U = uv or (lambda f, g: (f, g)); fs, uu, rg = [], [], []
    for k in range(len(rows) - 1):
        for i in range(n if closed else n - 1):
            j = (i + 1) % n; fs.append((k * n + i, k * n + j, (k + 1) * n + j, (k + 1) * n + i)); uu.append((U(F_[i], G[k]), U(F_[i + 1], G[k]), U(F_[i + 1], G[k + 1]), U(F_[i], G[k + 1]))); rg.append(reg(i, k) if callable(reg) else reg)
    return m.part([tuple(p) for r in V_ for p in r], fs, uu, rg, **kw)


def skin(m, rows, reg, uv, closed=False, **kw):
    """Like loft, but the texture position comes from each point itself: uv(point) -> (f, g). reg may be a function of (column, row)."""
    n = len(rows[0]); pts = [tuple(p) for r in rows for p in r]; fs, uu, rg = [], [], []
    for k in range(len(rows) - 1):
        for i in range(n if closed else n - 1):
            j = (i + 1) % n; q = (k * n + i, k * n + j, (k + 1) * n + j, (k + 1) * n + i); r_ = reg(i, k) if callable(reg) else reg
            if r_ is None: continue
            fs.append(q); uu.append(tuple(uv(pts[t]) for t in q) if not isinstance(uv, dict) else tuple(uv[r_](pts[t]) for t in q)); rg.append(r_)
    return m.part(pts, fs, uu, rg, **kw)


def strip(m, L, R_, reg, uv=None, **kw):
    """Ribbon between two lines of points. f = along, g = across."""
    n = len(L); U = uv or (lambda f, g: (f, g)); kw.setdefault("angle", 130)
    return m.part([tuple(p) for a in zip(L, R_) for p in a], [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(n - 1)], [(U(i / (n - 1), 0), U(i / (n - 1), 1), U((i + 1) / (n - 1), 1), U((i + 1) / (n - 1), 0)) for i in range(n - 1)], reg, **kw)


def band(m, A_, B_, reg, rep=1, uv=None, **kw):
    """A strip between two closed loops of points (same count), the region repeated evenly by point."""
    n = len(A_); U = uv or (lambda f, g: (f, g)); kw.setdefault("angle", 50); F_ = [mirror_rep(i / n, rep) if rep % 2 == 0 or i < n else 1 for i in range(n + 1)]
    return m.part([tuple(p) for p in list(A_) + list(B_)], [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)], [(U(F_[i], 0), U(F_[i + 1], 0), U(F_[i + 1], 1), U(F_[i], 1)) for i in range(n)], reg, **kw)


def wrap(m, prof, seg, reg, per=2, turn=0.0, uv=None, gs=None, **kw):
    """Like lathe, but the region tiles round without mirroring (lettering, stripes): `per` faces share one copy of it. prof = [(r, z)], g from the first point.
    0 degrees = front; seen from outside, f runs left to right."""
    L = [0.0]
    for a, b in zip(prof, prof[1:]): L.append(L[-1] + math.hypot(b[0] - a[0], b[1] - a[1]))
    G = gs or [l / L[-1] for l in L]; U = uv or (lambda f, g: (f, g)); pts = [pol(turn + 360 * i / seg, r, z) for r, z in prof for i in range(seg)]; fs, uu, rg = [], [], []
    for k in range(len(prof) - 1):
        for i in range(seg):
            j, f0 = (i + 1) % seg, (i % per) / per; f1 = f0 + 1 / per; fs.append((k * seg + i, k * seg + j, (k + 1) * seg + j, (k + 1) * seg + i)); uu.append((U(f0, G[k]), U(f1, G[k]), U(f1, G[k + 1]), U(f0, G[k + 1]))); rg.append(reg(i, k) if callable(reg) else reg)
    return m.part(pts, fs, uu, rg, **kw)


def pol(a, r, z=0.0):
    """Round the Z axis: 0 degrees = front (-Y), 90 = right (+X)."""
    return (r * math.sin(math.radians(a)), -r * math.cos(math.radians(a)), z)


def hexhead(m, c, n, r, h, reg="env_steel", seg=6, cap=True):
    """A real bolt head: 16 triangles."""
    with m.at(frame(c, n)): m.lathe([(0, h), (r * .86, h), (r, h * .8), (r, 0)] if cap == 2 else [(0, h), (r, h), (r, 0)], seg, reg, angle=40, flat=True)


def slab(m, P, y0, y1, reg, side, uv, back=None, buv=None, bev=0.0, shade=1.0, angle=30, **kw):
    """A plate cut to the outline P [(x, z)]: front at y0 facing -Y, back at y1. uv(x, z) for the front; the back uses buv (default: mirrored, so that lettering would read from behind)."""
    m.prism(P, y0, y1, reg, side_reg=side, bevel=bev, uv=uv, back=False, shade=shade, angle=angle, **kw)
    if back: u = buv or (lambda x, z: (1 - uv(x, z)[0], uv(x, z)[1])); m.flat([(x, y1, z) for x, z in P], back, lambda p: u(p[0], p[2]), normal=BK, shade=shade)


def caster(m, c, r=.045, w=.034, reg_w="rub", reg_f="env_steel", turn=0, seg=10, h=None):
    """Swivel castor standing on z = 0 under the point c (x, y, height of the plate): wheel, fork, plate."""
    x, y, z = c; d = m.lod; k = (seg, 6, 5)[d]
    with m.at(T(x, y, 0) @ R(turn)):
        cyl(m, (-w / 2, .02, r), (w / 2, .02, r), r, k, reg_w, "hub" if "hub" in m.reg else reg_w, "ab", angle=60)
        if d == 0:
            for s in (-1, 1): m.part([(s * (w / 2 + .006), -.02, z), (s * (w / 2 + .006), .045, z), (s * (w / 2 + .006), .034, r * .8), (s * (w / 2 + .006), .006, r * .8)], [(0, 1, 2, 3)], [((.3, .3),) * 4], reg_f, orient=(s, 0, 0))
        if d < 2: m.box((-w * .9, -.028, z - .012), (w * .9, .050, z), reg_f, skip="Z")


def tri_count(m):
    return sum(len(f["i"]) - 2 for f in m.Faces)
