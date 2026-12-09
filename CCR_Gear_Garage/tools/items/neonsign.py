"""CCR-007 Midnight Garage Neon Sign: a wall sign with real tubes: a low coupe, speed lines and a double border, over a lightbox on chains."""
from items.common import *

PLACE = "wall"
CHECK_DARK = True
SHOT = dict(az=-15, el=3)
CLOSE = (-18, 4, .40, (.20, -.08, .90))
X0, W, Z0, H = -.980, 1.960, .360, 1.120                                     # the plate (metres); the lightbox hangs below it
LAYOUT = dict(tex=[
    tex("NeonGlow", (256, 256), "glow", reg=dict(plate=(0, 0, 256, 146), box=(0, 148, 160, 190), cyan=(162, 148, 208, 160), magenta=(210, 148, 256, 160), amber=(162, 162, 208, 174), white=(210, 162, 256, 174))),
    tex("NeonMetal", (128, 128), reg=dict(env_black=(0, 0, 128, 40), env_chrome=(0, 42, 128, 78), back=(0, 80, 84, 128), dark=(86, 80, 104, 102), chain=(106, 80, 128, 128), glassclip=(86, 104, 104, 128)))])
# the coupe, nose to the left: the long line over the roof, the windows, the arches and the sill
Y = -.070
ROOF = [(-.715, .925), (-.730, .985), (-.690, 1.030), (-.430, 1.085), (-.300, 1.100), (-.110, 1.225), (.130, 1.245), (.330, 1.195), (.560, 1.105), (.690, 1.095), (.722, 1.060), (.712, .960), (.680, .925)]
WIN = [(-.215, 1.105), (-.085, 1.195), (.110, 1.212), (.285, 1.170), (.400, 1.112), (-.215, 1.105)]
WHEELS = ((-.470, .925), (.430, .925)); RW = .118
def ccr(x, z, e):
    """CCR as bent tubes, each letter one or two lines, its lower left corner at (x, z), e high."""
    c = [(.70, .34), (.70, .12), (.58, 0), (.12, 0), (0, .12), (0, .88), (.12, 1), (.58, 1), (.70, .88), (.70, .66)]; r = [(0, 0), (0, 1), (.58, 1), (.70, .88), (.70, .56), (.58, .44), (.06, .44)]; r2 = [(.36, .44), (.70, 0)]
    return [[(x + (a + k * .98 + .20 * b) * e, z + b * e) for a, b in g] for k, g in ((0, c), (1, c), (2, r), (2, r2))]


CCR = ccr(-.855, .555, .170)
C5 = [(X0 + .10, Z0), (X0 + W - .10, Z0), (X0 + W, Z0 + .10), (X0 + W, Z0 + H - .10), (X0 + W - .10, Z0 + H), (X0 + .10, Z0 + H), (X0, Z0 + H - .10), (X0, Z0 + .10)]


