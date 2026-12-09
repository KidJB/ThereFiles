"""CCR-037 Racing Bucket Seat Display: a carbon-shell racing bucket seat with red fabric, a CCR Gear Garage logo on the headrest and a big one on the back,
a red 5-point CCR harness, on chrome rails and side mounts on a black display plinth."""
from items.common import *

PLACE = "floor"
SHOT = dict(az=-30, el=16)
CLOSE = (-14, 16, .55, (0, -.05, .55))
LAYOUT = dict(tex=[tex("BucketSeat", (256, 256), reg=dict(seatback=(0, 0, 128, 160), shellback=(128, 0, 256, 160), cushion=(0, 162, 128, 256), carbon=(130, 162, 194, 226),
                                                         strap=(130, 228, 256, 240), basefront=(130, 242, 256, 256), env_black=(196, 162, 256, 172), env_chrome=(196, 174, 256, 184),
                                                         env_alu=(196, 186, 256, 196), env_red=(196, 198, 256, 208)))])
T_, TILT, ZB = .028, math.radians(12), .20                                    # shell thickness, back tilt, bottom of the cushion
BACK = [(-.04, .250, .10), (.14, .245, .13), (.30, .250, .14), (.44, .265, .15), (.52, .210, .08), (.62, .180, .055), (.74, .170, .05)]   # (height up the back, half-width, wing depth)
SEAT = [(.02, .250, .06), (-.10, .250, .10), (-.25, .260, .12), (-.40, .255, .10), (-.50, .240, .06)]                                    # (front-back place, half-width, bolster height)
C9, C7 = list(range(9)), [0, 2, 3, 4, 5, 6, 8]                                # columns of the U at full and reduced detail


def U(w, dw, t=0.0):
    """The seat's U section, opening forward (y < 0): tips, sides, back. t = the inside surface."""
    w -= t; p = [(-w, -dw), (-w - .01, -dw * .5), (-w * .9, 0), (-w * .5, .03), (0, .04), (w * .5, .03), (w * .9, 0), (w + .01, -dw * .5), (w, -dw)]
    return [(x, y - (t if 2 <= i <= 6 else 0)) for i, (x, y) in enumerate(p)]


def fracs(rows):
    """Where each column falls across the longest row (0..1), and that row's length."""
    best = max(rows, key=lambda r: sum(math.dist(a, b) for a, b in zip(r, r[1:]))); L = [0.0]
    for a, b in zip(best, best[1:]): L.append(L[-1] + math.dist(a, b))
    return [l / L[-1] for l in L], L[-1]


FB, LB = fracs([U(w, dw, T_) for _, w, dw in BACK])                           # inside of the back
FO, LO = fracs([U(w, dw) for _, w, dw in BACK])                               # outside of the back
FS, LS = fracs([U(w, dh, T_) for _, w, dh in SEAT])                           # top of the cushion
HB = BACK[-1][0] - BACK[0][0]; LSY = SEAT[0][0] - SEAT[-1][0]


def at_row(rows, v):
    """Row values (w, dw) at height or place v, between the listed rows."""
    for (a, wa, da), (b, wb, db) in zip(rows, rows[1:]):
        if min(a, b) <= v <= max(a, b):
            k = (v - a) / (b - a); return wa + (wb - wa) * k, da + (db - da) * k
    return rows[-1][1:]


def col(x, pts, F):
    """Picture position (0..1) of the point x across the middle of a section."""
    for i in range(2, 6):
        (x0, _), (x1, _) = pts[i], pts[i + 1]
        if x0 <= x <= x1: return F[i] + (F[i + 1] - F[i]) * (x - x0) / (x1 - x0)
    return .5


