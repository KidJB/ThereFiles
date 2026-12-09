"""CCR-005 Pro Rolling Tool Chest: a roller cabinet and top chest, one drawer out, the lid up over a lit tool tray."""
from items.common import *

PLACE = "floor"
CLOSE = (-24, 24, .42, (-.10, -.25, 1.05))
LAYOUT = dict(tex=[
    tex("ToolChest", (256, 256), reg=dict(base=(0, 0, 182, 124), top=(0, 126, 182, 184), side=(184, 0, 256, 106), env_red=(184, 108, 254, 136), env_alu=(184, 138, 254, 166), env_black=(184, 168, 254, 196), side2=(0, 186, 60, 238), tray=(62, 186, 182, 230), bump=(184, 198, 218, 226), hub=(220, 198, 254, 232), dark=(184, 234, 254, 255), plate=(62, 232, 182, 255), strut=(0, 240, 60, 255))),
    tex("ToolChestLid", (256, 128), reg=dict(lid=(0, 0, 168, 64), till=(0, 66, 168, 128), worktop=(170, 0, 256, 40), lidtop=(170, 42, 256, 88), foam2=(170, 90, 256, 128)))])
W, D, Z0, Z1, Z2, Z3 = 1.160, .520, .130, .920, .955, 1.330                  # cabinet width and depth; heights of its parts
TW, TD = 1.100, .440
LB = [(.100, .895), (.100, .790), (.130, .685), (.170, .550), (.215, .375)]; RB_ = [(.100, .895), (.100, .790), (.130, .685)]   # drawers: (height, top)


def drawer(c, x0, z1, w, h, rp="red", lv=.50):
    """A drawer front: shadow gap, slightly domed face."""
    c.fill(c.rect(x0 - .004, z1 - h - .004, x0 + w + .004, z1 + .002), "black", .08); M_ = c.rect(x0, z1 - h + .002, x0 + w, z1 - .002, .004); c.up(M_, rp, np.clip(lv + .9 * (c.Z - (z1 - h / 2)), 0, 1), .003, .35, 0)


