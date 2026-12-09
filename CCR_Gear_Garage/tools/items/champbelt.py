"""CCR-081 Championship Belt Case: a CCR WORLD CHAMPION title belt in a black lacquer wall case lined with crimson velvet: a black leather strap with
gold edging and stitching, a big gold centre plate set with stones around a black enamel field carrying the CCR logo, four gold side plates (2027 stars
and checkered flags), a soft gold glow behind the plate, a warm LED strip in the case top, a gold LEGENDARY nameplate and a glass front."""
from items.common import *

PLACE = "wall"
SHOT = dict(az=-18, el=6)
CLOSE = (-8, 4, .40, (0, -.05, .40))
LAYOUT = dict(tex=[tex("ChampBelt", (256, 256), reg=dict(velvet=(0, 0, 144, 94), plate=(146, 0, 256, 97), strap=(0, 100, 256, 128), sideA=(0, 130, 48, 182), sideB=(50, 130, 98, 182),
                                                       nameplate=(100, 130, 228, 150), env_black=(100, 152, 256, 158), env_gold=(100, 160, 256, 166), env_chrome=(100, 168, 256, 174))),
                   tex("ChampBeltLED", (64, 16), "glow", reg=dict(led=(0, 0, 64, 16))),
                   tex("ChampBeltHalo", (64, 64), "halo", reg=dict(halo=(0, 0, 64, 64))),
                   tex("ChampBeltGlass", (64, 64), "glass", reg=dict(glass=(0, 0, 64, 64)))])          # glass last, so it draws over what is inside
CW, CH, CD, FT = .55, .72, .12, .04                                            # case half width, height, depth, frame thickness
ZB, SL, SH_ = .37, .46, .055                                                   # belt centre height, strap half length, strap half height
PA, PB = .17, .15                                                              # centre plate half width and half height
SIDES = (-.38, -.24, .24, .38)


def sell(a, b, n, e=2.6):
    """Superellipse outline round (0, 0)."""
    out = []
    for k in range(n):
        t = TAU * k / n; c_, s_ = math.cos(t), math.sin(t); out.append((a * math.copysign(abs(c_) ** (2 / e), c_), b * math.copysign(abs(s_) ** (2 / e), s_)))
    return out


def bz(x):
    return ZB + .035 * (x / SL) ** 2                                           # the strap rises a little toward its ends


def star(cx, cz, r):
    return [(cx + r * (1 if k % 2 == 0 else .42) * math.cos(math.radians(90 + 36 * k)), cz + r * (1 if k % 2 == 0 else .42) * math.sin(math.radians(90 + 36 * k))) for k in range(10)]


