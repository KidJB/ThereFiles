"""CCR-045 Pit Wheel Gun Station: a black steel shadow board with hazard trim, holding two red CCR pit wheel guns nose down on their hooks,
a coiled black air hose, and a shelf of chrome impact sockets, under a CCR PIT CREW WHEEL GUN STATION header."""
from items.common import *

PLACE = "wall"
SHOT = dict(az=-22, el=10)
CLOSE = (-10, 6, .46, (-.15, -.10, .42))
LAYOUT = dict(tex=[tex("WheelGun", (256, 256), reg=dict(board=(0, 0, 192, 160), header=(0, 162, 256, 226), gun=(194, 0, 256, 96), shelf=(0, 228, 256, 244),
                                                       env_chrome=(194, 98, 256, 108), rubber=(194, 110, 256, 120), env_black=(194, 122, 256, 132), redpaint=(194, 134, 256, 144),
                                                       hose=(194, 146, 256, 156), env_gold=(0, 246, 128, 256)))])
BW, BH, BT = .90, .62, .014                                                   # board (the header sits on top)
GX, GZ0, GZ1, GR, GY = (-.33, -.11), .30, .50, .040, -.075                     # the guns: places, body bottom and top, radius, distance off the board
SOCK = [(.15, .032, .085), (.24, .029, .078), (.32, .026, .070), (.39, .023, .062)]   # socket x, radius, height


def paint(A):
    a = A[0]
    fill_std(A, dict(env_chrome=("env", "chrome"), rubber=("rubber", .14), env_black=("env", "black", 1, .30), redpaint=("painted", "red", .46, .06, .01), hose=("plastic", "yellow", .58),
                     env_gold=("env", "gold", .75, .64)))
    c = Cv(a, "board", BW, BH, lambda h, w: painted(h, w, "black", .20, .05, .02), key="wheelgun")
    m = c.frame(.0, .0, BW, BH, .030); hz = hazard(c.h, c.w, 24)
    over(c.img, hz, m, 1.0)
    for x in GX:                                                              # painted outlines of where each gun hangs (a shadow board)
        c.fill(c.frame(x + BW / 2 - .058, GZ0 - .11, x + BW / 2 + .058, GZ1 + .03, .004, .03), "white", .7)
        c.fill(c.frame(x + BW / 2 + .03, GZ1 - .045, x + BW / 2 + .135, GZ1 + .018, .004, .012), "white", .7)
    c.fill(c.ring(.25 + BW / 2, .40, .125, .004), "white", .7)
    c.text("GUN 1", GX[0] + BW / 2, GZ0 - .14, .016, "white", .75, fnt="din", spacing=.3); c.text("GUN 2", GX[1] + BW / 2, GZ0 - .14, .016, "white", .75, fnt="din", spacing=.3)
    c.text("AIR", .25 + BW / 2, .23, .016, "white", .75, fnt="din", spacing=.3); c.done()
    c = Cv(a, "header", BW, .20, lambda h, w: painted(h, w, "red", .46, .05, .01))
    c.fill(c.frame(.012, .012, BW - .012, .188, .004, .01), "white", .8)
    c.logo(.16, .100, .22, .130, "print", mark="stack", name="Gun header")
    c.text("PIT CREW", .56, .128, .060, "white", .92, fnt="race", spacing=.08, maxw=.52); c.text("WHEEL GUN STATION", .56, .055, .028, "black", .16, fnt="race", spacing=.12, maxw=.52); c.done()
    c = Cv(a, "gun", math.pi * GR, GZ1 - GZ0, lambda h, w: painted(h, w, "red", .46, .06, .01))
    c.fill(c.rect(-1, .000, 9, .020), "black", .16); c.fill(c.rect(-1, .180, 9, 9), "black", .16)
    c.logo(c.W / 2, .115, c.W * .66, .044, "print", mark="ccr", name="Gun"); c.text("PIT GUN", c.W / 2, .062, .011, "white", .9, fnt="race", spacing=.1, maxw=c.W * .56); c.done()
    c = Cv(a, "shelf", BW / 2, .03, lambda h, w: painted(h, w, "red", .46, .04, .01)); c.text("SOCKETS", c.W / 2, .015, .014, "white", .9, fnt="din", spacing=.4); c.done()


