"""CCR-015 Formula Steering Wheel Display: a carbon single-seater wheel with a lit dash screen, shift lights, rotary switches, paddles and grips, on a desk stand."""
from items.common import *

PLACE = "table"
SHOT = dict(az=-24, el=14)
CLOSE = (-14, 18, .48, (0, -.06, .35))
LAYOUT = dict(tex=[
    tex("RaceWheel", (256, 256), reg=dict(face=(0, 0, 256, 150), back=(0, 152, 128, 226), grip=(130, 152, 256, 190), knob=(130, 192, 160, 222), btn=(162, 192, 192, 222), paddle=(194, 192, 256, 224),
                                          plaque=(0, 228, 128, 256), carbon=(130, 226, 192, 256), env_alu=(194, 226, 256, 240), env_black=(194, 242, 256, 256))),
    tex("RaceWheelGlow", (128, 64), "glow", reg=dict(screen=(0, 0, 128, 46), leds=(0, 48, 128, 64)))])
HALF = [(0, .100), (.085, .100), (.110, .094), (.128, .110), (.160, .112), (.182, .090), (.188, .030), (.184, -.040), (.170, -.090), (.148, -.108), (.125, -.100), (.112, -.070), (.080, -.080), (0, -.084)]
OUT = HALF + [(-x, z) for x, z in HALF[-2:0:-1]]                              # the whole plate, clockwise from the top
X0, Z0, WF, HF = -.188, -.108, .376, .220                                    # the face picture covers this
C, TILT, Y0, Y1 = (0, -.010, .330), -20, -.012, .012                         # wheel centre, lean back, front and back of the plate
KNOBS = [(-.090, -.030, .013, "BB"), (.090, -.030, .013, "MAP"), (-.048, -.060, .010, "DIFF"), (.048, -.060, .010, "TC")]
BTNS = [(-.088, .050, "PIT", "red"), (-.088, .016, "RADIO", "blue"), (.088, .050, "BOOST", "yellow"), (.088, .016, "OK", "lime")]
SCR, LED = (-.054, .006, .054, .068), (-.076, .078, .076, .094)


