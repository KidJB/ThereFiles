"""CCR-078 Sim Racing Rig: an aluminium profile sim cockpit with a black bucket seat wearing the CCR logo on its back, a wheel with a CCR hub, a pedal
plate, red light strips under the rails, and three glowing wrap-round screens showing a CCR GP race from the cockpit with the HUD, crowd and pits."""
from items.common import *

PLACE = "floor"
SHOT = dict(az=-30, el=14)
CLOSE = (-14, 10, .42, (0, .55, 1.05))
GREEN = [(2, 30, 12), (8, 80, 34), (30, 150, 70), (130, 220, 150), (240, 255, 244)]
LAYOUT = dict(tex=[tex("SimRig", (256, 128), reg=dict(seatlogo=(0, 0, 48, 64), hub=(50, 0, 98, 48), alu=(100, 0, 256, 8), env_black=(100, 10, 256, 18), seatblack=(100, 20, 256, 28),
                                                     redpaint=(100, 30, 256, 38), rubber=(100, 40, 256, 48))),
                   tex("SimRigScreens", (256, 128), "glow", reg=dict(center=(0, 0, 128, 59), left=(128, 0, 256, 59), right=(0, 61, 128, 120), led=(130, 61, 256, 67)))])
SW, SH, SY, SZ, SA = .70, .40, .75, 1.05, 40                                  # screen width, height, centre screen y, height, side screen angle
SEAT = [(.05, .28), (-.40, .28), (-.58, .95), (-.50, .97), (-.33, .40), (.05, .38)]


def scene(c, which):
    H, W = c.H, c.W; hz = H * .58
    sky = np.clip(1 - (c.Z - hz) / (H - hz), 0, 1)[..., None]; c.img[:] = np.where((c.Z > hz)[..., None], np.array([.25, .50, .95]) * (1 - sky * .4) + np.array([.75, .85, 1.0]) * sky * .4, 0)
    c.fill((c.Z <= hz).astype(np.float32), GREEN, .45)
    if which == "center": road = [(.04, 0), (W - .04, 0), (W / 2 + .03, hz), (W / 2 - .03, hz)]
    elif which == "left": road = [(W * .55, 0), (W + .2, 0), (W + .2, hz * .55), (W, hz)]
    else: road = [(-.2, 0), (W * .45, 0), (0, hz), (-.2, hz * .55)]
    c.fill(c.poly(road), "graphite", .38)
    for i in range(len(road)):
        if which == "center" and i in (0, 2): continue
        a, b = road[i], road[(i + 1) % len(road)]
        if abs(a[1] - b[1]) > .01: c.fill(c.line([a, b], .010), "red", .55)
    if which == "center":
        for k in range(5): z0 = k * .05; c.fill(c.line([(W / 2, z0), (W / 2, z0 + .025)], .006 * (1 - z0 / hz) + .001), "white", .95)
        c.fill(c.rect(.03, .03, .17, .10, .01), "black", .03); c.text("P1", .06, .065, .040, "amber", .95, fnt="race"); c.text("LAP 3/10", .125, .065, .016, "white", .95, fnt="din", maxw=.07)
        c.fill(c.rect(W - .19, .03, W - .03, .10, .01), "black", .03); c.text("248", W - .13, .068, .040, "white", .98, fnt="race"); c.text("KM/H", W - .06, .050, .012, "white", .9, fnt="din")
        c.fill(c.disc(W / 2, .065, .035), "black", .03); c.text("6", W / 2, .065, .040, "lime", .95, fnt="race")
        c.fill(c.rect(W / 2 - .09, H - .06, W / 2 + .09, H - .015, .008), "black", .03); c.text("CCR GP", W / 2, H - .037, .026, "white", .98, fnt="race", spacing=.1)
    elif which == "left":
        c.fill(c.rect(.02, hz - .01, W * .52, hz + .12), "smoke", .55)
        rng = np.random.default_rng(5)
        for _ in range(60): c.fill(c.disc(rng.uniform(.03, W * .5), rng.uniform(hz + .01, hz + .11), .006), ["red", "white", "yellow", "blue"][_ % 4], .7)
        c.fill(c.rect(.04, hz + .125, W * .50, hz + .165), "red", .5); c.text("CCR GEAR GARAGE", W * .27, hz + .145, .024, "white", .98, fnt="race", spacing=.1, maxw=W * .42)
    else:
        c.fill(c.rect(W * .50, hz - .01, W - .02, hz + .10), "white", .85); c.fill(c.rect(W * .50, hz + .10, W - .02, hz + .14), "red", .5)
        c.text("CCR PITS", W * .76, hz + .12, .022, "white", .98, fnt="race", spacing=.12, maxw=W * .4)
        for k in range(4): c.fill(c.rect(W * .53 + k * .075, hz, W * .53 + k * .075 + .055, hz + .07), "graphite", .3)
        c.fill(c.rect(.03, H - .13, .22, H - .02, .01), "black", .03); c.text("BEST 1:32.4", .125, H - .05, .016, "magenta", .95, fnt="din", maxw=.17)
        c.text("GAP +0.39", .125, H - .095, .016, "lime", .95, fnt="din", maxw=.17)