def paint(A):
    a = A[0]
    fill_std(A, dict(carbon=("carbon",), env_black=("env", "black", 1, .32), env_chrome=("env", "chrome"), env_alu=("env", "chrome", .8, .42), env_red=("env", "red", .95)))
    bx = lambda x, h: col(x, U(*at_row(BACK, h), T_), FB) * LB
    # inside of the back: red fabric, black centre panel, harness slots, logo on the headrest
    c = Cv(a, "seatback", LB, HB, lambda h, w: fabric(h, w, "red", .40, 3), key="bucketseat"); z = lambda h: h - BACK[0][0]
    c.fill(c.rect(bx(-.115, .2), z(.02), bx(.115, .2), z(.42), .02), "black", .16)
    for xx in (-.115, .115): c.fill(c.rect(bx(xx, .2) - .003, z(.02), bx(xx, .2) + .003, z(.42)), "white", .8)
    for xx in (-.075, .075): c.fill(c.rect(bx(xx - .026, .50), z(.50) - .010, bx(xx + .026, .50), z(.50) + .010, .006), "black", .04)
    k = (bx(.10, .66) - bx(-.10, .66)) / .20; c.logo(LB / 2, z(.655), .17 * k, .085, "print", mark="stack", name="Headrest"); c.done()
    # outside of the back, read from behind: carbon with the big logo
    c = Cv(a, "shellback", LO, HB, lambda h, w: carbon(h, w)); ox = lambda x, h: (1 - col(x, U(*at_row(BACK, h)), FO)) * LO
    k = abs(ox(.12, .40) - ox(-.12, .40)) / .24; c.logo(LO / 2, z(.40), .24 * k, .15, "print", mark="stack", name="Seat back")
    for xx in (-.075, .075): c.fill(c.rect(ox(xx, .50) - .026 * k, z(.50) - .010, ox(xx, .50) + .026 * k, z(.50) + .010, .006), "black", .04)
    c.text("CCR GEAR GARAGE", LO / 2, z(.12), .030, "white", .85, fnt="race", spacing=.06, maxw=.36 * k); c.done()
    # top of the cushion
    sx = lambda x, y: col(x, U(*at_row(SEAT, y), T_), FS) * LS; zz = lambda y: LSY - (SEAT[0][0] - y)
    c = Cv(a, "cushion", LS, LSY, lambda h, w: fabric(h, w, "red", .40, 3))
    c.fill(c.rect(sx(-.115, -.25), zz(-.44), sx(.115, -.25), zz(-.04), .02), "black", .16)
    for xx in (-.115, .115): c.fill(c.rect(sx(xx, -.25) - .003, zz(-.44), sx(xx, -.25) + .003, zz(-.04)), "white", .8)
    c.text("CCR", LS / 2, zz(-.47), .026, "white", .85, fnt="race", spacing=.05); c.done()
    # harness webbing and the plinth's front
    c = Cv(a, "strap", .60, .045, lambda h, w: fabric(h, w, "red", .46, 2))
    for zz_ in (.006, .039): c.fill(c.rect(-1, zz_ - .0012, 9, zz_ + .0012), "white", .8)
    for i in range(3): c.text("CCR", .10 + .20 * i, .0225, .020, "white", .9, fnt="race", spacing=.05)
    c.done()
    c = Cv(a, "basefront", .64, .06, lambda h, w: painted(h, w, "black", .18, .05, .01)); c.fill(c.rect(-1, .052, 9, .055), "red", .5)
    c.text("CCR GEAR GARAGE  RACING BUCKET SEAT", .32, .028, .020, "white", .88, fnt="race", spacing=.06, maxw=.58); c.done()


def strap(m, pts, wd, reg="strap"):
    """A flat strap along pts, lying on the seat."""
    P = [Vector(p) for p in pts]; L, R_ = [], []
    for i, p in enumerate(P):
        t = (P[min(i + 1, len(P) - 1)] - P[max(i - 1, 0)]).normalized(); s = t.cross(Vector((0, -.5, 1))).normalized() * wd / 2
        L.append(tuple(p - s)); R_.append(tuple(p + s))
    strip(m, L, R_, reg, orient=("to", (0, -.8, ZB + .9)), angle=60)


