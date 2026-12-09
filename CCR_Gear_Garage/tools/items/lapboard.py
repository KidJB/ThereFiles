"""CCR-013 Pit Wall Lap Board: the board the crew holds out over the pit wall: slot-in number tiles, a taped pole, a weighted base and a stopwatch on a lanyard."""
from items.common import *

PLACE = "floor"
SHOT = dict(az=-24, el=10)
CLOSE = (-20, 8, .30, (0, -.05, 1.36))
LAYOUT = dict(tex=[
    tex("LapBoard", (256, 256), reg=dict(board=(0, 0, 160, 200), tiles=(162, 0, 256, 200), back=(0, 202, 96, 256), plate=(98, 202, 152, 256), watch=(154, 202, 202, 250),
                                         env_alu=(204, 202, 256, 222), env_black=(204, 224, 256, 240), env_red=(204, 242, 256, 256))),
    tex("LapBoardBase", (128, 64), reg=dict(rub=(0, 0, 64, 64), grip=(66, 0, 128, 40), strap=(66, 42, 128, 64)))])
BW, BH, B0, BY0, BY1 = .640, .800, .920, -.036, -.008                         # board width, height, bottom, front and back
ROWS = [("CCR07", "red"), (" P 1 ", "yellow"), ("+ 2.4", "white"), ("L 1 2", "white")]
RZ = [B0 + .620, B0 + .465, B0 + .310, B0 + .155]; RH, RW = .130, .560          # row centres, tile row height and width


def paint(A):
    a, b = A
    fill_std(A, dict(env_alu=("env", "alu", .9, .58), env_black=("env", "black", 1, .36), env_red=("env", "red", .95), rub=("rubber", .40), strap=("fabric", "red", .48, 24)))
    c = Cv(a, "board", BW, BH, lambda h, w: brushed(h, w, "graphite", .40, .10, 4, 1, .03), key="lapboard")
    c.fill(c.rect(0, BH - .110, BW, BH), "red", .50); c.fill(c.rect(0, BH - .114, BW, BH - .110), "white", .9)
    c.logo(BW / 2, BH - .055, .420, .080, "print", mark="wide", name="Board front, header")
    for z in RZ:                                                            # the slots the tiles sit in: a lit lower lip, a shadow above
        z = z - B0; c.fill(c.rect(.030, z - RH / 2 - .012, BW - .030, z + RH / 2 + .012, .006), "black", .06); c.up(c.rect(.030, z - RH / 2 - .016, BW - .030, z - RH / 2 - .008), "alu", .66, .002)
    for x in (.016, BW - .016):
        for z in np.arange(.06, BH - .12, .155): c.bolt(x, z, .006, "phillips", "steel", .6)
    c.scuffs(18, 6, .06, .06, .0016); c.done()
    # the tiles, four rows stacked in one region (top row first)
    c = Cv(a, "tiles", RW, 4 * RH, lambda h, w: flatc(h, w, "black", .08), key="lapboard")
    for k, (t, rp) in enumerate(ROWS):
        zc = (3.5 - k) * RH; n = len(t); tw = RW / n
        for i, ch in enumerate(t):
            x0 = i * tw + .006; tile = c.rect(x0, zc - RH / 2 + .008, x0 + tw - .012, zc + RH / 2 - .008, .006)
            lv = dict(red=.50, yellow=.56, white=.92)[rp]; c.up(tile, rp, lv + .04 * np.sin(c.Z * 40 + i), .003, .3, .5)
            if ch.strip(): ink = "white" if rp == "red" else "black"; M_ = c.text_m(ch, x0 + tw / 2 - .006, zc, .082, "din"); c.fill(M_, ink, .97 if ink == "white" else .08)
        c.scuffs(6, k + 3, .05, .04, .0014)
    c.done()
    c = Cv(a, "back", BW, BH, lambda h, w: brushed(h, w, "alu", .58, .14, 6), key="lapboard"); c.dark(c.frame(.04, .04, BW - .04, BH - .04, .006, .02), .6)
    c.logo(BW / 2, BH * .62, .330, .210, "print", mark="stack", name="Board back, middle")
    c.fill(c.rect(.12, .17, .52, .26, .004), "yellow", .55, .95); c.text("BOX  BOX  BOX", BW / 2, .215, .046, "black", .1, fnt="impact", rot=2)   # gaffer tape with a marker message
    c.text("CCR PIT CREW", BW / 2, .110, .028, "black", .2, fnt="din", spacing=.12); c.done()
    c = Cv(a, "plate", .34, .34, lambda h, w: brushed(h, w, "steel", .58, .12, 7)); c.down(c.ring(.17, .17, .162, .004), .55)
    c.logo(.17, .17, .250, .250, "engrave", mark="badge", name="Weight plate on the base"); [c.bolt(.17 + .145 * math.sin(t), .17 + .145 * math.cos(t), .008, "hex") for t in np.linspace(0, TAU, 6, endpoint=False) + .5]; c.done()
    c = Cv(a, "watch", .090, .090, lambda h, w: flatc(h, w, "white", .92), key="lapboard"); o = .045
    c.fill(c.ring(o, o, .043, .004), "black", .2); q = np.arctan2(c.X - o, c.Z - o); dd = np.hypot(c.X - o, c.Z - o)
    c.fill(c.sdf(np.abs(((q / TAU * 60 + .5) % 1) - .5) * TAU * dd / 60 - .0006) * (dd > .035) * (dd < .040), "black", .2)
    c.fill(c.rect(o - .026, o - .022, o + .026, o - .008, .003), "lime", .30); c.text("1:23.4", o, o - .015, .0075, "black", .1, fnt="mono")
    c.logo(o, o + .014, .036, .016, "print", mark="ccr", name="Stopwatch face"); c.fill(c.line([(o, o), (o + .024, o + .026)], .0016), "red", .55); c.fill(c.disc(o, o, .003), "red", .5); c.done()
    c = Cv(b, "grip", .14, .30, lambda h, w: fabric(h, w, "black", .40, 40)); [c.fill(c.rect(-1, z, 1, z + .022), "red", .50) for z in (.02, .276)]
    for z in np.arange(.05, .27, .028): c.dark(c.line([(0, z), (.14, z + .010)], .0016), .55)
    c.done()


