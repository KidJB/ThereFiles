"""CCR-061 Victory Lane Arch: a walk-through victory lane gate on a checkered platform: black and gold pillars with glowing gold light strips, a glowing
VICTORY LANE marquee header readable from both sides with a row of bulbs, a gold CCR crest on top and two checkered flags crossed behind it."""
from items.common import *

PLACE = "floor"
SHOT = dict(az=-22, el=8)
CLOSE = (-8, 6, .40, (0, -.10, 2.75))
LAYOUT = dict(tex=[tex("VictoryArch", (128, 256), reg=dict(pillar=(0, 0, 48, 256), floorchk=(50, 0, 128, 64), crest=(50, 66, 128, 144), flagchk=(50, 146, 128, 194),
                                                         env_gold=(50, 196, 128, 206), env_black=(50, 208, 128, 218), env_chrome=(50, 220, 128, 230), goldtrim=(50, 232, 128, 242))),
                   tex("VictoryGlow", (256, 256), "glow", reg=dict(header=(0, 0, 256, 64), headerback=(0, 66, 256, 130), bulbs=(0, 132, 256, 148), strip=(0, 150, 64, 158)))])
PX, PW_, PZ, HZ0, HZ1, HD = 1.15, .30, 2.30, 2.30, 2.85, .26                     # pillar centre x and width, pillar top, header bottom and top, header depth
CREST = [(-.34, .62), (.34, .62), (.36, .30), (.24, .10), (0, 0), (-.24, .10), (-.36, .30)]


def header(c, back=False):
    c.img[:] = np.array([.10, .01, .01], np.float32); c.fill(c.frame(.03, .03, c.W - .03, c.H - .03, .018, .02), "amber", .72)
    for x0 in (.06, c.W - .30):
        for i in range(6):
            for j in range(3): c.fill(c.rect(x0 + i * .04, .12 + j * .10, x0 + i * .04 + .04, .12 + j * .10 + .10), "white" if (i + j) % 2 else "black", .95 if (i + j) % 2 else .02)
    M = c.text_m("VICTORY LANE", c.W / 2, .32, .22, "race", spacing=.08, maxw=c.W - .80); c.fill(np.clip(blur(M, 3) * 3, 0, 1), "amber", .5, .8); c.fill(M, "white", .98)
    c.text("CCR GEAR GARAGE  CHAMPIONS ONLY" if not back else "CCR GEAR GARAGE  WINNERS CIRCLE", c.W / 2, .105, .045, "amber", .80, fnt="race", spacing=.15, maxw=c.W - .9)


def paint(A):
    a, g = A
    fill_std(A[:1], dict(env_gold=("env", "gold", .75, .64), env_black=("env", "black", 1, .30), env_chrome=("env", "chrome"), goldtrim=("env", "gold", .9, .55)))
    c = Cv(a, "floorchk", 2.8, 1.0, lambda h, w: checker(h, w, 14, 5), key="victoryarch"); c.done()
    c = Cv(a, "flagchk", .60, .40, lambda h, w: checker(h, w, 8, 5)); c.done()
    c = Cv(a, "pillar", PW_, PZ, lambda h, w: painted(h, w, "black", .14, .05, .01))
    for x in (.02, PW_ - .04): c.fill(c.rect(x, -1, x + .02, 9), "gold", .70)
    for z0 in (.10, PZ - .30):
        for i in range(4):
            for j in range(4): c.fill(c.rect(.05 + i * .05, z0 + j * .05, .10 + i * .05, z0 + j * .05 + .05), "white" if (i + j) % 2 else "black", .9 if (i + j) % 2 else .05)
    c.text("CCR", PW_ / 2, 1.30, .14, "gold", .72, fnt="race", spacing=.06, rot=90, maxw=.50); c.text("CHAMPIONS", PW_ / 2, .72, .055, "white", .9, fnt="race", spacing=.12, rot=90, maxw=.55); c.done()
    c = Cv(a, "crest", .72, .62, lambda h, w: env(h, w, "gold", .75, .64))
    loc = [(x + .36, z) for x, z in CREST]; c.fill(c.line([(x * .92 + .36 * .08, z * .92 + .03) for x, z in loc], .012, closed=True), "bronze", .40)
    c.fill(c.rect(.11, .32, .61, .52, .02), "black", .10); c.logo(.36, .42, .44, .17, "print", mark="ccr", name="Crest")
    c.text("LEGEND", .36, .22, .050, "bronze", .38, fnt="race", spacing=.15, maxw=.40); c.done()
    c = Cv(g, "header", 2 * PX + PW_, HZ1 - HZ0, None, key="victoryglow"); header(c); c.done()
    c = Cv(g, "headerback", 2 * PX + PW_, HZ1 - HZ0, None); header(c, True); c.done()
    c = Cv(g, "bulbs", 2 * PX + PW_, .05, None); c.img[:] = np.array([.05, .03, .01], np.float32)
    for i in range(48): c.fill(c.disc((i + .5) * c.W / 48, .025, .016), "white" if i % 2 else "amber", .95)
    c.done()
    h, w = g.dim("strip"); g.put("strip", np.ones((h, w, 3), np.float32) * np.array([1.0, .78, .30], np.float32))