def build(m):
    d = m.lod; cols = C9 if d == 0 else C7
    rb = BACK if d == 0 else ([BACK[i] for i in (0, 2, 3, 4, 6)] if d == 1 else [BACK[i] for i in (0, 3, 6)])
    rs = SEAT if d == 0 else ([SEAT[i] for i in (0, 2, 3, 4)] if d == 1 else [SEAT[i] for i in (0, 2, 4)])
    bp = lambda x, y, h: (x, y + h * math.sin(TILT), ZB + .03 + h * math.cos(TILT))
    bo = [[bp(*U(w, dw)[i], h) for i in cols] for h, w, dw in rb]; bi = [[bp(*U(w, dw, T_)[i], h) for i in cols] for h, w, dw in rb]
    so = [[(U(w, dh)[i][0], yy, ZB + .04 - U(w, dh)[i][1]) for i in cols] for yy, w, dh in rs]; si = [[(U(w, dh, T_)[i][0], yy, ZB + .04 - U(w, dh, T_)[i][1]) for i in cols] for yy, w, dh in rs]
    gb = [(h - BACK[0][0]) / HB for h, _, _ in rb]; gsy = [(SEAT[0][0] - y) / LSY for y, _, _ in rs]
    # the shell: inside (fabric) and outside (carbon), joined round the edges
    loft(m, bi, "seatback", closed=False, fs_=[FB[i] for i in cols], gs=gb, uv=lambda f, g: (f, 1 - g), orient=("to", (0, -.9, ZB + .6)), angle=50)
    loft(m, bo, "shellback", closed=False, fs_=[FO[i] for i in cols], gs=gb, uv=lambda f, g: (1 - f, 1 - g), angle=50)
    loft(m, si, "cushion", closed=False, fs_=[FS[i] for i in cols], gs=gsy, orient=("to", (0, -.25, ZB + 1)), angle=50)
    loft(m, so, "carbon", closed=False, angle=50)
    strip(m, bo[-1], bi[-1], "carbon", orient=(0, 0, 1))
    strip(m, so[-1], si[-1], "carbon", orient=(0, -1, 0))
    for s in (0, -1):
        strip(m, [r[s] for r in bo], [r[s] for r in bi], "carbon", orient=(0, -1, 0)); strip(m, [r[s] for r in so], [r[s] for r in si], "carbon", orient=(0, 0, 1))
    # 5-point harness and buckle
    if d < 2:
        bz = (0, -.28, ZB + .045)
        for s in (-1, 1):
            sh = [bp(s * .075, -.012, .50), bp(s * .070, -.012, .30), bp(s * .060, -.016, .10)] + ([(s * .040, -.12, ZB + .045)] if d == 0 else []) + [(s * .012, -.26, ZB + .046)]
            strap(m, sh, .046)
            strap(m, [(s * .205, -.05, ZB + .105), (s * .14, -.17, ZB + .06), (s * .03, -.27, ZB + .046)] if d == 0 else [(s * .205, -.05, ZB + .105), (s * .03, -.27, ZB + .046)], .046)
        strap(m, [(0, -.47, ZB + .040), (0, -.30, ZB + .046)], .040)
        cyl(m, (0, -.28, ZB + .040), (0, -.28, ZB + .056), .030, m.q(10, 6), "env_chrome", "env_red", "b", up=(0, 1, 0))
    # rails, side mounts and the plinth
    m.box((-.32, -.42, 0), (.32, .30, .06), "env_black", regs=dict(y="basefront"), bevel=m.q(.006, 0, 0), skip="z")
    for s in (-1, 1):
        m.box((s * .20 - .016, -.44, .06), (s * .20 + .016, .08, .085), "env_chrome", skip="z")
        m.box((s * .272 - (0 if s > 0 else .010), -.40, .06), (s * .272 + (.010 if s > 0 else 0), -.06, ZB + .09), "env_alu", skip="z")
        if d < 2: m.box((min(s * .20, s * .272), -.40, .085), (max(s * .20, s * .272), -.36, .10), "env_alu", skip="z")
    m.col_box((-.32, -.42, 0), (.32, .30, .06)); m.col_box((-.29, -.52, .06), (.29, .26, .96))
