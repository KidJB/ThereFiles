"""CCR-089 Pit DJ Booth: a flight-case DJ desk for garage parties: a glowing front of equalizer bars round a neon CCR PIT DJ mark, two turntables with
CCR records and neon platter rings, a mixer, a laptop showing the CCR MIX 2027, two speaker towers with glowing woofer rings, and a neon CCR PIT DJ
sign on chrome posts above the desk."""
from items.common import *

PLACE = "floor"
SHOT = dict(az=-24, el=14)
CLOSE = (-12, 22, .42, (0, -.05, 1.05))
LAYOUT = dict(tex=[tex("DJBooth", (256, 256), reg=dict(speaker=(0, 0, 36, 128), decktop=(38, 0, 166, 52), mixer=(168, 0, 216, 66), platter=(218, 0, 256, 38), caseside=(38, 54, 98, 150),
                                                     env_black=(100, 54, 256, 60), env_chrome=(100, 62, 256, 68), alu=(100, 70, 256, 76), rubber=(100, 78, 256, 84))),
                   tex("DJBoothGlow", (256, 128), "glow", reg=dict(facade=(0, 0, 128, 68), sign=(130, 0, 256, 38), screen=(130, 42, 194, 84), ringA=(196, 42, 226, 72), ringB=(228, 42, 256, 70)))])
BW, BD, BH = .75, .30, .95                                                     # booth half width, half depth, height
SX = 1.05                                                                      # speaker tower centre


def paint(A):
    a, g = A
    fill_std(A[:1], dict(env_black=("env", "black", 1, .30), env_chrome=("env", "chrome"), alu=("brushed", "alu", .62, .14), rubber=("rubber", .14)))
    c = Cv(a, "speaker", .30, 1.10, lambda h, w: painted(h, w, "black", .12, .05, .01), key="djbooth")
    for z, r in ((.45, .12), (.85, .06)): c.fill(c.disc(.15, z, r), "graphite", .25); c.fill(c.disc(.15, z, r * .45), "black", .05); c.fill(c.ring(.15, z, r, .006), "chrome", .7)
    c.text("CCR", .15, 1.02, .050, "red", .46, fnt="race", maxw=.22); c.text("PIT SOUND", .15, .16, .026, "white", .9, fnt="race", spacing=.12, maxw=.24); c.done()
    c = Cv(a, "decktop", 2 * BW, 2 * BD, lambda h, w: diamond(h, w, 30, "steel", .32)); c.fill(c.frame(.01, .01, 2 * BW - .01, 2 * BD - .01, .025, .0), "alu", .62); c.done()
    c = Cv(a, "mixer", .22, .30, lambda h, w: painted(h, w, "black", .14, .05, .01))
    for i in range(4):
        x = .035 + i * .05
        for z in (.25, .21, .17): c.fill(c.disc(x, z, .011), "graphite", .5); c.fill(c.disc(x, z, .004), "white", .9)
        c.fill(c.rect(x - .003, .04, x + .003, .13), "black", .02); c.fill(c.rect(x - .012, .07 + .015 * (i % 3), x + .012, .09 + .015 * (i % 3)), "white", .9)
    c.text("CCR", .11, .285, .016, "red", .46, fnt="race", maxw=.06); c.done()
    c = Cv(a, "platter", .30, .30, lambda h, w: flatc(h, w, "black", .05)); r = np.hypot(c.X - .15, c.Z - .15)
    c.fill(((np.abs((r / .006) % 1 - .5) < .12) & (r > .06)).astype(np.float32), "graphite", .25); c.fill(c.disc(.15, .15, .055), "red", .46)
    c.text("CCR", .15, .155, .030, "white", .95, fnt="race"); c.fill(c.disc(.15, .15, .005), "chrome", .7); c.done()
    c = Cv(a, "caseside", .60, .95, lambda h, w: painted(h, w, "black", .14, .05, .01)); c.fill(c.frame(.005, .005, .595, .945, .035, .0), "alu", .62)
    for x, z in ((.035, .035), (.565, .035), (.035, .915), (.565, .915)): c.fill(c.disc(x, z, .028), "chrome", .7)
    c.text("CCR", .30, .56, .12, "white", .9, fnt="race", spacing=.06, maxw=.40); c.text("ROAD CASE", .30, .43, .040, "white", .9, fnt="din", spacing=.3, maxw=.40); c.done()
    c = Cv(g, "facade", 1.40, .75, None); c.img[:] = np.array([.02, .02, .07], np.float32)
    rng = np.random.default_rng(9)
    for side in (0, 1):
        for i in range(9):
            x0 = .05 + i * .045 + side * .925; hgt = rng.uniform(.18, .62)
            for k in range(int(hgt / .04)):
                z0 = .06 + k * .04; t = z0 / .66; col = "lime" if t < .45 else ("yellow" if t < .75 else "red")
                c.fill(c.rect(x0, z0, x0 + .034, z0 + .030), col, .75)
    c.fill(c.ring(.70, .40, .19, .012), "magenta", .80); c.fill(c.ring(.70, .40, .215, .006), "cyan", .80)
    c.text("CCR", .70, .42, .15, "white", .98, fnt="race", spacing=.06, maxw=.30); c.text("PIT DJ", .70, .30, .045, "cyan", .85, fnt="race", spacing=.25, maxw=.24)
    c.text("CCR GEAR GARAGE", .70, .06, .032, "magenta", .80, fnt="race", spacing=.15, maxw=.44); c.done()
    c = Cv(g, "sign", 1.20, .36, None); c.img[:] = np.array([.02, .02, .06], np.float32); c.fill(c.frame(.015, .015, 1.185, .345, .012, .03), "magenta", .80)
    c.text("CCR", .32, .18, .20, "white", .98, fnt="race", spacing=.06, maxw=.40); c.text("PIT DJ", .82, .18, .13, "cyan", .85, fnt="race", spacing=.12, maxw=.50); c.done()
    c = Cv(g, "screen", .30, .20, None); c.img[:] = np.array([.03, .03, .08], np.float32)
    xs = np.linspace(.02, .28, 60)
    for row, (z0, col) in enumerate(((.13, "cyan"), (.07, "magenta"))):
        pts = [(x, z0 + .025 * math.sin(x * 70 + row) * math.sin(x * 9)) for x in xs]; c.fill(c.line(pts, .004), col, .8)
    c.text("CCR MIX 2027", .15, .178, .022, "white", .95, fnt="race", maxw=.24); c.done()
    for reg, col in (("ringA", (.25, .95, 1.0)), ("ringB", (1.0, .25, .85))): h, w = g.dim(reg); g.put(reg, np.ones((h, w, 3), np.float32) * np.array(col, np.float32))


