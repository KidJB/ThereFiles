"""CCR-068 Mini Go-Kart: a CCR team racing kart, number 68: red tube chassis, red nose and side pods in CCR livery, a white number panel, black bucket
seat with a CCR decal, steering wheel with a CCR hub, single-cylinder engine with a chrome exhaust, slick tyres on alloy wheels and a rear bumper."""
from items.common import *

PLACE = "floor"
SHOT = dict(az=-36, el=16)
CLOSE = (-20, 18, .45, (0, -.45, .30))
LAYOUT = dict(tex=[tex("GoKart", (256, 256), reg=dict(nose=(0, 0, 128, 24), side=(0, 26, 128, 52), floor=(0, 54, 128, 86), rim=(128, 0, 192, 64), hub=(192, 0, 256, 64),
                                                     seatlogo=(128, 66, 192, 104), enginefins=(192, 66, 256, 106), panel=(192, 108, 256, 166), redpaint=(0, 108, 190, 116), env_chrome=(0, 118, 190, 126),
                                                     env_black=(0, 128, 190, 136), rubber=(0, 138, 190, 146), seatblack=(0, 148, 190, 156), alu=(0, 158, 190, 166)))])


def paint(A):
    a = A[0]
    fill_std(A, dict(redpaint=("painted", "red", .46, .06, .01), env_chrome=("env", "chrome"), env_black=("env", "black", 1, .30), rubber=("rubber", .14), seatblack=("env", "black", 1.1, .26),
                     alu=("brushed", "alu", .60, .14)))
    c = Cv(a, "nose", .84, .16, lambda h, w: painted(h, w, "red", .46, .06, .01), key="gokart")
    for x0 in (0, .74):
        for i in range(5):
            for j in range(8): c.fill(c.rect(x0 + i * .02, j * .02, x0 + i * .02 + .02, j * .02 + .02), "white" if (i + j) % 2 else "black", .9 if (i + j) % 2 else .05)
    c.logo(.42, .085, .24, .12, "print", mark="ccr", name="Nose"); c.done()
    c = Cv(a, "side", .78, .16, lambda h, w: painted(h, w, "red", .46, .06, .01)); c.fill(c.rect(-1, .012, 9, .022), "white", .9)
    c.fill(c.disc(.12, .085, .060), "white", .92); c.text("68", .12, .085, .070, "black", .06, fnt="race", maxw=.10)
    c.text("CCR", .38, .095, .075, "white", .95, fnt="race", spacing=.06, maxw=.22); c.text("GEAR GARAGE", .62, .095, .030, "white", .9, fnt="din", spacing=.2, maxw=.22); c.done()
    c = Cv(a, "floor", .44, 1.0, lambda h, w: carbon(h, w, 24)); c.done()
    c = Cv(a, "rim", .28, .28, lambda h, w: rubber(h, w, .13)); r = np.hypot(c.X - .14, c.Z - .14)
    c.fill((r < .085).astype(np.float32), "alu", .70); c.fill(c.ring(.14, .14, .086, .006), "red", .46)
    for k in range(3): q = TAU * k / 3 + .5; c.dark(c.disc(.14 + .05 * math.cos(q), .14 + .05 * math.sin(q), .020), .3)
    c.fill(c.disc(.14, .14, .020), "chrome", .7); c.done()
    c = Cv(a, "hub", .10, .10, lambda h, w: plastic(h, w, "black", .10)); c.fill(c.ring(.05, .05, .045, .006), "red", .46); c.logo(.05, .05, .07, .040, "print", mark="ccr", name="Hub"); c.done()
    c = Cv(a, "seatlogo", .26, .16, lambda h, w: env(h, w, "black", 1.1, .26)); c.logo(.13, .085, .20, .11, "print", mark="stack", name="Seat"); c.done()
    c = Cv(a, "enginefins", .24, .26, lambda h, w: brushed(h, w, "alu", .55, .14))
    for k in range(7): c.dark(c.rect(.02, .12 + k * .018, .22, .12 + k * .018 + .008), .35)
    c.fill(c.rect(.03, .02, .21, .09, .01), "red", .46); c.text("CCR 125", .12, .055, .026, "white", .95, fnt="race", spacing=.06, maxw=.16); c.done()
    c = Cv(a, "panel", .32, .25, lambda h, w: flatc(h, w, "white", .92)); c.fill(c.frame(.008, .008, .312, .242, .012, .02), "red", .46)
    c.text("68", .16, .135, .13, "black", .06, fnt="race", spacing=.02, maxw=.24); c.text("CCR KART TEAM", .16, .040, .022, "red", .46, fnt="din", spacing=.2, maxw=.26); c.done()


