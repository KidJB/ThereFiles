"""JBD Name Ornaments - modelling kit (Blender 4.5). Z is up, the front faces -Y, the ring of the name is centred on the origin.

Nothing is lit by There (every surface is "not affected by light"), so the light is baked: a soft overhead studio plus
contact shadows go into the vertex colours, and metal parts look up a painted studio by the direction they face.
"""
import math
from mathutils import Vector, Matrix
from mathutils.bvhtree import BVHTree

TAU = 2 * math.pi
rad = math.radians


def T(x=0, y=0, z=0):
    return Matrix.Translation((x, y, z))


def R(deg, axis='Z'):
    return Matrix.Rotation(rad(deg), 4, axis)


def S(x, y=None, z=None):
    return Matrix.Diagonal((x, x if y is None else y, x if z is None else z, 1))


def sstep(a, b, x):
    t = min(1, max(0, (x - a) / (b - a)))
    return t * t * (3 - 2 * t)


def arc(r, a0, a1, n, cx=0.0, cz=0.0, sx=1.0, sz=1.0):
    """Profile points on a circle; angles in degrees from straight up."""
    return [(cx + r * sx * math.sin(rad(a0 + (a1 - a0) * i / n)), cz + r * sz * math.cos(rad(a0 + (a1 - a0) * i / n))) for i in range(n + 1)]


def curve(pts, n):
    P = [Vector(p) for p in pts]; m = len(P); out = []
    g = lambda j: P[max(0, min(m - 1, j))]
    for k in range(n + 1):
        t = k / n * (m - 1); i = min(int(t), m - 2); f = t - i
        a, b, c, d = g(i - 1), g(i), g(i + 1), g(i + 2)
        out.append(.5 * ((2 * b) + (c - a) * f + (2 * a - 5 * b + 4 * c - d) * f * f + (3 * b - a - 3 * c + d) * f ** 3))
    return out


