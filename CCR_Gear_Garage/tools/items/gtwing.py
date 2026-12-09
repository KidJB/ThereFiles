"""CCR-017 Carbon GT Wing Wall Display: a two-element carbon rear wing with CCR endplates, tipped forward on swan-neck pylons so its top shows, backlit red on the wall."""
from items.common import *

PLACE = "wall"
SHOT = dict(az=-24, el=8)
CLOSE = (-38, 10, .30, (.62, -.30, .52))
LAYOUT = dict(tex=[
    tex("GTWing", (256, 256), reg=dict(main=(0, 0, 256, 96), flap=(0, 98, 256, 134), under=(0, 136, 256, 166), carbon=(0, 168, 64, 232), wallplate=(66, 168, 256, 200),
                                       env_black=(66, 202, 160, 218), env_alu=(162, 202, 256, 218), env_red=(66, 220, 160, 236), env_chrome=(162, 220, 256, 236))),
    tex("GTWingPlates", (128, 128), reg=dict(endpR=(0, 0, 128, 62), endpL=(0, 64, 128, 126))),
    tex("GTWingHalo", (128, 64), "halo", reg=dict(halo=(0, 0, 128, 64)))])
SP, CM, CF, TH = .720, .300, .150, 50                                        # half span, main and flap chord, tip towards the viewer (degrees)
YW, ZW = -.390, .400                                                         # where the main plane's leading edge sits
UPPER = [(1.0, .020), (.75, .045), (.50, .060), (.25, .062), (.10, .050), (.03, .032), (0, .010)]
LOWER = [(.02, -.012), (.08, -.035), (.25, -.060), (.50, -.062), (.75, -.040), (1.0, .000)]
FLAP = ((.270, .050), 26)                                                    # flap leading edge (y, z) and its angle up
ENDP = [(-.060, -.100), (-.020, -.140), (.300, -.140), (.460, -.060), (.500, .120), (.460, .200), (.200, .200), (.020, .130), (-.060, .030)]
EY0, EZ1, EW, EH = -.060, .200, .560, .340


def flap_pt(s, t):
    """Point on the flap: s along its chord (0 = leading edge), t = thickness offset (fraction of chord)."""
    (y0, z0), a = FLAP; a = math.radians(a); return (y0 + CF * (s * math.cos(a) - t * math.sin(a)), z0 + CF * (s * math.sin(a) + t * math.cos(a)))


