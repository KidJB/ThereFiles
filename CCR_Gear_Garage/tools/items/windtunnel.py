"""CCR-090 Wind Tunnel Display: a CCR AERO LAB wind tunnel section on a black plinth: a red CCR 90 prototype race car with a rear wing on a rolling road
behind glass, glowing smoke streamlines bending over the car on the back wall, a fan at the inlet, a honeycomb outlet, chrome edge beams, a cyan LED
strip and a glowing readout of CD 0.29, 1240 KG downforce at 210 KM/H."""
from items.common import *

PLACE = "floor"
SHOT = dict(az=-24, el=14)
CLOSE = (-10, 10, .45, (.05, -.10, .55))
LAYOUT = dict(tex=[tex("WindTunnel", (256, 128), reg=dict(carA=(0, 0, 128, 33), carB=(0, 35, 128, 68), fan=(130, 0, 194, 68), honey=(196, 0, 256, 64), road=(0, 70, 128, 112),
                                                       env_black=(130, 70, 256, 76), env_chrome=(130, 78, 256, 84), rubber=(130, 86, 256, 92), redpaint=(130, 94, 256, 100), alu=(130, 102, 256, 108))),
                   tex("WindTunnelGlow", (256, 128), "glow", reg=dict(smoke=(0, 0, 192, 70), readout=(0, 72, 192, 94), led=(194, 0, 256, 8))),
                   tex("WindTunnelGlass", (64, 64), "glass", reg=dict(glass=(0, 0, 64, 64)))])                 # glass last, so it draws over what is inside
TX, TY, TZ0, TZ1 = .95, .32, .25, .95                                          # tunnel half length, half width, floor and roof
CAR = [(-.45, .0), (.45, .0), (.47, .03), (.30, .07), (.10, .10), (.02, .18), (-.18, .19), (-.30, .13), (-.42, .12), (-.46, .06)]
CAR = [(-x, z) for x, z in CAR][::-1]                                       # nose toward the fan, into the wind
CZ, CW_ = .27, .14                                                             # car floor height, half width


def paint(A):
    a, g, gl = A
    fill_std(A[:1], dict(env_black=("env", "black", 1, .30), env_chrome=("env", "chrome"), rubber=("rubber", .14), redpaint=("painted", "red", .46, .06, .01), alu=("brushed", "alu", .62, .14)))
    for reg, rl in (("carA", True), ("carB", False)):
        c = Cv(a, reg, .93, .19, lambda h, w: painted(h, w, "red", .46, .06, .01), key="windtunnel" if rl else None); X = (lambda x: x) if rl else (lambda x: .93 - x)
        c.fill(c.rect(-1, .045, 9, .060), "white", .92); c.fill(c.rect(-1, -1, 9, .02), "black", .08)
        c.text("CCR", X(.58), .098, .056, "white", .95, fnt="race", spacing=.06, maxw=.22); c.fill(c.disc(X(.40), .082, .026), "white", .92); c.text("90", X(.40), .082, .030, "black", .06, fnt="race")
        if not rl: c.img[:] = c.img[:, ::-1].copy()                             # a prism's back face shows its picture mirrored
        c.done()
    c = Cv(a, "fan", .68, .72, lambda h, w: painted(h, w, "black", .12, .05, .01)); r = np.hypot(c.X - .34, c.Z - .36); q = np.arctan2(c.Z - .36, c.X - .34)
    c.fill((r < .30).astype(np.float32), "graphite", .20)
    c.fill(((r < .29) & (r > .06) & (np.sin(5 * q + r * 9) > .55)).astype(np.float32), "alu", .62)
    c.fill(((np.abs((r / .04) % 1 - .5) < .08) & (r < .30)).astype(np.float32), "chrome", .7); c.fill(c.ring(.34, .36, .30, .012), "red", .46)
    c.fill(c.disc(.34, .36, .055), "red", .46); c.text("CCR", .34, .36, .036, "white", .95, fnt="race"); c.done()
    c = Cv(a, "honey", .64, .62, lambda h, w: flatc(h, w, "graphite", .30)); yy, xx = c.Z / .03, c.X / .026
    cell = (np.abs(((xx + (np.floor(yy) % 2) * .5) % 1) - .5) < .38) & (np.abs((yy % 1) - .5) < .36); c.fill(cell.astype(np.float32), "black", .04); c.done()
    c = Cv(a, "road", 1.90, .60, lambda h, w: flatc(h, w, "graphite", .16))
    for k in range(12): c.fill(c.rect(.05 + k * .16, .29, .13 + k * .16, .31), "white", .85)
    for z in (.02, .58): c.fill(c.rect(-1, z - .006, 9, z + .006), "yellow", .62)
    c.done()
    W, H = 2 * TX, TZ1 - TZ0
    c = Cv(g, "smoke", W, H, None); c.img[:] = np.array([.02, .03, .07], np.float32)
    for k in range(1, 19): c.fill(c.rect(k * .1 - .001, -1, k * .1 + .001, 9), "graphite", .25)
    for k in range(1, 7): c.fill(c.rect(-1, k * .1 - .001, 9, k * .1 + .001), "graphite", .25)
    xs = np.linspace(.02, W - .02, 90)
    for i, z0 in enumerate(np.linspace(.05, .62, 10)):
        B = max(0, .30 - z0) * .9 + .05 * math.exp(-z0 * 4); pts = []
        for x in xs:
            z = z0 + B * math.exp(-((x - 1.10) / .34) ** 2)
            if x > 1.40: z += .012 * math.sin(x * 40 + i) * min((x - 1.40) / .2, 1)
            pts.append((x, z))
        c.fill(c.line(pts, .006), "white" if i % 3 == 0 else "cyan", .88)
    c.text("CCR AERO LAB", .22, .66, .030, "white", .95, fnt="race", spacing=.12, maxw=.36); c.done()
    c = Cv(g, "readout", 1.60, .17, None); c.img[:] = np.array([.02, .02, .05], np.float32); c.fill(c.frame(.008, .008, 1.592, .162, .006, .01), "cyan", .75)
    for x, s, col in ((.22, "CCR WIND TUNNEL", "white"), (.62, "CD 0.29", "lime"), (.98, "DOWNFORCE 1240 KG", "amber"), (1.38, "210 KM/H", "cyan")):
        c.text(s, x, .085, .052 if s != "CCR WIND TUNNEL" else .042, col, .90, fnt="race", spacing=.06, maxw=.34)
    c.done()
    h, w = g.dim("led"); g.put("led", np.ones((h, w, 3), np.float32) * np.array([.25, .95, 1.0], np.float32))
    hh, ww = gl.dim("glass"); col, op = glass(hh, ww, base=.04, streaks=((.15, .02, .20), (.80, .03, .12)), rim=.03); gl.put("glass", col, op)