class Mesh:
    def __init__(s, tex, lod):
        s.lod, s.tex = lod, tex
        s.ids = [t["id"] for t in tex]
        s.V, s.F, s.G, s.stack = [], [], [], [Matrix()]
        s.hull = None

    def q(s, *v):
        return v[min(s.lod, len(v) - 1)]

    def at(s, m):
        me = s

        class C:
            def __enter__(_):
                me.stack.append(me.stack[-1] @ m)

            def __exit__(_, *a):
                me.stack.pop()
        return C()

    def tris(s, mat=None):
        return sum(len(f["i"]) - 2 for f in s.F if mat is None or s.ids[f["mat"]] == mat)

    # ---------------------------------------------------------------- strips of the trim picture
    def strip(s, name, u, g):
        """Point in a full-width strip of the trim picture: u repeats, g 0 (top) .. 1 (bottom)."""
        t = next(t for t in s.tex if t["id"] == "trim"); y0, y1 = t["strips"][name]; h = t["size"][1]
        p = min(1.0, (y1 - y0) * .12)
        return (u, 1 - (y0 + p + g * (y1 - y0 - 2 * p)) / h)

    def add(s, pts, faces, uv, mat, uv2=None, angle=60, flat=False, tint=1.0, ao=True, orient=None, env=None, light=True):
        """uv: per face a tuple of (u, v) in Blender's sense. env: name of a strip looked up by direction instead of uv.
        tint: number, colour, or function(point) -> number or colour. orient: "out" from the part's middle, or a direction."""
        M = s.stack[-1]; W = [M @ Vector(p) for p in pts]
        if M.to_3x3().determinant() < 0:
            faces = [tuple(reversed(f)) for f in faces]; uv = uv and [tuple(reversed(u)) for u in uv]; uv2 = uv2 and [tuple(reversed(u)) for u in uv2]
        key, remap = {}, []
        for p in W:
            k = (round(p.x, 5), round(p.y, 5), round(p.z, 5))
            if k not in key:
                key[k] = len(s.V); s.V.append(p)
            remap.append(key[k])
        g = len(s.G); out = []
        zero = [((0, 0),) * len(f) for f in faces]
        for f, a, b in zip(faces, uv or zero, uv2 or zero):
            ii, aa, bb = [], [], []
            for v, x, y in zip(f, a, b):
                v = remap[v]
                if v not in ii:
                    ii.append(v); aa.append(x); bb.append(y)
            if len(ii) < 3:
                continue
            n = s.nrm(ii)
            if n.length < 1e-9:
                continue
            out.append([ii, aa, bb, n])
        if orient == "out" and out:
            ids = {i for f in out for i in f[0]}; c = sum((s.V[i] for i in ids), Vector()) / len(ids)
            if sum(f[3].dot(s.V[f[0][0]] - c) for f in out) < 0:
                for f in out:
                    f[0].reverse(); f[1].reverse(); f[2].reverse()
        elif orient is not None and orient != "out":
            d = M.to_3x3() @ Vector(orient)
            for f in out:
                if f[3].dot(d) < 0:
                    f[0].reverse(); f[1].reverse(); f[2].reverse()
        mi = s.ids.index(mat)
        s.F += [dict(i=f[0], uv=f[1], uv2=f[2], mat=mi, g=g) for f in out]
        s.G.append(dict(angle=angle, flat=flat, tint=tint, ao=ao, env=env, light=light))

    def nrm(s, ii):
        a = s.V[ii[0]]; n = Vector()
        for k in range(1, len(ii) - 1):
            n += (s.V[ii[k]] - a).cross(s.V[ii[k + 1]] - a)
        return n / 2

    # ---------------------------------------------------------------- shapes
    def lathe(s, prof, seg, mat, uv=None, uv2=None, wob=None, phase=0.0, arc_=(0, 360), **kw):
        """Profile [(r, z)] from top to bottom, turned round Z, facing outwards.
        uv, uv2: function(a 0..1 round, g 0..1 along, j = profile index) -> (u, v). a runs to the viewer's right."""
        L = [0.0]
        for a, b in zip(prof, prof[1:]):
            L.append(L[-1] + math.hypot(b[0] - a[0], b[1] - a[1]))
        n, tot = len(prof), L[-1] or 1
        P, f, u0, u2 = [], [], [], []
        for j, (r, z) in enumerate(prof):
            for i in range(seg + 1):
                a = rad(arc_[0] + (arc_[1] - arc_[0]) * i / seg + phase)
                rr, zz = wob(r, z, a, j) if wob else (r, z)
                P.append((rr * math.sin(a), -rr * math.cos(a), zz))
        w = seg + 1
        U = uv or (lambda a, g, j: (a, 1 - g))
        for j in range(n - 1):
            for i in range(seg):
                c = [(j, i), (j + 1, i), (j + 1, i + 1), (j, i + 1)]
                f.append(tuple(a * w + b for a, b in c))
                u0.append(tuple(U(b / seg, L[a] / tot, a) for a, b in c))
                if uv2:
                    u2.append(tuple(uv2(b / seg, L[a] / tot, a) for a, b in c))
        s.add(P, f, u0, mat, u2 or None, **kw)

    def dome(s, prof, segs, mat, uv, uv2, **kw):
        """Like lathe, but each ring has its own number of points (equal, or half of its neighbour): fewer where it is narrow."""
        L = [0.0]
        for a, b in zip(prof, prof[1:]):
            L.append(L[-1] + math.hypot(b[0] - a[0], b[1] - a[1]))
        P, at, f, u0, u2 = [], [], [], [], []
        for (r, z), n in zip(prof, segs):
            at.append(len(P)); P += [(r * math.sin(TAU * i / n), -r * math.cos(TAU * i / n), z) for i in range(n + 1)]
        for j in range(len(prof) - 1):
            a, b = segs[j], segs[j + 1]; c = []
            if a == b:
                c = [((j, i), (j + 1, i), (j + 1, i + 1), (j, i + 1)) for i in range(a)]
            elif b == 2 * a:
                for i in range(a):
                    c += [((j, i), (j + 1, 2 * i), (j + 1, 2 * i + 1)), ((j, i), (j + 1, 2 * i + 1), (j, i + 1)), ((j, i + 1), (j + 1, 2 * i + 1), (j + 1, 2 * i + 2))]
            elif a == 2 * b:
                for i in range(b):
                    c += [((j + 1, i), (j, 2 * i + 1), (j, 2 * i)), ((j + 1, i), (j + 1, i + 1), (j, 2 * i + 1)), ((j + 1, i + 1), (j, 2 * i + 2), (j, 2 * i + 1))]
            for q in c:
                f.append(tuple(at[k] + i for k, i in q)); u0.append(tuple(uv(i / segs[k], L[k] / L[-1], k) for k, i in q)); u2.append(tuple(uv2(i / segs[k], L[k] / L[-1], k) for k, i in q))
        s.add(P, f, u0, mat, u2, **kw)

    def tube(s, path, r, sides, mat, uv=None, closed=False, caps=False, up=None, **kw):
        """Sweep; r number or function(t). uv: function(t along, v round)."""
        P = [Vector(p) for p in path]; n = len(P); rf = r if callable(r) else (lambda t: r); tn = []
        for i in range(n):
            a = P[(i - 1) % n] if closed or i else P[i]; b = P[(i + 1) % n] if closed or i < n - 1 else P[i]
            tn.append((b - a).normalized())
        x = Vector(up) if up else (Vector((0, 0, 1)) if abs(tn[0].z) < .9 else Vector((1, 0, 0)))
        cur = (x - tn[0] * x.dot(tn[0])).normalized(); m = n + 1 if closed else n; Q = []
        for k in range(m):
            i = k % n
            if up:
                c = x - tn[i] * x.dot(tn[i]); cur = c.normalized() if c.length > 1e-4 else cur
            else:
                cur = (cur - tn[i] * cur.dot(tn[i])).normalized()
            b = tn[i].cross(cur); t = k / (m - 1)
            for j in range(sides + 1):
                a = TAU * (j % sides) / sides
                Q.append(P[i] + (cur * math.cos(a) + b * math.sin(a)) * rf(t))
        U = uv or (lambda t, v: (t, v)); w = sides + 1; f, u = [], []
        for k in range(m - 1):
            for j in range(sides):
                c = [(k, j), (k, j + 1), (k + 1, j + 1), (k + 1, j)]
                f.append(tuple(a * w + b for a, b in c)); u.append(tuple(U(a / (m - 1), b / sides) for a, b in c))
        s.add(Q, f, u, mat, orient="out" if not closed else None, **kw)

    def poly(s, pts, uv, mat, **kw):
        n = len(pts)
        s.add(pts, [(0, k, k + 1) for k in range(1, n - 1)] if n > 4 else [tuple(range(n))],
              [(uv[0], uv[k], uv[k + 1]) for k in range(1, n - 1)] if n > 4 else [tuple(uv)], mat, **kw)

    def card(s, c, size, n, mat, spin=0.0, uv=(0, 0, 1, 1), **kw):
        n = Vector(n).normalized(); up = Vector((0, 0, 1)); up = (up - n * up.dot(n)); up = up.normalized() if up.length > 1e-3 else Vector((0, 1, 0))
        rt = up.cross(n); a = rad(spin); x, y = rt * math.cos(a) + up * math.sin(a), up * math.cos(a) - rt * math.sin(a)
        c, h = Vector(c), size / 2
        s.add([c - x * h - y * h, c + x * h - y * h, c + x * h + y * h, c - x * h + y * h], [(0, 1, 2, 3)],
              [((uv[0], uv[1]), (uv[2], uv[1]), (uv[2], uv[3]), (uv[0], uv[3]))], mat, orient=n, ao=False, light=False, **kw)

    # ---------------------------------------------------------------- the parts every ornament shares
    def name_ring(s, R_=.985, half=.325, seg=24, layers=2, gap=.022, inner=(.42, .36, .33), flat=None):
        """The travelling name. It bulges like the globe it runs round, and a second, darker copy just inside gives it thickness."""
        n = s.q(layers, 1, 1); seg = s.q(seg, 16, 12); row = [half, 0, -half] if s.lod < 2 else [half, -half]
        for k in range(n):
            r = R_ - gap * (n - 1 - k); t = (1, 1, 1) if k == n - 1 else inner
            s.lathe([(math.sqrt(r * r - z * z) if not flat else r, z) for z in row], seg, "name", uv=lambda a, g, j: (2 * a + .25, 1 - j / (len(row) - 1)), tint=t, ao=False, light=False)

    def sparkles(s, places, frames=8, tints=((1, 1, 1),)):
        """places: (angle, height, radius, size). Every card starts at another frame, so they never twinkle together."""
        if s.lod == 2:
            places = places[::3]
        elif s.lod == 1:
            places = places[::2]
        for k, (a, z, r, d) in enumerate(places):
            n = Vector((math.sin(rad(a)), -math.cos(rad(a)), .12 * (1 if z > 0 else -1)))
            f = (k * 3) % frames
            s.card((r * math.sin(rad(a)), -r * math.cos(rad(a)), z), d, n, "spark", spin=(k * 37) % 30 - 15, uv=(f, 0, f + 1, 1), tint=tints[k % len(tints)])

    def ring(s, c, r, t, seg, sides, axis='Y', strip="metal", **kw):
        """A torus standing in the XZ plane (axis Y) or lying flat (axis Z)."""
        P = []
        for i in range(seg):
            a = TAU * i / seg
            P.append((c[0] + r * math.cos(a), c[1], c[2] + r * math.sin(a)) if axis == 'Y' else
                     (c[0], c[1] + r * math.cos(a), c[2] + r * math.sin(a)) if axis == 'X' else (c[0] + r * math.cos(a), c[1] + r * math.sin(a), c[2]))
        s.tube_closed(P, t, sides, strip, **kw)

    def tube_closed(s, P, t, sides, strip, **kw):
        n0 = len(s.F)
        s.tube(P, t, sides, "trim", closed=True, env=strip, **kw)
        c = sum((Vector(p) for p in P), Vector()) / len(P); c = s.stack[-1] @ c      # face away from the centre line of the tube
        W = [s.stack[-1] @ Vector(p) for p in P]
        new = s.F[n0:]
        bad = 0
        for f in new:
            m = sum((s.V[i] for i in f["i"]), Vector()) / len(f["i"]); q = min(W, key=lambda w: (w - m).length)
            bad += 1 if s.nrm(f["i"]).dot(m - q) < 0 else -1
        if bad > 0:
            for f in new:
                f["i"].reverse(); f["uv"].reverse(); f["uv2"].reverse()

    def cord(s, z0, h=.80, w=.30, t=.026, rep=7, strip="cord", seg=12, sides=3):
        """A loop of twisted cord that goes over the branch, gathered in a small bead just above the ornament's ring."""
        P = [(0, 0, 0), (.16, 0, .20), (.40, 0, .48), (.5, 0, .72), (.40, 0, .90), (.15, 0, .99), (-.15, 0, .99), (-.40, 0, .90), (-.5, 0, .72), (-.40, 0, .48), (-.16, 0, .20), (0, 0, 0)]
        P = [P[k] for k in ((0, 1, 3, 4, 5, 6, 7, 8, 10, 11), (0, 2, 4, 5, 6, 7, 9, 11), (0, 4, 7, 11))[s.lod]]
        P = [(x * w, .012 * math.sin(k * 2.1), z0 + z * h) for k, (x, _, z) in enumerate(P)]
        s.tube(P, t if s.lod < 2 else t * 1.3, sides, "trim", uv=lambda a, v: s.strip(strip, a * rep, v), up=(0, 1, 0), angle=100, ao=False, tint=lambda p: 1.0)

    def cap(s, z, r=.20, h=.15, seg=10, rep=2, ring=True, strip="cap"):
        """Ornament cap: crimped skirt, rounded shoulder, standing ring. z = its lower edge."""
        n = s.q(seg, 8, 5); U = lambda a, g, j: s.strip(strip, a * rep, g)
        s.lathe([(r * .93, z + h), (r, z)], n, "trim", U, angle=80)
        s.lathe([(0, z + h * 1.36), (r * .62, z + h * 1.24), (r * .95, z + h * .97)] if s.lod == 0 else [(0, z + h * 1.36), (r * .95, z + h * .97)], n, "trim", env="metal", angle=80)
        if ring and s.lod < 2:
            s.ring((0, 0, z + h * 1.36 + .055), .075, .019, s.q(9, 6), 3)
        return z + h * 1.36 + .105

    def band(s, R_, seg, top, low, z=.350, dz=.034, out=.040, rep=8, crep=2, rail="rail", deep=.004, channel=True):
        """Two raised rails that follow the globe (radius R_) and the dark channel between them."""
        q = lambda zz, o=0: (math.sqrt(R_ * R_ - zz * zz) + o, zz); U = lambda a, g, j: s.strip(rail, a * rep, g); e = z - dz
        if s.lod == 0:
            s.lathe([top, q(z, out), q(e, -deep)], seg, "trim", U, angle=85); s.lathe([q(-e, -deep), q(-z, out), low], seg, "trim", U, angle=85)
        else:
            s.lathe([top, q(e, out * .7)], seg, "trim", U); s.lathe([q(-e, out * .7), low], seg, "trim", U)
        if channel:
            s.lathe([q(e + .003, -deep), (R_ + .004, 0), q(-e - .003, -deep)] if s.lod < 2 else [q(e, -deep), q(-e, -deep)], seg, "trim", lambda a, g, j: s.strip("band", a * crep, g), angle=85)

    def rail(s, z, r, h, seg, rep=4, strip="rail", depth=.035, **kw):
        """A free ring: a slim band with a raised middle, seen from both sides."""
        U = lambda a, g, j: s.strip(strip, a * rep, g)
        s.lathe([(r - depth, z + h), (r, z), (r - depth, z - h)] if s.lod < 2 else [(r, z + h), (r, z - h)], seg, "trim", U, angle=80, **kw)

    def facet(s, P, k=0, scale=.8, tint=1.0, mat="body", frame=True, shift=None):
        """One cut face of a gem (3 or 4 points, first two = lower edge or base). The moving picture lies flat on it, each face
        at another place, so the lights in the stone move differently in every face. The second map draws its polished edges."""
        V = [Vector(p) for p in P]; n = Vector()
        for i in range(1, len(V) - 1):
            n += (V[i] - V[0]).cross(V[i + 1] - V[0])
        n.normalize(); c = sum(V, Vector()) / len(V)
        if n.dot(c) < 0:
            n = -n
        x = Vector((0, 0, 1)).cross(n); x = x.normalized() if x.length > 1e-3 else Vector((1, 0, 0)); y = n.cross(x)
        ou, ov = ((k * .618) % 1, (k * .347) % .45) if shift is None else shift
        ys = [(p - c).dot(y) for p in V]; hh = max(ys) - min(ys); sc = min(scale, .52 / max(hh, 1e-3))
        uv = tuple((ou + (p - c).dot(x) * sc, .27 + ov + (p - c).dot(y) * sc) for p in V)
        i = .012
        uv2 = ((i, i), (.5 - i, i), (.5 - i, 1 - i), (i, 1 - i)) if len(V) == 4 else ((.5 + i, i), (1 - i, i), (.75, 1 - i * 2))
        s.add(P, [tuple(range(len(P)))], [uv], mat, [uv2], flat=True, orient=n, tint=tint)

    def hull_rings(s, rings, n=8):
        """Simple solid for bumping into: [(r, z)] rings of n points."""
        s.hull = [Vector((r * math.sin(TAU * i / n), -r * math.cos(TAU * i / n), z)) for r, z in rings for i in range(n if r > 1e-4 else 1)]


