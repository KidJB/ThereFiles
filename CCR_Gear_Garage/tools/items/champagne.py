"""CCR-077 Winners Champagne Bucket: a chrome ice bucket on a chrome floor stand, packed with ice and two bottles of CCR PODIUM BRUT in gold foil, a gold
CCR plate on the bucket, and a side tray holding two filled flutes for the winner's toast."""
from items.common import *

PLACE = "floor"
SHOT = dict(az=-24, el=14)
CLOSE = (-14, 18, .42, (.05, -.05, 1.00))
LAYOUT = dict(tex=[tex("Champagne", (256, 128), reg=dict(bottle=(0, 0, 40, 112), ice=(42, 0, 106, 64), plate=(42, 66, 106, 98), basetop=(108, 30, 172, 94), env_chrome=(108, 0, 256, 8),
                                                        env_gold=(108, 10, 256, 18), env_black=(108, 20, 256, 28), champ=(174, 30, 256, 38), stemglass=(174, 40, 256, 48), bucket=(174, 50, 256, 58)))])
BZ0, BZ1 = .72, 1.00                                                           # bucket bottom and rim
BOT = [(.012, .40), (.016, .395), (.016, .33), (.020, .30), (.045, .22), (.046, .03), (.040, 0)]


def bottle(d):
    return BOT if d == 0 else [BOT[i] for i in (0, 2, 4, 6)]


def plen(P):
    return sum(math.hypot(b[0] - a[0], b[1] - a[1]) for a, b in zip(P, P[1:]))


def paint(A):
    a = A[0]
    fill_std(A, dict(env_chrome=("env", "chrome"), env_gold=("env", "gold", .75, .64), env_black=("env", "black", 1, .30), champ=("env", "amber", .8, .70), stemglass=("env", "glass"), bucket=("env", "chrome", .55, .74)))
    H = plen(BOT); W = math.pi * .046
    def v(z):                                                                  # canvas height of a point on the bottle at height z
        L = 0
        for (r0, z0), (r1, z1) in zip(BOT, BOT[1:]):
            if z1 <= z: return H - (L + math.hypot(r1 - r0, z1 - z0) * (z0 - z) / max(z0 - z1, 1e-6))
            L += math.hypot(r1 - r0, z1 - z0)
        return 0
    c = Cv(a, "bottle", W, H, lambda h, w: env(h, w, [(2, 14, 6), (6, 40, 18), (20, 80, 40), (120, 170, 130), (230, 245, 235)], 1, .30), key="champagne")
    c.fill(c.rect(-1, v(.30), 9, 9), "gold", .70); c.fill(c.rect(-1, v(.305), 9, v(.315)), "red", .46)
    c.fill(c.rect(.006, v(.06), W - .006, v(.17), .004), "white", .92); c.fill(c.rect(.006, v(.145), W - .006, v(.17)), "red", .46)
    c.text("CCR", W / 2, (v(.17) + v(.145)) / 2, .018, "white", .95, fnt="race"); c.text("PODIUM", W / 2, v(.12), .016, "black", .08, fnt="race", maxw=W - .02)
    c.text("BRUT", W / 2, v(.093), .012, "red", .46, fnt="din", spacing=.2); c.text("2027", W / 2, v(.072), .009, "black", .2, fnt="din", spacing=.2); c.done()
    c = Cv(a, "ice", .32, .32, lambda h, w: flatc(h, w, "white", .86)); n = fbm(c.h, c.w, 10, 21, 3); c.img[:] = np.clip(c.img * (.75 + .4 * n[..., None]) * np.array([.92, .97, 1.05]), 0, 1)
    for k in range(18):
        q, r = TAU * k / 18, .06 + .07 * ((k * 7) % 5) / 4; c.down(c.rect(.16 + r * math.cos(q) - .018, .16 + r * math.sin(q) - .018, .16 + r * math.cos(q) + .018, .16 + r * math.sin(q) + .018, .006), .82, .004)
    c.done()
    c = Cv(a, "plate", .12, .06, lambda h, w: env(h, w, "gold", .75, .64)); c.fill(c.frame(.004, .004, .116, .056, .003, .006), "bronze", .4)
    c.text("CCR", .06, .036, .024, "black", .1, fnt="race"); c.text("WINNER", .06, .014, .010, "black", .15, fnt="din", spacing=.3); c.done()
    c = Cv(a, "basetop", .44, .44, lambda h, w: env(h, w, "chrome")); c.fill(c.ring(.22, .22, .18, .006), "black", .2)
    for i, ch in enumerate("CCR PODIUM  CCR PODIUM  "):
        q = math.pi / 2 - TAU * i / 24; c.text(ch, .22 + .145 * math.cos(q), .22 + .145 * math.sin(q), .026, "black", .12, fnt="race", rot=math.degrees(q) - 90)
    c.done()


