"""CCR-028 Vintage Fuel Pump: a 1950s style red and cream CCR pump with a lit milk-glass CCR globe, lit sale dials front and back, a chrome nozzle in its boot and a looped hose."""
from items.common import *

PLACE = "floor"
SHOT = dict(az=-30, el=8)
CLOSE = (-12, 4, .62, (.02, -.10, 1.30))
LAYOUT = dict(tex=[
    tex("FuelPump", (128, 256), reg=dict(front=(0, 0, 80, 232), side=(82, 0, 114, 32), sidelogo=(82, 34, 128, 98), env_chrome=(82, 100, 128, 112), env_black=(82, 114, 128, 126),
                                         env_red=(82, 128, 128, 140), hose=(82, 142, 128, 154))),
    tex("PumpGlow", (128, 64), "glow", reg=dict(globe=(0, 0, 64, 64), dial=(64, 0, 128, 64)))])
W2, D2, ZB, ZS, RT = .23, .17, .08, 1.30, .13                                 # half width, half depth, body bottom, top of the straight sides, top corner radius
ZT = ZS + RT                                                                  # top of the body
ZG, RG = ZT + .21, .15                                                        # globe centre and radius
DX, DZ = (-.165, .165), (1.00, 1.30)                                          # the lit dial


def outline(k):
    P = [(-W2, ZB), (W2, ZB), (W2, ZS)]
    P += [(W2 - RT + RT * math.cos(a), ZS + RT * math.sin(a)) for a in np.linspace(0, math.pi / 2, k + 1)[1:]]
    P += [(-W2 + RT + RT * math.cos(a), ZS + RT * math.sin(a)) for a in np.linspace(math.pi / 2, math.pi, k + 1)]
    return P


def paint(A):
    a, g = A
    fill_std(A, dict(env_chrome=("env", "chrome"), env_black=("env", "black", 1, .30), env_red=("env", "red", .95), hose=("rubber", .18)))
    H = ZT - ZB; X = lambda x: x + W2; Zc = lambda z: z - ZB
    c = Cv(a, "front", 2 * W2, H, lambda h, w: painted(h, w, "red", .46, .06, .01), key="fuelpump")
    c.fill(c.rect(-1, -1, 9, .09), "black", .14); c.fill(c.rect(-1, .09, 9, .10), "chrome", .72)
    c.fill(c.frame(.05, .14, .41, .44, .006), "white", .84); c.text("GEAR GARAGE", .23, .37, .024, "white", .9, fnt="din", spacing=.15); c.fill(c.rect(.355, .27, .385, .31, .006), "chrome", .7)
    c.fill(c.rect(.04, .50, .42, .84, .03), "white", .84); c.fill(c.frame(.04, .50, .42, .84, .006), "chrome", .7)
    c.logo(.23, .715, .30, .17, "print", mark="stack", name="Pump front, cream panel"); c.text("HI-OCTANE", .23, .585, .034, "red", .48, fnt="race"); c.text("RACING FUEL", .23, .535, .020, "black", .2, fnt="din", spacing=.2)
    c.fill(c.rect(X(DX[0]) - .016, Zc(DZ[0]) - .016, X(DX[1]) + .016, Zc(DZ[1]) + .016, .02), "chrome", .72)
    c.fill(c.rect(-1, Zc(ZS) + .045, 9, Zc(ZS) + .058), "white", .84); c.done()
    h, w = a.dim("side"); a.put("side", painted(h, w, "red", .46, .06, .01))
    c = Cv(a, "sidelogo", .26, .36, lambda h, w: painted(h, w, "red", .46, .06, .01), key="fuelpump"); c.fill(c.frame(.010, .010, .250, .350, .008), "white", .84)
    c.logo(.13, .215, .20, .15, "print", mark="stack", name="Pump left side"); c.text("PIT FUEL", .13, .085, .030, "white", .9, fnt="race"); c.done()
    # lit parts
    c = Cv(g, "globe", .30, .30, lambda h, w: flatc(h, w, "white", .90), key="fuelpump"); o = .15; dd = np.hypot(c.X - o, c.Z - o)
    c.dark(np.clip((dd - .06) / .09, 0, 1) ** 2, .78); c.fill(c.sdf(np.abs(dd - .127) - .009), "red", .55); c.fill(c.sdf(np.abs(dd - .143) - .004), "black", .2)
    c.logo(o, o + .014, .19, .085, "print", mark="ccr", name="Globe, both faces"); c.text("GEAR GARAGE", o, o - .060, .017, "red", .55, fnt="din", spacing=.15); c.text("RACING FUEL", o, o + .075, .013, "black", .2, fnt="din", spacing=.2); c.done()
    W_, H_ = DX[1] - DX[0], DZ[1] - DZ[0]
    c = Cv(g, "dial", W_, H_, lambda h, w: flatc(h, w, "white", .86), key="fuelpump"); c.fill(c.rect(-1, .24, 9, 9), "red", .5); c.text("CCR FUEL", W_ / 2, .270, .028, "white", .95, fnt="race")
    for z0, lab, val in ((.150, "TOTAL SALE", "$12.75"), (.055, "GALLONS", "42.5")):
        c.text(lab, W_ / 2, z0 + .075, .012, "black", .2, fnt="din", spacing=.2); c.fill(c.rect(.035, z0, W_ - .035, z0 + .060, .006), "black", .1); c.text(val, W_ / 2, z0 + .030, .036, "amber", .9, fnt="din", spacing=.12)
    c.text("PRICE PER GALLON  0.30", W_ / 2, .027, .011, "black", .2, fnt="din"); c.done()