def paint(A):
    a, b = A
    CY, MG, AM = (40, 222, 255), (255, 60, 170), (255, 168, 40); c = Cv(a, "plate", W, H, lambda h, w: ramp("black", .22 + .10 * vnoise(h, w, (h // 3, w // 3), 2)), key="neonsign"); P = lambda p: (p[0] - X0, p[1] - Z0); q = np.zeros((c.h, c.w, 3), np.float32)

    def glow(L, col, k=1.0, wd=.012):
        m_ = c.line([P(p) for p in L], wd)
        for s, w_ in ((.018, 1.1), (.050, 1.5), (.130, 2.0)): q[:] = q + blur(m_, s * c.p)[..., None] * np.array(col, np.float32) / 255 * w_ * k
    glow([tuple(p) for p in curve(ROOF, 60)], CY, 1.1); glow([tuple(p) for p in curve(WIN[:-1], 30)] + [WIN[0]], CY, .7)
    for x, z in WHEELS: glow([(x + RW * math.sin(t), z + RW * math.cos(t)) for t in np.linspace(0, TAU, 30)], MG, .9)
    for z, x0, x1 in SPEED: glow([(x0, z), (x1, z)], AM, .8)
    k = .955; glow([(p[0] * k, Z0 + H / 2 + (p[1] - Z0 - H / 2) * .925) for p in C5 + C5[:1]], MG, .85)
    for L_ in CCR: glow(L_, AM, 1.0)
    # lettering, painted as bright as the tubes
    for t, x_, z, s, col, rp in (("GEAR GARAGE", .300, .640, .128, MG, "magenta"), ("OPEN ALL NIGHT", 0, .466, .052, CY, "cyan")):
        e = c.text_m(t, *P((x_, z)), s, "din", spacing=.10, maxw=1.12)
        for s_, w_ in ((.014, .9), (.040, .9), (.110, .8)): q[:] = q + blur(e, s_ * c.p)[..., None] * np.array(col, np.float32) / 255 * w_ * (1 if s > .1 else .6)
        c.tubes = getattr(c, "tubes", []) + [(e, rp, .0045)]
    c.img[:] = c.img * (1 + 2.2 * q) + .23 * q
    for x in (X0 + .075, X0 + W - .075):
        for z in (Z0 + .155, Z0 + H - .155): c.bolt(x - X0, z - Z0, .014, "hex", "graphite", .66)
    c.img[:] = np.clip(1 - np.exp(-c.img * 1.25), 0, 1) * 1.08
    for e, rp, t in c.tubes: c.fill(np.clip(blur(e, .004 * c.p) * 2.2, 0, 1), rp, .46, .9); c.fill(e, rp, .66 if rp == "magenta" else .72)      # after the tone curve
    c.done()
    c = Cv(a, "box", 1.000, .260, lambda h, w: flatc(h, w, "white", .93), key="neonsign"); v = np.clip(1.06 - 1.5 * ((c.f - .5) ** 2 * .6 + (c.g - .5) ** 2 * .9), 0, 1); c.img[:] = c.img * v[..., None] * np.array([1.0, .975, .93])
    for x in (0, 1): c.img[:] = mix(c.img, checker(c.h, c.w, 25, 6.5, ("black", .30), ("white", .92)), c.rect(x * .840, 0, .160 + x * .840, .26)[..., None])
    for x in (.160, .840): c.fill(c.rect(x - .006, -1, x + .006, 1), "red", .52)
    c.logo(.500, .130, .650, .205, "print", name="Lightbox under the sign (front)", mark="wide"); c.dark(c.frame(0, 0, 1, .26, .010), .25); c.done()
    for r_ in ("cyan", "magenta", "amber", "white"): h, w = a.dim(r_); f, g = grid(h, w); a.put(r_, ramp(r_, .60 + .40 * np.cos(g * TAU)))
    fill_std([b], dict(env_black=("env", "black", 1, .36), env_chrome=("env", "chrome"), dark=("flat", "black", .10), chain=("flat", "steel", .6), glassclip=("flat", "glass", .7))); c = Cv(b, "back", 1.96, 1.12, lambda h, w: painted(h, w, "black", .34, .04)); c.up(c.rect(.66, .40, 1.30, .76, .02), "graphite", .5, .02); c.text("HIGH VOLTAGE", .98, .58, .07, "yellow", .56, fnt="din"); c.done()


SPEED = ((1.010, -.905, -.770), (.955, -.930, -.765), (1.300, -.620, -.260), (1.345, -.480, -.200))


def build(m):
    d = m.lod; UV = lambda x, z: ((x - X0) / W, (Z0 + H - z) / H)
    m.prism(C5, -.048, -.012, "plate", side_reg="env_black", bevel=0, uv=UV, back=False, angle=20, ao=False); m.flat([(x, -.012, z) for x, z in C5], "back", lambda p: (1 - UV(p[0], p[2])[0], UV(p[0], p[2])[1]), normal=BK)
    if d < 1:                                                                # a folded steel rim round the plate
        o = [(x * 1.012, z + (.012 if z > Z0 + H / 2 else -.012)) for x, z in C5]; skin(m, [[(x, -.050, z) for x, z in o], [(x, -.062, z) for x, z in o], [(x, -.062, Z0 + H / 2 + (z - Z0 - H / 2) * .985) for x, z in C5], [(x * .988, -.048, Z0 + H / 2 + (z - Z0 - H / 2) * .980) for x, z in C5]], "env_chrome", lambda p: (.5, .5), closed=True, orient=("from", (0, 0, Z0 + H / 2)) if False else None, angle=25)
        for f in m.Faces[-24:]:
            c = sum((m.V[i] for i in f["i"]), Vector()) / len(f["i"]); n = m._nrm(f["i"]); want = Vector((0, -1, 0)) if abs(n.y) > abs(n.x) + abs(n.z) else (c - Vector((0, c.y, Z0 + H / 2))) * (1 if c.y < -.054 and (abs(c.x) > W / 2 + .004 or abs(c.z - Z0 - H / 2) > H / 2 + .003) else -1)
            if n.dot(want) < 0: f["i"].reverse()

    def tube(L, reg, r=.0105, closed=False, y=Y):
        """Three-sided tube with an edge to the front; the side that faces the plate is left out."""
        fs = m.tube([(x, y, z) for x, z in L], r if d < 2 else r * 1.3, 3, reg, closed=closed, caps=False, angle=130, ao=False, up=(0, 1, 0), start=math.pi); hid = {id(f) for f in fs if m._nrm(f["i"]).normalized().y > .8}; m.Faces[:] = [f for f in m.Faces if id(f) not in hid]
    tube([tuple(p) for p in curve(ROOF, m.q(26, 14, 7))], "cyan", .012)
    if d < 2: tube([tuple(p) for p in curve(WIN[:-1], m.q(11, 6, 6))] + [WIN[0]], "cyan", .0095)
    tube([(.090, 1.212), (.105, 1.108)], "cyan", .0085) if d < 1 else None
    for x, z in WHEELS:
        k = m.q(16, 10, 5); tube([(x + RW * math.sin(TAU * i / k), z + RW * math.cos(TAU * i / k)) for i in range(k)], "magenta", .0115, True)
        if d < 1:
            tube([(x + .034 * math.sin(TAU * i / 8), z + .034 * math.cos(TAU * i / 8)) for i in range(8)], "magenta", .0080, True)
            for i in range(5): t = TAU * i / 5 + .3; tube([(x + .036 * math.sin(t), z + .036 * math.cos(t)), (x + .104 * math.sin(t), z + .104 * math.cos(t))], "magenta", .0065)
    tube([(-.335, .925), (.295, .925)], "cyan", .0105)
    for L_ in CCR: tube(L_ if d < 1 else L_[::2] + L_[-1:] if d < 2 and len(L_) > 8 else [L_[0], L_[3], L_[4], L_[5], L_[6], L_[-1]] if len(L_) > 8 else L_, "amber", .0135)
    for z, x0, x1 in SPEED if d < 2 else (): tube([(x0, z), (x1, z)], "amber", .0085)
    if d < 1: tube([(-.700, 1.000), (-.610, 1.018), (-.600, .990)], "amber", .009); tube([(.705, 1.050), (.620, 1.045)], "amber", .009); tube([(-.160, 1.040), (-.110, 1.040)], "cyan", .006)
    k = .955; tube([(x * k, Z0 + H / 2 + (z - Z0 - H / 2) * .925) for x, z in C5], "magenta", .0115, True)
    if d < 1:                                                                # glass stand-offs that hold the tubes
        for x, z in ((-.690, 1.030), (-.110, 1.225), (.330, 1.195), (.700, 1.05), (-.470, 1.043), (.430, 1.043), (0, .925)): rod(m, (x, -.048, z), (x, Y, z), .006, "glassclip", 3)
    # lightbox on chains
    bz0, bz1 = .020, .280; m.box((-.500, -.110, bz0), (.500, -.020, bz1), "env_black", regs=dict(y="box"), ao=True, bevel=0)
    if d < 1: fr_ = [(-.500, bz0), (.500, bz0), (.500, bz1), (-.500, bz1)]; [m.box((min(a[0], b_[0]) - .010, -.122, min(a[1], b_[1]) - .010), (max(a[0], b_[0]) + .010, -.104, max(a[1], b_[1]) + .010), "env_chrome", skip="Y") for a, b_ in zip(fr_, fr_[1:] + fr_[:1])]
    for s in (-1, 1):
        if d < 1:
            for i in range(2): z = bz1 + .020 + i * .040; w_ = .012; m.tube([(s * .400 + (w_ * math.cos(t) if i % 2 == 0 else 0), -.060 + (w_ * math.cos(t) if i % 2 else 0), z + .026 * math.sin(t)) for t in (.45, 1.571, 2.69, 3.59, 4.712, 5.83)], .0042, 3, "env_chrome", closed=True, angle=130)
        else: rod(m, (s * .40, -.06, bz1), (s * .40, -.04, Z0 + .01), .006, "env_chrome", 3)
    m.box((-.900, -.012, .52), (.900, 0, 1.34), "dark", skip="yY") if d < 1 else None
    m.col_box((X0, -.08, Z0), (X0 + W, 0, Z0 + H)); m.col_box((-.5, -.12, .01), (.5, 0, .29))
