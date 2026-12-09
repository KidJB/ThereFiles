"""CCR-012 Nitro Energy Six-Pack: CCR NITRO drink in three flavours, five cans in a printed carrier and the sixth pulled out, its tab open."""
from items.common import *

PLACE = "table"
SHOT = dict(az=-30, el=14)
CLOSE = (-26, 14, .50, (.20, -.14, .14))
LAYOUT = dict(tex=[
    tex("SixPack", (256, 256), reg=dict(lab_red=(0, 0, 128, 100), lab_lime=(128, 0, 256, 100), lab_blue=(0, 102, 128, 202), lid=(130, 102, 180, 152), lid_open=(182, 102, 232, 152),
                                        card=(130, 154, 256, 178), card_in=(130, 180, 256, 202), box_end=(0, 204, 128, 256), env_alu=(130, 204, 256, 230), hand=(130, 232, 256, 256))),
    tex("SixPackHandle", (128, 128), "cutout", reg=dict(handle=(0, 0, 128, 128))),
    tex("SixPackSide", (256, 64), reg=dict(box_side=(0, 0, 256, 64)))])
R, HC = .060, .220                                                           # can radius and height (a standard can, 1.8 times as large)
WB, DB, ZW = .190, .128, .115                                                # carrier half width, half depth, wall height
PB = [(-.186, 0), (.186, 0), (.186, .262), (.150, .330), (.110, .346), (-.110, .346), (-.150, .330), (-.186, .262)]   # handle board
HOLE = (-.056, .288, .056, .322)
FLAV = dict(lab_red=("red", "RED LINE", "black"), lab_lime=("lime", "GREEN FLAG", "black"), lab_blue=("blue", "BLUE FLAG", "white"))
CANS = [((-.124, .064), "lab_red", -195), ((0, .064), "lab_lime", -170), ((.124, .064), "lab_blue", -188), ((-.124, -.064), "lab_blue", -176), ((0, -.064), "lab_red", -186)]


def label(c, reg):
    rp, name, ink = FLAV[reg]; W, H = c.W, c.H; cx = W / 2
    c.img[:] = painted(c.h, c.w, rp, .50, .0, .01, 5, .14) if rp != "lime" else painted(c.h, c.w, "lime", .40, .0, .01, 5, .14)
    c.img[:] = mix(c.img, ramp("black", np.full((c.h, c.w), .30)), c.poly([(cx - .075, 0), (cx + .005, 0), (cx + .095, H), (cx + .015, H)])[..., None] * .85)   # dark slash behind the lettering
    bolt = c.poly([(cx + .030, .200), (cx - .024, .118), (cx + .004, .118), (cx - .030, .030), (cx + .034, .128), (cx + .006, .128), (cx + .046, .200)])
    c.fill(np.clip(blur(bolt, .004 * c.p) * 3, 0, 1), "black", .1, .6); c.fill(bolt, "yellow" if rp != "lime" else "white", .66 if rp != "lime" else .96)
    c.logo(cx, .166, .104, .044, "print", mark="ccr", name="Can front, top")
    M_ = c.text_m("NITRO", cx, .116, .036, "race", skew=-.18); c.fill(np.clip(blur(M_, .005 * c.p) * 4, 0, 1), "black", .05, .9); c.fill(M_, "white", .97)
    c.fill(c.rect(cx - .062, .074, cx + .062, .094, .004), "white" if ink == "black" else "black", .94 if ink == "black" else .12); c.text(name, cx, .084, .012, ink, .12 if ink == "black" else .96, fnt="din", spacing=.10, maxw=.11)
    c.text("ENERGY DRINK", cx, .060, .0095, "white", .92, fnt="din", spacing=.18)
    c.img[:] = mix(c.img, checker(c.h, c.w, int(W / .008), max(1, int(H / .008))), c.rect(-1, .026, W + 1, .042)[..., None])     # checkered band right round
    c.logo(cx - .135, .110, .070, .070, "print", mark="badge", name="Can back, left")
    c.text("PIT STOP FUEL", cx + .136, .150, .0090, "white", .92, fnt="din", spacing=.12, maxw=.07); c.text("GEAR GARAGE", cx + .136, .132, .0090, "white", .92, fnt="din", spacing=.10, maxw=.07)
    for i, t in enumerate(("ZERO LAG", "FULL THROTTLE", "SHAKE OFF", "LAP TRAFFIC")): c.text(t, cx + .136, .108 - i * .013, .0068, "white", .80, fnt="din", maxw=.075)
    c.text("500 mL", cx + .136, .048, .0080, "white", .85, fnt="din")
    sh = np.clip(1 - np.abs(c.Z - .205) / .002, 0, 1)                         # rolled shoulder and the bare metal above it
    c.img[:] = mix(c.img, env(c.h, c.w, "alu", .9, .60), (c.Z > .190).astype(np.float32)[..., None]); c.img[:] = mix(c.img, env(c.h, c.w, "alu", .9, .55), (c.Z < .016).astype(np.float32)[..., None])
    c.done()


