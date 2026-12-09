"""CCR-082 Summer 2027 Racing Surfboard (Limited Edition, Summer): a white CCR race-livery surfboard standing in a black cradle on a sandy display base:
a checkered band, CCR and number 82 on the deck around a glowing sunset inlay with palm, sea and sun, a teal CCR GEAR GARAGE bottom with red fins,
a chrome back support, a CCR beach ball, and a glowing SUMMER 2027 LIMITED EDITION sign across the base."""
from items.common import *

PLACE = "floor"
SHOT = dict(az=-24, el=10)
CLOSE = (-10, 6, .42, (0, -.05, 1.25))
SAND = [(60, 45, 20), (140, 110, 60), (205, 175, 115), (235, 215, 165), (255, 248, 225)]
TEAL = [(2, 25, 35), (5, 70, 90), (20, 140, 160), (120, 215, 225), (235, 255, 255)]
LAYOUT = dict(tex=[tex("Surfboard", (256, 256), reg=dict(deck=(0, 0, 72, 256), bottom=(74, 0, 146, 256), sand=(148, 0, 256, 72), ball=(148, 74, 212, 106), env_black=(148, 108, 256, 114),
                                                       env_chrome=(148, 116, 256, 122), rubber=(148, 124, 256, 130), railwhite=(148, 132, 256, 138), redpaint=(148, 140, 256, 146))),
                   tex("SurfboardGlow", (256, 128), "glow", reg=dict(sunset=(0, 0, 80, 124), sign=(82, 0, 256, 18)))])
Z0, BT = .125, .035                                                            # board tail height, board half thickness
SA, SB, SZ = .20, .31, 1.18                                                    # sunset inlay half width, half height, centre (up the board)


def board(n):
    right = [(float(x), float(z)) for x, z in curve([(.10, 0), (.22, .14), (.28, .62), (.27, 1.10), (.20, 1.56), (.09, 1.90), (0, 2.0)], n)]
    return right + [(-x, z) for x, z in right[-2::-1]]


def ell(n, a=SA, b=SB):
    return [(a * math.cos(TAU * k / n), SZ + b * math.sin(TAU * k / n)) for k in range(n)]


