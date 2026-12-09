"""CCR-053 Tripod LED Work Light: a red telescoping tripod stand with a CCR GEAR GARAGE T-bar carrying two red LED flood lights, their panels glowing
warm white with a soft bloom, a CCR sticker up the pole and the power cord coiled on the floor."""
from items.common import *

PLACE = "floor"
SHOT = dict(az=-26, el=8)
CLOSE = (-10, 4, .42, (0, -.06, 1.55))
LAYOUT = dict(tex=[tex("WorkLight", (256, 128), reg=dict(headback=(0, 0, 96, 80), bar=(0, 82, 256, 98), sticker=(98, 0, 130, 80), redpaint=(132, 0, 256, 10), env_black=(132, 12, 256, 22),
                                                        env_chrome=(132, 24, 256, 34), rubber=(132, 36, 256, 46), cord=(132, 48, 256, 58), finned=(132, 60, 256, 80))),
                   tex("WorkLightLED", (64, 64), "glow", reg=dict(lens=(0, 0, 64, 64))),
                   tex("WorkLightBloom", (64, 64), "halo", reg=dict(bloom=(0, 0, 64, 64)))])
HUB, PT, BARZ = .56, 1.46, 1.72                                                # leg hub height, outer pole top, T-bar height
HX, HZ, HW_, HH, HD = .195, 1.58, .26, .19, .07                                 # light heads: place, size


def paint(A):
    a, g, hl = A
    fill_std(A[:1], dict(redpaint=("painted", "red", .46, .06, .01), env_black=("env", "black", 1, .30), env_chrome=("env", "chrome"), rubber=("rubber", .14), cord=("plastic", "black", .14)))
    c = Cv(a, "headback", HW_, HH, lambda h, w: painted(h, w, "red", .44, .06, .01), key="worklight")
    for i in range(9): x = .025 + i * .026; c.fill(c.rect(x - .006, .02, x + .006, HH - .02, .003), "black", .2)
    c.logo(HW_ / 2, HH / 2, .12, .07, "print", mark="ccr", name="Head back"); c.done()
    c = Cv(a, "finned", .30, .05, lambda h, w: painted(h, w, "black", .18, .04, .01))
    for i in range(14): c.fill(c.rect(.01 + i * .021, -1, .01 + i * .021 + .008, 9), "graphite", .4)
    c.done()
    c = Cv(a, "bar", .60, .04, lambda h, w: painted(h, w, "black", .16, .04, .01)); c.text("CCR GEAR GARAGE", .30, .020, .022, "white", .92, fnt="race", spacing=.12, maxw=.50); c.done()
    c = Cv(a, "sticker", math.pi * .022, .25, lambda h, w: painted(h, w, "red", .46, .05, .01)); c.fill(c.rect(-1, .01, 9, .24), "white", .9)
    c.text("CCR", c.W / 2, .125, .040, "red", .46, fnt="race", spacing=.05, rot=90, maxw=.20); c.done()
    c = Cv(g, "lens", HW_ - .02, HH - .02, None); c.img[:] = np.array([.08, .07, .05], np.float32)
    for i in range(6):
        for j in range(4):
            x, z = .025 + i * .038, .030 + j * .040; r = np.hypot(c.X - x, c.Z - z)
            c.img[:] = np.maximum(c.img, (np.clip(1.15 - r / .019, 0, 1)[..., None] * np.array([1.0, .95, .80], np.float32)))
    c.fill(c.rect(-1, -1, 9, .010), "black", .05); c.done()
    h, w = hl.dim("bloom"); yy, xx = np.mgrid[0:h, 0:w]; u, v = (xx + .5) / w * 2 - 1, (yy + .5) / h * 2 - 1
    al = np.clip(1 - np.hypot(u * 1.0, v * 1.25), 0, 1) ** 2 * .65
    hl.put("bloom", np.concatenate([np.ones((h, w, 3), np.float32) * np.array([1.0, .92, .72], np.float32), al[..., None].astype(np.float32)], -1))


