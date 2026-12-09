"""CCR-033 Pit Lane Cooler: a red rolling cooler with a white lid, black T-latches, cup holders and the CCR Gear Garage logo, its tow handle pulled up ready to roll down pit lane."""
from items.common import *

PLACE = "floor"
SHOT = dict(az=-30, el=16)
CLOSE = (-18, 22, .50, (0, -.10, .26))
LAYOUT = dict(tex=[tex("PitCooler", (512, 128), reg=dict(front=(0, 0, 224, 128), lidtop=(224, 0, 416, 122), redpaint=(224, 123, 416, 128), side=(416, 0, 512, 90), wheel=(416, 92, 452, 128),
                                                         env_chrome=(454, 92, 512, 100), rubber=(454, 101, 512, 109), env_white=(454, 110, 512, 118), env_black=(454, 119, 512, 127)))])
BX, BY, Z0, ZB, ZL = .29, .18, .04, .38, .45                                  # body half-width and half-depth; body bottom, body top, lid top
WR, WY = .060, .125                                                           # wheel radius and the wheels' place front to back


def paint(A):
    a = A[0]
    fill_std(A, dict(env_chrome=("env", "chrome"), rubber=("rubber", .16), env_white=("env", "white", .7, .70), env_black=("env", "black", 1, .32), redpaint=("painted", "red", .46, .06, .01)))
    c = Cv(a, "front", .58, .34, lambda h, w: painted(h, w, "red", .46, .06, .01), key="pitcooler")
    for x in (.035, .055, .525, .545): c.down(c.rect(x, .06, x + .006, .25, .003), .55, .003)        # moulded ribs at the corners
    c.fill(c.rect(-1, -1, 9, .030), "black", .18); c.dark(c.rect(-1, .325, 9, 1), .62)
    c.fill(c.rect(-1, .284, 9, .292), "white", .9); c.fill(c.rect(-1, .271, 9, .275), "white", .9)
    c.logo(.29, .160, .25, .175, "print", mark="stack", name="Front")
    c.text("PIT LANE COOLER  45 QT", .29, .050, .014, "white", .88, fnt="din", spacing=.25, maxw=.34); c.done()
    c = Cv(a, "lidtop", .60, .38, lambda h, w: plastic(h, w, "white", .84))
    c.down(c.frame(.025, .025, .575, .355, .005, .03), .62, .004)
    for x in (.085, .515): c.fill(c.disc(x, .27, .040), "black", .16); c.down(c.ring(x, .27, .040, .006), .5, .004)
    c.text("CCR", .30, .235, .060, "red", .46, fnt="race", spacing=.04); c.text("GEAR GARAGE", .30, .175, .026, "black", .14, fnt="din", spacing=.18, maxw=.26)
    for i in range(21):                                                       # a ruler along the front edge, for measuring the catch of the day
        x = .10 + .02 * i; c.fill(c.rect(x - .0012, .045, x + .0012, .045 + (.022 if i % 5 == 0 else .012)), "black", .2)
    c.text("PIT WALL SIZE CHECK", .30, .085, .011, "black", .2, fnt="din", spacing=.3); c.done()
    c = Cv(a, "side", .36, .34, lambda h, w: painted(h, w, "red", .46, .06, .01))
    c.fill(c.rect(-1, -1, 9, .030), "black", .18); c.dark(c.rect(-1, .325, 9, 1), .62); c.dark(c.rect(.10, .255, .26, .315, .012), .5)
    c.fill(c.rect(-1, .222, 9, .228), "white", .9); c.logo(.18, .120, .22, .14, "print", mark="ccr", name="Side"); c.done()
    c = Cv(a, "wheel", .12, .12, lambda h, w: rubber(h, w, .15))
    c.fill(c.disc(.06, .06, .036), "chrome", .78); c.down(c.ring(.06, .06, .036, .004), .5, .003)
    for k in range(5): an = TAU * k / 5; c.fill(c.disc(.06 + .020 * math.cos(an), .06 + .020 * math.sin(an), .0065), "black", .2)
    c.fill(c.disc(.06, .06, .010), "red", .5); c.done()


def build(m):
    d = m.lod
    # body and lid
    m.box((-BX, -BY, Z0), (BX, BY, ZB), "redpaint", regs=dict(y="front", x="side", X="side"), bevel=m.q(.012, .012, 0))
    m.box((-BX - .01, -BY - .01, ZB), (BX + .01, BY + .01, ZL), "env_white", regs=dict(Z="lidtop"), bevel=m.q(.010, 0, 0), skip="z")
    # rear wheels with an axle, front feet
    for s in (-1, 1):
        cyl(m, (s * (BX + .002), WY, WR), (s * (BX + .040), WY, WR), WR, m.q(12, 8, 6), "rubber", "wheel", "b" if s > 0 else "a", angle=50)
        if d < 2: m.box((s * .26 - .035, -BY + .03, 0), (s * .26 + .035, -BY + .09, Z0 + .002), "env_black", skip="Z")
    # T-latches over the lid's lip
    if d < 2:
        for x in (-.17, .17):
            m.box((x - .028, -BY - .022, ZB - .045), (x + .028, -BY - .006, ZB + .030), "env_black", bevel=m.q(.004, 0), skip="Y")
            if d == 0: m.box((x - .040, -BY - .026, ZB + .018), (x + .040, -BY - .008, ZB + .034), "env_black", skip="Y")
    # side grips and the tow handle pulled up at the back
    if d < 2:
        for s in (-1, 1): m.box((s * BX - (.0 if s > 0 else .016), -.075, .305), (s * BX + (.016 if s > 0 else 0), .075, .330), "env_black", skip="x" if s > 0 else "X")
    for x in (-.13, .13):
        m.box((x - .018, BY - .004, .10), (x + .018, BY + .022, .36), "env_black", skip="y" if d else "")
        rod(m, (x, BY + .011, .34), (x, BY + .070, .80), .010, "env_chrome", sides=m.q(6, 4, 4))
    cyl(m, (-.15, BY + .070, .80), (.15, BY + .070, .80), .018, m.q(8, 6, 4), "rubber", "rubber", "ab")
    if d == 0: cyl(m, (.22, -BY + .002, .075), (.22, -BY - .014, .075), .016, 6, "env_black", "env_black", "b")
    m.col_box((-BX - .04, -BY - .03, 0), (BX + .04, BY + .03, ZL)); m.col_box((-.16, BY, .36), (.16, BY + .09, .82))
