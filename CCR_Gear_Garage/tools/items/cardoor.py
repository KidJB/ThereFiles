"""CCR-038 Signed Race Car Door: a red and black race car door hung on chrome standoffs, with the CCR Gear Garage logo, race number 38,
a black window net, a gold marker signature across the number and a small gold plaque."""
from items.common import *

PLACE = "wall"
SHOT = dict(az=-18, el=6)
CLOSE = (-8, 4, .45, (.10, -.09, .30))
LAYOUT = dict(tex=[tex("RaceDoor", (256, 256), reg=dict(door=(0, 0, 256, 176), plaque=(0, 178, 128, 210), env_red=(130, 178, 256, 188), env_chrome=(130, 190, 256, 200), env_black=(130, 202, 256, 212))),
                   tex("RaceDoorNet", (128, 64), "cutout", reg=dict(net=(0, 0, 128, 64)))])
OUT = [(-.46, 0), (.44, 0), (.48, .04), (.48, .44), (.42, .62), (.36, .66), (-.24, .66), (-.32, .60), (-.40, .47), (-.48, .44), (-.48, .04)]   # the door, seen from the front (x, z)
WIN = [(-.31, .47), (.37, .47), (.37, .58), (.33, .62), (-.24, .62), (-.31, .52)]                                                          # the window, with its net
DY0, DY1 = -.080, -.035                                                       # door front and back (the standoffs fill the gap to the wall)
NX0, NX1, NZ0, NZ1 = -.31, .37, .47, .62                                      # the net's box


def signature(x0, z0, L):
    """A made-up autograph: a looping scribble and a flourish under it."""
    pts = [(x0 + L * t + .018 * math.sin(TAU * 7 * t), z0 + .030 * math.sin(TAU * 3.5 * t + 1) * (1 - .5 * t) + .014 * math.cos(TAU * 7 * t)) for t in (i / 140 for i in range(141))]
    tail = [(x0 + L * (1.02 - .9 * t), z0 - .045 - .012 * math.sin(math.pi * t) + .01 * t) for t in (i / 30 for i in range(31))]
    return pts, tail


def inside(px, pz, poly):
    """Even-odd test of points (arrays) against a polygon."""
    res = np.zeros(px.shape, bool); n = len(poly)
    for i in range(n):
        (x0, z0), (x1, z1) = poly[i], poly[(i + 1) % n]
        hit = ((z0 > pz) != (z1 > pz)) & (px < (x1 - x0) * (pz - z0) / (z1 - z0 + 1e-12) + x0); res ^= hit
    return res


def paint(A):
    a, nt = A
    fill_std(A, dict(env_red=("env", "red", .95), env_chrome=("env", "chrome"), env_black=("env", "black", 1, .32)))
    X0 = OUT[-2][0]; c = Cv(a, "door", .96, .66, lambda h, w: painted(h, w, "red", .46, .10, .01), key="cardoor"); P = lambda pts: c.poly([(x - X0, z) for x, z in pts])
    c.fill(c.poly([(0, 0), (.96, 0), (.96, .21), (.62, .135), (.30, .10), (0, .085)]), "black", .14)
    c.fill(c.line([(0, .10), (.30, .115), (.62, .15), (.96, .225)], .008), "white", .9)
    c.fill(P(WIN), "steel", .30); c.fill(c.line([(x - X0, z) for x, z in WIN], .006, closed=True), "white", .85)
    c.logo(.24, .29, .27, .17, "print", mark="stack", name="Door")
    c.fill(c.disc(.64, .29, .135), "white", .92); c.fill(c.ring(.64, .29, .135, .010), "black", .14); c.text("38", .64, .29, .17, "black", .12, fnt="race", spacing=.02)
    for i, t in enumerate(("PIT CREW", "GEAR GARAGE")):
        x = .14 + i * .2; c.fill(c.rect(x - .085, .42, x + .085, .452, .004), "black", .14); c.text(t, x, .436, .016, "white", .9, fnt="race", spacing=.05, maxw=.15)
    c.text("CCR RACING", .79, .115, .034, "white", .9, fnt="race", spacing=.05)
    s, tail = signature(.42, .31, .40)
    for pts, t in ((s, .0065), (tail, .006)): c.fill(c.line(pts, t), "gold", .86)
    c.fill(c.poly([(.86 + .022 * math.sin(math.pi * i / 5) * (1 if i % 2 == 0 else .42), .245 + .022 * math.cos(math.pi * i / 5) * (1 if i % 2 == 0 else .42)) for i in range(10)]), "gold", .86); c.done()
    c = Cv(a, "plaque", .24, .05, lambda h, w: brushed(h, w, "gold", .64)); c.down(c.frame(.003, .003, .237, .047, .0012, .003), .6, .0012)
    c.text("SIGNED RACE DOOR", .12, .031, .010, "black", .12, "engrave", fnt="race", spacing=.1, maxw=.21)
    c.text("CCR GEAR GARAGE  #38", .12, .014, .0065, "black", .12, "engrave", fnt="din", spacing=.25, maxw=.21); c.done()
    # the window net: black webbing on the diagonal, red edge strap, clear where there is no webbing
    W, H = NX1 - NX0, NZ1 - NZ0; c = Cv(nt, "net", W, H, lambda h, w: flatc(h, w, "black", .12)); edge = c.line([(x - NX0, z - NZ0) for x, z in WIN], .016, closed=True); c.fill(edge, "red", .44); c.done()
    h, w = nt.dim("net"); px = NX0 + (np.arange(w) + .5) / w * W; pz = NZ1 - (np.arange(h) + .5) / h * H; PX, PZ = np.meshgrid(px, pz)
    mesh = (np.abs(((PX + PZ) / .028) % 1 - .5) > .38) | (np.abs(((PX - PZ) / .028) % 1 - .5) > .38)
    rim = np.zeros_like(mesh)
    for i in range(len(WIN)):
        (x0, z0), (x1, z1) = WIN[i], WIN[(i + 1) % len(WIN)]; dx, dz = x1 - x0, z1 - z0; t = np.clip(((PX - x0) * dx + (PZ - z0) * dz) / (dx * dx + dz * dz), 0, 1)
        rim |= np.hypot(PX - x0 - t * dx, PZ - z0 - t * dz) < .008
    ys, xs = nt.box("net"); nt.a[ys, xs, 3] = ((mesh | rim) & inside(PX, PZ, WIN)).astype(np.float32)


def build(m):
    d = m.lod
    m.prism(OUT, DY0, DY1, "door", side_reg="env_red", bevel=m.q(.008, .008, 0), back_reg="env_black", angle=40)
    quad(m, [(NX0, DY0 - .004, NZ0), (NX1, DY0 - .004, NZ0), (NX1, DY0 - .004, NZ1), (NX0, DY0 - .004, NZ1)], "net", orient=FR)
    if d < 2: m.box((-.12, DY0 - .004, .018), (.12, DY0, .068), "env_chrome", regs=dict(y="plaque"), skip="Y")
    for x, z in ((-.42, .06), (.42, .06), (-.42, .40), (.42, .40)):
        cyl(m, (x, DY1, z), (x, 0, z), .014, m.q(8, 6, 4), "env_chrome", caps="")
        if d == 0: cyl(m, (x, DY0 - .006, z), (x, DY0, z), .012, 8, "env_chrome", "env_chrome", "a")
    m.col_box((-.48, DY0 - .006, 0), (.48, 0, .66))