def head(m, x):
    d = m.lod
    with m.at(T(x, -.03, HZ) @ R(-14, 'X')):
        m.box((-HW_ / 2, -HD / 2, -HH / 2), (HW_ / 2, HD / 2, HH / 2), "redpaint", regs=dict(Y="headback", Z="finned"), bevel=m.q(.008, 0, 0), skip="y")
        m.box((-HW_ / 2, -HD / 2 - .012, -HH / 2), (HW_ / 2, -HD / 2, HH / 2), "env_black", skip="Y")                     # bezel
        quad(m, [(-HW_ / 2 + .010, -HD / 2 - .0125, -HH / 2 + .010), (HW_ / 2 - .010, -HD / 2 - .0125, -HH / 2 + .010), (HW_ / 2 - .010, -HD / 2 - .0125, HH / 2 - .010),
                 (-HW_ / 2 + .010, -HD / 2 - .0125, HH / 2 - .010)], "lens", orient=FR, ao=False)
        if d < 2:
            quad(m, [(-.22, -HD / 2 - .030, -.18), (.22, -HD / 2 - .030, -.18), (.22, -HD / 2 - .030, .18), (-.22, -HD / 2 - .030, .18)], "bloom", orient=FR, ao=False)
            rod(m, (-.08, 0, HH / 2), (-.08, 0, HH / 2 + .04), .007, "env_black", sides=4); rod(m, (.08, 0, HH / 2), (.08, 0, HH / 2 + .04), .007, "env_black", sides=4)
            rod(m, (-.08, 0, HH / 2 + .04), (.08, 0, HH / 2 + .04), .008, "env_black", sides=4)
    for s in (-1, 1): rod(m, (x + s * (HW_ / 2 + .010), -.03, BARZ - .010), (x + s * (HW_ / 2 + .010), -.03, HZ), .008, "env_black", sides=4)       # the yoke


def build(m):
    d = m.lod; legs = []
    for k in range(3):                                                         # tripod: legs and braces
        q = math.radians(90 + 120 * k); foot = (.42 * math.cos(q), .42 * math.sin(q), .02); legs.append(foot)
        rod(m, (0, 0, HUB), foot, .012, "env_black", sides=4)
        if d < 2: rod(m, (0, 0, .30), (.21 * math.cos(q), .21 * math.sin(q), HUB / 2 + .01), .008, "env_black", sides=4)
        cyl(m, (foot[0], foot[1], 0), (foot[0], foot[1], .035), .020, m.q(6, 4, 4), "rubber", "rubber", "b")
    cyl(m, (0, 0, .28), (0, 0, PT), .022, m.q(8, 6, 4), "redpaint", "env_black", "b")
    if d < 2: wrap(m, [(.0225, 1.40), (.0225, 1.15)], 8, "sticker", per=4, turn=-45, angle=60)
    cyl(m, (0, 0, PT), (0, 0, BARZ), .015, m.q(8, 6, 4), "env_chrome", None, "")
    if d < 2:
        cyl(m, (0, 0, HUB - .03), (0, 0, HUB + .05), .034, m.q(8, 6), "env_black", "env_black", "ab")
        cyl(m, (0, 0, PT - .02), (0, 0, PT + .03), .030, m.q(8, 6), "env_black", "env_black", "ab"); rod(m, (0, -.03, PT + .005), (0, -.08, PT + .005), .008, "env_black", sides=4)
    m.box((-.345, -.05, BARZ - .010), (.345, -.010, BARZ + .030), "env_black", regs=dict(y="bar"))
    for x in (-HX, HX): head(m, x)
    # power cord down the pole and coiled on the floor
    if d < 2:
        n = m.q(14, 8); cx, cy = .22, -.30
        path = [(0, .025, 1.20), (0, .03, .60), (.05, .03, .30), (.12, -.05, .015)] + [(cx + .10 * math.cos(TAU * 1.3 * i / n + 2.4), cy + .08 * math.sin(TAU * 1.3 * i / n + 2.4), .012) for i in range(n + 1)]
        m.tube(path, .008, 4, "cord", caps=False, angle=70)
    m.col_box((-.42, -.42, 0), (.42, .42, HUB)); m.col_box((-.32, -.14, 1.46), (.32, .08, 1.78))
