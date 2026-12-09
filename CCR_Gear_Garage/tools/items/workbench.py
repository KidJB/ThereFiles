"""CCR-065 Mechanic Workbench: a heavy steel-framed bench with a butcher block top, a red three-drawer CCR unit underneath, a blue bench vise on the
corner, a portable CCR toolbox, a torque wrench and a mug on top, and a steel backboard with a TORQUE TO SPEC stencil under a shelf with a glowing
LED work light."""
from items.common import *

PLACE = "floor"
SHOT = dict(az=-26, el=12)
CLOSE = (-20, 14, .42, (-.35, -.20, 1.05))
LAYOUT = dict(tex=[tex("Workbench", (256, 256), reg=dict(woodtop=(0, 0, 256, 104), drawers=(0, 106, 124, 256), backboard=(126, 106, 256, 160), shelflip=(126, 162, 256, 172),
                                                        env_black=(126, 174, 256, 182), redpaint=(126, 184, 256, 192), env_chrome=(126, 194, 256, 202), vise=(126, 204, 256, 212),
                                                        woodedge=(126, 214, 256, 222), toolbox=(126, 224, 256, 256))),
                   tex("WorkbenchLED", (32, 8), "glow", reg=dict(led=(0, 0, 32, 8)))])
BW, BD, TZ = .80, .33, .93                                                     # bench half width, half depth, top height
DX = (.18, .76)                                                                # drawer unit from x to x


def paint(A):
    a, g = A
    fill_std(A[:1], dict(env_black=("env", "black", 1, .30), redpaint=("painted", "red", .46, .06, .01), env_chrome=("env", "chrome"), vise=("painted", "blue", .40, .08, .02)))
    c = Cv(a, "woodtop", 2 * BW, 2 * BD, lambda h, w: flatc(h, w, "walnut", .55), key="workbench"); n = fbm(c.h, c.w, (3, 40), 9, 3); c.img[:] = np.clip(c.img * (.82 + .30 * n[..., None]), 0, 1)
    for k in range(1, 11): c.down(c.rect(-1, k * .06 - .0015, 9, k * .06 + .0015), .75, .001)
    c.fill(c.disc(1.12, .30, .055), "walnut", .30, .35); c.done()                                 # a coffee ring
    c = Cv(a, "woodedge", .40, .04, lambda h, w: flatc(h, w, "walnut", .48))
    for k in range(1, 8): c.down(c.rect(k * .05 - .002, -1, k * .05 + .002, 9), .75, .001)
    c.done()
    c = Cv(a, "drawers", DX[1] - DX[0], .70, lambda h, w: painted(h, w, "red", .46, .06, .01))
    for z0, z1 in ((.02, .30), (.32, .52), (.54, .68)):
        c.down(c.frame(.02, z0, c.W - .02, z1, .008, .01), .55, .004); c.fill(c.rect(c.W / 2 - .09, z1 - .045, c.W / 2 + .09, z1 - .030, .006), "chrome", .8)
    c.logo(c.W / 2, .17, .26, .16, "print", mark="stack", name="Bottom drawer"); c.text("CCR GEAR GARAGE", c.W / 2, .42, .030, "white", .9, fnt="race", spacing=.08, maxw=.44); c.done()
    c = Cv(a, "backboard", 2 * BW - .08, .62, lambda h, w: brushed(h, w, "steel", .46, .16))
    c.logo(.30, .34, .40, .24, "print", mark="ccr", name="Backboard"); c.text("TORQUE TO SPEC", 1.02, .40, .060, "black", .12, fnt="race", spacing=.12, maxw=.80)
    c.text("CHECK TWICE  RACE ONCE", 1.02, .30, .028, "red", .46, fnt="din", spacing=.3, maxw=.76)
    for x in (.05, c.W - .05):
        for z in (.05, .57): c.fill(c.disc(x, z, .012), "chrome", .7)
    c.done()
    c = Cv(a, "shelflip", 2 * BW, .03, lambda h, w: painted(h, w, "black", .14, .04, .01)); c.text("CCR GEAR GARAGE  WORKSHOP", BW, .015, .018, "white", .9, fnt="race", spacing=.2, maxw=1.2); c.done()
    c = Cv(a, "toolbox", .40, .10, lambda h, w: painted(h, w, "red", .46, .06, .01)); c.fill(c.rect(-1, .062, 9, .068), "black", .1)
    c.logo(.09, .032, .09, .045, "print", mark="ccr", name="Toolbox"); c.text("PIT KIT", .27, .032, .028, "white", .92, fnt="race", spacing=.1, maxw=.20)
    c.fill(c.rect(.18, .072, .22, .092, .003), "chrome", .8); c.done()
    h, w = g.dim("led"); g.put("led", np.ones((h, w, 3), np.float32) * np.array([1.0, .97, .88], np.float32))


