"""CCR-073 Pit Lollipop Sign Stand: the crew chief's two pit lollipops standing in a V in a black pit wall caddy: a red BRAKE paddle with 1ST GEAR on its
back, and a black CCR paddle with a green GO on its back, rubber grips on the poles and a hazard-striped CCR PIT CREW caddy."""
from items.common import *

PLACE = "floor"
SHOT = dict(az=-20, el=8)
CLOSE = (-10, 4, .62, (0, -.05, 1.50))
GREEN = [(2, 30, 12), (8, 80, 34), (30, 150, 70), (130, 220, 150), (240, 255, 244)]
LAYOUT = dict(tex=[tex("Lollipop", (256, 256), reg=dict(aF=(0, 0, 128, 102), aB=(128, 0, 256, 102), bF=(0, 103, 128, 204), bB=(128, 103, 256, 204), caddy=(0, 207, 64, 256),
                                                       caddyside=(66, 207, 104, 256), env_chrome=(106, 207, 256, 212), env_black=(106, 215, 256, 220), rubber=(106, 223, 256, 228),
                                                       redpaint=(106, 231, 256, 236), greenpaint=(106, 239, 256, 244)))])
PR, PZ, PX = .22, 1.55, .40                                                    # paddle radius, paddle centre height, paddle centre x
CW, CD, CH = .22, .14, .50                                                     # caddy half width, half depth, height


def paddle(c, rp, lv, word, sub, ring="white"):
    c.fill(c.ring(PR, PR, PR - .022, .020), ring, .92)
    if word: c.text(word, PR, PR + .012, .085 if len(word) < 6 else .060, "white", .96, fnt="race", spacing=.04, maxw=.34)
    if sub: c.text(sub, PR, PR - .085, .022, "white", .9, fnt="din", spacing=.3, maxw=.26)


def paint(A):
    a = A[0]
    fill_std(A, dict(env_chrome=("env", "chrome"), env_black=("env", "black", 1, .30), rubber=("rubber", .14), redpaint=("painted", "red", .46, .06, .01), greenpaint=("painted", GREEN, .40, .05, .01)))
    c = Cv(a, "aF", 2 * PR, 2 * PR, lambda h, w: painted(h, w, "red", .46, .06, .01), key="lollipop"); paddle(c, "red", .46, "BRAKE", "CCR PIT CREW"); c.done()
    c = Cv(a, "aB", 2 * PR, 2 * PR, lambda h, w: painted(h, w, "yellow", .58, .06, .01)); c.fill(c.ring(PR, PR, PR - .022, .020), "black", .08)
    c.text("1ST", PR, PR + .045, .080, "black", .06, fnt="race", maxw=.30); c.text("GEAR", PR, PR - .055, .070, "black", .06, fnt="race", maxw=.30); c.done()
    c = Cv(a, "bF", 2 * PR, 2 * PR, lambda h, w: painted(h, w, "black", .12, .05, .01)); c.fill(c.ring(PR, PR, PR - .022, .020), "red", .46)
    c.logo(PR, PR + .02, .30, .17, "print", mark="stack", name="Paddle"); c.text("PIT WALL", PR, PR - .110, .026, "white", .9, fnt="din", spacing=.3, maxw=.26); c.done()
    c = Cv(a, "bB", 2 * PR, 2 * PR, lambda h, w: painted(h, w, GREEN, .40, .05, .01)); paddle(c, GREEN, .40, "GO", "GO  GO  GO"); c.done()
    c = Cv(a, "caddy", 2 * CW, CH, lambda h, w: painted(h, w, "black", .12, .05, .01))
    m_ = c.rect(-1, .03, 9, .11)[..., None]; c.img[:] = c.img * (1 - m_) + hazard(c.h, c.w, 8) * m_
    c.logo(CW, .32, .30, .17, "print", mark="stack", name="Caddy"); c.text("PIT CREW", CW, .175, .040, "white", .92, fnt="race", spacing=.1, maxw=.36); c.done()
    c = Cv(a, "caddyside", 2 * CD, CH, lambda h, w: painted(h, w, "black", .12, .05, .01)); m_ = c.rect(-1, .03, 9, .11)[..., None]; c.img[:] = c.img * (1 - m_) + hazard(c.h, c.w, 5) * m_
    c.text("CCR", CD, .30, .070, "red", .46, fnt="race", spacing=.06, maxw=.22); c.done()


def build(m):
    d = m.lod
    m.box((-CW, -CD, 0), (CW, CD, CH), "env_black", regs=dict(y="caddy", Y="caddy", x="caddyside", X="caddyside"), bevel=m.q(.010, 0, 0), skip="z")
    if d < 2: m.box((-CW + .02, -CD + .02, CH - .01), (CW - .02, CD - .02, CH + .002), "rubber", skip="z")
    for s, (f, b) in ((-1, ("aF", "aB")), (1, ("bF", "bB"))):
        top, bot = (s * PX, 0, PZ - PR + .02), (s * .07, 0, .25)
        rod(m, bot, top, .016, "env_chrome", sides=m.q(6, 4, 4))
        t = .18; grip = tuple(bot[i] + (top[i] - bot[i]) * t for i in range(3)); grip2 = tuple(bot[i] + (top[i] - bot[i]) * .45 for i in range(3))
        rod(m, grip, grip2, .024, "rubber", sides=m.q(8, 6, 4), caps=True)
        disk(m, (s * PX, -.004, PZ), PR, m.q(28, 18, 10), f, n=FR, ao=False)
        disk(m, (s * PX, .004, PZ), PR, m.q(28, 18, 10), b, n=BK, ao=False)
        if d < 2: cyl(m, (s * PX, -.005, PZ), (s * PX, .005, PZ), PR + .004, m.q(28, 18), "redpaint" if s < 0 else "env_black", None, "", up=Z, angle=20)
    m.col_box((-CW, -CD, 0), (CW, CD, CH)); m.col_box((-PX - PR, -.03, CH), (PX + PR, .03, PZ + PR))