def paint(A):
    a, g_ = A
    fill_std(A, dict(env_alu=("env", "alu", .9, .58), env_black=("env", "black", 1, .36), carbon=("carbon", 16)))
    P = lambda x, z: (x - X0, z - Z0)
    c = Cv(a, "face", WF, HF, lambda h, w: carbon(h, w, 40), key="racewheel")
    c.dark(c.poly([P(x * .93, z * .90 + .004) for x, z in OUT]), .8, .0)
    c.fill(c.rect(*P(SCR[0] - .006, SCR[1] - .006), *P(SCR[2] + .006, SCR[3] + .006), .008), "black", .06); c.fill(c.frame(*P(SCR[0] - .006, SCR[1] - .006), *P(SCR[2] + .006, SCR[3] + .006), .002, .008), "alu", .6)
    c.fill(c.rect(*P(LED[0] - .004, LED[1] - .003), *P(LED[2] + .004, LED[3] + .003), .005), "black", .05)
    for x, z, t, rp in BTNS:
        c.fill(c.disc(*P(x, z), .0135), rp, .55); c.fill(c.disc(*P(x, z), .0100), "black", .1); c.text(t, *P(x, z - .022), .0062, "white", .92, fnt="din", maxw=.034)
    for x, z, r, t in KNOBS:
        c.fill(c.disc(*P(x, z), r + .005), "black", .12)
        for k in range(8): an = math.radians(-120 + 240 * k / 7); c.fill(c.line([P(x + (r + .0055) * math.sin(an), z + (r + .0055) * math.cos(an)), P(x + (r + .0085) * math.sin(an), z + (r + .0085) * math.cos(an))], .0012), "white", .85)
        c.text(t, *P(x, z - r - .015), .0060, "white", .92, fnt="din")
    c.logo(*P(0, -.054), .064, .036, "print", mark="stack", name="Wheel face, bottom centre")
    c.fill(c.rect(*P(-.010, .096), *P(.010, .100)), "red", .5)
    for x, z in ((-.058, .084), (.058, .084), (-.150, -.020), (.150, -.020)): c.bolt(*P(x, z), .0035, "allen", "steel", .6)
    c.done()
    c = Cv(a, "back", WF, HF, lambda h, w: carbon(h, w, 30), key="racewheel"); c.logo(WF / 2, .150, .120, .055, "decal", "white", .92, mark="ccr", name="Back of the wheel")
    c.text("GEAR GARAGE  No. 015", WF / 2, .056, .010, "white", .7, fnt="din", spacing=.1); c.done()
    c = Cv(a, "grip", .22, .15, lambda h, w: fabric(h, w, "black", .40, 70)); c.stitch([(0, .075), (.22, .075)], .006, .0016, "red", .55); c.stitch([(0, .002), (.22, .002)], .006, .0016, "red", .55); c.done()
    c = Cv(a, "knob", .030, .030, lambda h, w: brushed(h, w, "alu", .58)); o = .015; q = np.arctan2(c.X - o, c.Z - o); c.img[:] = np.clip(c.img * (.85 + .25 * np.cos(q * 18))[..., None], 0, 1); c.fill(c.disc(o, o, .010), "alu", .70); c.fill(c.line([(o, o), (o, o + .013)], .0028), "white", .95); c.done()
    c = Cv(a, "btn", .030, .030, lambda h, w: flatc(h, w, "black", .32)); c.up(c.disc(.015, .015, .012), "black", .46, .004); c.fill(c.disc(.011, .019, .003), "white", .9, .5); c.done()
    c = Cv(a, "paddle", .10, .06, lambda h, w: carbon(h, w, 16)); c.fill(c.rect(.07, -1, 1, 1), "red", .5); c.fill(c.rect(.064, -1, .068, 1), "white", .9); c.done()
    c = Cv(a, "plaque", .200, .023, lambda h, w: brushed(h, w, "gold", .60), key="racewheel"); c.logo(.050, .0115, .080, .018, "engrave", mark="wide", name="Plaque on the stand"); c.text("FORMULA WHEEL  No. 015", .140, .0115, .0072, "black", .1, "engrave", fnt="din", maxw=.10); c.done()
    # the dash screen and the shift lights (lit)
    c = Cv(g_, "screen", SCR[2] - SCR[0], SCR[3] - SCR[1], lambda h, w: ramp("smoke", .14 + .06 * grid(h, w)[1]), key="racewheel"); W, H = c.W, c.H
    c.fill(c.rect(0, H - .012, W, H), "black", .0); c.logo(.016, H - .006, .024, .010, "print", mark="ccr", name="Dash screen, top left"); c.text("LAP 12/20", W - .022, H - .006, .0050, "white", .92, fnt="din")
    c.fill(c.rect(.036, .010, .072, .052, .003), "black", .02); c.text("4", W / 2, .031, .034, "amber", .80, fnt="din")
    c.text("287", .018, .036, .011, "white", .95, fnt="din"); c.text("km/h", .018, .022, .0045, "white", .7, fnt="din")
    c.text("-0.214", W - .018, .036, .0085, "lime", .62, fnt="din"); c.text("DELTA", W - .018, .022, .0045, "white", .7, fnt="din")
    c.fill(c.rect(.004, .004, W - .004, .009), "black", .1); c.fill(c.rect(.004, .004, .004 + (W - .008) * .78, .009), "lime", .55); c.done()
    c = Cv(g_, "leds", LED[2] - LED[0], LED[3] - LED[1], lambda h, w: flatc(h, w, "black", .02)); n = 15
    for i in range(n):
        x = (i + .5) * c.W / n; rp = "lime" if i < 5 else "red" if i < 10 else "blue"; lit = i < 13; c.fill(c.disc(x, c.H / 2, .0055), rp, .30); c.fill(c.disc(x, c.H / 2, .0042), rp, .72 if lit else .30)
        if lit: c.fill(c.disc(x - .0012, c.H / 2 + .0012, .0014), "white", 1.0, .8)
    c.done()


