"""CCR-054 Pit Pass Wall Board: a red framed cork board under a CCR PIT PASSES header, five laminated passes (ALL ACCESS, PIT CREW, DRIVER, MEDIA, VIP)
hanging on CCR lanyards from a chrome hook rail, with race tickets, a track map and a garage photo pinned below."""
from items.common import *

PLACE = "wall"
SHOT = dict(az=-18, el=6)
CLOSE = (-8, 4, .45, (-.10, -.03, .42))
LAYOUT = dict(tex=[tex("PitPasses", (256, 256), reg=dict(cork=(0, 0, 160, 128), header=(0, 130, 256, 170), p0=(160, 0, 208, 64), p1=(208, 0, 256, 64), p2=(160, 64, 208, 128), p3=(208, 64, 256, 128),
                                                        p4=(0, 172, 48, 236), lanyard=(50, 172, 256, 182), redpaint=(50, 184, 256, 194), env_chrome=(50, 196, 256, 206), env_black=(50, 208, 256, 218)))])
BW, BH, BT = .80, .60, .02
CW, CH = .085, .12                                                             # pass card
PASSES = [("ALL ACCESS", "red", .46, "white"), ("PIT CREW", "graphite", .22, "white"), ("DRIVER", "gold", .66, "black"), ("MEDIA", "blue", .46, "white"), ("VIP", "magenta", .50, "white")]
HOOKZ = .505


def paint(A):
    a = A[0]
    fill_std(A, dict(redpaint=("painted", "red", .46, .06, .01), env_chrome=("env", "chrome"), env_black=("env", "black", 1, .30)))
    c = Cv(a, "cork", BW - .04, BH - .04, lambda h, w: flatc(h, w, [(70, 40, 16), (130, 84, 40), (176, 124, 70), (214, 170, 110), (240, 214, 170)], .55), key="pitpasses")
    n = fbm(c.h, c.w, 40, 3, 2); c.img[:] = np.clip(c.img * (.80 + .35 * n[..., None]), 0, 1)
    def paper(x, z, w, h, ang, rp, lv):
        ca, sa = math.cos(math.radians(ang)), math.sin(math.radians(ang)); P = [(x + px * ca - pz * sa, z + px * sa + pz * ca) for px, pz in ((-w / 2, -h / 2), (w / 2, -h / 2), (w / 2, h / 2), (-w / 2, h / 2))]
        c.fill(np.clip(blur(c.poly(P), 3), 0, 1), "black", .05, .35); c.fill(c.poly(P), rp, lv); return P
    paper(.12, .11, .16, .07, 6, "white", .92); c.text("CCR RACE DAY", .12, .125, .016, "red", .46, fnt="race", rot=6); c.text("ADMIT ONE", .12, .095, .010, "black", .2, fnt="din", spacing=.3, rot=6)
    paper(.31, .10, .15, .11, -4, "white", .90)
    trk = [(.27, .07), (.26, .12), (.31, .14), (.35, .12), (.33, .08)]; c.fill(c.line(curve(trk + [trk[0]], 30).tolist(), .005, closed=True), "black", .2)
    paper(.52, .12, .14, .10, 3, "black", .14); c.fill(c.rect(.46, .085, .58, .15), "smoke", .45); c.text("GEAR GARAGE CREW", .52, .078, .008, "white", .9, fnt="din", spacing=.2, rot=3)
    paper(.67, .11, .12, .07, -7, "yellow", .66); c.text("PIT LANE 40", .67, .11, .012, "black", .2, fnt="race", rot=-7)
    for x, z in ((.12, .145), (.31, .155), (.52, .17), (.67, .145)): c.fill(c.disc(x, z, .006), "red", .5)
    c.done()
    c = Cv(a, "header", BW, .10, lambda h, w: painted(h, w, "black", .14, .05, .01)); c.fill(c.frame(.008, .008, BW - .008, .092, .003, .006), "red", .46)
    c.logo(.11, .05, .14, .075, "print", mark="stack", name="Pass header"); c.text("PIT PASSES", .48, .052, .046, "white", .92, fnt="race", spacing=.12, maxw=.50); c.done()
    for i, (name, rp, lv, ink) in enumerate(PASSES):
        c = Cv(a, f"p{i}", CW, CH, lambda h, w: flatc(h, w, "white", .94)); c.fill(c.rect(-1, .080, 9, 9), rp, lv); c.fill(c.rect(.030, .108, .055, .114, .003), "black", .2)
        c.logo(CW / 2, .093, .055, .022, "print", mark="ccr", name="Pass")
        c.text(name, CW / 2, .062, .010 if len(name) > 6 else .014, "black", .14, fnt="race", spacing=.04, maxw=CW - .012); c.text("PIT PASS 2027", CW / 2, .045, .0055, "black", .3, fnt="din", spacing=.2)
        for k in range(16): x = .012 + k * .0038; c.fill(c.rect(x, .012, x + (.0016 if k % 3 else .0026), .030), "black", .1)
        c.done()
    c = Cv(a, "lanyard", .30, .012, lambda h, w: flatc(h, w, "red", .46))
    for k in range(5): c.text("CCR", .03 + k * .06, .006, .006, "white", .95, fnt="race")
    c.done()


