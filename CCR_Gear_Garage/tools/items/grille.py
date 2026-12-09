"""CCR-041 Hot Rod Grille Wall Display: a chrome hot rod grille shell with a CCR badge, two chrome headlights that glow, amber parking lights,
a CCR license plate, all on a black wall board painted with pinstriped hot rod flames and the CCR Gear Garage logo."""
from items.common import *

PLACE = "wall"
SHOT = dict(az=-20, el=6)
CLOSE = (-10, 4, .48, (0, -.12, .55))
LAYOUT = dict(tex=[tex("GrilleBoard", (256, 256), reg=dict(board=(0, 0, 256, 200), env_chrome=(0, 202, 128, 212), env_black=(0, 214, 128, 224), env_red=(0, 226, 128, 236), plate=(130, 202, 256, 256))),
                   tex("GrilleInsert", (128, 128), reg=dict(insert=(0, 0, 96, 128), badge=(98, 0, 128, 32))),
                   tex("GrilleLights", (128, 64), "glow", reg=dict(lens=(0, 0, 64, 64), park=(66, 0, 98, 32)))])
BW, BH, BD = 1.20, .95, .03                                                   # wall board
SHELL = [(-.19, .80), (-.12, .83), (0, .835), (.12, .83), (.19, .80), (.215, .74), (.215, .45), (.20, .32), (.16, .24), (.09, .205), (0, .195), (-.09, .205), (-.16, .24), (-.20, .32), (-.215, .45), (-.215, .74)]
HX, HZ, HR = .40, .52, .11                                                    # headlights: place either side, height, radius
BUCKET = [(.112, .12), (.110, .10), (.100, .06), (.070, .02), (.030, 0)]     # bucket profile, front first (depth forward from its back)


def flames(X, Z):
    """Signed distance to the painted flames along the board's bottom: pointed tongues that lean and curl to the right (< 0 inside)."""
    D = Z - .03
    for c, h, w in [(.10, .20, .09), (.23, .27, .10), (.37, .18, .08), (.50, .30, .11), (.64, .22, .09), (.78, .28, .10), (.92, .19, .08), (1.06, .26, .10), (1.16, .17, .07)]:
        q = np.clip(Z / h, 0, 1); xc = c + .9 * w * q ** 2; hw = w * (1 - q) ** .8 * (1 + .25 * np.sin(math.pi * q))
        D = np.minimum(D, np.where(Z < h, np.abs(X - xc) - hw, Z - h + .01))
    return D


def paint(A):
    a, b, g = A
    fill_std(A, dict(env_chrome=("env", "chrome"), env_black=("env", "black", 1, .30), env_red=("env", "red", .95)))
    c = Cv(a, "board", BW, BH, lambda h, w: painted(h, w, "black", .16, .06, .01), key="grille")
    D = flames(c.X, c.Z); fl = c.sdf(D); t = np.clip(c.Z / .30, 0, 1)[..., None]
    k0, k1, k2 = (np.array(v, np.float32) / 255 for v in ((255, 226, 60), (250, 120, 16), (214, 30, 18)))
    col = np.where(t < .5, k0 + (k1 - k0) * (t / .5), k1 + (k2 - k1) * ((t - .5) / .5)); c.img[:] = c.img * (1 - fl[..., None]) + col * fl[..., None]
    c.fill(c.sdf(np.abs(D) - .0035), "cyan", .66)                              # pinstripe round the flames
    c.fill(c.frame(.020, .020, BW - .020, BH - .020, .005, .02), "red", .5)
    c.logo(.18, .80, .22, .12, "print", mark="stack", name="Grille board")
    c.text("HOT ROD", BW - .18, .825, .055, "white", .92, fnt="race", spacing=.06, maxw=.24); c.text("GARAGE LEGEND", BW - .18, .765, .018, "red", .5, fnt="din", spacing=.3, maxw=.24); c.done()
    c = Cv(a, "plate", .30, .135, lambda h, w: flatc(h, w, "white", .90)); c.fill(c.frame(.005, .005, .295, .130, .004, .01), "red", .45)
    c.text("GEAR GARAGE", .15, .112, .014, "red", .45, fnt="din", spacing=.3); c.text("CCR 041", .15, .066, .056, "black", .12, fnt="race", spacing=.05, maxw=.26)
    c.text("LEGENDARY", .15, .020, .012, "black", .2, fnt="din", spacing=.4); c.done()
    # grille insert: chrome vertical bars, deep shadow between them
    c = Cv(b, "insert", .44, .64, lambda h, w: flatc(h, w, "black", .06)); bars = ((c.X % .022) < .013).astype(np.float32)
    L = .52 + .30 * np.sin(c.Z * 9) * np.cos(c.X * 3) + .12 * np.cos(((c.X % .022) / .013) * math.pi)
    c.img[:] = c.img * (1 - bars[..., None]) + ramp("chrome", np.clip(L, 0, 1)) * bars[..., None]; c.done()
    c = Cv(b, "badge", .13, .13, lambda h, w: flatc(h, w, "red", .45)); c.logo(.065, .065, .12, .09, "print", mark="ccr", name="Grille badge"); c.done()
    # headlight lenses: fluted glass, bright in the middle
    c = Cv(g, "lens", .20, .20, None); r = np.hypot(c.X - .1, c.Z - .1)[..., None] / .1
    flute = (np.abs(((r[..., 0] * 9) % 1) - .5) < .12)[..., None]; base = np.array([1.0, .97, .86], np.float32) * (1.08 - .35 * r ** 1.5)
    c.img[:] = np.clip(np.where(flute, base * .82, base), 0, 1); c.done()
    c = Cv(g, "park", .06, .06, None); r = np.hypot(c.X - .03, c.Z - .03)[..., None] / .03; c.img[:] = np.clip(np.array([1.0, .62, .10], np.float32) * (1.1 - .4 * r), 0, 1); c.done()


