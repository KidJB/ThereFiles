"""CCR-055 Engine Hoist Crane: a red CCR shop crane with a 2 TON boom lettered CCR GEAR GARAGE, a black and chrome hydraulic ram with its pump handle,
legs on swivel casters with hazard-striped tips, and a chain and hook hanging from the boom with a load leveler bar."""
from items.common import *

PLACE = "floor"
SHOT = dict(az=-62, el=10)
CLOSE = (-70, 8, .45, (0, -.45, 1.20))
LAYOUT = dict(tex=[tex("EngineHoist", (256, 256), reg=dict(boomside=(0, 0, 256, 32), mast=(0, 34, 48, 226), legside=(50, 34, 256, 50), redpaint=(50, 52, 256, 62), env_black=(50, 64, 256, 74),
                                                         env_chrome=(50, 76, 256, 86), rubber=(50, 88, 256, 98), hazard=(50, 100, 256, 116), env_steel=(50, 118, 256, 128))),
                   tex("HoistChain", (32, 128), "cutout", reg=dict(chain=(0, 0, 32, 128)))])
PIV = (.25, 1.25)                                                              # boom pivot (y, z) on the mast
BA, BL = -15, 1.20                                                             # boom angle and length
def boom(t):
    """A point t metres along the boom from the pivot."""
    a = math.radians(BA); return (0, PIV[0] - t * math.cos(a), PIV[1] - t * math.sin(a))


def paint(A):
    a, ch = A
    fill_std(A[:1], dict(redpaint=("painted", "red", .46, .06, .02), env_black=("env", "black", 1, .30), env_chrome=("env", "chrome"), rubber=("rubber", .14), env_steel=("env", "steel", .8, .5)))
    c = Cv(a, "hazard", .2, .05, lambda h, w: hazard(h, w, 4)); c.done()
    L = BL - .19; c = Cv(a, "boomside", L, .10, lambda h, w: painted(h, w, "red", .46, .06, .02), key="enginehoist")
    c.fill(c.rect(.16, .018, L - .16, .082, .006), "black", .14); c.text("CCR GEAR GARAGE  2 TON", L / 2, .050, .032, "white", .92, fnt="race", spacing=.06, maxw=L - .38); c.done()
    c = Cv(a, "mast", .10, 1.18, lambda h, w: painted(h, w, "red", .46, .06, .02))
    c.fill(c.rect(.012, .62, .088, 1.05, .006), "black", .14); c.text("CCR", .05, .835, .055, "white", .94, fnt="race", spacing=.06, rot=90, maxw=.38)
    c.text("SHOP CRANE", .05, .40, .026, "white", .85, fnt="din", spacing=.3, rot=90, maxw=.40); c.done()
    c = Cv(a, "legside", 1.25, .07, lambda h, w: painted(h, w, "red", .46, .06, .02)); c.done()
    h, w = ch.dim("chain"); yy, xx = np.mgrid[0:h, 0:w]; u = (xx + .5) / w; v = ((yy + .5) / h * 12) % 1
    ring = (np.abs(np.hypot((u - .5) / .36, (v - .5) / .62) - .78) < .20); side = (np.abs(u - .5) < .07) & ((v < .14) | (v > .86))
    al = (ring | side).astype(np.float32); rgb = ramp("steel", .45 + .4 * np.cos((u - .5) * 3) * al)
    ch.put("chain", np.concatenate([rgb.astype(np.float32), al[..., None]], -1))


def caster(m, x, y):
    d = m.lod
    if d < 2: m.box((x - .03, y - .03, .085), (x + .03, y + .03, .10), "env_black", skip="z")
    cyl(m, (x - .018, y, .045), (x + .018, y, .045), .045, m.q(10, 6, 4), "rubber", "env_steel", "ab", angle=50)


def build(m):
    d = m.lod
    # base: rear crossbar, two legs running forward, casters
    m.box((-.40, .24, .05), (.40, .32, .13), "redpaint", bevel=m.q(.006, 0, 0))
    for s in (-1, 1):
        m.box((s * .28 - .04, -1.00, .05), (s * .28 + .04, .24, .12), "redpaint", regs=dict(x="legside", X="legside"), bevel=m.q(.006, 0, 0))
        m.box((s * .28 - .041, -1.002, .05), (s * .28 + .041, -.86, .121), "hazard", skip="z")
        caster(m, s * .28, -.93); caster(m, s * .36, .28)
        if d < 2: rod(m, (s * .03, .22, .55), (s * .28, -.10, .12), .014, "redpaint", sides=4)          # braces
    # mast, boom with its extension, and the hydraulic ram
    m.box((-.05, .20, .13), (.05, .30, 1.31), "redpaint", regs=dict(y="mast"), bevel=m.q(.006, 0, 0))
    with m.at(T(0, *PIV) @ R(BA, 'X')):
        m.box((-.045, -BL + .25, -.05), (.045, .06, .05), "redpaint", regs=dict(x="boomside", X="boomside"), bevel=m.q(.006, 0, 0))
        m.box((-.036, -BL, -.040), (.036, -BL + .25, .040), "redpaint")
        if d < 2: cyl(m, (-.06, 0, 0), (.06, 0, 0), .018, m.q(8, 6), "env_chrome", "env_chrome", "ab")
    r0, r1 = (0, .17, .52), boom(.48); mid = tuple(r0[i] + (r1[i] - r0[i]) * .55 for i in range(3))
    cyl(m, r0, mid, .040, m.q(10, 8, 6), "env_black", "env_black", "a")
    cyl(m, mid, r1, .020, m.q(8, 6, 4), "env_chrome", "env_chrome", "b")
    if d < 2:
        rod(m, (0, .14, .62), (0, .48, 1.02), .011, "env_chrome", sides=4)                              # pump handle
        cyl(m, (0, .48, 1.02), (0, .52, 1.07), .018, 6, "rubber", "rubber", "b")
    # chain, hook and load leveler from the boom end
    e = boom(BL - .04); top, bot = e[2] - .05, e[2] - .55
    for ang in ((0, 1) if d < 2 else (0,)):
        dx, dy = (.016, 0) if ang == 0 else (0, .016)
        quad(m, [(e[0] - dx, e[1] - dy, bot), (e[0] + dx, e[1] + dy, bot), (e[0] + dx, e[1] + dy, top), (e[0] - dx, e[1] - dy, top)], "chain", uv=((0, 1), (1, 1), (1, 0), (0, 0)), orient=None, ao=False)
        quad(m, [(e[0] + dx, e[1] + dy, bot), (e[0] - dx, e[1] - dy, bot), (e[0] - dx, e[1] - dy, top), (e[0] + dx, e[1] + dy, top)], "chain", uv=((1, 1), (0, 1), (0, 0), (1, 0)), orient=None, ao=False)
    hk = [(e[0], e[1], bot), (e[0], e[1], bot - .05), (e[0] + .03, e[1], bot - .10), (e[0] + .06, e[1], bot - .07), (e[0] + .055, e[1], bot - .04)]
    m.tube(hk, .010, m.q(5, 4, 3), "env_steel", caps=False, angle=70)
    if d < 2:
        m.box((e[0] - .03, e[1] - .015, bot - .17), (e[0] + .03, e[1] + .015, bot - .11), "env_black")
        m.box((e[0] - .25, e[1] - .020, bot - .21), (e[0] + .25, e[1] + .020, bot - .17), "redpaint", bevel=m.q(.004, 0))
    m.col_box((-.40, -1.0, 0), (.40, .32, .14)); m.col_box((-.06, -.95, .13), (.06, .32, 1.60))