def build(m):
    d = m.lod
    m.box((-1.10, -.40, 0), (1.10, .40, TZ0), "env_black", bevel=m.q(.010, 0, 0), skip="z")
    quad(m, [(-.80, -.402, .04), (.80, -.402, .04), (.80, -.402, .21), (-.80, -.402, .21)], "readout", orient=FR, ao=False)
    quad(m, [(-TX, -.30, TZ0 + .001), (TX, -.30, TZ0 + .001), (TX, .30, TZ0 + .001), (-TX, .30, TZ0 + .001)], "road", orient=UP)
    m.box((-TX, TY - .01, TZ0), (TX, TY + .01, TZ1), "env_black", regs=dict(y="smoke"), skip="z")
    m.box((-TX - .10, -TY - .02, TZ0), (-TX, TY + .02, TZ1 + .02), "env_black", regs=dict(x="fan", X="honey"), skip="z")
    m.box((TX, -TY - .02, TZ0), (TX + .10, TY + .02, TZ1 + .02), "env_black", regs=dict(X="honey", x="honey"), skip="z")
    for y in (-TY, TY): m.box((-TX, y - .015, TZ1), (TX, y + .015, TZ1 + .03), "env_chrome")
    m.box((-TX, -TY - .015, TZ0), (TX, -TY + .015, TZ0 + .03), "env_chrome", skip="z")
    if d < 2: quad(m, [(-1.0, -.39, TZ0 + .002), (1.0, -.39, TZ0 + .002), (1.0, -.36, TZ0 + .002), (-1.0, -.36, TZ0 + .002)], "led", orient=UP, ao=False)
    with m.at(T(.05, 0, CZ)):
        m.prism(CAR, -CW_, CW_, "carA", side_reg="redpaint", back_reg="carB", bevel=m.q(.008, 0, 0), angle=40)
        m.box((.35, -CW_, .23), (.47, CW_, .245), "env_black")
        if d < 2:
            for y in (-.08, .08): m.box((.38, y - .006, .12), (.42, y + .006, .23), "env_black")
        for x in (-.30, .30):
            for s in (-1, 1): cyl(m, (x, s * (CW_ - .01), .03), (x, s * (CW_ + .03), .03), .052, m.q(10, 8, 6), "rubber", "env_chrome", "b", up=Z, angle=50)
    quad(m, [(-TX, -TY - .002, TZ0), (TX, -TY - .002, TZ0), (TX, -TY - .002, TZ1), (-TX, -TY - .002, TZ1)], "glass", orient=FR, ao=False)
    quad(m, [(-TX, -TY, TZ1 + .001), (TX, -TY, TZ1 + .001), (TX, TY, TZ1 + .001), (-TX, TY, TZ1 + .001)], "glass", orient=UP, ao=False)
    m.col_box((-1.10, -.40, 0), (1.10, .40, TZ1 + .03))