def build(m):
    d = m.lod; ws = m.q(12, 8, 6); ts = m.q(4, 3, 3)
    C = Vector((0, -.32, .44)); N = Vector((0, .6, .8)).normalized(); E1 = Vector((1, 0, 0)); E2 = N.cross(E1)          # steering wheel centre, facing the driver
    m.tube([(-.28, -.70, .07), (.28, -.70, .07), (.36, .62, .07), (-.36, .62, .07)], .016, ts, "redpaint", closed=True)
    m.box((-.22, -.68, .055), (.22, .34, .07), "env_black", regs=dict(Z="floor"), skip="z")
    for s in (-1, 1):
        if d < 2: rod(m, (s * .28, -.60, .10), (s * .47, -.60, .10), .014, "env_chrome", sides=ts)
        cyl(m, (s * .47, -.60, .14), (s * .60, -.60, .14), .14, ws, "rubber", "rim", "ab", up=Z, angle=50)            # front wheels
        cyl(m, (s * .50, .55, .145), (s * .70, .55, .145), .145, ws, "rubber", "rim", "ab", up=Z, angle=50)           # rear wheels, wider
        x0, x1 = sorted((s * .34, s * .52))
        m.box((x0, -.40, .06), (x1, .36, .22), "redpaint", regs=dict(x="side") if s < 0 else dict(X="side"), skip="z")
    rod(m, (-.62, .55, .145), (.62, .55, .145), .020, "env_chrome", sides=ts)
    m.box((-.42, -.94, .05), (.42, -.80, .21), "redpaint", regs=dict(y="nose"), skip="z")
    quad(m, [(-.16, -.67, .09), (.16, -.67, .09), (.16, -.60, .34), (-.16, -.60, .34)], "panel", orient=(0, -.96, .27), ao=False)
    if d < 2: quad(m, [(.16, -.665, .09), (-.16, -.665, .09), (-.16, -.595, .34), (.16, -.595, .34)], "env_black", orient=(0, .96, -.27))
    # seat (an L-shaped bucket seen from the side) and its decal
    with m.at(R(90, 'Z')):
        m.prism([(-.06, .08), (.24, .08), (.34, .50), (.27, .52), (.17, .17), (-.06, .15)], -.18, .18, "seatblack", side_reg="seatblack", bevel=m.q(.012, 0, 0), angle=40)
    yz = lambda z: .24 + (z - .08) * (.10 / .42); o = Vector((0, .973, -.232)) * .004
    P = [Vector((x, yz(z), z)) + o for x, z in ((.13, .25), (-.13, .25), (-.13, .41), (.13, .41))]; quad(m, P, "seatlogo", orient=(0, .973, -.232), ao=False)
    # steering column and wheel
    rod(m, (0, -.62, .10), tuple(C - N * .03), .012, "env_chrome", sides=ts)
    n = m.q(12, 8, 6)
    if d < 2: m.tube([tuple(C + (E1 * math.cos(TAU * k / n) + E2 * math.sin(TAU * k / n)) * .13) for k in range(n)], .014, ts, "env_black", closed=True)
    disk(m, tuple(C + N * .004), .05, m.q(10, 6, 6), "hub", n=tuple(N), up=tuple(E2), ao=False)
    if d < 2:
        for q in (0, math.pi, -math.pi / 2): rod(m, tuple(C + (E1 * math.cos(q) + E2 * math.sin(q)) * .045), tuple(C + (E1 * math.cos(q) + E2 * math.sin(q)) * .125), .008, "env_black", sides=3)
    # engine, exhaust and the rear bumper
    m.box((.20, .30, .08), (.42, .52, .34), "alu", regs=dict(x="enginefins", X="enginefins"), skip="z")
    if d < 2:
        cyl(m, (.31, .41, .34), (.31, .41, .40), .05, m.q(10, 6), "env_black", "env_black", "b")
        m.tube([(.31, .52, .28), (.31, .62, .30), (.28, .70, .30)], .018, 4, "env_chrome", caps=False)
    if d < 2: cyl(m, (.28, .68, .30), (.28, .86, .30), .050, m.q(10, 6), "env_chrome", "env_black", "b", up=Z)
    if d < 2: m.tube([(-.46, .68, .14), (-.40, .90, .14), (.40, .90, .14), (.46, .68, .14)], .018, ts, "env_chrome", caps=False)
    m.col_box((-.70, -.94, 0), (.70, .90, .30)); m.col_box((-.18, -.06, .30), (.18, .34, .52))