def paint(A):
    a, p, h_ = A
    fill_std(A, dict(env_black=("env", "black", 1, .36), env_alu=("env", "alu", .9, .58), env_red=("env", "red", .95), env_chrome=("env", "chrome"), carbon=("carbon", 12)))
    W = 2 * SP; cx = SP
    c = Cv(a, "main", W, CM, lambda h, w: carbon(h, w, 120), key="gtwing")              # top of the main plane: leading edge at the bottom
    for x0, x1 in ((0, .22), (W - .22, W)): c.fill(c.rect(x0, -1, x1, 1), "red", .50)
    for s in (-1, 1):
        for d_, t_, rp, lv in ((.000, .045, "white", .9), (.060, .012, "white", .9)): x = cx + s * (.30 + d_); c.fill(c.poly([(x, 0), (x + s * t_, 0), (x + s * (t_ + .12), CM), (x + s * .12, CM)]), rp, lv)
        c.img[:] = mix(c.img, checker(c.h, c.w, int(W / .025), int(CM / .025)), c.rect(cx + s * .55 - .05, .02, cx + s * .55 + .05, CM - .02)[..., None] if s > 0 else c.rect(cx - .60, .02, cx - .50, CM - .02)[..., None])
    c.logo(cx, CM * .50, .560, .200, "print", mark="wide", name="Top of the main plane, middle")
    c.fill(c.rect(-1, -1, 9, .010), "black", .2); c.done()
    c = Cv(a, "flap", W, CF, lambda h, w: painted(h, w, "red", .50, .06, .01, 3, .06), key="gtwing")
    c.fill(c.rect(-1, CF - .012, 9, 9), "black", .3); c.fill(c.rect(-1, CF - .016, 9, CF - .012), "white", .9)
    c.text("GEAR GARAGE", cx, CF * .45, .060, "white", .95, fnt="race", spacing=.10)
    for s in (-1, 1): c.logo(cx + s * .50, CF * .45, .170, .070, "print", mark="ccr", name="Top of the flap, both ends")
    c.done()
    c = Cv(a, "under", W, CM, lambda h, w: carbon(h, w, 90, lv=.36), key="gtwing"); c.done()
    c = Cv(a, "wallplate", .920, .160, lambda h, w: brushed(h, w, "alu", .60, .14, 6), key="gtwing"); c.down(c.frame(.008, .008, .912, .152, .003, .012), .6)
    c.logo(.460, .080, .380, .090, "engrave", mark="wide", name="Wall bracket, middle"); c.text("No. 017", .800, .080, .018, "black", .2, "engrave", fnt="din"); c.text("EPIC", .120, .080, .018, "black", .2, "engrave", fnt="din", spacing=.2); c.done()
    for reg, s in (("endpR", 1), ("endpL", -1)):                          # the logo stands level once the wing is tipped
        c = Cv(p, reg, EW, EH, lambda h, w: carbon(h, w, 40), key="gtwing"); Y = (lambda y: y - EY0) if s > 0 else (lambda y: EW - (y - EY0))
        c.fill(c.poly([(Y(-.08), -.01), (Y(.52), -.01), (Y(.52), .110), (Y(-.08), .060)]), "red", .50); c.fill(c.poly([(Y(-.08), .060), (Y(.52), .110), (Y(.52), .126), (Y(-.08), .076)]), "white", .9)
        c.logo(Y(.230), .215, .240, .120, "print", mark="stack", name="Endplates, outside", rot=-s * TH)
        c.text("GEAR GARAGE", Y(.300), .060, .026, "white", .95, fnt="din", spacing=.08, rot=-s * TH)
        for y_, z_ in ((.10, .140), (.22, .140), (.36, .210)): c.fill(c.disc(Y(y_), z_, .010), "black", .2)
        c.done()
    hh, ww = h_.dim("halo"); y_, x_ = np.mgrid[0:hh, 0:ww]; u, v = (x_ + .5) / ww * 2 - 1, (y_ + .5) / hh * 2 - 1
    r = (np.abs(u) ** 3 + np.abs(v * 1.15) ** 3) ** (1 / 3); g = np.clip((1 - r) / .40, 0, 1) ** 1.3 * .95    # a wide rounded glow that shows round the wing's edges
    h_.put("halo", np.concatenate([g[..., None] * np.array([1, .09, .14], np.float32), g[..., None]], -1))


def plate_x(m, P, xo, xi, ro, uo, ri, ui, re):
    """A flat plate across X: outline P [(y, z)], outer face at xo, inner at xi."""
    s = 1 if xo > xi else -1
    m.flat([(xo, y, z) for y, z in P], ro, lambda q: uo(q[1], q[2]), normal=(s, 0, 0)); m.flat([(xi, y, z) for y, z in P], ri, lambda q: ui(q[1], q[2]), normal=(-s, 0, 0))
    skin(m, [[(xo, y, z) for y, z in P], [(xi, y, z) for y, z in P]], re, lambda q: (.5, .5), closed=True, angle=30)