def paint(A):
    a, g, hl, gl = A
    fill_std(A[:1], dict(env_black=("env", "black", 1, .30), env_gold=("env", "gold", .75, .64), env_chrome=("env", "chrome")))
    c = Cv(a, "velvet", 2 * CW, CH, lambda h, w: fabric(h, w, "red", .44), key="champbelt")
    r = np.hypot((c.X - CW) / CW, (c.Z - CH / 2) / (CH / 2)); lift = 1 + .30 * np.clip((c.Z - .45) / .27, 0, 1)
    c.img[:] = np.clip(c.img * ((1 - .30 * np.clip(r - .45, 0, 1)) * lift)[..., None], 0, 1)
    c.text("CCR WORLD CHAMPIONSHIP", CW, .615, .042, "gold", .75, fnt="race", spacing=.12, maxw=.76)
    for x in (CW - .45, CW + .45): c.fill(c.poly(star(x, .615, .022)), "gold", .75)
    c.text("SEASON 2027", CW, .205, .030, "gold", .75, fnt="race", spacing=.25, maxw=.40); c.done()
    c = Cv(a, "plate", 2 * PA, 2 * PB, lambda h, w: env(h, w, "gold", .78, .64))
    se = lambda sa, sb: (np.abs(c.X - PA) / (PA * sa)) ** 2.6 + (np.abs(c.Z - PB) / (PB * sb)) ** 2.6
    c.down(((se(.90, .90) > 1) & (se(.95, .95) <= 1)).astype(np.float32), .8, .004)
    c.fill((se(.80, .76) <= 1).astype(np.float32), "black", .08)
    for k, (px, pz) in enumerate(sell(PA * .925, PB * .925, 14)):
        c.fill(c.disc(PA + px, PB + pz, .0075), ("red", "white", "blue", "white")[k % 4], (.5, .95, .55, .95)[k % 4])
    c.text("WORLD", PA, PB + .078, .028, "gold", .78, fnt="race", spacing=.15, maxw=.16)
    c.logo(PA, PB + .004, .19, .10, "print", mark="ccr", name="Belt plate")
    c.text("CHAMPION", PA, PB - .074, .024, "gold", .78, fnt="race", spacing=.12, maxw=.18); c.done()
    for reg in ("sideA", "sideB"):
        c = Cv(a, reg, .12, .13, lambda h, w: env(h, w, "gold", .78, .64)); c.fill(c.frame(.008, .008, .112, .122, .005, .02), "bronze", .45)
        c.fill(c.rect(.018, .018, .102, .112, .014), "black", .08)
        if reg == "sideA":
            c.fill(c.poly(star(.06, .082, .024)), "gold", .78); c.text("2027", .06, .040, .024, "gold", .78, fnt="race", maxw=.070)
        else:
            for i in range(6):
                for j in range(4):
                    if (i + j) % 2 == 0: c.fill(c.rect(.026 + i * .0113, .055 + j * .0113, .026 + (i + 1) * .0113, .055 + (j + 1) * .0113), "white", .95)
            c.text("CCR", .06, .036, .022, "gold", .78, fnt="race", maxw=.070)
        c.done()
    c = Cv(a, "strap", 2 * SL, 2 * SH_, lambda h, w: painted(h, w, "black", .12, .05, .01))
    for z0 in (.006, .098): c.fill(c.rect(-1, z0, 9, z0 + .006), "gold", .72)
    for k in range(46):
        x = .01 + k * .02
        for z0 in (.019, .088): c.fill(c.rect(x, z0, x + .010, z0 + .003), "gold", .60)
    for x in (.06, .10, .14, .78, .82, .86): c.fill(c.disc(x, SH_, .009), "gold", .80); c.fill(c.ring(x, SH_, .009, .002), "bronze", .40)
    c.done()
    c = Cv(a, "nameplate", .40, .06, lambda h, w: env(h, w, "gold", .75, .64)); c.fill(c.frame(.004, .004, .396, .056, .003, .004), "bronze", .45)
    c.text("LEGENDARY  CCR-081", .20, .030, .026, "black", .08, fnt="race", spacing=.12, maxw=.36); c.done()
    h, w = g.dim("led"); g.put("led", np.ones((h, w, 3), np.float32) * np.array([1.0, .92, .75], np.float32))
    h, w = hl.dim("halo"); yy, xx = np.mgrid[0:h, 0:w]; rr = np.hypot((xx + .5) / w - .5, (yy + .5) / h - .5) * 2; al = np.clip(1 - rr, 0, 1) ** 2 * .55
    hl.put("halo", np.concatenate([np.ones((h, w, 3), np.float32) * np.array([1.0, .78, .35], np.float32), al[..., None].astype(np.float32)], -1))
    hh, ww = gl.dim("glass"); col, op = glass(hh, ww, base=.02, streaks=((.12, .020, .22), (.86, .030, .14)), rim=.03); gl.put("glass", col, op)