def build(m):
    d = m.lod; n = m.q(18, 12, 8)
    # weighted base: rubber ring, steel plate with the badge
    m.lathe([(.075, .094), (.180, .084), (.236, .072), (.252, .046), (.246, .012), (.230, 0)] if d < 1 else [(.08, .094), (.236, .072), (.25, .02), (.23, 0)] if d < 2 else [(.08, .094), (.25, .04), (.23, 0)], n, "rub", angle=45)
    disk(m, (0, 0, .086 if d < 1 else .090), .168, n, "plate", n=UP, up=(0, 1, 0)) if d < 2 else None
    if d < 1:
        cyl(m, (0, .012, .086), (0, .012, .118), .040, 10, "env_black", caps="b")          # the socket the pole stands in
    # the pole: taped grip, clamps to the board
    cyl(m, (0, .012, .086), (0, .012, B0 + BH - .030), .017, m.q(8, 6, 4), "env_alu", caps="b")
    if d < 2: cyl(m, (0, .012, .460), (0, .012, .760), .0215, m.q(10, 6), "grip", caps="")
    for z in ((B0 + .060, B0 + BH - .080) if d < 2 else ()): m.box((-.045, BY1, z - .022), (.045, .034, z + .022), "env_black", skip="y", bevel=m.q(.004, 0))
    # the board and its four rows of tiles
    m.box((-BW / 2, BY0, B0), (BW / 2, BY1, B0 + BH), "env_alu", regs=dict(y="board", Y="back"), bevel=m.q(.005, .004, 0))
    for k, z in enumerate(RZ if d < 2 else ()):
        m.box((-RW / 2, BY0 - .010, z - RH / 2), (RW / 2, BY0, z + RH / 2), "env_black", regs=dict(y="tiles"), skip="Y", uvs_for={"y": lambda ua, va, k=k: (ua, (k + 1 - va) / 4)})
    if d >= 2: quad(m, [(-RW / 2, BY0 - .002, RZ[-1] - RH / 2), (RW / 2, BY0 - .002, RZ[-1] - RH / 2), (RW / 2, BY0 - .002, RZ[0] + RH / 2), (-RW / 2, BY0 - .002, RZ[0] + RH / 2)], "tiles", orient=FR)
    if d < 1:                                                               # a grab bar along the top, stopwatch on a lanyard from the lower corner
        m.tube([(-.20, BY1 - .010, B0 + BH - .010), (-.17, BY1 - .012, B0 + BH + .055), (.17, BY1 - .012, B0 + BH + .055), (.20, BY1 - .010, B0 + BH - .010)], .012, 6, "env_black", caps=False, angle=100)
        x, y = -.230, BY0 - .018; zt = B0 + .010
        m.tube([(x - .012, BY0 + .002, B0 + .004), (x - .016, y, zt - .060), (x, y - .004, zt - .118), (x + .016, y, zt - .060), (x + .012, BY0 + .002, B0 + .004)], .0035, 3, "strap", caps=False, angle=120)
        cyl(m, (x, y + .010, zt - .165), (x, y - .010, zt - .165), .045, 14, "env_black", "watch", "b", up=Z)
        cyl(m, (x, y, zt - .118), (x, y, zt - .110), .007, 6, "env_alu", caps="b"); cyl(m, (x + .030, y, zt - .132), (x + .036, y, zt - .126), .005, 5, "env_red", caps="b")
    m.col_pts([pol(30 * i, .25, z) for i in range(12) for z in (0, .095)]); m.col_box((-.02, -.008, .09), (.02, .03, B0)); m.col_box((-BW / 2, BY0 - .010, B0), (BW / 2, .034, B0 + BH + .06))