def paint(A):
    a, b, s = A
    RAMP["kraft"] = [(52, 30, 12), (110, 70, 34), (164, 116, 66), (202, 160, 108), (236, 212, 170)]
    for reg in FLAV: label(Cv(a, reg, TAU * R, HC, key="sixpack"), reg)
    for reg, open_ in (("lid", 0), ("lid_open", 1)):
        c = Cv(a, reg, .092, .092, lambda h, w: env(h, w, "alu", .7, .60), key="sixpack"); o = .046
        c.fill(c.ring(o, o, .043, .003), "alu", .85); c.down(c.ring(o, o, .038, .002), .7, .001)
        if open_: c.fill(c.poly([(o - .012, o + .004), (o + .012, o + .004), (o + .010, o + .026), (o - .010, o + .026)]), "black", .04); c.dark(c.poly([(o - .013, o + .003), (o + .013, o + .003), (o + .011, o + .028), (o - .011, o + .028)]), .7, .5)
        else: c.down(c.poly([(o - .011, o + .005), (o + .011, o + .005), (o + .009, o + .025), (o - .009, o + .025)]), .8, .0012)
        c.up(c.rect(o - .010, o - .022, o + .010, o + .006 if not open_ else o - .002, .008), "alu", .62 if not open_ else .70, .0016); c.fill(c.rect(o - .005, o - .016, o + .005, o - .008, .003), "alu", .30)
        c.up(c.disc(o, o + .000, .003), "alu", .75, .001); c.text("CCR", o, o - .030, .006, "black", .3, "engrave", fnt="din"); c.done()
    fill_std(A, dict(card=("flat", "kraft", .52), card_in=("flat", "kraft", .40), env_alu=("env", "alu", .9, .58), hand=("flat", "black", .3)))
    c = Cv(s, "box_side", 2 * WB, ZW, lambda h, w: flatc(h, w, "black", .30), key="sixpack")
    for x0, t_, rp, lv in ((.235, .040, "red", .50), (.285, .012, "red", .50), (.305, .006, "white", .9)): c.fill(c.poly([(x0, 0), (x0 + t_, 0), (x0 + t_ + .05, ZW), (x0 + .05, ZW)]), rp, lv)
    c.logo(.120, .060, .200, .060, "print", mark="wide", name="Carrier, both long sides")
    M_ = c.text_m("NITRO", .310, .074, .030, "race", skew=-.18); c.fill(M_, "white", .97); c.text("6 x 500 mL  ENERGY", .310, .040, .010, "white", .85, fnt="din", spacing=.1, maxw=.11)
    c.img[:] = mix(c.img, checker(c.h, c.w, int(2 * WB / .010), 1), c.rect(-1, ZW - .010, 1, ZW + 1)[..., None]); c.fill(c.rect(-1, -1, 1, .012), "red", .5); c.done()
    c = Cv(a, "box_end", 2 * DB, ZW, lambda h, w: flatc(h, w, "black", .30), key="sixpack"); c.fill(c.rect(-1, -1, 1, .012), "red", .5)
    c.logo(DB, .062, .090, .090, "print", mark="badge", name="Carrier, both ends"); c.img[:] = mix(c.img, checker(c.h, c.w, int(2 * DB / .010), 1), c.rect(-1, ZW - .010, 1, ZW + 1)[..., None]); c.done()
    # the handle board: see-through hand hole
    W_, H_ = .372, .346; c = Cv(b, "handle", W_, H_, lambda h, w: flatc(h, w, "black", .30), key="sixpack"); X0 = -.186
    c.fill(c.poly([(.20, 0), (.30, 0), (.24, .25), (.14, .25)]), "red", .48); c.fill(c.rect(-1, -1, 1, .012), "red", .5)
    c.logo(.186, .250, .150, .056, "print", mark="stack", name="Handle board, both faces, under the hand hole")
    hm = c.rect(HOLE[0] - X0, HOLE[1], HOLE[2] - X0, HOLE[3], .016); c.fill(c.frame(HOLE[0] - X0 - .006, HOLE[1] - .006, HOLE[2] - X0 + .006, HOLE[3] + .006, .006, .02), "red", .55); c.done()
    ys, xs = b.box("handle"); h, w = b.dim("handle"); b.a[ys, xs, 3] = np.clip(resize(1 - hm, h, w), 0, 1)


