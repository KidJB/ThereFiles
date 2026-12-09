"""CCR-018 Turbo Racer Arcade Cabinet: an upright driving cabinet with a lit game screen and marquee, glowing red edge trim, wheel, shifter, pedals and a coin door."""
from items.common import *

PLACE = "floor"
SHOT = dict(az=-30, el=8)
CLOSE = (-12, 6, .95, (0, -.32, 1.18))
LAYOUT = dict(tex=[
    tex("Arcade", (256, 256), reg=dict(side=(0, 0, 128, 256), kick=(130, 0, 256, 126), deck=(130, 128, 256, 170), body=(130, 172, 192, 210), env_black=(194, 172, 256, 190), env_chrome=(194, 192, 256, 210),
                                       env_red=(130, 212, 192, 232), env_alu=(130, 234, 192, 256), hub=(194, 212, 238, 256), pedal=(240, 212, 256, 256))),
    tex("ArcadeGlow", (256, 128), "glow", reg=dict(screen=(0, 0, 150, 128), marquee=(152, 0, 256, 36), tmold=(152, 38, 256, 46), coin=(152, 48, 204, 80), btn=(206, 48, 256, 80)))])
PR = [(.40, 0), (-.36, 0), (-.36, .78), (-.50, .86), (-.50, .93), (-.28, 1.00), (-.14, 1.55), (-.24, 1.60), (-.24, 1.84), (.40, 1.84)]   # side profile (y, z)
SEG = {1: "kick", 2: "env_black", 3: "env_red", 4: "deck", 5: "screen", 6: "env_black", 7: "marquee", 8: "body", 9: "body"}           # what fills the front between the sides
XI, XO = .33, .35                                                             # inside and outside of the side panels
BEZ = math.hypot(.14, .55)                                                    # length of the screen slope
RW = .13                                                                       # wheel radius
deck_z = lambda y: .93 + (y + .50) * .07 / .22


def put(c, mk, col):
    mk = np.clip(mk, 0, 1)[..., None]; c.img[:] = c.img * (1 - mk) + np.asarray(col, np.float32) * mk


def grad(c, mk, c0, c1, z0, z1):
    t = np.clip((c.Z - z0) / (z1 - z0), 0, 1)[..., None]; put(c, mk, 0); c.img[:] += (np.asarray(c0, np.float32) * (1 - t) + np.asarray(c1, np.float32) * t) * np.clip(mk, 0, 1)[..., None]