def build(m):
    d = m.lod
    m.box((-BW / 2, -BD, 0), (BW / 2, 0, BH), "env_black", regs=dict(y="board"), bevel=m.q(.006, 0, 0))
    # grille: flat chrome insert behind a tubular chrome shell, badge and radiator cap
    sh = SHELL if d < 2 else SHELL[::2]
    m.prism(sh, -.060, -BD, "insert", side_reg="env_black", back=False, angle=40)
    m.tube([(x, -.090, z) for x, z in sh], .030, m.q(6, 4, 3), "env_chrome", closed=True, angle=60, up=(0, -1, 0))
    if d < 2:
        m.prism([(.065 * math.cos(TAU * i / 10), .74 + .040 * math.sin(TAU * i / 10)) for i in range(10)], -.128, -.110, "badge", side_reg="env_chrome", back=False, angle=40)
        cyl(m, (0, -.090, .855), (0, -.090, .895), .022, m.q(8, 6), "env_chrome", "env_chrome", "b")
    # headlights on a bar, with parking lights
    sg = m.q(14, 8, 8)
    for s in (-1, 1):
        with m.at(T(s * HX, -.060, HZ) @ R(90, 'X')): m.lathe(BUCKET if d == 0 else [BUCKET[0], BUCKET[2], BUCKET[4]], sg, "env_chrome", angle=50)
        disk(m, (s * HX, -.180, HZ), .100, sg, "lens", n=FR, up=Z, ao=False)
        if d < 2: disk(m, (s * HX, -.183, HZ), .114, sg, "env_chrome", n=FR, r0=.098)
        rod(m, (s * HX, -.10, HZ - .08), (s * HX, -.07, .36), .012, "env_chrome", sides=4)
        if d < 2:
            cyl(m, (s * .30, -BD, .36), (s * .30, -.095, .36), .030, m.q(8, 6), "env_chrome", "park", "b", up=Z, ao=False)
    rod(m, (-HX - .04, -.07, .36), (HX + .04, -.07, .36), .014, "env_chrome", sides=m.q(6, 4, 4))
    for s in ((-1, 1) if d < 2 else ()): m.box((s * (HX + .04) - .025, -.085, .335), (s * (HX + .04) + .025, -BD, .385), "env_chrome", skip="Y")
    # license plate
    m.box((-.15, -.046, .045), (.15, -BD, .180), "env_chrome", regs=dict(y="plate"), skip="Y")
    m.col_box((-BW / 2, -BD, 0), (BW / 2, 0, BH)); m.col_box((-HX - .12, -.19, .20), (HX + .12, -BD, .90))
