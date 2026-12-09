"""CCR-048 Pit Timing Monitor Stand: a rolling pit wall stand with two glowing screens, the live CCR timing board and a track map with lap count and gap,
under a sunshade with the CCR Gear Garage logo, on a caster base carrying a CCR TIMING flight case."""
from items.common import *

PLACE = "floor"
SHOT = dict(az=-24, el=8)
CLOSE = (-8, 4, .40, (0, -.10, 1.32))
LAYOUT = dict(tex=[tex("TimingStand", (256, 128), reg=dict(case=(0, 0, 128, 80), canopy=(130, 0, 256, 60), lip=(130, 62, 256, 78), basetop=(0, 82, 128, 128),
                                                          env_black=(130, 80, 256, 88), env_chrome=(130, 90, 256, 98), rubber=(130, 100, 256, 108), redpaint=(130, 110, 256, 118), env_red=(130, 120, 256, 128))),
                   tex("TimingScreens", (256, 256), "glow", reg=dict(board=(0, 0, 256, 128), map=(0, 128, 256, 256)))])
SW_, SH_, SD_ = .56, .34, .05                                                  # one monitor
MZ = (1.00, 1.37)                                                              # monitor bottoms
ROWS = [("1", "CCR 07  VEGA", "1:32.418", "purple"), ("2", "CCR 22  KANE", "+0.391", "white"), ("3", "CCR 14  RIOS", "+1.207", "green"), ("4", "CCR 31  HALE", "+2.880", "white"),
        ("5", "CCR 09  MARSH", "+4.115", "white")]


def paint(A):
    a, g = A
    fill_std(A[:1], dict(env_black=("env", "black", 1, .30), env_chrome=("env", "chrome"), rubber=("rubber", .14), redpaint=("painted", "red", .46, .06, .01), env_red=("env", "red", .95)))
    c = Cv(a, "case", .42, .26, lambda h, w: plastic(h, w, "black", .14), key="timingstand")
    c.down(c.frame(.012, .012, .408, .248, .006, .02), .6, .004); c.fill(c.rect(.03, .17, .39, .23, .01), "red", .46)
    c.text("CCR TIMING", .21, .200, .032, "white", .92, fnt="race", spacing=.08, maxw=.34); c.logo(.21, .095, .16, .085, "print", mark="stack", name="Case")
    for x in (.06, .36): c.fill(c.rect(x - .02, .02, x + .02, .045, .004), "chrome", .7)
    c.done()
    c = Cv(a, "canopy", .72, .30, lambda h, w: painted(h, w, "black", .16, .05, .01)); c.fill(c.frame(.01, .01, .71, .29, .010, .01), "red", .46)
    c.logo(.36, .15, .34, .20, "print", mark="stack", name="Canopy"); c.done()
    c = Cv(a, "lip", .72, .05, lambda h, w: painted(h, w, "red", .46, .04, .01)); c.text("CCR GEAR GARAGE  PIT WALL", .36, .025, .022, "white", .92, fnt="race", spacing=.1, maxw=.66); c.done()
    c = Cv(a, "basetop", .62, .46, lambda h, w: diamond(h, w, 14, "alu", .42)); c.done()
    # the timing board
    c = Cv(g, "board", SW_ - .04, SH_ - .04, None); c.img[:] = np.array([.02, .03, .08], np.float32)
    c.fill(c.rect(-1, .262, 9, 9), "red", .46); c.text("CCR LIVE TIMING", .14, .281, .022, "white", .95, fnt="race", spacing=.06); c.text("LAP 42 / 60", .43, .281, .018, "white", .95, fnt="din", spacing=.12)
    for i, (p, n, t_, col) in enumerate(ROWS):
        z = .232 - i * .047
        if i % 2 == 0: c.fill(c.rect(-1, z - .021, 9, z + .021), "smoke", .55)
        c.text(p, .030, z, .022, "amber", .9, fnt="race"); c.text(n, .175, z, .020, "white", .95, fnt="din", spacing=.08, maxw=.22)
        rp = {"purple": "magenta", "green": "lime"}.get(col, "white"); c.text(t_, .425, z, .022, rp, .9, fnt="din", spacing=.06, maxw=.13)
    c.done()
    # the track map with gap and weather
    c = Cv(g, "map", SW_ - .04, SH_ - .04, None); c.img[:] = np.array([.02, .03, .08], np.float32)
    trk = [(.05, .10), (.08, .24), (.16, .27), (.22, .20), (.30, .24), (.34, .16), (.28, .09), (.18, .12), (.12, .05)]
    c.fill(c.line(curve(trk + [trk[0]], 60).tolist(), .010, closed=True), "white", .85); c.fill(c.line(curve(trk + [trk[0]], 60).tolist(), .004, closed=True), "smoke", .4)
    for (x, z), rp in (((.16, .27), "red"), ((.30, .24), "amber"), ((.12, .05), "lime"), ((.34, .16), "cyan")): c.fill(c.disc(x, z, .011), rp, .9)
    c.fill(c.rect(.025, .014, .045, .036), "white", .95)
    c.text("GAP", .44, .262, .016, "white", .8, fnt="din", spacing=.2); c.text("+0.391", .44, .222, .032, "lime", .9, fnt="race")
    c.text("PIT IN", .44, .160, .016, "white", .8, fnt="din", spacing=.2); c.text("LAP 44", .44, .123, .026, "amber", .9, fnt="race")
    c.text("TRACK 31C  DRY", .44, .055, .013, "cyan", .9, fnt="din", spacing=.15, maxw=.12); c.done()