def paint(A):
    a, g = A
    fill_std(A, dict(env_black=("env", "black", 1, .36), env_chrome=("env", "chrome"), env_red=("env", "red", .95), env_alu=("env", "alu", .9, .58), body=("painted", "black", .30)))
    # the sides: one picture, the same way round on both (only the middle of the lower half is inside both outlines)
    c = Cv(a, "side", .90, 1.84, lambda h, w: painted(h, w, "black", .26, .05), key="arcade")
    c.fill(c.poly([(0, .70), (.90, 1.30), (.90, 1.62), (0, 1.02)]), "red", .50); c.fill(c.poly([(0, 1.06), (.90, 1.66), (.90, 1.72), (0, 1.12)]), "white", .9); c.fill(c.poly([(0, .62), (.90, 1.22), (.90, 1.25), (0, .65)]), "white", .9)
    c.img[:] = mix(c.img, checker(c.h, c.w, 30, 61), c.rect(-1, .02, 9, .08)[..., None])
    c.logo(.45, .52, .50, .22, "print", mark="ccr", name="Cabinet sides, lower middle")
    c.text("TURBO RACER", .45, .32, .075, "white", .95, fnt="race", maxw=.58); c.text("GEAR GARAGE  ARCADE", .45, .22, .026, "red", .55, fnt="din", spacing=.12, maxw=.56)
    c.done()
    c = Cv(a, "kick", .66, .78, lambda h, w: painted(h, w, "black", .28, .05), key="arcade")
    c.fill(c.rect(-1, .74, 9, .76), "red", .5); c.fill(c.rect(-1, .715, 9, .725), "white", .9)
    c.fill(c.rect(.215, .40, .445, .66, .006), "steel", .55); c.down(c.frame(.225, .41, .435, .65, .003, .004), .6, .003)
    for x in (.28, .38): c.fill(c.rect(x - .022, .43, x + .022, .452, .003), "black", .05)
    c.text("CCR", .33, .49, .030, "black", .2, "engrave", fnt="din", spacing=.1)
    c.logo(.33, .22, .40, .12, "print", mark="name", name="Kick panel, under the coin door"); c.text("No. 018  EPIC", .33, .08, .016, "white", .55, fnt="din", spacing=.15)
    c.done()
    c = Cv(a, "deck", .66, .23, lambda h, w: painted(h, w, "black", .30, .05), key="arcade"); zb = (-.40 + .50) / .22 * .23
    c.fill(c.rect(-1, 0, 9, .008), "red", .5); c.text("START", .12, zb - .046, .016, "white", .9, fnt="din")
    c.fill(c.rect(.49, zb - .055, .59, zb + .055, .006), "steel", .55); c.text("HI", .54, zb + .038, .016, "black", .2, fnt="din"); c.text("LO", .54, zb - .040, .016, "black", .2, fnt="din")
    c.text("TURBO", .33, .200, .018, "red", .55, fnt="race"); c.done()
    c = Cv(a, "pedal", .06, .20, lambda h, w: flatc(h, w, "black", .16)); c.fill(c.frame(.001, .001, .059, .199, .005, .004), "steel", .55)
    for z in np.arange(.016, .19, .018): c.fill(c.rect(.010, z, .050, z + .008, .003), "rubber", .30)
    c.done()
    c = Cv(a, "hub", .09, .09, lambda h, w: painted(h, w, "black", .30, .05), key="arcade"); c.logo(.045, .045, .075, .034, "print", mark="ccr", name="Steering wheel hub"); c.done()
    # lit: the game on the screen
    c = Cv(g, "screen", .66, BEZ, lambda h, w: flatc(h, w, "black", .10), key="arcade"); S0, S1 = (.07, .10), (.59, .49); zh, vx = .33, .33; scr = c.rect(*S0, *S1, .012)
    grad(c, scr * (c.Z >= zh), (1.0, .50, .16), (.22, .08, .40), zh, S1[1]); put(c, c.disc(vx + .07, zh + .015, .038) * (c.Z >= zh) * scr, (1, .86, .42))
    put(c, c.poly([(S0[0], zh), (.12, zh + .05), (.17, zh + .02), (.23, zh + .07), (.29, zh + .025), (.36, zh + .045), (.44, zh + .015), (.50, zh + .06), (.55, zh + .03), (S1[0], zh + .045), (S1[0], zh)]) * scr, (.20, .07, .26))
    grad(c, scr * (c.Z < zh), (.06, .20, .10), (.10, .28, .14), S0[1], zh)
    put(c, c.poly([(.12, S0[1]), (.54, S0[1]), (vx + .012, zh), (vx - .012, zh)]) * scr, (.20, .20, .24))
    band = (np.floor(.6 / np.maximum(zh - c.Z, .004)) % 2 == 0).astype(np.float32)
    for P in ([(.12, S0[1]), (.155, S0[1]), (vx - .009, zh), (vx - .012, zh)], [(.505, S0[1]), (.54, S0[1]), (vx + .012, zh), (vx + .009, zh)]):
        e = c.poly(P) * scr; put(c, e, (.95, .95, .95)); put(c, e * band, (.9, .1, .1))
    put(c, c.poly([(vx - .005, S0[1]), (vx + .005, S0[1]), (vx + .001, zh), (vx - .001, zh)]) * scr * (1 - band), (.95, .95, .85))
    for x in (.165, .485): put(c, c.rect(x, .23, x + .01, .31) * scr, (.85, .85, .9))
    c.img[:] = mix(c.img, checker(c.h, c.w, 53, 45), (c.rect(.165, .285, .495, .31) * scr)[..., None])
    put(c, c.rect(.345, .24, .375, .256, .002), (.15, .35, .95)); put(c, c.rect(.350, .250, .370, .258, .002), (.05, .05, .10))
    for x in (.255, .375): put(c, c.rect(x, .115, x + .030, .150, .004), (.03, .03, .03))
    put(c, c.poly([(.265, .125), (.395, .125), (.40, .16), (.26, .16)]), (.85, .08, .08)); put(c, c.poly([(.285, .16), (.375, .16), (.36, .19), (.30, .19)]), (.62, .05, .06))
    put(c, c.poly([(.295, .165), (.365, .165), (.355, .185), (.305, .185)]), (.08, .08, .12)); put(c, c.rect(.255, .19, .405, .20), (.05, .05, .05))
    for x in (.27, .36): put(c, c.rect(x, .14, x + .03, .148), (1, .35, .22))
    c.text("CCR", .33, .133, .013, "white", .95, fnt="din")
    c.text("LAP 2/3", .135, .465, .018, "yellow", .80, fnt="din"); c.text("1ST", .545, .465, .022, "yellow", .80, fnt="din"); c.text("186", .535, .14, .028, "white", .95, fnt="din"); c.text("km/h", .535, .118, .010, "white", .8, fnt="din")
    v = 1 - .30 * (((c.X - .33) / .26) ** 2 + ((c.Z - .295) / .195) ** 2) / 2; sl = 1 - .16 * (np.arange(c.h) % 2)[:, None]
    c.img[:] *= np.where(scr[..., None] > .5, (v * sl)[..., None], 1).clip(0, 1)
    c.fill(c.frame(S0[0] - .012, S0[1] - .012, S1[0] + .012, S1[1] + .012, .004, .018), "red", .5)
    for x0, z0 in ((.07, .508), (.44, .508), (.07, .022), (.44, .022)):    # speaker grilles; the wheel hides the middle of the bottom
        pl = c.rect(x0, z0, x0 + .15, z0 + .047, .006); c.fill(pl, "graphite", .25); c.fill((((np.mod(c.X, .012) - .006) ** 2 + (np.mod(c.Z, .012) - .006) ** 2) < .0028 ** 2) * pl, "black", .02)
    c.logo(.33, .532, .13, .044, "print", mark="wide", name="Screen bezel, top"); c.done()
    c = Cv(g, "marquee", .66, .24, lambda h, w: flatc(h, w, "black", .05), key="arcade"); grad(c, c.rect(-1, -1, 9, 9), (.50, .02, .05), (.06, 0, .02), 0, .24)
    for z in (.032, .052, .182, .202): c.fill(c.rect(-1, z, 9, z + .006), "red", .62)
    c.img[:] = mix(c.img, checker(c.h, c.w, 44, 16), (c.rect(-1, .222, 9, 9) + c.rect(-1, -1, 9, .018)).clip(0, 1)[..., None])
    c.logo(.12, .12, .17, .085, "print", mark="ccr", name="Marquee, left"); c.text("TURBO RACER", .43, .128, .072, "yellow", .82, fnt="race", maxw=.42); c.text("GEAR GARAGE ARCADE", .43, .068, .020, "white", .9, fnt="din", spacing=.15, maxw=.40)
    c.done()
    c = Cv(g, "tmold", .10, .008, lambda h, w: flatc(h, w, "red", .62)); c.done()
    c = Cv(g, "coin", .045, .06, lambda h, w: flatc(h, w, "red", .45)); c.fill(c.frame(.002, .002, .043, .058, .002, .003), "white", .9); c.fill(c.rect(.0195, .012, .0255, .048, .002), "black", .02); c.done()
    c = Cv(g, "btn", .056, .056, lambda h, w: flatc(h, w, "black", .1)); c.fill(c.disc(.028, .028, .027), "lime", .62); c.fill(c.disc(.022, .036, .007), "white", 1, .6); c.text("START", .028, .024, .0075, "black", .1, fnt="din"); c.done()


