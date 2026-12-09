"""CCR-002 Shop Oil Drum: a full-size steel drum with pressed hoops, a hand-crank pump with its hose, and a shop rag over the rim."""
from items.common import *

PLACE = "floor"
CLOSE = (-14, 24, .45, (.02, -.05, 1.12))
LAYOUT = dict(tex=[tex("OilDrum", (256, 256), reg=dict(
    side=(0, 0, 166, 166), lid=(168, 0, 254, 86), env_black=(168, 88, 254, 124), env_steel=(168, 126, 254, 162), env_red=(0, 168, 86, 204), rag=(88, 168, 150, 230), rub=(152, 168, 254, 190), pump=(152, 192, 214, 254), drip=(216, 192, 254, 222), env_brass=(0, 206, 86, 242), dark=(216, 224, 254, 254)))])
R0, HH = .335, 1.045; W, H = math.pi * R0, HH                                # half the way round
Z_ = (.345, .375, .675, .705)


def paint(A):
    a = A[0]
    fill_std(A, dict(env_black=("env", "black", 1.0, .38), env_steel=("env", "chrome"), env_red=("env", "red", .95), env_brass=("env", "gold", .9), rub=("rubber", .42), dark=("flat", "black", .10)))
    c = Cv(a, "side", W, H, lambda h, w: painted(h, w, "black", .42, .05, .015, 2), key="oildrum"); m = W / 2
    c.img[:] = np.clip(c.img + (.10 * np.exp(-((c.X - .20) / .035) ** 2) + .05 * np.exp(-((c.X - .27) / .012) ** 2) + .05 * np.exp(-((c.X - .86) / .05) ** 2))[..., None], 0, 1)
    c.fill(c.rect(-1, .392, 2, .658), "white", .86); c.fill(c.rect(-1, .376, 2, .386), "red", .5); c.fill(c.rect(-1, .664, 2, .674), "red", .5)
    for z in (.360, .690): c.fill(c.rect(-1, z - .015, 2, z + .015), "red", .50 + .30 * np.clip((c.Z - z) / .015, -1, 1))
    for q in (-1, 1): c.img[:] = mix(c.img, checker(c.h, c.w, 40, 40), (c.rect(m + q * .425 - .078, .392, m + q * .425 + .078, .658))[..., None])
    c.up(c.disc(m, .525, .150), "red", .50, .010); c.fill(c.disc(m, .525, .136), "white", .92); c.fill(c.ring(m, .525, .126, .005), "red", .5)
    c.logo(m, .525, .205, .150, "print", blank=lambda c: (c.fill(ic_drop(c, m, .535, .200), "oil", .50 + 1.1 * (c.Z - .535)), None), name="Round badge on the white band (front and back)")
    for q, t, u in ((-1, "20W-50", "GRADE"), (1, "55 GAL", "208 L")): c.text(t, m + q * .248, .542, .034, "black", .18, fnt="din", maxw=.135); c.text(u, m + q * .248, .492, .019, "red", .48, fnt="din", spacing=.12)
    c.text("MOTOR OIL", m, .868, .100, "white", .92, fnt="race", maxw=.70); c.text("HIGH TEMP RACE BLEND", m, .772, .032, "red", .68, fnt="din", spacing=.10, maxw=.62)
    c.text("TRACK TESTED  -  SHOP APPROVED", m, .286, .028, "white", .74, fnt="din", spacing=.06, maxw=.66)
    c.fill(c.rect(m - .235, .120, m + .235, .238, .006), "yellow", .54); c.fill(c.frame(m - .229, .126, m + .229, .232, .004, .004), "black", .2); tri = [(m - .205, .146), (m - .115, .146), (m - .160, .220)]; c.fill(c.poly(tri), "black", .2); c.text("!", m - .160, .174, .040, "yellow", .56, fnt="heavy")
    for i, t in enumerate(("SLIPPERY WHEN SPILLED", "WIPE UP BEFORE RACING")): c.text(t, m + .055, .199 - i * .036, .021, "black", .14, fnt="din", maxw=.30)
    for x, l in ((.265, .30), (.285, .17), (.80, .24)):                       # oil that ran down from the rim
        c.fill(c.line([(x, 1.04), (x + .004, 1.04 - l)], .011), "oil", .20, .75); c.fill(c.disc(x + .004, 1.04 - l, .009), "oil", .30, .9); c.fill(c.line([(x - .003, 1.02), (x, 1.05 - l)], .0025), "oil", .8, .6)
    c.img[:] = np.clip(c.img * (1 - .35 * np.exp(-(c.Z / .05) ** 2) - .25 * np.exp(-((HH - c.Z) / .03) ** 2))[..., None], 0, 1); c.scuffs(46, 3, .10, .06, .0018); c.done()
    c = Cv(a, "lid", .66, .66, lambda h, w: painted(h, w, "black", .46, .06, .02, 5)); r = np.hypot(c.X - .33, c.Z - .33); c.dark(c.ring(.33, .33, .305, .02), .55); c.up(c.ring(.33, .33, .225, .012), "black", .50, .006); n = fbm(c.h, c.w, (5, 5), 8, 4) - .5
    c.fill(np.clip((.115 + .10 * n - np.hypot(c.X - .40, c.Z - .25)) * 40, 0, 1), "oil", .22 + .5 * n, .85); c.fill(np.clip((.05 + .05 * n - np.hypot(c.X - .22, c.Z - .18)) * 40, 0, 1), "oil", .20, .8); c.up(c.disc(.33, .56, .030), "steel", .60, .006); c.fill(c.rect(.315, .553, .345, .567), "black", .2)
    c.text("NO SMOKING", .33, .120, .030, "white", .75, fnt="din"); c.scuffs(20, 6, .09, .08, .002); c.done()
    c = Cv(a, "rag", .30, .30, lambda h, w: fabric(h, w, "red", .52, 40)); n = fbm(c.h, c.w, (4, 4), 3, 4) - .5; c.dark(np.clip((n - .08) * 14, 0, 1), .30, .7); c.stitch([(.012, .012), (.288, .012), (.288, .288), (.012, .288)], .012, .0035, "white", .7, True); c.done()
    c = Cv(a, "pump", .18, .18, lambda h, w: painted(h, w, "red", .48, .05)); c.up(c.disc(.09, .09, .086), "red", .50, .010); c.up(c.disc(.09, .09, .060), "steel", .56, .006); [c.bolt(.09 + .073 * math.sin(q), .09 + .073 * math.cos(q), .008, "hex", "steel", .62) for q in np.arange(0, TAU, TAU / 6)]
    c.down(c.ring(.09, .09, .050, .003)); c.text("GEAR GARAGE", .09, .118, .010, "black", .1, "engrave", fnt="dinsc", maxw=.075); c.up(c.disc(.09, .09, .016), "steel", .5, .005); c.text("No. 002", .09, .060, .011, "black", .1, "engrave", fnt="din"); c.done()
    h, w = a.dim("drip"); f, g = grid(h, w); a.put("drip", ramp("oil", .35 + .55 * np.exp(-((f - .35) / .12) ** 2) - .2 * g))


