"""CCR Gear Garage - modelling kit (Blender 4.5), grown out of the JBD home decor kit.

A Mesh collects parts. Each part is welded within itself and gets face-area weighted normals, so bevels and domes
stay smooth while flat faces stay flat. Metals look up a painted studio panorama by surface normal
(region names starting with "env_"). Soft contact shadows (ambient occlusion) are baked into vertex colours.
Shading, materials, collision and export are in gexport.py.
"""
import math, random
from mathutils import Vector, Matrix, Quaternion
from mathutils.geometry import tessellate_polygon

X, Y, Z = Vector((1, 0, 0)), Vector((0, 1, 0)), Vector((0, 0, 1))
rad = math.radians
TAU = 2 * math.pi


def T(x=0, y=0, z=0):
    return Matrix.Translation((x, y, z))


def R(deg, axis='Z'):
    return Matrix.Rotation(rad(deg), 4, axis)


def Sc(x, y=None, z=None):
    y = x if y is None else y
    z = x if z is None else z
    return Matrix.Diagonal((x, y, z, 1))


def frame(origin, zdir, xhint=X):
    """Matrix whose +Z is zdir at origin."""
    z = Vector(zdir).normalized()
    x = Vector(xhint) - z * Vector(xhint).dot(z)
    if x.length < 1e-5:
        x = Y - z * Y.dot(z)
    x.normalize()
    y = z.cross(x)
    m = Matrix((x, y, z)).transposed().to_4x4()
    m.translation = Vector(origin)
    return m


def mirror_rep(u, rep):
    t = (u * rep) % 2
    if rep >= 1 and abs(u - 1) < 1e-9 and rep == int(rep):
        t = rep % 2 if rep % 2 else (2 if rep else 0)
    return 2 - t if t > 1 else t


def catmull(pts, n, closed=False):
    """n + 1 points (n if closed) along a smooth curve through pts."""
    P = [Vector(p) for p in pts]
    m = len(P)
    segs = m if closed else m - 1
    out = []
    for k in range(n if closed else n + 1):
        t = k / n * segs
        i = min(int(t), segs - 1); f = t - i
        g = (lambda j: P[j % m]) if closed else (lambda j: P[max(0, min(m - 1, j))])
        a, b, c, d = g(i - 1), g(i), g(i + 1), g(i + 2)
        out.append(0.5 * ((2 * b) + (c - a) * f + (2 * a - 5 * b + 4 * c - d) * f * f + (3 * b - a - 3 * c + d) * f ** 3))
    return out


def ring_strip(inner, outer):
    """Triangles between two closed rings of vertex indices: equal counts, or twice as many outside (inner sits between pairs)."""
    n, m = len(inner), len(outer)
    out = []
    if m == 2 * n:
        for i in range(n):
            a, a2 = inner[i], inner[(i + 1) % n]
            o = [outer[(2 * i + k) % m] for k in range(3)]
            out += [(a, o[0], o[1]), (a, o[1], o[2]), (a, o[2], a2)]
    else:
        for i in range(n):
            j = (i + 1) % n
            out += [(inner[i], outer[i], outer[j]), (inner[i], outer[j], inner[j])]
    return out