def build(m):
    d = m.lod; Mw = T(0, YW, ZW) @ R(TH, 'X')
    up_ = UPPER if d < 1 else UPPER[::2] if d < 2 else [UPPER[0], UPPER[3], UPPER[-1]]; lo_ = LOWER if d < 1 else LOWER[1::2] if d < 2 else [LOWER[3]]
    prof = up_ + lo_; n = len(prof); iLE = len(up_) - 1
    with m.at(Mw):
        # main plane: printed top, carbon underneath
        rows = [[(x, y * CM, z * CM) for y, z in prof] for x in (-SP, SP)]
        reg = lambda i, k: "main" if i < iLE else "under" if i < n - 1 else "env_black"
        skin(m, rows, reg, dict(main=lambda q: ((q[0] + SP) / (2 * SP), (CM - q[1]) / CM), under=lambda q: ((q[0] + SP) / (2 * SP), q[1] / CM), env_black=lambda q: (.5, .5)), closed=True, angle=40)
        # flap: the same section, smaller, steeper, with a gurney strip on its trailing edge
        fp = [flap_pt(y, z) for y, z in prof]; frows = [[(x, y, z) for y, z in fp] for x in (-SP, SP)]
        (fy0, fz0), fa = FLAP; ca, sa = math.cos(math.radians(fa)), math.sin(math.radians(fa)); s_of = lambda q: ((q[1] - fy0) * ca + (q[2] - fz0) * sa) / CF
        skin(m, frows, lambda i, k: "flap" if i < iLE else "under" if i < n - 1 else "env_black", dict(flap=lambda q: ((q[0] + SP) / (2 * SP), 1 - s_of(q)), under=lambda q: ((q[0] + SP) / (2 * SP), s_of(q)), env_black=lambda q: (.5, .5)), closed=True, angle=40)
        if d < 2:
            g0, g1 = flap_pt(1.0, .02), flap_pt(1.0, .14); quad(m, [(-SP, *g0), (SP, *g0), (SP, *g1), (-SP, *g1)], "env_red", orient=(0, -sa, ca))
            m.box((-.050, .255, -.010), (.050, .330, .060), "env_black", bevel=m.q(.006, 0)); cyl(m, (0, .290, .060), (0, .300, .085), .012, 6, "env_chrome", caps="b")   # flap actuator
        # endplates
        UE = lambda y, z, s: (((y - EY0) / EW) if s > 0 else (1 - (y - EY0) / EW), (EZ1 - z) / EH)
        ep = ENDP if d < 2 else [ENDP[i] for i in (1, 3, 5, 7)]
        for s in (-1, 1):
            plate_x(m, ep, s * (SP + .012), s * SP, "endpR" if s > 0 else "endpL", lambda y, z, s=s: UE(y, z, s), "carbon", lambda y, z: ((y - EY0) / EW, (EZ1 - z) / EH), "env_black")
            if d < 1:
                for y_, z_ in ((.10, .060), (.22, .060), (.36, .130)): hexhead(m, (s * (SP + .012), y_, z_), (s, 0, 0), .009, .006, "env_chrome", seg=6)
    # swan-neck pylons from under the main plane to the wall bracket (worked out in the room's own frame)
    for s in (-1, 1):
        x = s * .360; A1, A2 = Mw @ Vector((x, .070, -.020)), Mw @ Vector((x, .230, -.024)); B1, B2 = Vector((x, -.024, .255)), Vector((x, -.024, .345))
        mt = (A2 + B2) / 2 + Vector((0, .010, .045)); mb = (A1 + B1) / 2 + Vector((0, -.020, -.010))
        P = [(q.y, q.z) for q in ((A1, A2, mt, B2, B1, mb) if d < 1 else (A1, A2, B2, B1))]
        plate_x(m, P, x + s * .008, x - s * .008, "env_black", lambda y, z: (.5, .5), "env_black", lambda y, z: (.5, .5), "env_alu")
    m.box((-.460, -.030, .220), (.460, 0, .380), "env_alu", regs=dict(y="wallplate"), bevel=m.q(.006, .004, 0), skip="Y")
    if d < 1:
        for x in (-.420, .420):
            for z in (.250, .350): hexhead(m, (x, -.030, z), FR, .011, .007, "env_chrome", seg=6)
    m.card((0, -.0015, .450), (1.76, .78), "halo", n=FR)
    m.col_pts([Mw @ Vector((x, y * CM, z * CM)) for x in (-SP - .012, SP + .012) for y, z in ((0, 0), (1, .02), (.5, .06), (.5, -.062))]); m.col_box((-.46, -.03, .22), (.46, 0, .38))
    m.col_pts([Mw @ Vector((x, y, z)) for x in (-SP - .012, SP + .012) for y, z in ENDP[::2]])