def flag(m, base, top, side, FW=.60, FH=.40):
    rod(m, base, top, .012, "env_chrome", sides=4); cyl(m, top, (top[0], top[1], top[2] + .05), .025, 6, "env_gold", "env_gold", "b", r2=.006)
    t, b = Vector(top), Vector(base); dv = (t - b).normalized(); A_, B_ = t - dv * (FH + .03), t - dv * .03; e = Vector((side, 0, 0)); e = (e - dv * e.dot(dv)).normalized()
    us = [0, .5, 1] if m.lod < 2 else [0, 1]; off = lambda u: e * FW * u + Vector((0, .04 * math.sin(u * math.pi * 1.4), -.05 * u))
    bot, tp = [A_ + off(u) for u in us], [B_ + off(u) for u in us]
    for k in range(len(us) - 1):
        i, j = (k, k + 1) if side > 0 else (k + 1, k); f_, b_ = Vector((0, -.003, 0)), Vector((0, .003, 0))
        quad(m, [bot[i] + f_, bot[j] + f_, tp[j] + f_, tp[i] + f_], "flagchk", orient=FR, ao=False); quad(m, [bot[j] + b_, bot[i] + b_, tp[i] + b_, tp[j] + b_], "flagchk", orient=BK, ao=False)


def build(m):
    d = m.lod
    m.box((-1.40, -.50, 0), (1.40, .50, .08), "env_black", regs=dict(Z="floorchk"), bevel=m.q(.012, 0, 0), skip="z")
    for s in (-1, 1):
        x = s * PX
        m.box((x - PW_ / 2, -PW_ / 2, .08), (x + PW_ / 2, PW_ / 2, PZ), "env_black", regs=dict(x="pillar", X="pillar", y="pillar", Y="pillar"), skip="zZ")
        m.box((x - PW_ / 2 - .03, -PW_ / 2 - .03, .08), (x + PW_ / 2 + .03, PW_ / 2 + .03, .20), "goldtrim", bevel=m.q(.008, 0, 0), skip="z")
        if d < 2:
            for yy, o in ((-PW_ / 2 - .002, FR), (PW_ / 2 + .002, BK)):
                for dx in (-.10, .10):
                    xs = (x + dx - .008, x + dx + .008) if o is FR else (x + dx + .008, x + dx - .008)
                    quad(m, [(xs[0], yy, .25), (xs[1], yy, .25), (xs[1], yy, PZ - .05), (xs[0], yy, PZ - .05)], "strip", orient=o, ao=False)
    W = PX + PW_ / 2
    m.box((-W, -HD / 2, HZ0), (W, HD / 2, HZ1), "env_black", skip="yY", bevel=m.q(.010, 0, 0))
    quad(m, [(-W, -HD / 2, HZ0), (W, -HD / 2, HZ0), (W, -HD / 2, HZ1), (-W, -HD / 2, HZ1)], "header", orient=FR, ao=False)
    quad(m, [(W, HD / 2, HZ0), (-W, HD / 2, HZ0), (-W, HD / 2, HZ1), (W, HD / 2, HZ1)], "headerback", orient=BK, ao=False)
    if d < 2:
        for yy, o in ((-HD / 2 - .002, FR), (HD / 2 + .002, BK)):
            xs = (-W + .05, W - .05) if o is FR else (W - .05, -W + .05)
            quad(m, [(xs[0], yy, HZ0 - .05), (xs[1], yy, HZ0 - .05), (xs[1], yy, HZ0), (xs[0], yy, HZ0)], "bulbs", orient=o, ao=False)
        for s in (-1, 1): flag(m, (s * .20, .06, HZ1 - .02), (s * .70, .06, HZ1 + .95), s)
    m.box((-.55, -HD / 2 - .02, HZ1), (.55, HD / 2 + .02, HZ1 + .06), "goldtrim", bevel=m.q(.008, 0, 0), skip="z")
    with m.at(T(0, 0, HZ1 + .06)):
        m.prism(CREST, -.06, .06, "crest", side_reg="env_gold", bevel=m.q(.012, 0, 0), back_reg="env_gold", angle=40)
    m.col_box((-1.40, -.50, 0), (1.40, .50, .08))
    for s in (-1, 1): m.col_box((s * PX - PW_ / 2, -PW_ / 2, .08), (s * PX + PW_ / 2, PW_ / 2, PZ))
    m.col_box((-W, -HD / 2, HZ0), (W, HD / 2, HZ1 + .70))