class Mesh:
    def __init__(self, layout, lod):
        self.layout, self.lod = layout, lod
        self.V, self.Faces, self.groups = [], [], []
        self.stack = [Matrix()]
        self.reg = {}
        for ti, t in enumerate(layout["tex"]):
            for n, r in t["reg"].items():
                self.reg[n] = (ti, r, t["size"])
        self.cols = []                         # collision hulls: lists of points
        self.rng = random.Random(1402)

    # -------------------------------------------------------------- basics
    def q(self, *v):
        return v[min(self.lod, len(v) - 1)]

    def at(self, m):
        me = self

        class _C:
            def __enter__(s):
                me.stack.append(me.stack[-1] @ m)

            def __exit__(s, *a):
                me.stack.pop()
        return _C()

    def count(self):
        return sum(len(f["i"]) - 2 for f in self.Faces)

    def uv(self, name, f, g, inset=1.0):
        ti, (x0, y0, x1, y1), (w, h) = self.reg[name]
        ix, iy = min(inset, (x1 - x0) * 0.25), min(inset, (y1 - y0) * 0.25)
        return ((x0 + ix + f * (x1 - x0 - 2 * ix)) / w, 1 - (y0 + iy + g * (y1 - y0 - 2 * iy)) / h)

    def _nrm(self, ii):
        n = Vector()
        for k in range(len(ii)):
            n += self.V[ii[k]].cross(self.V[ii[(k + 1) % len(ii)]])
        return n / 2

    def part(self, pts, faces, uvs, reg, angle=55, shade=1.0, orient="vol", k_env=0.35, ao=True, flat=False, tint=None):
        """pts: local points; faces: index tuples; uvs: matching (f, g) tuples in region `reg` (or one region per face).
        orient: "vol" = outward from the part, a vector = facing that way, None = as given."""
        M = self.stack[-1]
        W = [M @ Vector(p) for p in pts]
        if M.to_3x3().determinant() < 0:
            faces = [tuple(reversed(f)) for f in faces]; uvs = [tuple(reversed(u)) for u in uvs]
        key, remap = {}, []
        for p in W:
            k = (round(p.x, 5), round(p.y, 5), round(p.z, 5))
            if k not in key:
                key[k] = len(self.V); self.V.append(p)
            remap.append(key[k])
        g = len(self.groups)
        regs = reg if isinstance(reg, (list, tuple)) else [reg] * len(faces)
        clean = []
        for f, u, rn in zip(faces, uvs, regs):
            ii, uu = [], []
            for a, b in zip(f, u):
                a = remap[a]
                if a not in ii:
                    ii.append(a); uu.append(b)
            if len(ii) >= 3:
                n = self._nrm(ii)
                if n.length > 1e-10 and len(ii) <= 4:
                    clean.append([ii, uu, rn, n])
                elif n.length > 1e-10:                         # the exporter wants triangles and quads only
                    clean += [[[ii[0], ii[k], ii[k + 1]], [uu[0], uu[k], uu[k + 1]], rn, self._nrm([ii[0], ii[k], ii[k + 1]])] for k in range(1, len(ii) - 1)]
        if not clean:
            return []
        if orient == "vol":
            ids = {i for f in clean for i in f[0]}
            c = sum((self.V[i] for i in ids), Vector()) / len(ids)
            if sum(f[3].dot(self.V[f[0][0]] - c) for f in clean) < 0:
                for f in clean:
                    f[0].reverse(); f[1].reverse()
        elif isinstance(orient, tuple) and orient[0] in ("from", "to"):        # every face looks away from (or towards) a point: ("from", (x, y, z))
            o = M @ Vector(orient[1]); s = 1 if orient[0] == "from" else -1
            for f in clean:
                if s * f[3].dot(sum((self.V[i] for i in f[0]), Vector()) / len(f[0]) - o) < 0:
                    f[0].reverse(); f[1].reverse()
        elif orient is not None:
            d = M.to_3x3() @ Vector(orient)
            for f in clean:
                if f[3].dot(d) < 0:
                    f[0].reverse(); f[1].reverse()
        out = []
        for ii, uu, rn, n in clean:
            env = rn.startswith("env_")
            out.append(dict(i=ii, uv=None if env else [self.uv(rn, *p) for p in uu], reg=rn, mat=self.reg[rn][0], g=g))
        self.Faces += out
        self.groups.append(dict(angle=angle, shade=shade, k_env=k_env, ao=ao, flat=flat, tint=tint))
        return out

    # -------------------------------------------------------------- parametric surfaces
    def surf(self, P, nu, nv, reg, uv=None, **kw):
        """P(u, v) over 0..1; nu, nv = cell counts or explicit lists. uv(u, v) -> (f, g), default (u, v)."""
        uv = uv or (lambda u, v: (u, v))
        us = nu if isinstance(nu, (list, tuple)) else [i / nu for i in range(nu + 1)]
        vs = nv if isinstance(nv, (list, tuple)) else [i / nv for i in range(nv + 1)]
        pts = [P(u, v) for v in vs for u in us]
        pu = [uv(u, v) for v in vs for u in us]
        w = len(us)
        fs = [(j * w + i, j * w + i + 1, (j + 1) * w + i + 1, (j + 1) * w + i) for j in range(len(vs) - 1) for i in range(w - 1)]
        regs = reg(us, vs) if callable(reg) else reg
        return self.part(pts, fs, [tuple(pu[k] for k in f) for f in fs], regs, **kw)

    def lathe(self, prof, seg, reg, uv=None, rep=1, arc=(0, 360), vlen=True, wob=None, **kw):
        """Profile [(r, z)] round Z. f = round (mirror-repeated `rep` times), g = along the profile (0 = first point)."""
        L = [0.0]
        for a, b in zip(prof, prof[1:]):
            L.append(L[-1] + math.hypot(b[0] - a[0], b[1] - a[1]))
        n = len(prof)
        g = [l / L[-1] for l in L] if vlen else [i / (n - 1) for i in range(n)]
        a0, a1 = rad(arc[0]), rad(arc[1])
        ks = [k / (n - 1) for k in range(n)]

        def P(u, v):
            j = int(round(v * (n - 1)))
            r, z = prof[j]
            a = a0 + (a1 - a0) * u
            if wob:
                r, z = wob(r, z, a, g[j])
            return (r * math.sin(a), -r * math.cos(a), z)

        def U(u, v):
            t = mirror_rep(u, rep)
            gg = g[int(round(v * (n - 1)))]
            return uv(t, gg) if uv else (t, gg)
        return self.surf(P, seg, ks, reg, U, **kw)

    def tube(self, path, r, sides, reg, closed=False, rep=1, caps=True, uv=None, up=None, shape=None, start=0.0, **kw):
        """Sweep along path (list of points). r: number or function(t). f = along (mirror-repeated), g = round."""
        P = [Vector(p) for p in path]
        n = len(P)
        Tn = []
        for i in range(n):
            a = P[(i - 1) % n] if (closed or i > 0) else P[i]
            b = P[(i + 1) % n] if (closed or i < n - 1) else P[i]
            Tn.append((b - a).normalized())
        N0 = Vector(up) if up is not None else (Z if abs(Tn[0].z) < 0.9 else X)
        Ns, cur = [], (N0 - Tn[0] * N0.dot(Tn[0])).normalized()
        for i in range(n):
            if up is not None:
                c = Vector(up) - Tn[i] * Vector(up).dot(Tn[i])
                cur = c.normalized() if c.length > 1e-4 else cur
            else:
                cur = (cur - Tn[i] * cur.dot(Tn[i])).normalized()
            Ns.append(cur.copy())
        if closed and up is None:                      # spread the closing twist
            e = (Ns[0] - Tn[0] * Ns[0].dot(Tn[0])).normalized()
            q = (Ns[-1] - Tn[0] * Ns[-1].dot(Tn[0])).normalized()
            tw = math.atan2(q.cross(e).dot(Tn[0]), q.dot(e))
            Ns = [Quaternion(Tn[i], tw * i / n) @ Ns[i] for i in range(n)]
        m = n + 1 if closed else n
        rf = r if callable(r) else (lambda t: r)

        def Pt(u, v):
            i = int(round(u * (m - 1)))
            ii = i % n
            a = TAU * (v % 1.0) + start
            rr = rf(u)
            sx, sy = shape(v % 1.0, u) if shape else (math.cos(a), math.sin(a))
            return P[ii] + (Ns[ii] * sx + Tn[ii].cross(Ns[ii]) * sy) * rr

        def U(u, v):
            t = mirror_rep(u, rep)
            return uv(t, v) if uv else (t, v)
        fs = self.surf(Pt, m - 1, sides, reg, U, **kw)
        if caps and not closed:
            kw2 = {k: v for k, v in kw.items() if k in ("shade", "ao", "tint")}
            for e in (0, n - 1):
                if rf(e / (n - 1)) < 1e-4:
                    continue
                ring = [Pt(e / (n - 1), k / sides) for k in range(sides)]
                self.part(ring, [tuple(range(sides))], [tuple((0.5, 0.5) for _ in range(sides))], reg, orient=Tn[e] * (1 if e else -1), **kw2)
        return fs

    # -------------------------------------------------------------- solids
    def sphere(self, c, r, seg, rings, reg, uv=None, scale=(1, 1, 1), rep=1, z0=-1.0, z1=1.0, **kw):
        a0, a1 = math.asin(z0), math.asin(z1)
        prof = [(max(0.0, r * math.cos(a1 + (a0 - a1) * i / rings)), r * math.sin(a1 + (a0 - a1) * i / rings)) for i in range(rings + 1)]
        if z1 >= 1:
            prof[0] = (0.0, r)
        if z0 <= -1:
            prof[-1] = (0.0, -r)
        with self.at(T(*c) @ Sc(*scale)):
            return self.lathe(prof, seg, reg, uv=uv, rep=rep, vlen=False, **kw)

    def box(self, lo, hi, reg, bevel=0.0, skip="", regs=None, shade=1.0, uvs_for=None, **kw):
        """Box lo..hi with an optional one-step bevel. Each side maps to its whole region; regs = per-side region, e.g. {'y': 'front'}.
        Sides: x X y Y z Z (lower case = minus side). skip = sides left out."""
        lo, hi = Vector(lo), Vector(hi)
        b, regs = bevel, regs or {}
        ax = {'x': (0, 0, 1, 2), 'X': (0, 1, 1, 2), 'y': (1, 0, 0, 2), 'Y': (1, 1, 0, 2), 'z': (2, 0, 0, 1), 'Z': (2, 1, 0, 1)}
        pts, corner, fs, uvs, rn = [], {}, [], [], []
        for s in "xXyYzZ":
            a, top, u, v = ax[s]
            ids = []
            for ua, va in ((0, 0), (1, 0), (1, 1), (0, 1)):
                p = [0, 0, 0]
                p[a] = hi[a] if top else lo[a]
                p[u] = (hi[u] - b) if ua else (lo[u] + b)
                p[v] = (hi[v] - b) if va else (lo[v] + b)
                corner[(s, ua, va)] = len(pts); ids.append(len(pts)); pts.append(tuple(p))
            if s in skip:
                continue
            fs.append(tuple(ids))
            if uvs_for and s in uvs_for:
                uvs.append(tuple(uvs_for[s](*c) for c in ((0, 0), (1, 0), (1, 1), (0, 1))))
            else:
                uvs.append(tuple(((ua if s in 'yXzZ' else 1 - ua), 1 - va) for ua, va in ((0, 0), (1, 0), (1, 1), (0, 1))))
            rn.append(regs.get(s, reg))
        if b > 0:
            def edge(s1, c1, c2, s2, d1, d2):
                fs.append((corner[(s1, *c1)], corner[(s1, *c2)], corner[(s2, *d2)], corner[(s2, *d1)]))
                uvs.append(((.02, .02), (.98, .02), (.98, .05), (.02, .05))); rn.append(regs.get('edge', regs.get(s1, reg)))
            for sx, xi in (('x', 0), ('X', 1)):
                for sy, yi in (('y', 0), ('Y', 1)):
                    edge(sx, (yi, 0), (yi, 1), sy, (xi, 0), (xi, 1))
                for sz, zi in (('z', 0), ('Z', 1)):
                    if sz not in skip:
                        edge(sx, (0, zi), (1, zi), sz, (xi, 0), (xi, 1))
            for sy, yi in (('y', 0), ('Y', 1)):
                for sz, zi in (('z', 0), ('Z', 1)):
                    if sz not in skip:
                        edge(sy, (0, zi), (1, zi), sz, (0, yi), (1, yi))
            for xi, sx in ((0, 'x'), (1, 'X')):
                for yi, sy in ((0, 'y'), (1, 'Y')):
                    for zi, sz in ((0, 'z'), (1, 'Z')):
                        if sz in skip:
                            continue
                        fs.append((corner[(sx, yi, zi)], corner[(sy, xi, zi)], corner[(sz, xi, yi)]))
                        uvs.append(((.02, .02), (.04, .02), (.03, .04))); rn.append(regs.get('edge', regs.get(sx, reg)))
        c = (lo + hi) / 2
        f2, u2 = [], []
        for f, u in zip(fs, uvs):
            n = Vector()
            for k in range(len(f)):
                n += Vector(pts[f[k]]).cross(Vector(pts[f[(k + 1) % len(f)]]))
            mid = sum((Vector(pts[i]) for i in f), Vector()) / len(f)
            # shared corner loops repeat the first point: use offsets from the face middle, so the sign is the face's own
            n = Vector()
            for k in range(len(f)):
                n += (Vector(pts[f[k]]) - mid).cross(Vector(pts[f[(k + 1) % len(f)]]) - mid)
            if n.dot(mid - c) < 0:
                f, u = tuple(reversed(f)), tuple(reversed(u))
            f2.append(f); u2.append(u)
        return self.part(pts, f2, u2, rn, shade=shade, orient=None, **kw)

    def flat(self, outline, reg, uv, normal=(0, -1, 0), **kw):
        """Filled (possibly concave) polygon given as 3D points."""
        fs = [tuple(t) for t in tessellate_polygon([[Vector(p) for p in outline]])]
        uu = [uv(p) for p in outline]
        return self.part(outline, fs, [tuple(uu[i] for i in f) for f in fs], reg, orient=normal, **kw)

    def prism(self, outline, y0, y1, reg, side_reg=None, bevel=0.0, uv=None, back=True, front=True, back_reg=None, side_uv=None, angle=40, **kw):
        """2D outline (x, z) extruded along Y from y0 (front) to y1, with an optional front bevel."""
        n = len(outline)
        area = sum(outline[i][0] * outline[(i + 1) % n][1] - outline[(i + 1) % n][0] * outline[i][1] for i in range(n)) / 2
        pts = list(outline) if area > 0 else list(outline)[::-1]
        xs, zs = [p[0] for p in pts], [p[1] for p in pts]
        U = uv or (lambda x, z: ((x - min(xs)) / (max(xs) - min(xs)), (max(zs) - z) / (max(zs) - min(zs))))

        def inset(d):
            out = []
            for i in range(n):
                a, b, c = Vector(pts[i - 1]), Vector(pts[i]), Vector(pts[(i + 1) % n])
                e1, e2 = (b - a).normalized(), (c - b).normalized()
                n1, n2 = Vector((-e1.y, e1.x)), Vector((-e2.y, e2.x))
                m = n1 + n2
                m = m.normalized() if m.length > 1e-5 else n1
                k = d / max(0.35, m.dot(n1))
                out.append((b.x + m.x * k, b.y + m.y * k))
            return out

        def tri(q, ccw):
            out = []
            for t in tessellate_polygon([[Vector((x, z, 0)) for x, z in q]]):
                a, b, c = [Vector(q[i]) for i in t]
                cr = (b - a).x * (c - a).y - (b - a).y * (c - a).x
                out.append(tuple(t) if (cr > 0) == ccw else tuple(reversed(t)))
            return out
        fr = inset(bevel) if bevel else pts
        P = [(x, y0, z) for x, z in fr]
        fs, uvs, rn = [], [], []
        if front:
            fs = tri(fr, True)                                   # ccw in (x, z) faces -Y
            uvs = [tuple(U(*fr[i]) for i in f) for f in fs]; rn = [reg] * len(fs)
        S = side_reg or reg
        per = [0.0]
        for i in range(n):
            a, b = pts[i], pts[(i + 1) % n]
            per.append(per[-1] + math.hypot(b[0] - a[0], b[1] - a[1]))
        su = side_uv or (lambda s, d: (s, d))
        top = 0

        def band(a, b, d0, d1):
            for i in range(n):
                j = (i + 1) % n
                s0, s1 = per[i] / per[-1], per[i + 1] / per[-1]
                fs.append((a + i, b + i, b + j, a + j)); uvs.append((su(s0, d0), su(s0, d1), su(s1, d1), su(s1, d0))); rn.append(S)
        if bevel:
            top = len(P)
            P += [(x, y0 + bevel, z) for x, z in pts]
            band(0, top, 0.0, 0.1)
        k = len(P)
        P += [(x, y1, z) for x, z in pts]
        band(top, k, 0.1 if bevel else 0.0, 1.0)
        if back:
            for f in tri(pts, False):
                fs.append(tuple(k + i for i in f)); uvs.append(tuple(U(*pts[i]) for i in f)); rn.append(back_reg or S)
        return self.part(P, fs, uvs, rn, orient=None, angle=angle, **kw)

    def card(self, c, size, reg, n=(0, -1, 0), up=Z, uv=((0, 0), (1, 1))):
        """Flat square facing n (halos, sparkles, cut-outs)."""
        n = Vector(n).normalized(); up = Vector(up); up = (up - n * up.dot(n)).normalized(); r = up.cross(n)
        w, h = size if isinstance(size, (tuple, list)) else (size, size)
        c = Vector(c); (f0, g0), (f1, g1) = uv
        P = [c - r * w / 2 - up * h / 2, c + r * w / 2 - up * h / 2, c + r * w / 2 + up * h / 2, c - r * w / 2 + up * h / 2]
        return self.part([tuple(p) for p in P], [(0, 1, 2, 3)], [((f0, g1), (f1, g1), (f1, g0), (f0, g0))], reg, orient=n, ao=False)

    def bead(self, c, r, reg, uv=(0.5, 0.5), k=(1, 1, 1)):
        """Eight-sided bead."""
        c = Vector(c)
        P = [c + Vector((a * r * k[0], b * r * k[1], z * r * k[2])) for a, b, z in ((1, 0, 0), (0, 1, 0), (-1, 0, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1))]
        fs = [(0, 1, 4), (1, 2, 4), (2, 3, 4), (3, 0, 4), (1, 0, 5), (2, 1, 5), (3, 2, 5), (0, 3, 5)]
        return self.part([tuple(p) for p in P], fs, [(uv, uv, uv)] * 8, reg, angle=100)

    # -------------------------------------------------------------- collision
    def col_box(self, lo, hi):
        self.cols.append([Vector((x, y, z)) for x in (lo[0], hi[0]) for y in (lo[1], hi[1]) for z in (lo[2], hi[2])])

    def col_pts(self, pts):
        self.cols.append([Vector(p) for p in pts])