def paint(A):
    a, b = A
    fill_std(A, dict(env_red=("env", "red", .95), env_alu=("env", "alu", .9, .58), env_black=("env", "black", 1, .38), bump=("rubber", .40), dark=("flat", "black", .10), strut=("brushed", "steel", .6)))
    c = Cv(a, "base", W, Z1 - Z0, lambda h, w: painted(h, w, "black", .40, .04), key="toolchest"); z = lambda v: v - Z0
    for h, t in LB: drawer(c, .030, z(t), .700, h - .004)
    for h, t in RB_: drawer(c, .750, z(t), .380, h - .004)
    drawer(c, .750, z(.550), .380, .386); c.fill(c.rect(.030, z(.165) - .0, .730, z(.160)), "black", .1)
    c.fill(c.rect(.772, z(.188), 1.108, z(.500), .012), "black", .38); c.fill(c.frame(.772, z(.188), 1.108, z(.500), .006, .012), "alu", .72)                      # logo panel on the locker door
    c.logo(.940, z(.344), .290, .290, "print", mark="badge", blank=lambda c: (c.up(ic_wrenches(c, .940, z(.344), .250), "alu", .70, .005)), name="Locker door, front")
    for i in range(5): h, t = LB[i]; c.text(("SOCKETS", "WRENCHES", "PLIERS", "AIR TOOLS", "HEAVY STUFF")[i], .135, z(t - h + .034), .030, "white", .86, fnt="din", maxw=.18)
    for i in range(3): h, t = RB_[i]; c.text(("BITS", "GAUGES", "LUG NUTS")[i], .860, z(t - h + .034), .030, "white", .86, fnt="din", maxw=.18)
    clip = sum(c.rect(.030, z(t - h) + .006, .730, z(t) - .004) for h, t in LB[2:]); ST = lambda a_, t_: c.fill(c.poly([(a_, z(.690)), (a_ + t_, z(.690)), (a_ + t_ + .225, z(.160)), (a_ + .225, z(.160))]) * clip, "white", .86); ST(.330, .085); ST(.435, .022)
    c.up(c.disc(1.085, z(.906), .010), "steel", .7, .004); c.fill(c.rect(1.083, z(.901), 1.087, z(.911)), "black", .1); c.scuffs(24, 8, .08, .05, .0016); c.done()
    c = Cv(a, "top", TW, Z3 - Z2, lambda h, w: painted(h, w, "black", .40, .04), key="toolchest"); hh = Z3 - Z2; c.fill(c.rect(0, hh - .075, TW, hh), "red", .52)
    for x in (.020, .378, .736): drawer(c, x, hh - .085, .344, .075)
    drawer(c, .020, hh - .168, 1.060, .085); drawer(c, .020, hh - .260, 1.060, .095); c.text("SCREWDRIVERS", .145, hh - .226, .028, "white", .86, fnt="din", maxw=.21); c.text("HAMMERS", .130, hh - .325, .028, "white", .86, fnt="din", maxw=.21)
    c.text("GEAR GARAGE", TW / 2, hh - .038, .036, "white", .92, fnt="race", spacing=.08); c.done()
    for reg, w_, h_, nm in (("side", D, Z1 - Z0, 1), ("side2", TD, Z3 - Z2, 0)):
        c = Cv(a, reg, w_, h_, lambda h, w: painted(h, w, "red", .50, .08, .012), key="toolchest")
        if nm:
            for x0, t, rp, lv in ((.02, .10, "white", .86), (.135, .025, "white", .86), (.175, .012, "black", .3)): c.fill(c.poly([(x0, 0), (x0 + t, 0), (x0 + t + .26, h_), (x0 + .26, h_)]), rp, lv)
            c.up(c.rect(.070, .300, .450, .520, .014), "black", .42, .006); c.fill(c.frame(.078, .308, .442, .512, .004, .010), "alu", .7); c.logo(.260, .410, .345, .190, "print", mark="stack", blank=lambda c: c.img.__setitem__(slice(None), mix(c.img, checker(c.h, c.w, int(c.W / .028), int(c.H / .028)), c.rect(.100, .332, .420, .488)[..., None])), name="Cabinet sides, badge over the stripes")
        else: c.dark(c.frame(.03, .03, w_ - .03, h_ - .05, .006, .02), .6); [c.dark(c.rect(.13, .10 + i * .030, .31, .112 + i * .030, .006), .25) for i in range(5)]
        for x in (.018, w_ - .018): [c.bolt(x, z_, .007, "rivet", "red", .6) for z_ in np.arange(.04, h_, .14)]
        c.scuffs(14, 3, .08, .05, .0016); c.done()
    c = Cv(a, "tray", .680, .250, lambda h, w: flatc(h, w, "black", .30)); c.fill(c.rect(0, 0, .680, .250), "red", .40); c.fill(c.rect(.006, .006, .674, .244, .006), ramp("black", .34 + .10 * vnoise(c.h, c.w, (60, 160), 3)))      # foam tray: red under black
    for i in range(9): L_ = .205 - i * .012; x = .040 + i * .037; M_ = ic_wrench(c, x, .022 + L_ / 2, L_, math.pi / 2); c.fill(np.clip(blur(M_, .003 * c.p) * 3, 0, 1), "red", .42); c.up(M_, "chrome", .62, .0035, .6, .5)
    for i in range(7):
        for j, r in ((0, .020), (1, .015), (2, .011)): x, y = .395 + i * .040, .205 - j * .052; rr = r * (1 - i * .035); c.fill(c.disc(x, y, rr + .003), "red", .42); c.up(c.disc(x, y, rr), "chrome", .66, .004); c.fill(c.hexa(x, y, rr * .60), "black", .08)
    M_ = np.maximum(c.line([(.390, .045), (.640, .045)], .014), c.disc(.395, .045, .019)); c.fill(np.clip(blur(M_, .003 * c.p) * 3, 0, 1), "red", .42); c.up(M_, "chrome", .62, .005); c.fill(c.line([(.550, .045), (.636, .045)], .018), "black", .45); c.done()
    c = Cv(a, "plate", .30, .058, lambda h, w: brushed(h, w, "alu", .62)); c.down(c.frame(.003, .003, .297, .055, .002, .004)); c.text("PRO SERIES  No. 005", .15, .029, .020, "black", .1, "engrave", fnt="din", maxw=.25); [c.bolt(x, .029, .006, "phillips") for x in (.014, .286)]; c.done()
    c = Cv(a, "hub", .10, .10, lambda h, w: rubber(h, w, .36)); c.up(c.disc(.05, .05, .030), "alu", .58, .006); c.bolt(.05, .05, .010, "hex"); c.done()
    # inside of the lid: dark brushed panel with a light bar along the top, logo, torque chart
    c = Cv(b, "lid", TW, .420, lambda h, w: brushed(h, w, "graphite", .40, .12, 5, 1, .03), key="toolchest"); glow = np.clip(1 - (.385 - c.Z) / .34, 0, 1) ** 1.6; c.img[:] = np.clip(c.img * (1 + 1.1 * glow)[..., None] + .05 * glow[..., None], 0, 1)
    c.up(c.rect(.030, .372, TW - .030, .402, .012), "white", .98, .004, .2); c.down(c.rect(.330, .070, .770, .330, .016), .55, .004); c.logo(.550, .200, .400, .230, "print", mark="stack", blank=lambda c: [c.fill(q, rp, lv) for fl in [ic_flag(c, .550, .200, .235)] for q, rp, lv in ((fl[1], "white", .9), (fl[0], "black", .2))], name="Inside the lid, under the light bar")
    c.fill(c.rect(.060, .070, .300, .330, .004), "white", .86); c.fill(c.rect(.060, .290, .300, .330, .004), "red", .5); c.text("TORQUE CHART", .180, .310, .019, "white", .95, fnt="din", maxw=.21)
    for i in range(7): zz = .268 - i * .030; c.text(("M6", "M8", "M10", "M12", "M14", "LUGS", "HEAD")[i], .105, zz, .0155, "black", .15, fnt="din"); c.text(("10", "25", "50", "85", "135", "110", "95")[i] + " Nm", .235, zz, .0155, "black", .15, fnt="din"); c.fill(c.rect(.070, zz - .0155, .290, zz - .0140), "black", .4, .5)
    c.fill(c.rect(.805, .215, 1.040, .330, .008), "yellow", .55); c.text("PUT IT BACK", .9225, .293, .023, "black", .12, fnt="heavy", maxw=.20); c.text("WHERE YOU FOUND IT", .9225, .250, .016, "black", .12, fnt="din", maxw=.205); gauge(c, .870, .135, .055, "BAR", .55); gauge(c, .985, .135, .055, "PSI", .72); c.done()
    c = Cv(b, "till", TW - .04, TD - .04, lambda h, w: flatc(h, w, "black", .30)); c.img[:] = ramp("black", .34 + .10 * vnoise(c.h, c.w, (100, 260), 4))
    def lay(M_, rp, lv, e=.005): c.fill(np.clip(blur(M_, .004 * c.p) * 3, 0, 1), "red", .42); c.up(M_, rp, lv, e, .6, .6)
    for i in range(6): x = .060 + i * .060; L_ = .33 - i * .028; lay(c.line([(x, .36), (x, .36 - L_ * .42)], .030), ("red", "black", "yellow")[i % 3], .52, .010); c.up(c.line([(x, .36 - L_ * .45), (x, .36 - L_)], .010), "chrome", .62, .003)
    lay(np.maximum(c.line([(.450, .080), (.800, .080)], .030), c.poly([(.405, .030), (.455, .030), (.455, .150), (.425, .165), (.405, .130)])), "chrome", .58, .008); c.fill(c.line([(.600, .080), (.800, .080)], .032), "red", .50); M_ = ic_wrench(c, .630, .200, .400, 0); lay(M_, "chrome", .62); M_ = ic_wrench(c, .640, .290, .350, math.pi); lay(M_, "chrome", .62)
    lay(c.rect(.870, .040, 1.030, .180, .020), "yellow", .50, .010); c.fill(c.rect(.886, .104, 1.014, .166, .006), "lime", .30); c.text("12.6 V", .950, .135, .032, "black", .12, fnt="mono", maxw=.11); c.up(c.disc(.950, .070, .022), "black", .5, .006); [c.up(c.disc(.90 + i * .050, .250, .022 - i * .003), "chrome", .66, .005) for i in range(3)]; [c.up(c.disc(.90 + i * .050, .320, .022 - i * .003), "chrome", .66, .005) for i in range(3)]; c.done()
    h, w = b.dim("worktop"); b.put("worktop", rubber(h, w, .52, 5, .14)); c = Cv(b, "lidtop", TW, TD, lambda h, w: painted(h, w, "red", .50, .06, .012)); [c.fill(c.rect(x, 0, x + t, TD), "white", .86) for x, t in ((.44, .10), (.555, .025), (.40, .025))]; c.done(); h, w = b.dim("foam2"); b.put("foam2", flatc(h, w, "black", .22))


