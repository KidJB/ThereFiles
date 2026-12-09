"""CCR-024 Garage Pegboard Tool Wall: a red pegboard shadow board under a CCR Gear Garage header, with wrenches, hammer, screwdrivers, pliers, sockets and a tape measure hung on it."""
from items.common import *

PLACE = "wall"
SHOT = dict(az=-20, el=6)
CLOSE = (-14, 6, .42, (-.33, -.03, .40))
LAYOUT = dict(tex=[tex("Pegboard", (256, 256), reg=dict(board=(0, 0, 256, 170), header=(0, 172, 128, 198), tape=(130, 172, 170, 212), env_chrome=(172, 172, 256, 186), env_black=(172, 188, 256, 202),
                                                         env_red=(172, 204, 256, 218), trim=(0, 200, 128, 214)))])
BW, BH, YB = .60, .80, -.018                                                  # half width, height, front of the board
WRENCHES = [(-.52 + i * .052, .62, L, w) for i, (L, w) in enumerate(((.14, .030), (.165, .033), (.19, .036), (.215, .040), (.24, .044)))]
DRIVERS = [(.000, .10, "red"), (.045, .14, "black"), (.090, .12, "red"), (.135, .17, "black")]
SOCKETS = [(-.50 + i * .042, .008 + i * .0015) for i in range(7)]
PX = .32                                                                      # pliers
TQ_HEAD = [(-.15 + .022 * math.cos(a), .12 + .022 * math.sin(a)) for a in np.linspace(0, TAU, 9)[:-1]]   # torque wrench: ratchet head and bar
TQ_BAR = [(-.135, .112), (.10, .114), (.10, .126), (-.135, .128)]