def build(m):
    d = m.lod
    # case: velvet back, black frame with a gold lip, LED strip in the top, glass front
    m.box((-CW, -.01, 0), (CW, 0, CH), "env_black", regs=dict(y="velvet"), skip="Y")
    m.box((-CW, -CD, CH - FT), (CW, -.01, CH), "env_black", bevel=m.q(.006, 0, 0), skip="Y"); m.box((-CW, -CD, 0), (CW, -.01, FT), "env_black", bevel=m.q(.006, 0, 0), skip="Y")
    for s in (-1, 1): m.box((min(s * CW, s * (CW - FT)), -CD, FT), (max(s * CW, s * (CW - FT)), -.01, CH - FT), "env_black", skip="YzZ")
    if d == 0:
        L = .010
        m.box((-CW + FT, -CD, CH - FT - L), (CW - FT, -CD + .012, CH - FT), "env_gold"); m.box((-CW + FT, -CD, FT), (CW - FT, -CD + .012, FT + L), "env_gold")
        for s in (-1, 1): m.box((min(s * (CW - FT), s * (CW - FT - L)), -CD, FT + L), (max(s * (CW - FT), s * (CW - FT - L)), -CD + .012, CH - FT - L), "env_gold", skip="zZ")
    if d < 2: quad(m, [(-CW + FT, -.10, CH - FT - .001), (CW - FT, -.10, CH - FT - .001), (CW - FT, -.02, CH - FT - .001), (-CW + FT, -.02, CH - FT - .001)], "led", orient=(0, 0, -1), ao=False)
    quad(m, [(-.30, -.012, ZB - .27), (.30, -.012, ZB - .27), (.30, -.012, ZB + .27), (-.30, -.012, ZB + .27)], "halo", orient=FR, ao=False)
    # the strap, with its top edge and ends
    n = m.q(16, 10, 6); xs = [-SL + 2 * SL * i / n for i in range(n + 1)]; yf = -.030
    for i in range(n):
        x0, x1 = xs[i], xs[i + 1]; u0, u1 = i / n, (i + 1) / n
        quad(m, [(x0, yf, bz(x0) - SH_), (x1, yf, bz(x1) - SH_), (x1, yf, bz(x1) + SH_), (x0, yf, bz(x0) + SH_)], "strap", uv=((u0, 1), (u1, 1), (u1, 0), (u0, 0)), orient=FR)
        if d < 2: quad(m, [(x0, yf, bz(x0) + SH_), (x1, yf, bz(x1) + SH_), (x1, -.012, bz(x1) + SH_), (x0, -.012, bz(x0) + SH_)], "env_black", orient=(0, 0, 1))
    if d < 2:
        for s in (-1, 1):
            x = s * SL; quad(m, [(x, -.012, bz(x) - SH_), (x, yf, bz(x) - SH_), (x, yf, bz(x) + SH_), (x, -.012, bz(x) + SH_)], "env_black", orient=(s, 0, 0))
            rod(m, (s * .31, -.010, bz(s * .31) - SH_ - .006), (s * .31, -.036, bz(s * .31) - SH_ - .006), .008, "env_chrome", sides=4)
    # gold plates
    with m.at(T(0, 0, ZB)): m.prism(sell(PA, PB, m.q(24, 16, 10)), -.064, yf, "plate", side_reg="env_gold", bevel=m.q(.008, 0, 0), back=False, angle=40)
    for x in SIDES:
        if d == 2 and abs(x) > .3: continue
        tilt = -math.degrees(math.atan(2 * .035 * x / SL ** 2))
        with m.at(T(x, 0, bz(x)) @ R(tilt, 'Y')):
            m.prism(sell(.06, .065, m.q(16, 12, 8), e=4), -.048, yf, "sideA" if abs(x) < .3 else "sideB", side_reg="env_gold", bevel=m.q(.005, 0, 0), back=False, angle=40)
    m.box((-.20, -.022, .075), (.20, -.010, .135), "env_gold", regs=dict(y="nameplate"), skip="Y")
    quad(m, [(-CW + FT, -CD + .006, FT), (CW - FT, -CD + .006, FT), (CW - FT, -CD + .006, CH - FT), (-CW + FT, -CD + .006, CH - FT)], "glass", orient=FR, ao=False)
    m.col_box((-CW, -CD, 0), (CW, 0, CH))
