"""CCR-019 Molten Turbo Showpiece: an oversized turbocharger on gold posts over a black-and-gold marble pedestal. Chrome compressor with gold blades, molten glowing turbine, gold CCR badge."""
from items.common import *

PLACE = "floor"
SHOT = dict(az=-26, el=14)
CLOSE = (-20, 12, .62, (0, -.05, .64))
LAYOUT = dict(tex=[
    tex("Turbo", (256, 256), reg=dict(marble=(0, 0, 128, 96), top=(130, 0, 256, 90), plaque=(0, 98, 128, 130), chra=(130, 92, 256, 130), blades=(0, 132, 64, 196), badge=(66, 132, 130, 196),
                                      env_chrome=(132, 132, 194, 164), env_alu=(196, 132, 256, 164), env_gold=(132, 166, 194, 196), env_red=(196, 166, 256, 196), env_black=(0, 198, 64, 230))),
    tex("TurboGlow", (256, 128), "glow", reg=dict(molten=(0, 0, 128, 128), turbwheel=(130, 0, 194, 64), hot=(196, 0, 256, 64)))])
ZA, YAW = .64, 25                                                            # height of the shaft, turn towards the viewer
TOP = .39                                                                    # top of the pedestal


def vnoise(h, w, n, seed):
    """Smooth noise that tiles both ways."""
    from PIL import Image
    s = np.tile(np.random.default_rng(seed).random((n, n)).astype(np.float32), (3, 3))
    im = Image.fromarray((s * 255).astype(np.uint8)).resize((3 * w, 3 * h), Image.BICUBIC)
    return np.asarray(im, np.float32)[h:2 * h, w:2 * w] / 255


def fbm(h, w, seed): return vnoise(h, w, 4, seed) * .5 + vnoise(h, w, 8, seed + 1) * .3 + vnoise(h, w, 16, seed + 2) * .2


def marble(h, w, seed=3):
    f = fbm(h, w, seed); yy, xx = np.mgrid[0:h, 0:w].astype(np.float32) / max(h, w)
    vein = np.exp(-np.abs(np.sin((xx * 3 + yy * 1.6 + f * 3.2) * np.pi)) * 16); fine = np.exp(-np.abs(np.sin((xx * 7 - yy * 5 + f * 5) * np.pi)) * 34)
    img = np.array([.035, .035, .04], np.float32) + f[..., None] * .05 + vein[..., None] * np.array([.50, .50, .52], np.float32) + fine[..., None] * np.array([.55, .42, .16], np.float32)
    return np.clip(img, 0, 1)


def lava(h, w, seed=7, n=34, hot=0.0):
    """Dark crust split by glowing cracks; tiles both ways."""
    rng = np.random.default_rng(seed); px, py = rng.random(n) * w, rng.random(n) * h; yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    dx = np.abs(xx[..., None] - px); dx = np.minimum(dx, w - dx); dy = np.abs(yy[..., None] - py); dy = np.minimum(dy, h - dy)
    d = np.sort(np.sqrt(dx * dx + dy * dy), -1); crack = np.clip(1 - (d[..., 1] - d[..., 0]) / (max(h, w) * .045), 0, 1) ** 1.4
    t = np.clip(crack * .92 + fbm(h, w, seed) * .30 - .05 + hot, 0, 1)
    stops, cols = [0, .25, .5, .75, 1], [(.06, .015, .01), (.30, .04, .015), (.85, .22, .03), (1, .58, .12), (1, .93, .58)]
    return np.stack([np.interp(t, stops, [c_[k] for c_ in cols]) for k in range(3)], -1).astype(np.float32)


def put(c, mk, col):
    mk = np.clip(mk, 0, 1)[..., None]; c.img[:] = c.img * (1 - mk) + np.asarray(col, np.float32) * mk