def build(m):
    d = m.lod; UV = lambda x, z: ((x - X0) / WF, (Z0 + HF - z) / HF); M_ = T(*C) @ R(TILT, 'X')
    with m.at(M_):
        out = OUT if d < 1 else [OUT[i] for i in range(0, len(OUT), 2)]
        slab(m, out, Y0, Y1, "face", "env_black", UV, back="back", angle=35)
        quad(m, [(SCR[0], Y0 - .0015, SCR[1]), (SCR[2], Y0 - .0015, SCR[1]), (SCR[2], Y0 - .0015, SCR[3]), (SCR[0], Y0 - .0015, SCR[3])], "screen", orient=FR, ao=False)
        if d < 2: quad(m, [(LED[0], Y0 - .0025, LED[1]), (LED[2], Y0 - .0025, LED[1]), (LED[2], Y0 - .0025, LED[3]), (LED[0], Y0 - .0025, LED[3])], "leds", orient=FR, ao=False)
        for s in (-1, 1):                                                    # the grips
            path = [(s * .150, 0, .094), (s * .166, 0, .040), (s * .169, 0, -.020), (s * .160, 0, -.075), (s * .142, 0, -.100)] if d < 1 else [(s * .152, 0, .090), (s * .168, 0, -.010), (s * .142, 0, -.098)]
            m.tube(path, .0235, m.q(8, 6, 4), "grip", caps=True, angle=70)
        if d < 2:
            for x, z, r, t in KNOBS: cyl(m, (x, Y0, z), (x, Y0 - .011, z), r, m.q(8, 6), "env_alu", "knob", "b", up=Z)
            for x, z, t, rp in BTNS: cyl(m, (x, Y0, z), (x, Y0 - .005, z), .0095, 6, "env_black", "btn", "b", up=Z)
            for s in (-1, 1):                                                # paddles behind, and the quick-release hub
                pp = [(s * .050, .040), (s * .135, .052), (s * .150, .012), (s * .140, -.022), (s * .050, -.012)]; slab(m, pp, Y1 + .004, Y1 + .010, "paddle", "env_black", lambda x, z: ((abs(x) - .05) / .10, (.052 - z) / .074), back="paddle")
        cyl(m, (0, Y1, 0), (0, Y1 + .040, 0), .028, m.q(12, 8, 6), "env_alu", caps="b")
        if d < 1: cyl(m, (0, Y1 + .010, 0), (0, Y1 + .022, 0), .034, 6, "env_black", caps="ab", flat=True)
    hub = M_ @ Vector((0, Y1 + .040, 0))
    # desk stand: lacquered base with a carbon inlay and a gold plaque, a column up to the hub
    m.box((-.150, -.110, 0), (.150, .110, .035), "env_black", bevel=m.q(.006, .004, 0))
    if d < 2:
        quad(m, [(-.120, -.080, .0352), (.120, -.080, .0352), (.120, .080, .0352), (-.120, .080, .0352)], "carbon", orient=UP)
        m.box((-.100, -.116, .007), (.100, -.109, .030), "env_alu", regs=dict(y="plaque"), skip="Y")
    rod(m, (0, .060, .035), (hub.x, hub.y + .010, hub.z - .012), .022, "env_black", m.q(6, 6, 4), caps=False)
    if d < 2: m.box((-.030, hub.y - .004, hub.z - .040), (.030, hub.y + .034, hub.z + .020), "env_black", bevel=m.q(.004, 0))
    m.col_box((-.15, -.116, 0), (.15, .11, .035)); m.col_box((-.03, .02, .035), (.03, .10, .33))
    m.col_pts([M_ @ Vector((x, y, z)) for x in (-.19, .19) for y in (-.024, .03) for z in (-.11, .113)])
