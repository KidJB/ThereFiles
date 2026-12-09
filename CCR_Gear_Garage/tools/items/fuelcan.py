"""CCR-001 Race Fuel Can: a pressed-steel jerry can with a racing stripe, three handles and a cam-lock spout."""
from items.common import *

PLACE = "floor"
CLOSE = (-18, 12, .42, (.02, -.10, .40))
LAYOUT = dict(tex=[tex("FuelCan", (256, 256), reg=dict(
    front=(0, 0, 127, 161), back=(129, 0, 256, 161), env_red=(0, 163, 94, 208), env_black=(96, 163, 190, 208), env_steel=(0, 210, 94, 255), cap=(192, 163, 254, 225), strap=(96, 210, 190, 224), rub=(96, 226, 190, 254), tag=(192, 227, 254, 255)))])
W, H, D = .60, .76, .30                                                      # the part the front texture covers
# outline of the can, anticlockwise from the front: (x, z), and how far in each step of the rounded edge lies
OUT = [(-.250, .030), (.250, .030), (.296, .052), (.300, .090), (.300, .520), (.286, .570), (.130, .690), (.095, .700), (-.250, .700), (-.290, .684), (-.300, .645), (-.300, .090), (-.296, .052)]


def stripe(c, flip=1):
    """Two slanted racing stripes, thick and thin."""
    for a, b, rp, lv in ((.00, .105, "white", .86), (.120, .145, "black", .34)):
        x0 = .05 if flip > 0 else .55; q = flip
        c.fill(c.poly([(x0 + q * (a - .10), -.02), (x0 + q * (b - .10), -.02), (x0 + q * (b + .28), H + .02), (x0 + q * (a + .28), H + .02)]), rp, lv)


def paint(A):
    a = A[0]
    fill_std(A, dict(env_red=("env", "red", .95), env_black=("env", "black", .9, .36), env_steel=("env", "chrome", 1.0), strap=("flat", "black", .36), rub=("rubber", .42)))
    for reg in ("front", "back"):
        c = Cv(a, reg, W, H, lambda h, w: painted(h, w, "red", .52, .07, .012, 3), key="fuelcan"); stripe(c, 1 if reg == "front" else -1)
        c.fill(c.rect(0, 0, W, .105), "black", .34); c.fill(c.rect(0, .105, W, .115), "white", .80)
        c.dark(c.frame(.052, .128, .548, .612, .010, .045), .62); c.fill(c.frame(.060, .120, .556, .604, .004, .045), "red", .80, .5)   # edge of the pressed panel
        for q in (-1, 1):                                                   # the pressed cross, lit from the top left
            for p in (-1, 1):
                L_ = [(.300 + q * .080, .366 + p * .080), (.300 + q * .212, .366 + p * .208)]; c.img[:] = np.clip(c.img * (1 - .40 * c.line([(x + .007, z - .008) for x, z in L_], .050)[..., None]), 0, 1); c.img[:] = np.clip(c.img + .10 * c.line([(x - .006, z + .007) for x, z in L_], .020)[..., None], 0, 1)
        if reg == "front":
            c.up(c.disc(.300, .366, .132), "steel", .60, .010); c.fill(c.disc(.300, .366, .114), "white", .88); c.fill(c.ring(.300, .366, .104, .005), "black", .3)
            c.logo(.300, .366, .262, .262, "print", mark="badge", blank=lambda c: c.fill(ic_flame(c, .300, .368, .165), "red", .50), name="Round badge on the front")
            for t, z in (("RACE", .545), ("FUEL", .190)): M_ = c.text_m(t, .300, z, .060, "race"); c.fill(np.clip(blur(M_, .0045 * c.p) * 5, 0, 1), "black", .30); c.fill(M_, "white", .95)
            c.text("GEAR GARAGE", .300, .064, .042, "white", .95, fnt="race", spacing=.06, maxw=.44); c.text("20 L  /  5.3 GAL", .300, .022, .017, "white", .70, fnt="din", spacing=.1)
        else:
            c.fill(c.rect(.190, .262, .410, .470, .008), "yellow", .56); c.fill(c.frame(.196, .268, .404, .464, .004, .006), "black", .2); flammable(c, .246, .376, .088); c.text("DANGER", .343, .436, .020, "black", .12, fnt="heavy", maxw=.10)
            for i, (t, s_) in enumerate((("EXTREMELY", .0125), ("FLAMMABLE", .0125), ("KEEP AWAY", .0110), ("FROM SPARKS", .0110))): c.text(t, .347, .404 - i * .024, s_, "black", .12, fnt="din", maxw=.100)
            c.text("USE IN THE PIT LANE ONLY", .300, .290, .0125, "black", .12, fnt="din", maxw=.19); c.logo(.300, .200, .270, .070, "print", mark="wide", name="Back, under the warning label")
        for x in (.028, .572): [c.bolt(x, z, .009, "rivet", "red", .56) for z in (.150, .58)]
        c.scuffs(26, 4 if reg == "front" else 9, .07, .05, .0016); c.done()
    c = Cv(a, "cap", .16, .16, lambda h, w: painted(h, w, "black", .42, .05)); c.up(c.disc(.08, .08, .074), "graphite", .46, .008); c.up(c.disc(.08, .08, .050), "steel", .60, .005); c.text("OPEN", .08, .096, .016, "black", .15, "engrave"); c.fill(c.poly([(.052, .076), (.100, .076), (.100, .088), (.116, .068), (.100, .048), (.100, .060), (.052, .060)]), "red", .5); c.done()
    c = Cv(a, "tag", .12, .06, lambda h, w: brushed(h, w, "gold", .56)); c.down(c.frame(.004, .004, .116, .056, .003, .004)); c.text("GEAR GARAGE", .06, .040, .011, "black", .1, "engrave", fnt="dinsc", maxw=.1); c.text("No. 001", .06, .019, .013, "black", .1, "engrave", fnt="din"); c.done()


