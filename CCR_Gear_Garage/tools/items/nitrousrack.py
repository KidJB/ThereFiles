"""CCR-040 Nitrous Bottle Rack: three blue CCR nitrous bottles clamped in a black steel rack on a diamond-plate base, each with a chrome valve,
a red handwheel, a gauge and a braided line up to the CCR NITROUS header sign."""
from items.common import *

PLACE = "floor"
SHOT = dict(az=-26, el=14)
CLOSE = (-12, 10, .42, (0, -.05, .55))
LAYOUT = dict(tex=[tex("NitrousRack", (256, 256), reg=dict(bottle=(0, 0, 96, 192), header=(98, 0, 256, 32), basefront=(98, 34, 256, 50), plate=(98, 52, 162, 116), gauge=(164, 52, 196, 84),
                                                          env_blue=(198, 52, 256, 62), env_chrome=(198, 64, 256, 74), env_black=(198, 76, 256, 86), env_red=(198, 88, 256, 98), env_steel=(198, 100, 256, 110)))])
XS, RB, Z0, Z1 = (-.20, 0, .20), .070, .05, .55                              # bottle places, radius, bottom and top of the straight part
DOME = [(.022, .620), (.045, .610), (.063, .585), (RB, Z1)]
ZH0, ZH1 = .72, .82                                                           # header sign


def paint(A):
    a = A[0]
    fill_std(A, dict(env_blue=("env", "blue", .95, .50), env_chrome=("env", "chrome"), env_black=("env", "black", 1, .30), env_red=("env", "red", .95), env_steel=("brushed", "steel", .62),
                     plate=("diamond", 8, "steel", .52)))
    c = Cv(a, "bottle", math.pi * RB, Z1 - Z0, lambda h, w: painted(h, w, "blue", .50, .12, .01), key="nitrousrack"); x = c.W / 2
    c.fill(c.rect(-1, .475, 9, .485), "white", .9); c.fill(c.rect(-1, .020, 9, .030), "white", .9)
    c.logo(x, .370, .12, .070, "print", mark="ccr", name="Bottles")
    c.text("NITROUS", x, .210, .040, "white", .92, fnt="race", spacing=.06, rot=90)
    c.text("N2O  10 LB", x - .05, .210, .012, "white", .88, fnt="din", spacing=.25, rot=90); c.text("GEAR GARAGE", x + .05, .210, .012, "white", .88, fnt="din", spacing=.25, rot=90); c.done()
    c = Cv(a, "header", .64, .10, lambda h, w: painted(h, w, "black", .16, .05, .01)); c.fill(c.frame(.006, .006, .634, .094, .003), "blue", .6)
    c.logo(.12, .05, .15, .075, "print", mark="ccr", name="Header sign"); c.text("NITROUS", .40, .060, .042, "white", .92, fnt="race", spacing=.06, maxw=.38)
    c.text("CCR GEAR GARAGE  PERFORMANCE", .40, .024, .012, "blue", .62, fnt="din", spacing=.25, maxw=.38); c.done()
    c = Cv(a, "basefront", .72, .05, lambda h, w: painted(h, w, "black", .18, .05, .01))
    c.text("CCR GEAR GARAGE  NITROUS STATION", .36, .025, .020, "white", .88, fnt="race", spacing=.06, maxw=.64); c.done()
    c = Cv(a, "gauge", .03, .03, lambda h, w: flatc(h, w, "black", .1)); gauge(c, .015, .015, .014, "PSI"); c.done()


def build(m):
    d = m.lod; sg = m.q(12, 8, 6)
    # base and rack
    m.box((-.36, -.16, 0), (.36, .16, Z0), "env_black", regs=dict(y="basefront", Z="plate"), bevel=m.q(.006, 0, 0), skip="z")
    for s in (-1, 1): m.box((s * .32 - .02, .06, Z0), (s * .32 + .02, .10, ZH1), "env_black", skip="z")
    for z in ((.095, .47) if d < 2 else (.30,)): m.box((-.32, .075, z), (.32, .095, z + .04), "env_black", skip="y" if d else "")
    m.box((-.34, -.025, ZH0), (.34, .06, ZH1), "env_black", regs=dict(y="header"), bevel=m.q(.005, 0, 0))
    for x in XS:
        # bottle: lettered body, dome, valve with gauge and handwheel
        with m.at(T(x, 0, 0)):
            wrap(m, [(RB, Z1), (RB, Z0)], sg, "bottle", per=sg // 2, turn=-90, angle=60)
            if d < 2: m.lathe(DOME if d == 0 else [DOME[0], DOME[2], DOME[3]], sg, "env_blue", angle=60)
            else: disk(m, (0, 0, Z1), RB, sg, "env_blue", n=UP)
            if d < 2: cyl(m, (0, 0, DOME[0][1] - .004), (0, 0, .640), .018, m.q(6, 4), "env_chrome", caps="")
            if d < 2: m.box((-.022, -.022, .640), (.022, .022, .675), "env_chrome", skip="z")
            if d < 2: cyl(m, (0, 0, .675), (0, 0, .688), .034, m.q(8, 6), "env_red", "env_red", "b")
            if d == 0: disk(m, (0, -.0228, .658), .012, 6, "gauge", n=FR)
            for z in ((.095, .47) if d < 2 else ()): cyl(m, (0, 0, z), (0, 0, z + .04), RB + .005, sg, "env_black", caps="")
        # braided line up to the header
        if d < 2:
            path = [(x + .022, 0, .657), (x + .060, -.012, .650), (x + .095, -.016, .672), (x + .100, -.014, ZH0 + .002)]
            m.tube(path if d == 0 else [path[0], path[2], path[3]], .007, m.q(4, 3), "env_steel", caps=False, angle=60)
            if d == 0: cyl(m, (x + .100, -.014, ZH0 - .012), (x + .100, -.014, ZH0), .011, 6, "env_chrome", caps="")
    m.col_box((-.36, -.16, 0), (.36, .16, Z0)); m.col_box((-.34, -.08, Z0), (.34, .10, ZH1))