def paint(A):
    a, g = A
    fill_std(A, dict(env_chrome=("env", "chrome"), env_alu=("env", "alu", .9, .60), env_gold=("env", "gold", .8, .64), env_red=("env", "red", .95), env_black=("env", "black", 1, .30)))
    c = Cv(a, "marble", .84, .33, marble); c.done()
    c = Cv(a, "top", .88, .64, lambda h, w: marble(h, w, 11), key="turbo"); c.fill(c.frame(.02, .02, .86, .62, .006, .01), "gold", .66)
    c.text("CCR  GEAR GARAGE   LEGENDARY COLLECTION", .44, .050, .020, "gold", .66, fnt="din", spacing=.15, maxw=.70); c.done()
    c = Cv(a, "plaque", .40, .10, lambda h, w: brushed(h, w, "gold", .62), key="turbo"); c.down(c.frame(.004, .004, .396, .096, .0015, .004), .6, .0015)
    c.logo(.085, .050, .130, .070, "engrave", mark="stack", name="Gold plaque on the pedestal, left")
    c.text("MOLTEN TURBO", .265, .064, .022, "black", .1, "engrave", fnt="din", spacing=.10, maxw=.22); c.text("LEGENDARY   No. 019", .265, .030, .013, "black", .1, "engrave", fnt="din", spacing=.12, maxw=.22); c.done()
    c = Cv(a, "chra", .50, .16, lambda h, w: brushed(h, w, "steel", .56)); c.down(c.rect(-1, .052, 9, .056), .6, .002); c.down(c.rect(-1, .104, 9, .108), .6, .002); c.done()
    c = Cv(a, "blades", .17, .17, lambda h, w: flatc(h, w, "black", .08)); o = .085; r = np.hypot(c.X - o, c.Z - o); q = np.arctan2(c.X - o, c.Z - o)
    c.fill(((np.cos(q * 7 + r / o * 2.6) > .15) * (r < .080) * (r > .018)).astype(np.float32), "gold", .72); c.fill(((np.cos(q * 14 + r / o * 2.6) > .6) * (r < .060) * (r > .018)).astype(np.float32), "gold", .52)
    c.fill(c.ring(o, o, .082, .004), "alu", .75); c.fill(c.disc(o, o, .020), "chrome", .80); c.fill(c.disc(o, o, .008), "black", .2); c.done()
    c = Cv(a, "badge", .092, .092, key="turbo"); o = .046; c.fill(c.disc(o, o, .046), "gold", .64); c.down(c.ring(o, o, .041, .0018), .6, .002); c.fill(c.disc(o, o, .037), "black", .12)
    c.logo(o, o, .060, .060, "print", mark="badge", name="Gold badge on the turbo's centre housing"); c.done()
    # lit: molten turbine
    hh, ww = g.dim("molten"); g.put("molten", lava(hh, ww, 7))
    hh, ww = g.dim("hot"); g.put("hot", lava(hh, ww, 9, 18, .08))
    c = Cv(g, "turbwheel", .17, .17, lambda h, w: lava(h, w, 5, 20)); o = .085; r = np.hypot(c.X - o, c.Z - o); q = np.arctan2(c.X - o, c.Z - o); inner = (r < .078).astype(np.float32)
    put(c, inner, (.22, .035, .015)); put(c, ((np.cos(q * 9 - r / o * 3.2) > .1) * inner).astype(np.float32), (1, .52, .10)); put(c, ((np.cos(q * 9 - r / o * 3.2) > .7) * inner).astype(np.float32), (1, .80, .35))
    put(c, c.disc(o, o, .026), (1, .90, .55)); put(c, c.disc(o, o, .012), (1, 1, .85)); c.done()


def spiral(xc, s, R0, R1, r0, r1, nr, tail):
    """A volute's centre line: wraps round the shaft, ends at the front (local -Y) heading up (s = 1) or down (s = -1), then runs straight on."""
    pts, rad = [], []
    for k in range(nr + 1):
        t = k / nr; th = math.radians(270 - s * 320 * (1 - t)); R = R0 + (R1 - R0) * t
        pts.append((xc, R * math.sin(th), R * math.cos(th))); rad.append(r0 + (r1 - r0) * t)
    end = Vector(pts[-1])
    for L_ in tail: pts.append(tuple(end + Vector((0, 0, s * L_)))); rad.append(r1)
    return pts, rad