def build(m):
    d = m.lod; n_ = len(PR); WC, UPW, NW = Vector((0, -.41, 1.09)), Vector((0, .5, .866)), Vector((0, -.866, .5)); DN_ = Vector((0, -.07, .22)).normalized()   # wheel centre, its up, its facing; the deck's facing
    for s in (-1, 1):                                                         # side panels with their edge trim
        u = (lambda p: ((p[1] + .50) / .90, (1.84 - p[2]) / 1.84)) if s > 0 else (lambda p: ((.40 - p[1]) / .90, (1.84 - p[2]) / 1.84))
        m.flat([(s * XO, y, z) for y, z in PR], "side", u, normal=(s, 0, 0))
        for i in range(1, n_):
            (ya, za), (yb, zb) = PR[i], PR[(i + 1) % n_]; L = math.hypot(yb - ya, zb - za); nn = (0, -(zb - za) / L, (yb - ya) / L)
            quad(m, [(s * XI, ya, za), (s * XO, ya, za), (s * XO, yb, zb), (s * XI, yb, zb)], "tmold" if i < 8 else "env_black", orient=nn, ao=i >= 8)
    for i in range(1, n_):                                                    # the front, top and back between the sides
        (ya, za), (yb, zb) = PR[i], PR[(i + 1) % n_]; L = math.hypot(yb - ya, zb - za); nn = (0, -(zb - za) / L, (yb - ya) / L)
        quad(m, [(-XI, ya, za), (XI, ya, za), (XI, yb, zb), (-XI, yb, zb)], SEG[i], orient=nn, ao=SEG[i] not in ("screen", "marquee"))
    # coin door with lit slots
    m.box((-.115, -.372, .40), (.115, -.36, .66), "env_chrome", skip="Y", regs=dict(y="kick"), uvs_for={"y": lambda ua, va: ((ua * .23 + .215) / .66, (.78 - (.40 + va * .26)) / .78)})
    if d < 2:
        for x in (-.05, .05): quad(m, [(x - .0225, -.3735, .55), (x + .0225, -.3735, .55), (x + .0225, -.3735, .61), (x - .0225, -.3735, .61)], "coin", orient=FR, ao=False)
    # steering wheel on its column
    k = m.q(12, 8, 6); ring = [tuple(WC + (X * math.sin(TAU * i / k) + UPW * math.cos(TAU * i / k)) * RW) for i in range(k)]
    m.tube(ring, .016, m.q(5, 4, 3), "env_black", closed=True, angle=70)
    cyl(m, WC - NW * .16, WC - NW * .01, .028, m.q(8, 6, 4), "env_black", caps="")
    if d < 2:
        for a_ in ((90, 270, 180) if d < 1 else (90, 270)): rod(m, tuple(WC), tuple(WC + (X * math.sin(math.radians(a_)) + UPW * math.cos(math.radians(a_))) * RW), .010, "env_alu", sides=4)
        cyl(m, WC - NW * .01, WC + NW * .012, .045, m.q(10, 8), "env_black", caps=""); disk(m, tuple(WC + NW * .012), .045, m.q(10, 8), "hub", n=tuple(NW), up=tuple(UPW))
        # shifter and start button on the deck
        cyl(m, (.21, -.40, deck_z(-.40) - .005), (.21, -.40, deck_z(-.40) + .025), .035, m.q(8, 6), "env_black", caps="b")
        cyl(m, (.21, -.40, deck_z(-.40) + .025), (.21, -.43, 1.11), .008, m.q(6, 4), "env_chrome", caps="")
        m.sphere((.21, -.432, 1.12), .024, m.q(8, 6), m.q(5, 4), "env_red")
        b0 = Vector((-.21, -.40, deck_z(-.40) - .002)); cyl(m, tuple(b0), tuple(b0 + DN_ * .010), .028, m.q(10, 8), "env_chrome", "btn", "b", up=Y, ao=False)
    # pedals
    m.box((-.22, -.64, 0), (.22, -.36, .035), "env_black", skip="z", bevel=m.q(.006, 0, 0))
    if d < 2:
        for x, w_, l_ in ((-.09, .050, .17), (.09, .035, .20)):
            with m.at(T(x, -.61, .035) @ R(28, 'X')): m.box((-w_, 0, 0), (w_, l_, .014), "env_black", skip="z", regs=dict(Z="pedal"))
    m.col_box((-XO, -.36, 0), (XO, .40, 1.84)); m.col_box((-XO, -.50, .78), (XO, -.36, 1.0)); m.col_box((-.22, -.64, 0), (.22, -.36, .12))
