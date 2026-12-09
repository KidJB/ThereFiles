"""CCR-069 Neon Pit Jukebox: an arched walnut and chrome jukebox in CCR colours: red and blue neon tubes glowing round the arch, a lit window of race-day
hits round a spinning CCR record, glowing amber bubble tubes at the corners, a lit selector strip and a chrome speaker grille with the CCR logo."""
from items.common import *

PLACE = "floor"
SHOT = dict(az=-22, el=8)
CLOSE = (-8, 4, .42, (0, -.30, 1.15))
LAYOUT = dict(tex=[tex("Jukebox", (256, 256), reg=dict(front=(0, 0, 160, 256), side=(160, 0, 256, 128), env_chrome=(160, 130, 256, 138), env_black=(160, 140, 256, 148), redpaint=(160, 150, 256, 158))),
                   tex("JukeboxGlow", (128, 128), "glow", reg=dict(window=(0, 0, 128, 96), buttons=(0, 98, 100, 114), neonR=(0, 116, 32, 124), neonB=(34, 116, 66, 124), bubble=(102, 98, 128, 128)))])
HW, ZA, D2 = .45, 1.10, .30                                                    # half width, arch spring height, half depth
WR, WZ = .33, .86                                                              # window arch radius, window bottom
HITS = ["TURBO LOVE", "PIT STOP", "REDLINE", "LAST LAP", "NITRO NIGHTS", "CHECKERED"]


def arch(R, z0, n):
    return [(R, z0)] + [(R * math.cos(math.pi * k / n), ZA + R * math.sin(math.pi * k / n)) for k in range(n + 1)] + [(-R, z0)]


def paint(A):
    a, g = A
    fill_std(A[:1], dict(env_chrome=("env", "chrome"), env_black=("env", "black", 1, .30), redpaint=("painted", "red", .46, .06, .01)))
    c = Cv(a, "side", .60, 1.55, lambda h, w: flatc(h, w, "walnut", .45)); n = fbm(c.h, c.w, (40, 3), 5, 3); c.img[:] = np.clip(c.img * (.8 + .35 * n[..., None]), 0, 1); c.done()
    c = Cv(a, "front", 2 * HW, ZA + HW, lambda h, w: painted(h, w, "red", .42, .08, .01), key="jukebox")
    c.fill(c.rect(.06, .08, 2 * HW - .06, .62, .03), "black", .05)
    for k in range(14): c.fill(c.rect(.07, .10 + k * .036, 2 * HW - .07, .10 + k * .036 + .014, .006), "chrome", .72)
    c.fill(c.rect(HW - .20, .24, HW + .20, .48, .02), "black", .08); c.logo(HW, .36, .34, .20, "print", mark="stack", name="Grille")
    c.fill(c.rect(.05, .65, 2 * HW - .05, .84, .015), "chrome", .70); c.fill(c.rect(.07, .025, 2 * HW - .07, .055, .01), "chrome", .7)
    c.text("CCR GEAR GARAGE", HW, .040, .020, "black", .1, fnt="race", spacing=.2, maxw=.6); c.done()
    # the lit window: race-day hits round a CCR record
    c = Cv(g, "window", 2 * WR, (ZA - WZ) + WR, None); c.img[:] = np.array([.03, .04, .14], np.float32)
    cx, cz = WR, .22; c.fill(c.disc(cx, cz, .13), "black", .05)
    for r in (.06, .085, .11): c.fill(c.ring(cx, cz, r, .003), "smoke", .3)
    c.fill(c.disc(cx, cz, .045), "red", .5); c.text("CCR", cx, cz, .028, "white", .98, fnt="race")
    for i, s in enumerate(HITS):
        x = .105 if i % 2 == 0 else 2 * WR - .105; z = .30 - (i // 2) * .095
        c.fill(c.rect(x - .068, z - .028, x + .068, z + .028, .006), "white", .95); c.text(s, x, z + .006, .018, "red", .5, fnt="race", maxw=.125); c.text(f"CCR {i + 1:02d}", x, z - .016, .010, "black", .1, fnt="din", spacing=.2)
    c.fill(c.ring(cx, cz, .150, .008), "amber", .8); c.done()
    c = Cv(g, "buttons", .78, .10, None); c.img[:] = np.array([.10, .06, .02], np.float32)
    for k in range(10): c.fill(c.rect(.04 + k * .072, .020, .04 + k * .072 + .055, .060, .008), "white" if k % 2 else "amber", .95); c.text("ABCDEFGHJK"[k], .0675 + k * .072, .040, .022, "black", .1, fnt="race")
    c.text("SELECT  YOUR  RACE  SONG", .39, .082, .014, "amber", .85, fnt="din", spacing=.3); c.done()
    for reg, col in (("neonR", (1.0, .16, .12)), ("neonB", (.25, .55, 1.0))):
        h, w = g.dim(reg); g.put(reg, np.ones((h, w, 3), np.float32) * np.array(col, np.float32))
    h, w = g.dim("bubble"); yy, xx = np.mgrid[0:h, 0:w]; b = np.zeros((h, w), np.float32); rng = np.random.default_rng(3)
    for _ in range(14): b = np.maximum(b, (np.hypot(xx - rng.uniform(0, w), yy - rng.uniform(0, h)) < 2.2).astype(np.float32))
    g.put("bubble", np.clip(np.array([1.0, .62, .12], np.float32) * (.85 + .3 * b[..., None]), 0, 1))


def build(m):
    d = m.lod; n = m.q(12, 7, 5)
    m.box((-HW - .02, -D2 - .02, 0), (HW + .02, D2 + .02, .06), "env_chrome", skip="z")
    with m.at(T(0, 0, .06)):
        m.prism(arch(HW, 0, n), -D2, D2, "front", side_reg="side", back_reg="side", angle=40)
    m.prism(arch(WR, WZ, n), -D2 - .006, -D2, "window", side_reg="env_chrome", back=False, angle=40)
    quad(m, [(-.39, -D2 - .004, .76), (.39, -D2 - .004, .76), (.39, -D2 - .004, .86), (-.39, -D2 - .004, .86)], "buttons", orient=FR, ao=False)
    # neon round the arch: red near the edge, blue round the window
    for R, z0, reg in ((HW - .03, .10, "neonR"), (WR + .04, .86, "neonB")):
        if d == 2 and reg == "neonB": continue
        m.tube([(-x, -D2 - .02, z + .06 if reg == "neonR" else z) for x, z in arch(R, z0, n)], .018, m.q(4, 3, 3), reg, caps=False, ao=False, angle=70)
    for s in (-1, 1):                                                          # bubble tubes up the front corners
        cyl(m, (s * (HW - .03), -D2 - .03, .12), (s * (HW - .03), -D2 - .03, 1.04), .028, m.q(8, 5, 4), "bubble", "env_chrome", "ab", ao=False)
    if d < 2: m.box((-.10, -D2 - .03, ZA + HW + .06 - .02), (.10, -D2 + .02, ZA + HW + .06 + .06), "redpaint", bevel=m.q(.008, 0), skip="z")
    m.col_box((-HW - .02, -D2 - .04, 0), (HW + .02, D2 + .02, ZA + .06)); m.col_box((-HW * .7, -D2, ZA + .06), (HW * .7, D2, ZA + HW + .06))