def build(m):
    d = m.lod
    m.box((-BW / 2, -BT, 0), (BW / 2, 0, BH), "env_black", regs=dict(y="cork"))
    for x0, z0, x1, z1 in ((-BW / 2, 0, BW / 2, .02), (-BW / 2, BH - .02, BW / 2, BH), (-BW / 2, .02, -BW / 2 + .02, BH - .02), (BW / 2 - .02, .02, BW / 2, BH - .02)):
        m.box((x0, -BT - .012, z0), (x1, -BT, z1), "redpaint", skip="Y")
    m.box((-BW / 2, -BT - .016, BH), (BW / 2, 0, BH + .10), "env_black", regs=dict(y="header"), bevel=m.q(.005, 0, 0))
    rod(m, (-.33, -BT - .035, HOOKZ), (.33, -BT - .035, HOOKZ), .006, "env_chrome", sides=4)
    if d < 2:
        for x in (-.33, .33): rod(m, (x, -BT - .012, HOOKZ), (x, -BT - .035, HOOKZ), .006, "env_chrome", sides=4)
    Y = -BT - .040
    for i in range(5):
        x = -.28 + i * .14; tilt = (-4, 3, -2, 5, -3)[i]; top = HOOKZ - .19 - .012 * (i % 2)
        ca, sa = math.cos(math.radians(tilt)), math.sin(math.radians(tilt)); rot = lambda px, pz: (x + px * ca - pz * sa, top - CH / 2 + px * sa + pz * ca)
        corners = [rot(-CW / 2, -CH / 2), rot(CW / 2, -CH / 2), rot(CW / 2, CH / 2), rot(-CW / 2, CH / 2)]
        quad(m, [(cx, Y - .004 * (i % 2), cz) for cx, cz in corners], f"p{i}", orient=FR)
        clip = rot(0, CH / 2 + .006)
        for s in (-1, 1):                                                      # the lanyard: two straps up to the hook
            a0, a1 = (x + s * .004, HOOKZ - .004), (clip[0] + s * .010, clip[1])
            w = .007; quad(m, [(a1[0] - w, Y + .002, a1[1]), (a1[0] + w, Y + .002, a1[1]), (a0[0] + w, Y + .003, a0[1]), (a0[0] - w, Y + .003, a0[1])], "lanyard",
                             uv=((0, 1), (0, 0), (1, 0), (1, 1)), orient=FR)
        if d < 2: m.box((clip[0] - .006, Y - .006, clip[1] - .008), (clip[0] + .006, Y + .001, clip[1] + .006), "env_chrome", skip="Y")
    m.col_box((-BW / 2, -.07, 0), (BW / 2, 0, BH + .10))