def build(m):
    d = m.lod
    cyl(m, (0, 0, 0), (0, 0, .03), .22, m.q(18, 12, 8), "env_chrome", "basetop", "b", up=Y, angle=40)
    rod(m, (0, 0, .03), (0, 0, BZ0 + .02), .018, "env_chrome", sides=m.q(8, 6, 4))
    if d == 0: m.tube([(.15 * math.cos(TAU * k / 12), .15 * math.sin(TAU * k / 12), BZ0 + .05) for k in range(12)], .010, 3, "env_chrome", closed=True)
    # the bucket: outside, a little of the inside, the ice and the plate
    m.lathe([(.163, BZ1), (.178, BZ1), (.175, BZ1 - .03), (.135, BZ0 + .02), (.11, BZ0)] if d < 2 else [(.178, BZ1), (.135, BZ0 + .02), (.11, BZ0)], m.q(18, 10, 8), "bucket", angle=50)
    if d < 2: m.lathe([(.160, BZ1 - .035), (.163, BZ1)], m.q(18, 12), "bucket", angle=50)
    disk(m, (0, 0, BZ1 - .035), .161, m.q(18, 12, 8), "ice", n=UP, up=(0, 1, 0))
    rz = lambda z: .135 + (z - BZ0 - .02) * (.040 / (BZ1 - .03 - BZ0 - .02)); t = .174
    P = [(-.06, -(rz(.83) + .003), .83), (.06, -(rz(.83) + .003), .83), (.06, -(rz(.89) + .003), .89), (-.06, -(rz(.89) + .003), .89)]
    quad(m, P, "plate", orient=(0, -.985, -t), ao=False)
    if d < 2:
        for s in (-1, 1): m.tube([(s * .175, -.035, .93), (s * .215, -.02, .90), (s * .215, .02, .90), (s * .175, .035, .93)], .008, 3, "env_chrome", caps=False)
    for s, y in ((-1, -.02), (1, .03)):
        with m.at(T(s * .060, y, .92) @ R(s * 13, 'Y') @ Sc(1.25)): wrap(m, bottle(d), m.q(10, 8, 6), "bottle", per=m.q(10, 8, 6) // 2, turn=-90)
    # side tray with two flutes
    if d < 2:
        rod(m, (0, 0, .60), (.30, 0, .60), .012, "env_chrome", sides=4)
        cyl(m, (.32, 0, .60), (.32, 0, .615), .11, m.q(14, 10), "env_chrome", "env_chrome", "b")
        for x, y in ((.29, -.04), (.35, .045)):
            with m.at(T(x, y, .615)):
                m.lathe([(.032, .22), (.026, .13), (.004, .10)], m.q(8, 5), "champ", angle=50); m.lathe([(.004, .10), (.004, .01), (.028, 0)], m.q(8, 5), "stemglass", angle=50)
                disk(m, (0, 0, .205), .030, m.q(8, 6), "champ", n=UP)
    m.col_box((-.22, -.22, 0), (.22, .22, .05)); m.col_box((-.18, -.18, .05), (.18, .18, 1.42)); m.col_box((.20, -.11, .55), (.43, .11, .85))