def rows(y0, y1, n):
    """The rounded edge: rings of the outline moved in towards the middle as they come forward."""
    out = []; cx, cz = 0, .365
    for k in range(n + 1):
        t = k / n * math.pi / 2; d = .034 * (1 - math.cos(t)); y = y0 + (y1 - y0) * math.sin(t); out.append([(x - math.copysign(min(d, abs(x)), x), y, z + (d if z < .3 else -d if z > .55 else 0)) for x, z in OUT])
    return out


def build(m):
    UV = lambda p: ((p[0] + W / 2) / W, (H - .02 - p[2]) / H); UB = lambda p: ((W / 2 - p[0]) / W, (H - .02 - p[2]) / H); n = len(OUT)
    with m.at(T(0, 0, .0)):
        y = D / 2; e = m.q(2, 1, 1); FR_, BK_ = rows(-.095, -y, e), rows(.095, y, e)
        skin(m, [FR_[0], BK_[0]], "env_red", lambda p: (.5, .5), closed=True, angle=40)
        for R_, sgn, U, reg in ((FR_, -1, UV, "front"), (BK_, 1, UB, "back")):
            skin(m, R_, "env_red", lambda p: (.5, .5), closed=True, angle=60)
            edge = R_[-1]
            if m.lod < 1:                                                    # pressed panel: sunk edge, floor, cross and badge
                pn = [(x, z) for x, z in [(-.205, .125), (.205, .125), (.240, .160), (.240, .520), (.205, .565), (.06, .600), (-.205, .600), (-.240, .565), (-.240, .160)]]; yo = sgn * y
                outer = [Vector(p) for p in edge]; ring_ = [(x, yo, z) for x, z in pn]; holed = [outer, [Vector(p) for p in ring_]]; pts = [tuple(p) for l in holed for p in l]; fs = [tuple(t) for t in tessellate_polygon(holed)]
                m.part(pts, fs, [tuple(U(pts[i]) for i in f) for f in fs], reg, orient=(0, sgn, 0)); yi = yo - sgn * .014; inn = [(x * .965, yi, .362 + (z - .362) * .972) for x, z in pn]
                m.part(ring_ + inn, [(i, (i + 1) % 9, 9 + (i + 1) % 9, 9 + i) for i in range(9)], [tuple(U((ring_ + inn)[j]) for j in (i, (i + 1) % 9, 9 + (i + 1) % 9, 9 + i)) for i in range(9)], reg, orient=(0, sgn, 0), angle=25)
                m.flat(inn, reg, U, normal=(0, sgn, 0))
                for qx in (-1, 1):
                    for qz in (-1, 1):                                       # each arm of the cross is a ridge
                        k_ = .070 if sgn < 0 else .125; a_, b_ = Vector((qx * k_, yi, .366 + qz * k_)), Vector((qx * .208, yi, .366 + qz * .204)); d = (b_ - a_).normalized(); s_ = Vector((-d.z, 0, d.x)) * .028; h_ = Vector((0, sgn * .016, 0))
                        P = [a_ + s_, a_ - s_, b_ - s_, b_ + s_, a_ + h_, b_ - d * .025 + h_]; f_ = [(0, 3, 5, 4), (1, 4, 5, 2), (3, 2, 5)]; m.part([tuple(p) for p in P], f_, [tuple(U(P[i]) for i in f) for f in f_], reg, orient=(0, sgn, 0), angle=20)
                if sgn < 0: disk(m, (0, yo + .000, .366), .122, 14, reg, n=(0, sgn, 0), uv=lambda x, z: UV((x * .122, 0, .366 + z * .122))); cyl(m, (0, yi, .366), (0, yo, .366), .122, 14, "env_steel", caps="")
                else: m.part([(x, yi + .006, z) for x, z in ((-.114, .258), (.114, .258), (.114, .474), (-.114, .474))], [(0, 1, 2, 3)], [tuple(U((x, 0, z)) for x, z in ((-.114, .258), (.114, .258), (.114, .474), (-.114, .474)))], reg, orient=BK)
            else: m.flat(edge, reg, U, normal=(0, sgn, 0))
        if m.lod < 1:                                                        # weld seam right round
            a_, b_, c_ = [[(x * k, y_, .365 + (z - .365) * k) for x, z in OUT] for k, y_ in ((.995, -.012), (1.022, 0), (.995, .012))]; skin(m, [a_, b_, c_], "env_red", lambda p: (.5, .5), closed=True, angle=30)
        m.box((-.235, -.105, 0), (.235, .105, .034), "env_black", skip="zZ")
        # three handles
        for y_ in (-.078, 0, .078) if m.lod < 2 else (0,):
            P = [(-.205, y_, .690), (-.198, y_, .765), (-.170, y_, .788), (.030, y_, .788), (.058, y_, .765), (.066, y_, .690)] if m.lod < 1 else [(-.205, y_, .690), (-.18, y_, .785), (.04, y_, .785), (.066, y_, .690)]
            m.tube(P, .0185, m.q(6, 4, 3), "env_black", caps=False, angle=100)
        # spout on the slope: neck, cap, cam lever
        S0 = Vector((.209, 0, .626)); dr = Vector((.61, 0, .79))
        with m.at(frame(S0, dr, Y)):
            m.lathe([(.056, .060), (.056, .0)], m.q(12, 8, 6), "env_steel", angle=40)
            m.lathe([(.070, .052), (.074, .060), (.074, .092), (.066, .100)] if m.lod < 1 else [(.074, .052), (.074, .100)], m.q(12, 8, 6), "env_black", angle=45); disk(m, (0, 0, .100), .066 if m.lod < 1 else .074, m.q(12, 8, 6), "cap", n=UP)
            if m.lod < 1:
                for s in (-1, 1): m.part([(-.020, s * .078, .020), (.020, s * .078, .020), (.026, s * .084, .088), (-.026, s * .084, .088)], [(0, 1, 2, 3)], [((.3, .3),) * 4], "env_steel", orient=(0, s, 0))
                m.tube([(.0, -.084, .075), (.095, -.070, .112), (.112, 0, .118), (.095, .070, .112), (0, .084, .075)], .0085, 4, "env_steel", caps=False, angle=100)
        if m.lod < 1:                                                        # tag on a strap round the first handle
            m.part([(-.150, -.098, .790), (-.110, -.098, .790), (-.108, -.112, .764), (-.152, -.112, .764)], [(0, 1, 2, 3)], [((0, 0), (1, 0), (1, 1), (0, 1))], "strap", orient=FR)
            with m.at(T(-.130, -.117, .738) @ R(8, 'X')): m.box((-.052, -.004, -.032), (.052, .004, .032), "env_steel", regs=dict(y="tag", Y="tag"))
    m.col_box((-.30, -.15, 0), (.30, .15, .70)); m.col_box((-.21, -.10, .70), (.07, .10, .80)); m.col_box((.16, -.08, .62), (.33, .08, .78))