def build(m):
    d = m.lod; top = BH
    m.box((-BW, -BD, 0), (BW, BD, BH), "env_black", regs=dict(Z="decktop", x="caseside", X="caseside"), bevel=m.q(.010, 0, 0), skip="z")
    quad(m, [(-BW + .05, -BD - .002, .10), (BW - .05, -BD - .002, .10), (BW - .05, -BD - .002, .85), (-BW + .05, -BD - .002, .85)], "facade", orient=FR, ao=False)
    for s in (-1, 1):
        x = s * .45
        m.box((x - .17, -.24, top), (x + .17, .12, top + .05), "env_black")
        cyl(m, (x, -.06, top + .05), (x, -.06, top + .07), .14, m.q(16, 12, 8), "env_black", "platter", "b", up=(0, 1, 0))
        disk(m, (x, -.06, top + .051), .162, m.q(16, 12, 8), "ringA" if s < 0 else "ringB", n=UP, r0=.142, ao=False)
        if d < 2: m.tube([(x + .13, .08, top + .06), (x + .13, .06, top + .09), (x + .06, -.03, top + .09)], .006, 3, "env_chrome", caps=False)
    m.box((-.11, -.24, top), (.11, .06, top + .06), "env_black", regs=dict(Z="mixer"))
    if d < 2:
        m.box((-.15, .10, top), (.15, .27, top + .015), "alu")
        with m.at(T(0, .27, top + .015) @ R(-15, 'X')):
            m.box((-.15, -.008, 0), (.15, .0, .20), "alu")
            quad(m, [(-.145, -.009, .005), (.145, -.009, .005), (.145, -.009, .195), (-.145, -.009, .195)], "screen", orient=FR, ao=False)
    for s in (-1, 1):
        x = s * SX
        m.box((x - .15, -.15, 0), (x + .15, .15, 1.10), "env_black", regs=dict(y="speaker"), bevel=m.q(.008, 0, 0), skip="z")
        disk(m, (x, -.152, .45), .135, m.q(16, 12, 8), "ringB" if s < 0 else "ringA", n=FR, r0=.122, up=(0, 0, 1), ao=False)
        if d < 2: disk(m, (x, -.152, .85), .070, m.q(12, 8), "ringA" if s < 0 else "ringB", n=FR, r0=.062, up=(0, 0, 1), ao=False)
    for s in (-1, 1): rod(m, (s * .70, .25, top), (s * .70, .25, 1.78), .018, "env_chrome", sides=m.q(6, 4, 4))
    m.box((-.64, .24, 1.32), (.64, .28, 1.72), "env_black", skip="Y")
    quad(m, [(-.60, .238, 1.34), (.60, .238, 1.34), (.60, .238, 1.70), (-.60, .238, 1.70)], "sign", orient=FR, ao=False)
    m.col_box((-BW, -BD, 0), (BW, BD, BH)); m.col_box((-SX - .15, -.15, 0), (-SX + .15, .15, 1.10)); m.col_box((SX - .15, -.15, 0), (SX + .15, .15, 1.10))
