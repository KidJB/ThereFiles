"""CCR-034 Garage Air Compressor: a red 30-gallon tank on wheels with a finned pump, motor and belt guard on top, twin gauges, and a yellow coiled air hose hung on the handle. CCR Gear Garage logo on both sides of the tank."""
from items.common import *

PLACE = "floor"
SHOT = dict(az=-24, el=14)
CLOSE = (-12, 10, .50, (0, -.10, .30))
LAYOUT = dict(tex=[tex("Compressor", (512, 128), reg=dict(tank=(0, 0, 256, 128), guard=(256, 0, 352, 48), panel=(256, 50, 316, 110), wheel=(368, 0, 432, 64),
                                                         env_red=(434, 0, 512, 12), env_black=(434, 14, 512, 26), env_chrome=(434, 28, 512, 40), rubber=(434, 42, 512, 54),
                                                         env_alu=(434, 56, 512, 68), env_yellow=(434, 70, 512, 82), env_gold=(434, 84, 512, 96)))])
ZT, RT = .20, .16                                                             # tank axis height and radius
TX = [(-.383, .050), (-.370, .110), (-.345, .148), (-.320, .160), (.320, .160), (.345, .148), (.370, .110), (.383, .050)]   # along the tank: (x, radius)
XW, RW = .26, .10                                                             # wheels: place along the tank and radius
FLY, PUL = (-.13, .46, .080), (.10, .45, .045)                                # flywheel and motor pulley under the belt guard: x, z, r
HC, HR = (.44, .535), .085                                                    # air hose coil: centre (x, z) and radius


def paint(A):
    a = A[0]
    fill_std(A, dict(env_red=("env", "red", .95), env_black=("env", "black", 1, .32), env_chrome=("env", "chrome"), rubber=("rubber", .15), env_alu=("env", "chrome", .8, .40),
                     env_yellow=("env", "yellow", .9, .60), env_gold=("env", "gold", .8, .56)))
    L = TX[-1][0] - TX[0][0]; c = Cv(a, "tank", L, math.pi * RT, lambda h, w: painted(h, w, "red", .46, .10, .01), key="compressor")
    for x in (.063, L - .063): c.down(c.rect(x - .002, -1, x + .002, 9), .55, .003)                 # weld seams where the ends meet the shell
    H = c.H; c.fill(c.rect(-1, H * .30, 9, H * .30 + .010), "white", .9); c.fill(c.rect(-1, H * .30 + .016, 9, H * .30 + .020), "white", .9)
    c.logo(.27, H * .54, .20, .14, "print", mark="stack", name="Tank, both sides")
    c.text("CCR GEAR GARAGE", .54, H * .60, .030, "white", .9, fnt="race", spacing=.05, maxw=.30); c.text("30 GALLON  SHOP AIR", .54, H * .52, .014, "white", .86, fnt="din", spacing=.3, maxw=.28)
    c.fill(c.rect(.42, H * .36, .66, H * .45, .004), "yellow", .74); c.text("CAUTION  135 PSI MAX", .54, H * .42, .011, "black", .12, fnt="din", spacing=.2, maxw=.22)
    c.text("DRAIN TANK DAILY", .54, H * .385, .009, "black", .12, fnt="din", spacing=.2, maxw=.22); c.done()
    c = Cv(a, "guard", .33, .17, lambda h, w: painted(h, w, "black", .20, .06, .01))
    for i in range(6): x = .155 + .022 * i; c.down(c.rect(x - .004, .035, x + .004, .135, .004), .35, .003)
    c.logo(.080, .085, .125, .085, "print", mark="ccr", name="Belt guard"); c.done()
    c = Cv(a, "panel", .12, .12, lambda h, w: brushed(h, w, "steel", .5))
    gauge(c, .033, .082, .024, "TANK"); gauge(c, .087, .082, .024, "LINE"); c.text("CCR", .06, .022, .014, "red", .5, fnt="race"); c.done()
    c = Cv(a, "wheel", .20, .20, lambda h, w: rubber(h, w, .15)); o = .10
    for k in range(24): an = TAU * k / 24; c.dark(c.rect(o + .092 * math.cos(an) - .004, o + .092 * math.sin(an) - .004, o + .092 * math.cos(an) + .004, o + .092 * math.sin(an) + .004), .6)
    c.fill(c.disc(o, o, .058), "red", .46); c.down(c.ring(o, o, .058, .006), .5, .004)
    for k in range(6): an = TAU * k / 6; c.dark(c.disc(o + .035 * math.cos(an), o + .035 * math.sin(an), .010), .35)
    c.fill(c.disc(o, o, .018), "chrome", .8); c.done()