def build(m):
    d = m.lod
    m.box((-BW, -BD, TZ - .05), (BW, BD, TZ), "woodedge", regs=dict(Z="woodtop"), bevel=m.q(.006, 0, 0))
    for x in (-BW + .04, BW - .04):
        for y in (-BD + .04, BD - .04): m.box((x - .022, y - .022, 0), (x + .022, y + .022, TZ - .05), "env_black", skip="zZ")
    m.box((-BW + .04, -BD + .05, .12), (BW - .04, BD - .05, .145), "env_black")
    m.box((DX[0], -BD + .02, .145), (DX[1], BD - .04, TZ - .05), "redpaint", regs=dict(y="drawers"), skip="Z")
    # back uprights, backboard, shelf and the LED under it
    for x in (-BW + .02, BW - .02): m.box((x - .022, BD - .045, TZ), (x + .022, BD, 1.72), "env_black", skip="z")
    quad(m, [(-BW + .04, BD - .025, TZ), (BW - .04, BD - .025, TZ), (BW - .04, BD - .025, TZ + .62), (-BW + .04, BD - .025, TZ + .62)], "backboard", orient=FR)
    if d < 2: quad(m, [(BW - .04, BD - .02, TZ), (-BW + .04, BD - .02, TZ), (-BW + .04, BD - .02, TZ + .62), (BW - .04, BD - .02, TZ + .62)], "env_black", orient=BK)
    m.box((-BW, BD - .24, 1.56), (BW, BD, 1.59), "env_black", regs=dict(y="shelflip"))
    quad(m, [(-BW + .06, BD - .20, 1.557), (-BW + .06, BD - .12, 1.557), (BW - .06, BD - .12, 1.557), (BW - .06, BD - .20, 1.557)], "led", orient=DN, ao=False)
    # the vise on the front left corner
    vx = -BW + .17
    m.box((vx - .08, -BD - .02, TZ), (vx + .08, -BD + .12, TZ + .035), "vise", bevel=m.q(.006, 0, 0), skip="z")
    m.box((vx - .035, -BD - .08, TZ + .035), (vx + .035, -BD + .10, TZ + .085), "vise", skip="z")
    for y0, y1 in ((-BD + .06, -BD + .10), (-BD - .02, -BD + .02)): m.box((vx - .075, y0, TZ + .05), (vx + .075, y1, TZ + .13), "vise", bevel=m.q(.005, 0, 0))
    if d < 2:
        for y0 in (-BD + .055, -BD + .022): m.box((vx - .072, y0, TZ + .10), (vx + .072, y0 + .004, TZ + .128), "env_chrome", skip="zZ")
    cyl(m, (vx, -BD - .08, TZ + .065), (vx, -BD - .15, TZ + .065), .012, m.q(8, 6, 4), "env_chrome", None, "")
    rod(m, (vx - .085, -BD - .15, TZ + .065), (vx + .085, -BD - .15, TZ + .065), .008, "env_chrome", sides=m.q(6, 4, 4))
    if d == 0:
        for s in (-1, 1): cyl(m, (vx + s * .085, -BD - .15, TZ + .065), (vx + s * .10, -BD - .15, TZ + .065), .014, 8, "env_chrome", "env_chrome", "b")
    # toolbox, torque wrench, mug
    m.box((.25, -.06, TZ), (.65, .14, TZ + .10), "redpaint", regs=dict(y="toolbox"), bevel=m.q(.008, 0, 0), skip="z")
    m.box((.25, -.06, TZ + .10), (.65, .14, TZ + .14), "env_black", bevel=m.q(.008, 0, 0), skip="z")
    if d < 2: m.tube([(.36, .04, TZ + .14), (.38, .04, TZ + .18), (.52, .04, TZ + .18), (.54, .04, TZ + .14)], .010, m.q(6, 4), "env_chrome", caps=False)
    rod(m, (-.32, -.22, TZ + .012), (.10, -.12, TZ + .012), .012, "env_chrome", sides=m.q(6, 4, 4))
    if d < 2:
        rod(m, (-.32, -.22, TZ + .012), (-.16, -.18, TZ + .012), .017, "env_black", sides=6)
        cyl(m, (.13, -.11, TZ), (.13, -.11, TZ + .024), .026, 10, "env_chrome", "env_chrome", "b")
        cyl(m, (-.05, .16, TZ), (-.05, .16, TZ + .10), .042, m.q(12, 8), "redpaint", "env_black", "b", angle=50)
        if d == 0: m.tube([(-.008, .16, TZ + .08), (.012, .16, TZ + .07), (.012, .16, TZ + .03), (-.008, .16, TZ + .02)], .008, 4, "redpaint", caps=False)
    m.col_box((-BW, -BD, 0), (BW, BD, TZ)); m.col_box((-BW, BD - .05, TZ), (BW, BD, 1.72)); m.col_box((vx - .08, -BD - .15, TZ), (vx + .08, -BD + .12, TZ + .13))