def build(m):
    d = m.lod; L = T(0, 0, ZA) @ R(YAW, 'Z'); nr, sd, sg = m.q(10, 6, 4), m.q(6, 5, 4), m.q(12, 8, 6)
    # pedestal: gold plinth and cap, black marble between, gold plaque
    m.box((-.44, -.32, 0), (.44, .32, .03), "env_gold", skip="z")
    m.box((-.42, -.30, .03), (.42, .30, .36), "marble", skip="zZ")
    m.box((-.44, -.32, .36), (.44, .32, TOP), "env_gold", regs=dict(Z="top"), bevel=m.q(.006, 0, 0))
    if d < 2: m.box((-.20, -.306, .12), (.20, -.30, .24), "env_gold", regs=dict(y="plaque"), skip="Y")
    with m.at(L):
        # compressor: chrome volute into an outlet pipe, chrome inlet bellmouth, gold wheel in the mouth
        P, rad = spiral(-.17, 1, .100, .135, .032, .066, nr, (.07, .13)); m.tube(P, lambda t, rad=rad: rad[int(round(t * (len(rad) - 1)))], sd, "env_chrome", caps=True, angle=60)
        if d < 2: cyl(m, (-.17, -.135, .125), (-.17, -.135, .150), .078, sg, "env_gold", "env_black", "b")
        with m.at(frame((-.08, 0, 0), (-1, 0, 0), Z)): m.lathe([(.100, .228), (.084, .20), (.085, .03), (.100, 0)] if d < 1 else [(.100, .228), (.083, .17), (.100, 0)] if d < 2 else [(.098, .228), (.098, 0)], sg, "env_chrome", angle=50)
        disk(m, (-.306, 0, 0), .090, sg, "blades", n=(-1, 0, 0), up=Z)
        # centre housing with the gold badge and an oil feed
        with m.at(frame((-.08, 0, 0), (1, 0, 0), Z)): m.lathe([(.088, .16), (.074, .14), (.074, .02), (.088, 0)] if d < 2 else [(.080, .16), (.080, 0)], m.q(10, 8, 6), "chra", angle=50)
        if d < 2: cyl(m, (0, -.060, 0), (0, -.081, 0), .046, m.q(12, 8), "env_gold", "badge", "b", up=Z)
        if d < 1: cyl(m, (0, 0, .07), (0, 0, .115), .020, 6, "env_gold", caps="b", flat=True)
        # turbine: molten volute down into a gold flange, molten exhaust housing, glowing wheel
        P, rad = spiral(.17, -1, .095, .125, .030, .060, nr, (.07, .14)); m.tube(P, lambda t, rad=rad: rad[int(round(t * (len(rad) - 1)))], sd, "molten", caps=True, angle=60, ao=False)
        m.box((.095, -.200, -.165), (.245, -.050, -.140), "env_gold")
        with m.at(frame((.08, 0, 0), (1, 0, 0), Z)): m.lathe([(.104, .22), (.084, .20), (.088, .02), (.100, 0)] if d < 1 else [(.104, .22), (.083, .10), (.100, 0)] if d < 2 else [(.100, .22), (.100, 0)], sg, "hot", angle=50, ao=False)
        if d < 1: cyl(m, (.282, 0, 0), (.302, 0, 0), .110, sg, "env_gold", caps="")
        disk(m, (.296, 0, 0), .086, sg, "turbwheel", n=(1, 0, 0), up=Z, ao=False)
        if d < 1:                                                            # red wastegate can with its rod
            cyl(m, (-.090, -.110, .130), (-.010, -.110, .130), .038, m.q(10, 8), "env_red", caps="ab")
            rod(m, (-.010, -.110, .130), (.135, -.110, .085), .006, "env_chrome", sides=4); m.box((.125, -.120, .070), (.150, -.100, .095), "env_gold")
            m.box((-.070, -.090, .085), (-.030, -.070, .100), "env_gold")
        if d < 2: m.box((-.045, -.035, -.110), (.045, .035, -.068), "env_gold", skip="Z")   # saddle under the centre housing
    # gold posts down to the pedestal
    for p_ in ((0, 0, -.105), (.17, -.125, -.165), (-.17, 0, -.170)):
        w = L @ Vector(p_); cyl(m, (w.x, w.y, TOP), (w.x, w.y, w.z + .004), .020, m.q(8, 6, 4), "env_gold", caps="")
    m.col_box((-.44, -.32, 0), (.44, .32, TOP))
    m.col_pts([tuple(L @ Vector((x, y, z))) for x in (-.31, .31) for y in (-.21, .19) for z in (-.19, .18)])