def build(m):
    w, d, e = W / 2, D / 2, m.q(.010, 0, 0); d0 = m.lod
    m.box((-w, -d, Z0), (w, d, Z1), "env_red", regs=dict(y="base", x="side", X="side", Y="side2", edge="env_black", z="dark"), bevel=e)
    m.box((-w - .008, -d - .008, Z1), (w + .008, d + .008, Z2), "env_black", regs=dict(Z="worktop"), skip="z", bevel=0)
    tw, y0, y1 = TW / 2, -TD / 2 + .020, TD / 2 + .020
    m.box((-tw, y0, Z2), (tw, y1, Z3), "env_red", regs=dict(y="top", x="side2", X="side2", Y="side2", Z="till"), skip="zZ" if d0 < 2 else "z")
    if d0 < 2:                                                               # open top: rim, inner walls, tool tray
        zt = Z3 - .060; i = .020; O = [(-tw, y0), (tw, y0), (tw, y1), (-tw, y1)]; I = [(-tw + i, y0 + i), (tw - i, y0 + i), (tw - i, y1 - i), (-tw + i, y1 - i)]
        skin(m, [[(x, y, Z3) for x, y in O], [(x, y, Z3) for x, y in I], [(x, y, zt) for x, y in I]], lambda i_, k: ("env_red", "foam2")[k], lambda p: (.5, .5), closed=True, orient=None, angle=20)
        for f in m.Faces[-8:]:
            c = sum((m.V[q] for q in f["i"]), Vector()) / len(f["i"]); n = m._nrm(f["i"])
            if n.z < -1e-9 or (abs(n.z) < 1e-9 and n.dot(Vector((0, .02, c.z)) - c) < 0): f["i"].reverse(); f["uv"] = f["uv"][::-1] if f["uv"] else None
        quad(m, [(-tw + i, y0 + i, zt), (tw - i, y0 + i, zt), (tw - i, y1 - i, zt), (-tw + i, y1 - i, zt)], "till", orient=UP)
    # the lid, up and leaning back a little
    with m.at(T(0, y1 - .005, Z3) @ R(-8, 'X')):
        m.box((-tw, .0, 0), (tw, .045, .420), "env_red", regs=dict(y="lid", Y="lidtop"), bevel=e)
    if d0 < 1:
        for s in (-1, 1): a_, b_ = Vector((s * (tw - .012), y0 + .16, Z3 - .02)), Vector((s * (tw - .012), y1 + .022, Z3 + .235)); c_ = a_.lerp(b_, .55); rod(m, a_, c_, .0095, "env_black", 5); rod(m, c_, b_, .0055, "env_alu", 4)
    # drawer pulls: full-width aluminium channels
    if d0 < 2:
        B = lambda x0, x1, z, y, t=.022: m.box((x0, y - .024, z - t), (x1, y, z), "env_alu", skip="Y" if d0 < 1 else "YxXz")
        for k, (h, t) in enumerate(LB):
            if k != 1: B(-w + .034, -w + .726, t - .004, -d)
        for h, t in RB_: B(-w + .754, -w + 1.126, t - .004, -d)
        B(-w + .754, -w + 1.126, .546, -d)
        if d0 < 1:
            for x in (.020, .378, .736): B(-tw + x + .004, -tw + x + .340, Z3 - .087, y0)
        for zz in (.170, .262): B(-tw + .024, -tw + 1.076, Z3 - zz, y0)
        # the open drawer
        h, t = LB[1]; x0, x1, yo, zt, zb = -w + .030, -w + .730, -d - .260, t - .004, t - h + .002
        quad(m, [(x0, yo, zb), (x1, yo, zb), (x1, yo, zt), (x0, yo, zt)], "env_red", orient=FR); m.box((x0 + .004, yo - .024, zt - .022), (x1 - .004, yo, zt), "env_alu", skip="Y"); quad(m, [(x0, yo, zt), (x1, yo, zt), (x1, yo + .014, zt), (x0, yo + .014, zt)], "env_alu", orient=UP)
        quad(m, [(x0 + .010, yo + .010, zt - .016), (x1 - .010, yo + .010, zt - .016), (x1 - .010, -d, zt - .016), (x0 + .010, -d, zt - .016)], "tray", orient=UP)
        for x, s in ((x0 + .010, -1), (x1 - .010, 1)): quad(m, [(x, yo, zb), (x, -d, zb), (x, -d, zt - .004), (x, yo, zt - .004)], "strut", orient=(s, 0, 0)); quad(m, [(x, yo, zt - .016), (x, -d, zt - .016), (x, -d, zt - .004), (x, yo, zt - .004)], "strut", orient=(-s, 0, 0))
        quad(m, [(x0 + .010, yo, zb), (x1 - .010, yo, zb), (x1 - .010, -d, zb), (x0 + .010, -d, zb)], "dark", orient=DN)
    # corner bumpers, push handle, maker's plate
    if d0 < 1:
        for x in (-1, 1):
            for y in (-1, 1): m.box((x * w - .014, y * d - .014, Z0 - .006), (x * w + .014, y * d + .014, Z0 + .080), "bump", skip="")
        m.tube([(w, -.180, .800), (w + .070, -.180, .815), (w + .085, -.160, .818), (w + .085, .160, .818), (w + .070, .180, .815), (w, .180, .800)], .0145, 7, "env_alu", caps=False, angle=100, up=Z)
        for i, (x, l, rp) in enumerate(((-.470, .155, "env_red"), (-.415, .135, "env_black"), (-.360, .150, "env_red"), (-.305, .120, "env_black"), (-.250, .140, "env_red"))):   # T-handles standing in a rack at the back of the tray
            x, y_, zb = x, y1 - .060, Z3 - .060; rod(m, (x, y_, zb), (x, y_, zb + l + .035), .0055, "env_alu", 4); cyl(m, (x - .034 * (i % 2), y_ - .034 * ((i + 1) % 2), zb + l + .045), (x + .034 * (i % 2), y_ + .034 * ((i + 1) % 2), zb + l + .045), .013, 6, rp, caps="ab")
        cyl(m, (.440, y1 - .085, Z3 - .060), (.440, y1 - .085, Z3 + .100), .033, 10, "env_red", "env_alu", caps=""); cyl(m, (.440, y1 - .085, Z3 + .100), (.440, y1 - .085, Z3 + .122), .033, 10, "env_alu", caps="", r2=.014); cyl(m, (.440, y1 - .085, Z3 + .122), (.440, y1 - .085, Z3 + .150), .015, 8, "env_black", caps="b")   # spray can
        m.box((-.150, -d - .016, Z1 + .003), (.150, -d - .008, Z2 - .0), "env_alu", regs=dict(y="plate"), skip="Yz")
    elif d0 < 2: m.tube([(w, -.18, .80), (w + .085, -.17, .818), (w + .085, .17, .818), (w, .18, .80)], .015, 4, "env_alu", caps=False, angle=100, up=Z)
    for i, (x, y) in enumerate(((-1, -1), (1, -1), (1, 1), (-1, 1))): caster(m, (x * (w - .085), y * (d - .085), Z0), r=.058, w=.044, reg_w="bump", reg_f="env_alu", turn=(20, -35, 10, 60)[i], seg=10)
    m.col_box((-w - .01, -d - .01, 0), (w + .01, d + .01, Z2)); m.col_box((-tw, y0, Z2), (tw, y1, Z3)); m.col_box((-tw, y1 - .01, Z3), (tw, y1 + .11, Z3 + .42)); m.col_box((-w + .03, -d - .285, .69), (-w + .73, -d, .79))