def paint(A):
    a, g = A
    fill_std(A[:1], dict(env_black=("env", "black", 1, .30), env_chrome=("env", "chrome"), rubber=("rubber", .14), railwhite=("painted", "white", .92, .04, .01), redpaint=("painted", "red", .46, .06, .01)))
    P = board(24); xs = [p[0] for p in P]; zs = [p[1] for p in P]; W, H = max(xs) - min(xs), max(zs) - min(zs); cx = -min(xs)
    c = Cv(a, "deck", W, H, lambda h, w: painted(h, w, "white", .92, .04, .01), key="surfboard")
    c.fill(c.rect(cx - .004, -1, cx + .004, 9), "walnut", .45)                                        # stringer
    for i in range(14):
        for j in range(2): c.fill(c.rect(i * .04, .16 + j * .04, i * .04 + .04, .20 + j * .04), ("black", "white")[(i + j) % 2], (.06, .95)[(i + j) % 2])
    c.fill(c.rect(-1, .25, 9, .27), "red", .46); c.fill(c.rect(-1, .13, 9, .15), "red", .46)
    c.fill(c.disc(cx, .40, .075), "red", .46); c.fill(c.ring(cx, .40, .075, .008), "black", .06); c.text("82", cx, .40, .080, "white", .96, fnt="race")
    c.text("CCR", cx, .63, .15, "red", .46, fnt="race", spacing=.06, maxw=.44); c.text("SURF RACING", cx, .52, .034, "black", .06, fnt="race", spacing=.15, maxw=.40)
    r = ((c.X - cx) / (SA + .014)) ** 2 + ((c.Z - SZ) / (SB + .014)) ** 2; c.fill(((r <= 1) & (r > .80)).astype(np.float32), "black", .06)
    c.text("SUMMER", cx, 1.62, .044, "red", .46, fnt="race", spacing=.12, maxw=.30); c.text("2027", cx, 1.555, .040, "black", .06, fnt="race", spacing=.12, maxw=.24)
    c.done()
    c = Cv(a, "bottom", W, H, lambda h, w: painted(h, w, TEAL, .50, .08, .01)); c.fill(c.rect(cx - .004, -1, cx + .004, 9), "walnut", .45)
    for k in range(9):
        z0 = .90 + k * .06
        if k % 2 == 0: c.fill(c.rect(-1, z0, 9, z0 + .03), "white", .9)
    c.text("CCR", cx, .62, .16, "white", .95, fnt="race", spacing=.06, maxw=.44); c.text("GEAR GARAGE", cx, .50, .040, "white", .95, fnt="race", spacing=.12, maxw=.42)
    c.text("LIMITED EDITION", cx, 1.62, .030, "yellow", .70, fnt="race", spacing=.12, maxw=.30); c.text("SUMMER 2027", cx, 1.56, .030, "white", .95, fnt="race", spacing=.12, maxw=.30)
    c.img[:] = c.img[:, ::-1].copy(); c.done()                                # the back face shows its picture mirrored, so paint it mirrored
    c = Cv(a, "sand", .90, .60, lambda h, w: flatc(h, w, SAND, .62)); n = fbm(c.h, c.w, 12, 3, 3); c.img[:] = np.clip(c.img * (.85 + .25 * n[..., None]), 0, 1)
    for x, z in ((.12, .12), (.20, .20), (.14, .30), (.22, .38)): c.fill(c.disc(x, z, .022), SAND, .45)                   # footprints
    pts = [(.74 + (.05 if k % 2 == 0 else .02) * math.cos(math.radians(90 + 36 * k)), .44 + (.05 if k % 2 == 0 else .02) * math.sin(math.radians(90 + 36 * k))) for k in range(10)]
    c.fill(c.poly(pts), "orange", .55)
    for x, z in ((.62, .12), (.80, .22), (.10, .50)): c.fill(c.disc(x, z, .014), "white", .88); c.fill(c.ring(x, z, .014, .003), SAND, .50)
    c.done()
    c = Cv(a, "ball", 1.0, .5, None); cols = [("red", .46), ("white", .95), ("black", .08), ("white", .95), ("yellow", .62), ("white", .95)]
    for k, (rp, lv) in enumerate(cols): c.fill(c.rect(k / 6, -1, (k + 1) / 6, 9), rp, lv)
    for z0 in (-1, .45): c.fill(c.rect(-1, z0, 9, z0 + .55 if z0 < 0 else 9), "white", .95)
    c.text("CCR", 1 / 12, .25, .09, "white", .95, fnt="race", maxw=.15); c.done()
    c = Cv(g, "sunset", 2 * SA, 2 * SB, None); hz = .24; t = np.clip((c.Z - hz) / (2 * SB - hz), 0, 1)[..., None]
    sky = np.array([1.0, .55, .15]) * (1 - t) ** 2 + np.array([.90, .25, .55]) * 2 * t * (1 - t) + np.array([.28, .10, .45]) * t ** 2
    c.img[:] = np.where((c.Z > hz)[..., None], sky, np.array([.10, .10, .32]))
    sun = np.hypot(c.X - SA, c.Z - hz); c.img[:] = np.where(((sun < .085) & (c.Z > hz))[..., None], np.array([1.0, .95, .60]), c.img)
    c.img[:] = np.clip(c.img + (np.exp(-(sun / .16) ** 2) * (c.Z > hz))[..., None] * np.array([.35, .20, .05]), 0, 1)
    for k in range(4):
        z0 = hz - .02 - k * .03; hw = .07 - k * .010; c.fill(c.rect(SA - hw, z0 - .006, SA + hw, z0), "orange", .70)
    trunk = [(.045, .10), (.06, .20), (.09, .30), (.13, .40)]; c.fill(c.line(trunk, .016), "black", .02); cr = (.13, .40)
    for q in (-15, 15, 45, 80, 115, 150, 185, 215):
        dx, dz = math.cos(math.radians(q)), math.sin(math.radians(q))
        c.fill(c.line([cr, (cr[0] + .06 * dx, cr[1] + .035 + .03 * dz), (cr[0] + .11 * dx, cr[1] - .01 + .035 * dz)], .012), "black", .02)
    for x, z in ((.26, .46), (.31, .50)): c.fill(c.line([(x - .02, z + .01), (x, z), (x + .02, z + .01)], .004), "black", .02)
    c.text("CCR SURF CLUB", SA + .015, .10, .026, "white", .95, fnt="race", spacing=.12, maxw=.20); c.done()
    c = Cv(g, "sign", .80, .08, None); c.img[:] = np.array([.03, .02, .06], np.float32)
    c.text("SUMMER 2027", .22, .040, .044, "magenta", .80, fnt="race", spacing=.10, maxw=.36); c.text("LIMITED EDITION", .60, .040, .036, "cyan", .80, fnt="race", spacing=.10, maxw=.34)
    c.done()


def build(m):
    d = m.lod
    m.box((-.45, -.30, 0), (.45, .30, .12), "env_black", regs=dict(Z="sand"), bevel=m.q(.010, 0, 0), skip="z")
    quad(m, [(-.40, -.302, .02), (.40, -.302, .02), (.40, -.302, .10), (-.40, -.302, .10)], "sign", orient=FR, ao=False)
    with m.at(T(0, 0, Z0)):
        m.prism(board(m.q(14, 10, 6)), -BT, BT, "deck", side_reg="railwhite", back_reg="bottom", bevel=m.q(.012, .008, 0), angle=40)
        m.prism(ell(m.q(20, 14, 10)), -BT - .004, -BT, "sunset", side_reg="env_black", back=False, angle=40)
        if d < 2:
            for x, z, s in ((0, .10, 1.0), (-.17, .30, .8), (.17, .30, .8)):
                with m.at(T(x, BT, z) @ R(90, 'Z') @ Sc(s)): m.prism([(0, 0), (.12, -.01), (.10, .05), (0, .16)], -.005, .005, "redpaint", side_reg="redpaint", angle=40)
    m.box((-.16, -.075, .12), (.16, -BT - .002, .24), "env_black", skip="z"); m.box((-.16, BT + .002, .12), (.16, .075, .24), "env_black", skip="z")
    rod(m, (0, .22, .12), (0, .22, 1.10), .015, "env_chrome", sides=m.q(6, 4, 4))
    m.box((-.02, BT + .02, 1.04), (.02, .22, 1.08), "env_chrome"); m.box((-.12, BT + .002, 1.02), (.12, BT + .022, 1.10), "rubber")
    if d < 2: m.sphere((.32, -.17, .12 + .085), .085, m.q(10, 8), m.q(7, 5), "ball", angle=50)
    m.col_box((-.45, -.30, 0), (.45, .30, .24)); m.col_box((-.28, -.04, .24), (.28, .23, 2.13))