def paint(A):
    a, g = A
    fill_std(A[:1], dict(alu=("brushed", "alu", .62, .14), env_black=("env", "black", 1, .30), seatblack=("env", "black", 1.1, .26), redpaint=("painted", "red", .46, .06, .01), rubber=("rubber", .14)))
    c = Cv(a, "seatlogo", .30, .40, lambda h, w: env(h, w, "black", 1.1, .26), key="simrig"); c.fill(c.rect(-1, .30, 9, .33), "red", .46); c.fill(c.rect(-1, .07, 9, .10), "red", .46)
    c.logo(.15, .20, .24, .14, "print", mark="stack", name="Seat back"); c.done()
    c = Cv(a, "hub", .10, .10, lambda h, w: carbon(h, w, 12)); c.fill(c.ring(.05, .05, .045, .006), "red", .46); c.logo(.05, .05, .07, .04, "print", mark="ccr", name="Hub"); c.done()
    for reg in ("center", "left", "right"):
        c = Cv(g, reg, SW - .04, SH - .04, None, key="simrigscreens" if reg == "center" else None); scene(c, reg); c.done()
    h, w = g.dim("led"); g.put("led", np.ones((h, w, 3), np.float32) * np.array([1.0, .12, .10], np.float32))


def build(m):
    d = m.lod
    for x in (-.28, .28): m.box((x - .025, -.68, 0), (x + .025, .52, .06), "alu", skip="z")
    for y in (-.62, .12, .46): m.box((-.255, y - .025, 0), (.255, y + .025, .06), "alu", skip="z")
    if d < 2:
        for s in (-1, 1):
            x = s * .306; quad(m, [(x, -.64 * s, .012), (x, .48 * s, .012), (x, .48 * s, .03), (x, -.64 * s, .03)], "led", orient=(s, 0, 0), ao=False)
    # seat on its mount, facing the screens; CCR on its back
    m.box((-.16, -.42, .06), (.16, -.06, .28), "env_black", skip="z")
    with m.at(R(90, 'Z')): m.prism(SEAT, -.24, .24, "seatblack", side_reg="seatblack", bevel=m.q(.015, 0, 0), angle=40)
    yz = lambda z: -.40 - (z - .28) * (.18 / .67); n = Vector((0, -.966, -.26)); o = n * .005
    P = [Vector((x, yz(z), z)) + o for x, z in ((-.15, .45), (.15, .45), (.15, .85), (-.15, .85))]; quad(m, P, "seatlogo", orient=tuple(n), ao=False)
    # wheel post, wheel and pedals
    m.box((-.03, .17, .06), (.03, .23, .66), "alu", skip="z"); m.box((-.12, .13, .66), (.12, .27, .72), "env_black")
    C = Vector((0, .10, .82)); N = Vector((0, -.94, .34)).normalized(); E1 = Vector((1, 0, 0)); E2 = N.cross(E1)
    if d < 2: rod(m, (0, .18, .72), tuple(C + Vector((0, .02, -.01))), .025, "env_black", sides=6)
    k = m.q(14, 10, 6); m.tube([tuple(C + (E1 * math.cos(TAU * i / k) + E2 * math.sin(TAU * i / k)) * .15) for i in range(k)], .016, m.q(4, 3, 3), "rubber", closed=True)
    disk(m, tuple(C + N * .006), .055, m.q(12, 8, 6), "hub", n=tuple(N), up=tuple(E2), ao=False)
    if d < 2:
        for q in (0, math.pi, -math.pi / 2): rod(m, tuple(C + (E1 * math.cos(q) + E2 * math.sin(q)) * .05), tuple(C + (E1 * math.cos(q) + E2 * math.sin(q)) * .14), .009, "env_black", sides=3)
    quad(m, [(-.20, .38, .07), (.20, .38, .07), (.20, .50, .24), (-.20, .50, .24)], "env_black", orient=(0, -.82, .57))
    if d < 2:
        for x in (-.10, 0, .10): m.box((x - .025, .42, .12), (x + .025, .45, .22), "alu")
    # the three screens and their stand
    m.box((-.03, SY + .05, 0), (.03, SY + .11, SZ), "alu", skip="z")
    for side, ang in ((0, 0), (-1, SA), (1, -SA)):
        org = (0, SY, SZ) if side == 0 else (side * SW / 2, SY, SZ)
        with m.at(T(*org) @ R(ang, 'Z')):
            x0, x1 = (-SW / 2, SW / 2) if side == 0 else ((-SW, 0) if side < 0 else (0, SW))
            m.box((x0, 0, -SH / 2), (x1, .035, SH / 2), "env_black", bevel=m.q(.006, 0, 0))
            quad(m, [(x0 + .02, -.002, -SH / 2 + .02), (x1 - .02, -.002, -SH / 2 + .02), (x1 - .02, -.002, SH / 2 - .02), (x0 + .02, -.002, SH / 2 - .02)], {0: "center", -1: "left", 1: "right"}[side], orient=FR, ao=False)
    m.col_box((-.30, -.68, 0), (.30, .52, .40)); m.col_box((-.24, -.60, .40), (.24, -.30, .97)); m.col_box((-1.0, SY - .45, SZ - SH / 2), (1.0, SY + .11, SZ + SH / 2))