def build(m):
    d = m.lod; k = m.q(5, 3, 2)
    m.box((-W2 - .06, -D2 - .06, 0), (W2 + .06, D2 + .06, ZB), "env_black", bevel=m.q(.010, 0, 0), skip="z")
    UV = lambda x, z: ((x + W2) / (2 * W2), (ZT - z) / (ZT - ZB))
    slab(m, outline(k), -D2, D2, "front", "side", UV, back="front", angle=35)
    for y, n in ((-D2 - .002, FR), (D2 + .002, BK)):                         # lit sale dials front and back
        P = [(DX[0], y, DZ[0]), (DX[1], y, DZ[0]), (DX[1], y, DZ[1]), (DX[0], y, DZ[1])]
        if n == BK: P = [(-x, y, z) for x, _, z in P]
        quad(m, P, "dial", orient=n, ao=False)
    if d < 1:                                                                 # chrome trim over the rounded top, front and back
        for y in (-D2 - .004, D2 + .004): m.tube([(x, y, z) for x, z in outline(4)[2:]], .008, 4, "env_chrome", caps=False, angle=60)
    # the globe on its neck
    cyl(m, (0, 0, ZT - .01), (0, 0, ZT + .025), .080, m.q(12, 8, 6), "env_chrome", "env_chrome", "b")
    cyl(m, (0, 0, ZT + .02), (0, 0, ZG - RG + .02), .045, m.q(8, 6, 5), "env_chrome", "", "")
    cyl(m, (0, .045, ZG), (0, -.045, ZG), RG, m.q(18, 12, 8), "env_red", "globe", "ab", up=Z, ao=False)
    # left side: a CCR panel
    x = -W2 - .002; quad(m, [(x, .13, .55), (x, -.13, .55), (x, -.13, .91), (x, .13, .91)], "sidelogo", orient=(-1, 0, 0))
    # right side: the nozzle in its boot, and the hose looping back into the pump
    m.box((W2, -.095, .93), (W2 + .045, -.030, 1.06), "env_chrome", bevel=m.q(.006, 0, 0), skip="x")
    m.box((W2 + .010, -.085, .80), (W2 + .055, -.040, .935), "env_chrome", bevel=m.q(.008, 0, 0))
    if d < 2:
        rod(m, (W2 + .032, -.040, .815), (W2 + .032, -.010, .845), .005, "env_chrome", sides=4)
        m.tube([(W2 + .032, -.062, .80), (W2 + .045, -.058, .60), (W2 + .070, -.040, .42), (W2 + .085, -.005, .36), (W2 + .080, .040, .44), (W2 + .040, .055, .58), (W2 - .010, .050, .64)] if d < 1 else
               [(W2 + .032, -.062, .80), (W2 + .070, -.040, .42), (W2 + .080, .040, .44), (W2 - .010, .050, .64)], .016, m.q(6, 5), "hose", caps=False, up=(0, 0, 1), angle=70)
    else: m.box((W2, -.06, .40), (W2 + .07, .05, .80), "hose")
    m.col_box((-W2 - .06, -D2 - .06, 0), (W2 + .06, D2 + .06, ZB)); m.col_box((-W2, -D2, ZB), (W2 + .09, D2, ZT)); m.col_box((-RG, -.05, ZT), (RG, .05, ZG + RG))