# -------------------------------------------------------------------- baked light
def corner_normals(m):
    fn, by = [], {}
    for k, f in enumerate(m.F):
        n = m.nrm(f["i"]); fn.append((n.normalized(), n.length))
        for v in f["i"]:
            by.setdefault((f["g"], v), []).append(k)
    out = []
    for k, f in enumerate(m.F):
        g = m.G[f["g"]]; ca = math.cos(rad(g["angle"])); cn = []
        for v in f["i"]:
            if g["flat"]:
                cn.append(fn[k][0]); continue
            a = Vector()
            for o in by[(f["g"], v)]:
                if fn[k][0].dot(fn[o][0]) >= ca - 1e-6:
                    a += fn[o][0] * fn[o][1]
            cn.append(a.normalized() if a.length > 1e-12 else fn[k][0])
        out.append(cn)
    return out


def env_uv(m, cn):
    """Metal parts: where the surface faces picks the place in the painted studio."""
    for f, ns in zip(m.F, cn):
        e = m.G[f["g"]]["env"]
        if not e:
            continue
        mid = sum(ns, Vector()); a0 = math.atan2(mid.x, -mid.y) / TAU if math.hypot(mid.x, mid.y) > 1e-3 else 0.0; uv = []
        for v, n in zip(f["i"], ns):
            a = math.atan2(n.x, -n.y) / TAU if math.hypot(n.x, n.y) > 2e-2 else a0
            a = a0 + ((a - a0 + .5) % 1.0 - .5)
            p = m.V[v]; uv.append(m.strip(e, a * 2 + .55 * p.z, min(1, max(0, (1 - n.z) / 2 - .05 * math.sin(p.z * 11 + p.x * 9)))))
        f["uv"] = uv