def build(m):
    d = m.lod
    # caster base with diamond plate top, and the flight case
    m.box((-.31, -.23, .07), (.31, .23, .11), "env_black", regs=dict(Z="basetop"), bevel=m.q(.006, 0, 0))
    for x in (-.26, .26):
        for y in (-.18, .18):
            if d < 2: m.box((x - .012, y - .012, .055), (x + .012, y + .012, .07), "env_chrome", skip="Z")
            cyl(m, (x - .015, y, .035), (x + .015, y, .035), .035, m.q(8, 6, 4), "rubber", "env_chrome", "ab", angle=50)
    m.box((-.21, -.20, .11), (.21, .06, .37), "env_black", regs=dict(y="case"), bevel=m.q(.010, 0, 0), skip="z")
    if d < 2: m.box((-.08, -.07, .37), (.08, -.03, .40), "env_black", skip="z")                         # case handle
    # the mast, the two monitors (tilted a little down) and the sunshade
    m.box((-.025, .085, .11), (.025, .135, 1.86), "redpaint", skip="z" if d else "")
    for k, z0 in enumerate(MZ):
        with m.at(T(0, .060, z0 + SH_ / 2) @ R(-6 if k else -3, 'X')):
            m.box((-SW_ / 2, -SD_, -SH_ / 2), (SW_ / 2, 0, SH_ / 2), "env_black", bevel=m.q(.008, 0, 0))
            quad(m, [(-SW_ / 2 + .02, -SD_ - .002, -SH_ / 2 + .02), (SW_ / 2 - .02, -SD_ - .002, -SH_ / 2 + .02), (SW_ / 2 - .02, -SD_ - .002, SH_ / 2 - .02), (-SW_ / 2 + .02, -SD_ - .002, SH_ / 2 - .02)],
                 ("board", "map")[1 - k] if False else ("map", "board")[k], orient=FR, ao=False)
            if d < 2: m.box((-.05, 0, -.06), (.05, .028, .06), "env_black", skip="Y")              # the mount
    with m.at(T(0, .0, 1.86) @ R(10, 'X')):
        m.box((-.36, -.20, 0), (.36, .10, .018), "env_black", regs=dict(Z="canopy"))
        m.box((-.36, -.206, -.034), (.36, -.20, .018), "redpaint", regs=dict(y="lip"), skip="Y")
    if d < 2: rod(m, (.30, .12, 1.88), (.30, .12, 2.10), .005, "env_black", sides=4); cyl(m, (.30, .12, 2.10), (.30, .12, 2.13), .010, 6, "env_red", "env_red", "b")
    m.col_box((-.31, -.23, 0), (.31, .23, .40)); m.col_box((-.36, -.20, .98), (.36, .14, 1.92))
