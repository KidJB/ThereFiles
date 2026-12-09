"""CCR-039 Coilover Floor Lamp: a floor lamp made from race parts. A drilled brake rotor with a red CCR caliper for the base, a coilover shock
with a red spring for the stem, and a glowing drum shade printed with the CCR Gear Garage logo and checkered bands."""
from items.common import *

PLACE = "floor"
SHOT = dict(az=-28, el=10)
CLOSE = (-16, 8, .42, (0, -.05, .35))
LAYOUT = dict(tex=[tex("CoilLamp", (256, 128), reg=dict(rotor=(0, 0, 128, 128), caliper=(130, 0, 194, 32), env_chrome=(130, 34, 256, 44), env_red=(130, 46, 256, 56),
                                                       env_alu=(130, 58, 256, 68), env_black=(130, 70, 256, 80), env_steel=(130, 82, 256, 92))),
                   tex("CoilLampGlow", (256, 128), "glow", reg=dict(shade=(0, 0, 256, 96), shadein=(0, 98, 128, 128), bulb=(130, 98, 256, 128)))])
RR, ZR = .20, .03                                                             # brake rotor radius and thickness
ZS0, ZS1, RS = .27, .86, .052                                                 # spring: bottom, top, coil radius
RL, ZL0, ZL1 = .22, 1.30, 1.58                                                # shade radius, bottom, top


def paint(A):
    a, g = A
    fill_std(A, dict(env_chrome=("env", "chrome"), env_red=("env", "red", .95), env_alu=("env", "chrome", .8, .44), env_black=("env", "black", 1, .32), env_steel=("brushed", "steel", .5)))
    c = Cv(a, "rotor", 2 * RR, 2 * RR, lambda h, w: brushed(h, w, "steel", .56), key="coilamp"); o = RR; r = np.hypot(c.X - o, c.Z - o); an = np.arctan2(c.Z - o, c.X - o)
    for k in range(3):                                                        # drilled holes in three rings, curved slots between
        rr_ = .125 + .022 * k
        for i in range(18): q = TAU * (i + .5 * k) / 18; c.dark(c.disc(o + rr_ * math.cos(q), o + rr_ * math.sin(q), .0055), .25)
    for i in range(6): q = TAU * i / 6; c.dark(c.line([(o + .11 * math.cos(q + .1 * s), o + .11 * math.sin(q + .1 * s)) for s in range(5)], .004), .5)
    c.fill(c.disc(o, o, .088), "steel", .40); c.dark(c.ring(o, o, .195, .006), .7); c.done()
    c = Cv(a, "caliper", .11, .06, lambda h, w: painted(h, w, "red", .46, .08, .01)); c.text("CCR", .055, .030, .030, "white", .92, fnt="race", spacing=.05); c.done()
    # the shade: warm glow, brighter in the middle, checkered bands, the logo printed on (it shows dark where the ink is)
    c = Cv(g, "shade", math.pi * RL, ZL1 - ZL0, None); t = np.abs(c.Z / c.H - .5) * 2; warm = np.array([1.0, .80, .52], np.float32)
    c.img[:] = np.clip(warm * (1.02 - .22 * t[..., None] ** 2), 0, 1)
    for z0 in (0, c.H - .026):
        chk = (((c.X / .013).astype(int) + ((c.Z - z0) / .013).astype(int)) % 2 == 0) & (c.Z >= z0) & (c.Z < z0 + .026)
        c.dark(chk.astype(np.float32), .08)
    c.logo(c.W / 2, c.H / 2 + .006, .30, .16, "print", mark="stack", name="Lamp shade"); c.done()
    c = Cv(g, "shadein", .2, .1, None); c.img[:] = np.array([1.0, .86, .62], np.float32); c.done()
    c = Cv(g, "bulb", .2, .1, None); r = np.hypot(c.X - .1, (c.Z - .05) * 2)[..., None] / .1; c.img[:] = np.clip(np.array([1.0, .95, .84], np.float32) * (1.1 - .3 * r), 0, 1); c.done()


def build(m):
    d = m.lod
    # brake rotor base with its hat, studs and caliper
    cyl(m, (0, 0, 0), (0, 0, ZR), RR, m.q(20, 12, 8), "env_steel", "rotor", "b", up=(0, 1, 0))
    cyl(m, (0, 0, ZR), (0, 0, .075), .085, m.q(16, 10, 6), "env_alu", "env_alu", "b")
    if d == 0:
        for i in range(5): q = TAU * i / 5; cyl(m, (.05 * math.sin(q), -.05 * math.cos(q), .075), (.05 * math.sin(q), -.05 * math.cos(q), .095), .008, 4, "env_chrome", "env_chrome", "b")
    with m.at(R(-40, 'Z')): m.box((-.045, -RR - .035, 0), (.045, -RR + .075, .072), "env_red", regs=dict(y="caliper"), bevel=m.q(.006, 0, 0), skip="z")
    # the coilover: body, shaft, spring perches, spring, top mount
    if d < 2:
        cyl(m, (0, 0, .075), (0, 0, .52), .030, m.q(10, 6), "env_black", caps="")
        cyl(m, (0, 0, .52), (0, 0, .90), .014, m.q(8, 6), "env_chrome", caps="")
        for z in (ZS0 - .02, ZS1): cyl(m, (0, 0, z), (0, 0, z + .02), .066, m.q(12, 8), "env_alu", "env_alu", "ab")
        k = m.q(8, 5); turns = 6
        path = [(RS * math.sin(TAU * turns * i / (turns * k)), -RS * math.cos(TAU * turns * i / (turns * k)), ZS0 + .011 + (ZS1 - ZS0 - .022) * i / (turns * k)) for i in range(turns * k + 1)]
        m.tube(path, .011, m.q(4, 3), "env_red", caps=False, angle=60)
    else:
        cyl(m, (0, 0, .075), (0, 0, .90), .030, 4, "env_black", caps="")
        cyl(m, (0, 0, ZS0), (0, 0, ZS1), RS + .01, 8, "env_red", caps="")
    cyl(m, (0, 0, .90), (0, 0, .95), .045, m.q(10, 8, 6), "env_alu", "env_alu", "b")
    rod(m, (0, 0, .95), (0, 0, ZL0 + .14), .012, "env_chrome", sides=4)
    # the glowing shade
    sg = m.q(16, 12, 8)
    wrap(m, [(RL, ZL1), (RL, ZL0)], sg, "shade", per=sg // 2, turn=-90, angle=60, ao=False)
    if d == 0:
        wrap(m, [(RL - .003, ZL0), (RL - .003, ZL1)], sg, "shadein", per=sg, orient=("to", (0, 0, (ZL0 + ZL1) / 2)), angle=60, ao=False)
        for z in (ZL0 - .004, ZL1 - .008): cyl(m, (0, 0, z), (0, 0, z + .012), RL + .003, sg, "env_chrome", caps="")
    for n_, z in ((DN, ZL0 + .14), (UP, ZL0 + .145)): disk(m, (0, 0, z), RL - .01, m.q(14, 10, 6), "bulb", n=n_, ao=False)
    m.col_box((-RR, -RR - .04, 0), (RR + .04, RR, .10)); m.col_box((-.07, -.07, .10), (.07, .07, ZL0)); m.col_box((-RL, -RL, ZL0), (RL, RL, ZL1))