def wrench(cx, zt, L, w, k=6):
    """Combination wrench hanging ring-end up: outline (x, z), anticlockwise."""
    r = w / 2; hw = w * .18; aj = math.degrees(math.acos(hw / r)); top, bot = zt - r, zt - L + r
    arc = lambda zc, a0, a1, n: [(cx + r * math.cos(math.radians(a)), zc + r * math.sin(math.radians(a))) for a in np.linspace(a0, a1, n)]
    return arc(top, -aj, 180 + aj, k + 2) + arc(bot, 180 - aj, 240, max(2, k // 2)) + [(cx - .30 * r, bot - .35 * r), (cx + .30 * r, bot - .35 * r)] + arc(bot, 300, 360 + aj, max(2, k // 2))


PLIERS = [[(PX - .012, .50), (PX + .012, .50), (PX + .008, .55), (PX, .566), (PX - .008, .55)],
          [(PX - .010, .505), (PX - .001, .500), (PX - .020, .340), (PX - .036, .346)], [(PX + .001, .500), (PX + .010, .505), (PX + .036, .346), (PX + .020, .340)]]


def paint(A):
    a = A[0]
    fill_std(A, dict(env_chrome=("env", "chrome"), env_black=("env", "black", 1, .30), env_red=("env", "red", .95), trim=("flat", "black", .2)))
    c = Cv(a, "board", 2 * BW, BH, lambda h, w: painted(h, w, "red", .44, .05, .01), key="pegboard"); X = lambda x: x + BW
    def outline(P, k=.006):                                                  # white silhouette a little bigger than the tool
        m_ = np.zeros_like(c.X)
        for dx, dz in ((k, 0), (-k, 0), (0, k), (0, -k), (k * .7, k * .7), (-k * .7, k * .7), (k * .7, -k * .7), (-k * .7, -k * .7)): m_ = np.maximum(m_, c.poly([(X(x) + dx, z + dz) for x, z in P]))
        c.fill(m_, "white", .88)
    for cx, zt, L, w in WRENCHES: outline(wrench(cx, zt, L, w))
    outline([(-.27, .53), (-.15, .53), (-.15, .57), (-.27, .57)]); outline([(-.212, .30), (-.188, .30), (-.188, .53), (-.212, .53)])
    for x, L, _ in DRIVERS: outline([(x - .011, .50), (x + .011, .50), (x + .011, .60), (x - .011, .60)], .004); outline([(x - .003, .50 - L), (x + .003, .50 - L), (x + .003, .50), (x - .003, .50)], .004)
    outline(TQ_HEAD); outline(TQ_BAR); outline([(.10, .108), (.25, .108), (.25, .132), (.10, .132)])
    for P in PLIERS: outline(P)
    for x, r in SOCKETS: outline([(x - r, .20 - .03 - .0025 * SOCKETS.index((x, r))), (x + r, .20 - .03), (x + r, .20), (x - r, .20)], .004)
    outline([(.42, .38), (.50, .38), (.50, .46), (.42, .46)])
    holes = (((np.mod(c.X, .025) - .0125) ** 2 + (np.mod(c.Z, .025) - .0125) ** 2) < .0034 ** 2).astype(np.float32); c.fill(holes, "black", .05)
    c.text("EVERY TOOL HAS A HOME", X(.38), .62, .020, "white", .9, fnt="din", spacing=.12); c.text("CCR SHOP RULE No. 1", X(.38), .59, .013, "white", .75, fnt="din", spacing=.12)
    c.logo(X(.36), .16, .26, .10, "print", mark="stack", name="Pegboard, lower right"); c.done()
    c = Cv(a, "header", .64, .115, lambda h, w: painted(h, w, "black", .30, .05), key="pegboard"); c.fill(c.rect(-1, .010, 9, .016), "red", .5); c.fill(c.rect(-1, .099, 9, .105), "red", .5)
    c.logo(.20, .0575, .30, .070, "print", mark="wide", name="Header sign"); c.text("TOOL WALL", .48, .0575, .036, "white", .92, fnt="race"); c.done()
    c = Cv(a, "tape", .08, .08, lambda h, w: plastic(h, w, "yellow", .55), key="tape"); c.fill(c.disc(.04, .04, .030), "black", .12); c.logo(.04, .046, .044, .018, "print", mark="ccr", name="Tape measure")
    c.text("5 M", .04, .022, .010, "white", .9, fnt="din"); c.done()


def build(m):
    d = m.lod; F = lambda P, y, reg: m.flat([(x, y, z) for x, z in P], reg, lambda p: (.5, .5), normal=FR)
    m.box((-BW, YB, 0), (BW, 0, BH), "trim", regs=dict(y="board"), skip="Y")
    m.box((-.32, YB - .014, .670), (.32, YB, .785), "env_black", regs=dict(y="header"), skip="Y", bevel=m.q(.004, 0, 0))
    for cx, zt, L, w in WRENCHES:
        F(wrench(cx, zt, L, w, m.q(6, 4, 2)) if d < 2 else [(cx - w * .3, zt - L), (cx + w * .3, zt - L), (cx + w * .45, zt), (cx - w * .45, zt)], YB - .006, "env_chrome")
        if d < 1: rod(m, (cx, YB, zt - w / 2 + .004), (cx, YB - .012, zt - w / 2 + .010), .0025, "env_chrome", sides=3)
    # hammer
    m.box((-.212, YB - .018, .30), (-.188, YB - .004, .53), "env_red", skip="Y"); m.box((-.270, YB - .024, .53), (-.150, YB - .002, .57), "env_chrome", skip="Y", bevel=m.q(.004, 0, 0))
    if d < 2: m.box((-.214, YB - .020, .30), (-.186, YB - .002, .40), "env_black", skip="Y")
    # screwdrivers in their rack
    if d < 2:
        m.box((-.030, YB - .028, .500), (.165, YB, .515), "env_black", skip="Y")
        for x, L, rp in DRIVERS:
            cyl(m, (x, YB - .014, .515), (x, YB - .014, .600), .011, m.q(8, 6), "env_" + rp, "env_" + rp, "b")
            rod(m, (x, YB - .014, .500), (x, YB - .014, .500 - L), .003, "env_chrome", sides=4)
    # pliers
    F(PLIERS[0], YB - .006, "env_chrome")
    for P in PLIERS[1:]: F(P, YB - .008, "env_red")
    # socket rail
    m.box((-.52, YB - .012, .200), (-.22, YB, .215), "env_red", skip="Y")
    if d < 2:
        for i, (x, r) in enumerate(SOCKETS): cyl(m, (x, YB - .014, .200), (x, YB - .014, .170 - .0025 * i), r, m.q(8, 6), "env_chrome", "env_black", "b")
    # torque wrench along the bottom
    F(TQ_HEAD, YB - .006, "env_chrome"); F(TQ_BAR, YB - .006, "env_chrome"); m.box((.10, YB - .016, .108), (.25, YB - .004, .132), "env_red", skip="Y", bevel=m.q(.004, 0, 0))
    # tape measure
    m.box((.42, YB - .028, .38), (.50, YB, .46), "env_black", regs=dict(y="tape"), skip="Y", bevel=m.q(.006, 0, 0))
    m.col_box((-BW, YB - .03, 0), (BW, 0, BH))