def gun(m, x):
    d = m.lod; sg = m.q(10, 8, 6)
    with m.at(T(x, GY, 0)):
        wrap(m, [(GR, GZ1), (GR, GZ0)], sg, "gun", per=sg // 2, turn=-90, angle=60)
        if d < 2: disk(m, (0, 0, GZ1), GR, sg, "env_black", n=UP)
        m.lathe([(GR, GZ0), (.030, GZ0 - .040), (.024, GZ0 - .045), (.024, GZ0 - .110)] if d == 0 else [(GR, GZ0), (.024, GZ0 - .045), (.024, GZ0 - .110)] if d == 1 else [(GR, GZ0), (.024, GZ0 - .110)], m.q(10, 6, 6), "env_chrome", angle=50)
        disk(m, (0, 0, GZ0 - .110), .024, m.q(6, 6, 4), "env_black", n=DN)
        # the pistol grip sticks out to the side near the top, the trigger under it, the air fitting at its end
        m.box((.030, -.026, GZ1 - .045), (.120, .026, GZ1 + .005), "rubber", bevel=m.q(.008, 0, 0), skip="x")
        if d < 2:
            m.box((.050, -.012, GZ1 - .070), (.066, .012, GZ1 - .045), "env_black", skip="Z")
            cyl(m, (.120, 0, GZ1 - .020), (.150, 0, GZ1 - .020), .010, m.q(6, 4), "env_chrome", "env_chrome", "b")
            if d == 0: m.box((-.010, -.050, GZ1 - .060), (.010, -GR + .004, GZ1 - .020), "env_black", skip="Y")      # forward/reverse switch
    rod(m, (x + .075, -BT, GZ1 + .040), (x + .075, GY, GZ1 + .040), .007, "env_chrome", sides=4)          # the hook it hangs on
    rod(m, (x + .075, GY, GZ1 + .040), (x + .075, GY - .004, GZ1 + .006), .007, "env_chrome", sides=4)


def build(m):
    d = m.lod
    m.box((-BW / 2, -BT, 0), (BW / 2, 0, BH), "env_black", regs=dict(y="board"))
    m.box((-BW / 2, -BT - .006, BH), (BW / 2, 0, BH + .20), "env_black", regs=dict(y="header"), bevel=m.q(.006, 0, 0))
    for x in GX: gun(m, x)
    # coiled air hose on its hook
    n = m.q(18, 12, 9); hx, hz, hr = .25, .40, .110
    path = [(hx + hr * math.sin(TAU * 1.5 * i / n) * (1 - .06 * i / n), -BT - .030 - .030 * i / n, hz + hr * math.cos(TAU * 1.5 * i / n) * (1 - .06 * i / n)) for i in range(n + 1)]
    m.tube(path, .011, m.q(4, 4, 3), "hose", caps=False, angle=70)
    if d == 0:
        m.tube([(hx, -BT - .060, hz - hr * .94), (hx - .03, -BT - .055, hz - .16), (hx - .06, -BT - .040, hz - .20)], .011, 4, "hose", caps=False, angle=70)
        cyl(m, (hx - .06, -BT - .040, hz - .20), (hx - .075, -BT - .040, hz - .225), .014, 6, "env_gold", "env_gold", "a")
    rod(m, (hx, -BT, hz + hr), (hx, -BT - .075, hz + hr), .008, "env_chrome", sides=4)
    # socket shelf
    m.box((.05, -.115, .055), (BW / 2 - .02, -BT, .070), "env_black")
    m.box((.05, -.121, .045), (BW / 2 - .02, -.115, .078), "redpaint", regs=dict(y="shelf"))
    if d < 2:
        for x, r, h in SOCK:
            if d == 1: disk(m, (x, -.065, .070 + h), r, 6, "env_black", n=UP)
            with m.at(T(x, -.065, .070)): m.lathe([(r * .55, h), (r, h), (r, .02), (r * .8, 0)] if d == 0 else [(r, h), (r, 0)], m.q(8, 6), "env_chrome", angle=45)
    m.col_box((-BW / 2, -.20, 0), (BW / 2, 0, BH + .20))
