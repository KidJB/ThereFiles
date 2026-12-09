"""CCR-074 Racing Tire Swing: a CCR racing slick hung on two ropes from a red steel A-frame, its sidewalls lettered CCR RACING SLICK in white with a red
ring, a black top beam lettered CCR GEAR GARAGE, cross braces and rubber feet."""
from items.common import *

PLACE = "floor"
SHOT = dict(az=-24, el=8)
CLOSE = (-12, 6, .40, (0, -.10, .70))
LAYOUT = dict(tex=[tex("TireSwing", (256, 128), reg=dict(sidewall=(0, 0, 96, 96), beamtext=(98, 0, 256, 12), rope=(98, 14, 256, 22), redpaint=(98, 24, 256, 32), env_black=(98, 34, 256, 42),
                                                        rubber=(98, 44, 256, 52), tread=(98, 54, 256, 96)))])
FX, FY, FZ = .85, .55, 2.10                                                    # A-frame end x, leg spread, beam height
TZ, TO, TI, TW = .68, .34, .20, .11                                            # tire centre, outer and inner radius, half width


def paint(A):
    a = A[0]
    fill_std(A, dict(redpaint=("painted", "red", .46, .06, .01), env_black=("env", "black", 1, .30), rubber=("rubber", .14)))
    c = Cv(a, "sidewall", 2 * TO, 2 * TO, lambda h, w: rubber(h, w, .13), key="tireswing"); c.fill(c.ring(TO, TO, .228, .006), "red", .46)
    for i, ch in enumerate("CCR RACING SLICK  GEAR GARAGE  "):
        q = math.pi / 2 - TAU * i / 31; c.text(ch, TO + .265 * math.cos(q), TO + .265 * math.sin(q), .030, "white", .9, fnt="race", rot=math.degrees(q) - 90)
    c.done()
    c = Cv(a, "tread", 1.0, .22, lambda h, w: rubber(h, w, .13))
    for k in range(25): c.dark(c.rect(k * .04, .095, k * .04 + .012, .125), .4)
    c.done()
    c = Cv(a, "beamtext", 1.84, .10, lambda h, w: painted(h, w, "black", .12, .05, .01)); c.fill(c.rect(-1, .008, 9, .016), "red", .46); c.fill(c.rect(-1, .084, 9, .092), "red", .46)
    c.text("CCR GEAR GARAGE", .50, .050, .050, "white", .95, fnt="race", spacing=.12, maxw=.70); c.text("CCR GEAR GARAGE", 1.34, .050, .050, "white", .95, fnt="race", spacing=.12, maxw=.70); c.done()
    c = Cv(a, "rope", .5, .02, lambda h, w: flatc(h, w, "bronze", .55))
    for k in range(40): c.dark(c.line([(k * .0125, 0), (k * .0125 + .01, .02)], .003), .3)
    c.done()


def build(m):
    d = m.lod; ls = m.q(6, 4, 4)
    for s in (-1, 1):
        x = s * FX
        for y in (-FY, FY):
            rod(m, (x, y, 0), (x, 0, FZ), .035, "redpaint", sides=ls)
            if d < 2: m.box((x - .05, y - .05, 0), (x + .05, y + .05, .03), "rubber", skip="z")
        if d < 2: rod(m, (x, -FY * .62, .80), (x, FY * .62, .80), .022, "redpaint", sides=4)
    m.box((-FX - .07, -.05, FZ - .04), (FX + .07, .05, FZ + .06), "env_black", regs=dict(y="beamtext"), bevel=m.q(.008, 0, 0))
    for x in (-.09, .09): rod(m, (x, 0, FZ - .04), (x * .5, 0, TZ + TO - .02), .014, "rope", sides=m.q(5, 4, 3))
    if d < 2: m.tube([(-.09, 0, TZ + TO + .01), (0, -.02, TZ + TO + .04), (.09, 0, TZ + TO + .01)], .018, 4, "rope", caps=False)
    with m.at(T(0, 0, TZ) @ R(90, 'X')):
        m.lathe([(TO - .04, TW), (TO, TW - .03), (TO, -TW + .03), (TO - .04, -TW)] if d < 2 else [(TO, TW), (TO, -TW)], m.q(18, 12, 10), "tread", angle=50)
        m.lathe([(TI + .02, -TW), (TI, -TW + .03), (TI, TW - .03), (TI + .02, TW)] if d < 2 else [(TI, -TW), (TI, TW)], m.q(14, 10, 8), "rubber", angle=50)
    disk(m, (0, -TW, TZ), TO - (.04 if d < 2 else 0), m.q(18, 12, 10), "sidewall", n=FR, r0=TI + (.02 if d < 2 else 0), ao=False)
    disk(m, (0, TW, TZ), TO - (.04 if d < 2 else 0), m.q(18, 12, 10), "sidewall", n=BK, r0=TI + (.02 if d < 2 else 0), ao=False)
    for s in (-1, 1): m.col_box((s * FX - .06, -FY - .05, 0), (s * FX + .06, FY + .05, FZ))
    m.col_box((-FX, -.06, FZ - .05), (FX, .06, FZ + .06)); m.col_box((-TO, -TW, TZ - TO), (TO, TW, TZ + TO))