def build(m):
    n = m.q(16, 12, 8); U = lambda f, g: (f, g); G = lambda z: 1 - z / HH
    P = [(.330, HH), (.350, HH), (.350, 1.018), (R0, 1.008), (R0, .705), (.351, .690), (R0, .675), (R0, .375), (.351, .360), (R0, .345), (R0, .036), (.349, .026), (.349, 0)] if m.lod < 1 else [(.349, HH), (R0, .99), (R0, .70), (.349, .69), (R0, .375), (.349, .36), (R0, .04), (.349, 0)] if m.lod < 2 else [(.345, HH), (.345, 0)]
    wrap(m, P, n, lambda i, k: "env_black" if (m.lod < 1 and k in (0, 1, 2, 10, 11)) else "side", per=n // 2, turn=-90, gs=[G(z) for _, z in P], angle=40)
    if m.lod < 1: wrap(m, [(.330, 1.012), (.330, HH)], n, "env_black", per=n, orient=None, angle=40); disk(m, (0, 0, 1.014), .331, n, "lid", n=UP, turn=math.radians(-90))
    else: disk(m, (0, 0, HH - .002), .345, n, "lid", n=UP, turn=math.radians(-90))
    # hand pump: standpipe, round body facing the front, crank, spout
    px, py = .070, .060
    cyl(m, (px, py, 1.014), (px, py, 1.060), .040, m.q(6, 6, 4), "env_brass", caps="b", flat=True) if m.lod < 2 else None
    cyl(m, (px, py, 1.03), (px, py, 1.36), .019, m.q(8, 5, 4), "env_steel", caps="")
    with m.at(T(px, py, 1.400)):
        k = m.q(14, 8, 6)
        with m.at(R(90, 'X')): m.lathe([(.088, .062), (.094, .054), (.094, -.054), (.088, -.062)] if m.lod < 1 else [(.092, .060), (.092, -.060)], k, "env_red", angle=45)
        disk(m, (0, -.062, 0), .088 if m.lod < 1 else .092, k, "pump", n=FR); disk(m, (0, .062, 0), .088 if m.lod < 1 else .092, k, "pump", n=BK)
        if m.lod < 2:
            cyl(m, (0, -.060, 0), (0, -.100, 0), .014, m.q(6, 4), "env_steel", caps="b"); d = Vector((.63, 0, .78)); e = d * .170
            m.tube([(0, -.098, 0), tuple(e + Vector((0, -.102, 0)))], .013, 4, "env_steel", up=(0, 1, 0), start=math.pi / 4, angle=40); cyl(m, e + Vector((0, -.094, 0)), e + Vector((0, -.185, 0)), .019, m.q(8, 5), "env_black", caps="ab", r2=.022)
            m.lathe([(0, .125), (.030, .118), (.030, .085)], m.q(6, 5), "env_brass", angle=40)
    # outlet, hose and nozzle hooked over the rim
    O = [(px - .085, py, 1.400), (px - .165, py, 1.408), (px - .250, py - .030, 1.380), (px - .345, py - .080, 1.260), (px - .430, py - .130, 1.080), (px - .455, py - .170, .860), (px - .430, py - .215, .760)]
    cyl(m, (px - .080, py, 1.400), (px - .135, py, 1.405), .030, m.q(6, 5, 4), "env_brass", caps="b", flat=True) if m.lod < 2 else None
    m.tube([tuple(p) for p in curve(O, m.q(9, 5, 3))], .0215, m.q(6, 4, 3), "rub", caps=False, angle=100, rep=4)
    if m.lod < 2:
        a_ = Vector(O[-1]); b_ = a_ + Vector((.045, -.060, -.085)); cyl(m, a_ - (b_ - a_) * .25, b_, .027, m.q(8, 5), "env_red", caps="b"); cyl(m, b_, b_ + (b_ - a_) * .75, .013, m.q(6, 4), "env_steel", caps="b")
        if m.lod < 1: t_ = b_ + (b_ - a_) * .75; m.sphere(tuple(t_ + Vector((0, 0, -.020))), .012, 5, 3, "drip", scale=(1, 1, 1.6), angle=100)
    # shop rag over the front rim
    if m.lod < 2:
        nu, nv = m.q(5, 2), m.q(6, 3); q0 = 90

        def C(u, v):
            a = q0 + (u - .5) * 46 + 5 * math.sin(v * 5 + u * 3); s = v * .34; w_ = .010 * math.sin(u * 9 + v * 4) * min(1, v * 2)
            if s < .13: r, z = .225 + s, 1.030 + .030 * math.sin(s / .13 * math.pi * .8) + w_ * .6
            else: r, z = .368 + w_ + .012 * (s - .13) / .2, 1.050 - (s - .13) * (1 + .18 * math.sin(u * 5))
            return pol(a, r, z)
        m.surf(C, nu, nv, "rag", lambda u, v: (u, v), orient=("from", (.10, 0, .85)), angle=120, shade=1.1)
    m.col_pts([pol(i * 45 + 22.5, .36, z) for i in range(8) for z in (0, HH)]); m.col_box((px - .30, py - .12, HH), (px + .12, py + .08, 1.50))