def tank(m):
    """The tank as two halves, each mapped to the whole picture, so the lettering reads the right way round from the front and from the back."""
    d = m.lod; xs = TX if d == 0 else [TX[0], TX[2], TX[3], TX[4], TX[5], TX[7]]; x0, x1 = TX[0][0], TX[-1][0]; nv = m.q(6, 4, 4)
    us = [(x - x0) / (x1 - x0) for x, _ in xs]; rr = {round(u, 6): r for u, (_, r) in zip(us, xs)}
    for back in (False, True):
        def P(u, v, back=back):
            th = math.pi / 2 + v * math.pi if back else math.pi / 2 - v * math.pi; r = rr[round(u, 6)]
            return (x0 + u * (x1 - x0), -r * math.cos(th), ZT + r * math.sin(th))
        m.surf(P, us, nv, "tank", uv=(lambda u, v: (1 - u, v)) if back else None, angle=60)
    for s in (-1, 1): disk(m, (s * x1, 0, ZT), TX[0][1], m.q(12, 8, 6), "env_red", n=(s, 0, 0))


def build(m):
    d = m.lod
    tank(m)
    # wheels, axle and feet
    for s in (-1, 1):
        cyl(m, (XW, s * .175, RW), (XW, s * .225, RW), RW, m.q(14, 8, 6), "rubber", "wheel", "b", up=Z, angle=50)
        if d < 2: m.box((-.30, s * .09 - .03, 0), (-.24, s * .09 + .03, .075), "rubber", skip="Z")
    if d < 2: cyl(m, (XW, -.18, RW), (XW, .18, RW), .010, 4, "env_chrome", caps="")
    if d == 0:
        for s in (-1, 1): m.box((XW - .02, s * .13 - .008, RW - .012), (XW + .02, s * .13 + .008, ZT - .085), "env_black")   # axle bracket up into the tank
    # deck, motor, pump
    m.box((-.24, -.12, ZT + RT - .008), (.20, .12, ZT + RT + .010), "env_black", skip="z")
    cyl(m, (-.02, .02, .45), (.17, .02, .45), .072, m.q(10, 8, 6), "env_black", "env_alu", "ab", angle=40)
    if d == 0: m.box((.00, -.05, ZT + RT), (.15, .09, .39), "env_black", skip="z")
    m.box((-.20, -.05, ZT + RT), (-.06, .08, .47), "env_red", skip="z")
    cyl(m, (-.13, .02, .47), (-.13, .02, .60), .045, m.q(8, 6, 5), "env_alu", "env_alu", "b")
    if d < 2:
        for z in ((.495, .525, .555) if d == 0 else (.51, .54)): cyl(m, (-.13, .02, z), (-.13, .02, z + .008), .066, m.q(8, 6), "env_alu", "env_alu", "b", angle=70)
        m.box((-.175, -.025, .60), (-.085, .065, .63), "env_red", skip="z")
    # belt guard over the flywheel and the motor pulley
    if d < 2:
        (xa, za, ra), (xb, zb, rb) = FLY, PUL; ang = math.atan2(zb - za, xb - xa); k = m.q(9, 4)
        out = [(xa + ra * math.cos(ang + math.pi / 2 + math.pi * i / k), za + ra * math.sin(ang + math.pi / 2 + math.pi * i / k)) for i in range(k + 1)]
        out += [(xb + rb * math.cos(ang - math.pi / 2 + math.pi * i / k), zb + rb * math.sin(ang - math.pi / 2 + math.pi * i / k)) for i in range(k + 1)]
        m.prism(out, -.115, -.080, "guard", side_reg="env_black", back=False, angle=40)
    # pressure switch, gauge panel, coupler
    m.box((.20, -.10, ZT + RT), (.31, .02, .50), "env_red", regs=dict(y="panel") if d == 2 else None, skip="z")
    if d < 2:
        m.box((.195, -.125, .37), (.315, -.100, .49), "env_black", regs=dict(y="panel"), skip="Y")
    if d == 0:
        cyl(m, (.255, -.125, .395), (.255, -.150, .395), .012, 6, "env_gold", "env_gold", "b")
        cyl(m, (.29, -.125, .44), (.29, -.150, .44), .016, 8, "env_black", "env_black", "b")
    # handle, and the air hose coiled over it
    for s in (-1, 1): rod(m, (.30, s * .12, .30), (HC[0], s * .12, HC[1] + HR + .012), .011, "env_chrome", sides=m.q(6, 4, 4))
    cyl(m, (HC[0], -.15, HC[1] + HR + .012), (HC[0], .15, HC[1] + HR + .012), .018, m.q(8, 6, 4), "rubber", "rubber", "ab")
    if d < 2:
        n = m.q(22, 12); loops = 1.5
        path = [(HC[0] + HR * math.sin(TAU * loops * i / n), -.05 + .10 * i / n, HC[1] + HR * math.cos(TAU * loops * i / n)) for i in range(n + 1)]
        path += [(HC[0] + .02, .07, HC[1] - .03), (HC[0] + .03, .08, HC[1] - .17)]
        m.tube(path, .0075, m.q(4, 3), "env_yellow", caps=False, angle=70)
        if d == 0: cyl(m, (HC[0] + .03, .08, HC[1] - .17), (HC[0] + .03, .08, HC[1] - .21), .011, 6, "env_gold", "env_gold", "b")
    m.col_box((-.39, -.23, 0), (.39, .23, .64)); m.col_box((.34, -.16, .30), (.54, .16, .65))