WARM = (.82, 1.14, 1.50)


def bake(m, cn, sky=.70, rays=72, reach=.55, strength=1.0, shade=None):
    """Vertex colours: soft light from above, contact shadows, times the part's tint.
    shade: per surface a power for red, green and blue, so shaded gold turns warm brown instead of khaki."""
    shade = dict(dict(body=(1, 1, 1), trim=WARM, name=(1, 1, 1), spark=(1, 1, 1)), **(shade or {}))
    solid = [f for f in m.F if m.G[f["g"]]["ao"]]
    bvh = BVHTree.FromPolygons(m.V, [f["i"] for f in solid]) if solid else None
    D = []
    for i in range(rays):
        r = math.sqrt((i + .5) / rays); a = i * 2.399963
        D.append(Vector((r * math.cos(a), r * math.sin(a), math.sqrt(max(0, 1 - r * r)))))
    cache, out = {}, []
    for f, ns in zip(m.F, cn):
        g = m.G[f["g"]]; c = sum((m.V[i] for i in f["i"]), Vector()) / len(f["i"]); row = []
        for v, n in zip(f["i"], ns):
            L = 1.0
            if g["light"]:
                L = sky + (1 - sky) * sstep(-.75, .70, n.z)
            if g["ao"] and bvh:
                k = (f["g"], v, round(n.x, 2), round(n.y, 2), round(n.z, 2))
                if k not in cache:
                    P = m.V[v] + (c - m.V[v]) * .06 + n * .012
                    q = n.to_track_quat('Z', 'Y').to_matrix(); o = 0.0
                    for d in D:
                        h = bvh.ray_cast(P, q @ d, reach)
                        if h[0] is not None:
                            o += (1 - h[3] / reach) ** .8
                    cache[k] = max(0.0, min(1.0, (1 - o / rays * strength) * 1.06))
                a = cache[k]
                L *= .40 + .60 * a
            t = g["tint"]
            if callable(t):
                t = t(m.V[v])
            t = (t, t, t) if isinstance(t, (int, float)) else t
            L = max(0.0, min(1.0, L)); E = shade[m.ids[f["mat"]]]
            row.append(tuple(min(1.0, max(0.0, L ** e * x)) for x, e in zip(t[:3], E)) + ((t[3],) if len(t) > 3 else (1.0,)))
        out.append(row)
    return out