def can(m, x, y, reg, turn, prof, lid, seg):
    with m.at(T(x, y, 0)):
        wrap(m, prof, seg, reg, per=seg, turn=turn, gs=[1 - z / HC for r, z in prof], angle=60)
        r_, z_ = prof[-1]; disk(m, (0, 0, z_), r_, seg, lid, n=UP)


def build(m):
    d = m.lod; sc, sl = m.q(10, 8, 6), m.q(12, 8, 6)
    top = [(R, .100), (R, .190), (.051, .211), (.050, .220), (.046, .216)] if d < 1 else [(R, .100), (R, .190), (.050, .220)] if d < 2 else [(R, .10), (.05, .22)]
    for (x, y), reg, t in CANS: can(m, x, y, reg, t, top, "lid", sc)
    full = [(.046, 0), (.055, .005), (R, .018), (R, .190), (.051, .211), (.050, .220), (.046, .216)] if d < 1 else [(.050, 0), (R, .018), (R, .190), (.050, .220)] if d < 2 else [(R, 0), (R, .19), (.05, .22)]
    can(m, .300, -.105, "lab_red", -212, full, "lid_open", sl)
    # carrier: printed walls, a rim, the inside you can see where a can is missing
    m.box((-WB, -DB, 0), (WB, DB, ZW), "card", regs=dict(y="box_side", Y="box_side", x="box_end", X="box_end", z="card"), skip="Z")
    O = [(-WB, -DB), (WB, -DB), (WB, DB), (-WB, DB)]; I = [(x * (WB - .004) / WB, y * (DB - .004) / DB) for x, y in O]
    if d < 2:
        skin(m, [[(x, y, ZW) for x, y in O], [(x, y, ZW) for x, y in I]], "card", lambda p: (.5, .5), closed=True, orient=UP, angle=20)
        skin(m, [[(x, y, ZW) for x, y in I], [(x, y, .004) for x, y in I]], "card_in", lambda p: (.5, .5), closed=True, orient=("to", (0, 0, .06)), angle=20)
        quad(m, [(.062, -.124, .004), (.186, -.124, .004), (.186, 0, .004), (.062, 0, .004)], "card_in", orient=UP)
        quad(m, [(.062, -.124, .004), (.062, 0, .004), (.062, 0, .100), (.062, -.124, .100)], "card_in", orient=RT)
    UV = lambda x, z: ((x - PB[0][0]) / .372, (.346 - z) / .346)
    slab(m, PB, -.003, .003, "handle", "card", UV, back="handle")
    if d < 1:                                                                # a black grip strip along the top edge
        m.box((-.110, -.0045, .338), (.110, .0045, .349), "hand", skip="")
    m.col_box((-WB, -DB, 0), (WB, DB, ZW)); m.col_box((-.19, -.01, 0), (.19, .01, .35)); m.col_box((.24, -.165, 0), (.36, -.045, HC)); m.col_box((-.19, -DB, ZW), (.19, DB, HC))
