"""CCR-016 Podium Medal Display: gold, silver and bronze CCR medals on striped ribbons, hung from a gold bar over a 2-1-3 podium."""
from items.common import *

PLACE = "table"
SHOT = dict(az=-20, el=12)
CLOSE = (-14, 8, .40, (0, .02, .30))
LAYOUT = dict(tex=[tex("Podium", (256, 256), reg=dict(
    m1=(0, 0, 96, 96), m2=(98, 0, 178, 80), m3=(180, 0, 256, 76), env_black=(0, 98, 96, 130), mb1=(98, 82, 146, 130), mb2=(148, 82, 196, 130), mb3=(198, 82, 246, 130),
    steps=(0, 132, 256, 190), plinth=(0, 192, 256, 214), header=(0, 216, 128, 256), ribbon=(130, 216, 192, 256), env_gold=(194, 216, 256, 230), env_silver=(194, 232, 256, 244), env_bronze=(194, 246, 256, 256)))])
XS0, WS, Z1, HS = -.210, .420, .125, .095                                    # the three step fronts share one picture
STEPS = [(-.210, -.070, .090), (-.070, .070, .125), (.070, .210, .070)]       # x from, x to, top: 2nd, 1st, 3rd
MEDALS = [(0, .300, .054, "m1", "mb1", "env_gold", "gold", "1ST"), (-.140, .262, .046, "m2", "mb2", "env_silver", "chrome", "2ND"), (.140, .248, .043, "m3", "mb3", "env_bronze", "bronze", "3RD")]
YM, YP, ZB = .040, .062, .455                                                # medals, posts, the bar


def paint(A):
    a = A[0]
    fill_std(A, dict(env_black=("env", "black", 1, .36), env_gold=("env", "gold", .8, .64), env_silver=("env", "chrome", .8, .62), env_bronze=("env", "bronze", .85, .62)))
    for x, z, r, fr, bk, env_, rp, t in MEDALS:
        R_ = r * .84; c = Cv(a, fr, 2 * R_, 2 * R_, lambda h, w: brushed(h, w, rp if rp != "chrome" else "steel", .62, .06, 3), key="podium"); o = R_
        dd = np.hypot(c.X - o, c.Z - o); c.img[:] = np.clip(c.img * (1.08 - .35 * (dd / R_) ** 2)[..., None], 0, 1)
        c.down(c.ring(o, o, R_ * .86, R_ * .025), .7, R_ * .02); c.up(ic_laurel(c, o, o - R_ * .02, R_ * 1.55, 7, 40), rp, .66, R_ * .03, .6, .5)
        c.logo(o, o + R_ * .12, R_ * .95, R_ * .44, "up", rp, .74, mark="ccr", name=f"Medal {t}, front")
        c.text(t, o, o - R_ * .38, R_ * .20, rp, .78, "up", fnt="din", spacing=.06); c.up(ic_star(c, o, o + R_ * .64, R_ * .26), rp, .80, R_ * .03)
        c.done()
        c = Cv(a, bk, 2 * R_, 2 * R_, lambda h, w: brushed(h, w, rp if rp != "chrome" else "steel", .56, .06, 5), key="podium")
        c.down(c.ring(o, o, R_ * .86, R_ * .025), .7, R_ * .02); c.text("CCR", o, o + R_ * .36, R_ * .26, "black", .2, "engrave", fnt="din", spacing=.1)
        c.text("GEAR GARAGE", o, o + R_ * .02, R_ * .13, "black", .2, "engrave", fnt="din", spacing=.1, maxw=R_ * 1.4); c.text("PODIUM  " + t, o, o - R_ * .26, R_ * .13, "black", .2, "engrave", fnt="din", maxw=R_ * 1.3); c.text("No. 016", o, o - R_ * .52, R_ * .11, "black", .2, "engrave", fnt="din"); c.done()
    # the step fronts: black lacquer, gold numbers, the winner's laurel
    c = Cv(a, "steps", WS, HS, lambda h, w: painted(h, w, "black", .38, .06, .01, 4, .05), key="podium"); Z_ = lambda z: z - .030
    for (x0, x1, top), n in zip(STEPS, "213"):
        cx = (x0 + x1) / 2 - XS0; h = Z_(top); c.fill(c.rect(x0 - XS0, h - .006, x1 - XS0, h), "gold", .66); c.fill(c.rect(x0 - XS0 + .001, -1, x0 - XS0 + .003, h), "black", .05)
        c.up(c.text_m(n, cx, h * .52 + (.004 if n == "1" else 0), dict(zip("213", (.034, .040, .026)))[n], "din"), "gold", .70, .003, .6, .5)
    c.up(ic_laurel(c, .210, .052, .082, 7, 44), "gold", .66, .002, .6, .5); c.logo(.210, .012, .060, .014, "print", mark="name", name="Top step, under the 1")
    c.done()
    c = Cv(a, "plinth", .460, .030, lambda h, w: brushed(h, w, "gold", .60), key="podium"); c.logo(.080, .015, .110, .022, "engrave", mark="wide", name="Plinth front, left")
    c.text("CCR CHAMPIONSHIP  PODIUM COLLECTION", .290, .015, .0090, "black", .1, "engrave", fnt="din", spacing=.10, maxw=.30); c.done()
    c = Cv(a, "header", .170, .043, lambda h, w: painted(h, w, "black", .36, .05), key="podium"); c.fill(c.frame(.002, .002, .168, .041, .002, .004), "gold", .7)
    c.logo(.050, .0215, .072, .032, "print", mark="stack", name="Header on the bar"); c.text("CHAMPIONS", .118, .0215, .0105, "gold", .72, fnt="din", spacing=.08, maxw=.085); c.done()
    c = Cv(a, "ribbon", .120, .024, lambda h, w: fabric(h, w, "red", .50, 50), key="podium")
    for z, rp, lv in ((.0, "white", .9), (.0205, "white", .9)): c.fill(c.rect(-1, z, 9, z + .0035), rp, lv)
    c.fill(c.rect(-1, .0105, 9, .0135), "black", .3)
    for x in np.arange(.010, .12, .030): c.text("CCR", x, .012, .0052, "white", .95, fnt="din")
    c.done()


def medal(m, x, z, r, fr, bk, env_, d):
    seg = m.q(14, 10, 8); t = .0045
    with m.at(frame((x, YM, z), FR, X)):                                    # local +Z faces the front, local +Y is up
        m.lathe([(r * .84, t), (r, t * .35), (r, -t * .35), (r * .84, -t)] if d < 1 else [(r, t), (r, -t)], seg, env_, angle=50)
        R_ = r * .84 if d < 1 else r; disk(m, (0, 0, t), R_, seg, fr, n=UP); disk(m, (0, 0, -t), R_, seg, bk, n=DN)
        if d < 2: m.box((-.006, r - .004, -.0035), (.006, r + .010, .0035), env_)


def ribbon(m, x, ztop, d):
    """Two striped strips from the bar down to the medal's ring, crossing into a V."""
    for s in (-1, 1):
        top, bot = Vector((x + s * .024, YP - .010, ZB - .004)), Vector((x - s * .004, YM + .001, ztop))
        w = Vector((.0115, 0, 0)); bend = Vector((0, -.006, 0))
        L = [top - w, (top + bot) / 2 - w + bend, bot - w * .6] if d < 1 else [top - w, bot - w * .6]; R_ = [top + w, (top + bot) / 2 + w + bend, bot + w * .6] if d < 1 else [top + w, bot + w * .6]
        strip(m, [tuple(p) for p in L], [tuple(p) for p in R_], "ribbon", uv=lambda f, g: (f, g), orient=FR, angle=60)


def build(m):
    d = m.lod
    m.box((-.230, -.090, 0), (.230, .090, .030), "env_black", regs=dict(y="plinth"), bevel=m.q(.004, 0, 0))
    for x0, x1, top in STEPS:
        m.box((x0, -.075, .030), (x1, .070, top), "env_black", skip="z", bevel=m.q(.003, 0, 0),
              regs=dict(y="steps"), uvs_for={"y": lambda ua, va, x0=x0, x1=x1, top=top: ((x0 + ua * (x1 - x0) - XS0) / WS, (Z1 - (.030 + va * (top - .030))) / HS)})
    # the gold frame
    for s in (-1, 1):
        cyl(m, (s * .215, YP, .030), (s * .215, YP, ZB + .020), .0075, m.q(8, 6, 4), "env_gold", caps="b")
        if d < 1: cyl(m, (s * .215, YP, .030), (s * .215, YP, .046), .016, 8, "env_gold", caps="b"); m.bead((s * .215, YP, ZB + .030), .012, "env_gold")
    cyl(m, (-.226, YP, ZB), (.226, YP, ZB), .0085, m.q(8, 6, 4), "env_gold", caps="ab")
    if d < 2: m.box((-.085, YP - .006, ZB + .010), (.085, YP + .006, ZB + .053), "env_gold", regs=dict(y="header"), skip="z")
    for x, z, r, fr, bk, env_, rp, t in MEDALS:
        medal(m, x, z, r, fr, bk, env_, d); ribbon(m, x, z + r + .006, d)
    m.col_box((-.23, -.09, 0), (.23, .09, .030)); m.col_box((-.21, -.075, .03), (.21, .07, .125)); m.col_box((-.23, YP - .012, .03), (.23, YP + .012, ZB + .06)); m.col_box((-.19, YM - .008, .20), (.19, YM + .008, ZB))
