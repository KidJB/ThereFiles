"""CCR-021 Mechanic's Creeper: a padded roll-under creeper with a red tube frame, headrest and six casters, a wrench and shop rag left on it."""
from items.common import *

PLACE = "floor"
SHOT = dict(az=-28, el=26)
CLOSE = (-20, 34, .55, (.05, 0, .10))
LAYOUT = dict(tex=[tex("Creeper", (256, 128), reg=dict(deck=(0, 0, 200, 100), head=(202, 0, 232, 64), rag=(234, 0, 256, 64), side=(0, 102, 100, 114), env_chrome=(102, 102, 166, 114),
                                                       env_red=(0, 116, 64, 128), env_black=(66, 116, 128, 128), rubber=(130, 116, 166, 128)))])
Z0, Z1, Z2 = .062, .080, .106                                                # bottom of the board, top of the board, top of the pad
WRENCH = [(-.118, .000), (-.112, .014), (-.098, .020), (-.084, .014), (-.078, .006), (.070, .006), (.082, .016), (.100, .018), (.104, .010), (.090, .004), (.090, -.004), (.104, -.010),
          (.100, -.018), (.082, -.016), (.070, -.006), (-.078, -.006), (-.084, -.014), (-.098, -.020), (-.112, -.014)]


def paint(A):
    a = A[0]
    fill_std(A, dict(env_chrome=("env", "chrome"), env_red=("env", "red", .95), env_black=("env", "black", 1, .30), rubber=("flat", "rubber", .25)))
    c = Cv(a, "deck", .76, .38, lambda h, w: leather(h, w, "black", .26), key="creeper")      # padded vinyl, seen from the front edge
    for x in np.arange(.06, .76, .07): c.down(c.rect(x - .002, .025, x + .002, .355), .55, .004)
    c.fill(c.frame(.008, .008, .752, .372, .006, .03), "red", .5); c.stitch([(.02, .025), (.74, .025)], .008, .0016, "red", .6); c.stitch([(.02, .355), (.74, .355)], .008, .0016, "red", .6)
    c.fill(c.rect(.10, .165, .66, .215, .01), "red", .48); c.logo(.38, .19, .30, .13, "print", mark="stack", name="Creeper pad, middle")
    c.text("GEAR GARAGE  SHOP CREW", .38, .055, .020, "white", .85, fnt="din", spacing=.18); c.done()
    c = Cv(a, "head", .15, .34, lambda h, w: leather(h, w, "black", .28), key="creeper"); c.fill(c.rect(.055, -1, .095, 9), "red", .48); c.stitch([(.05, .02), (.05, .32)], .008, .0014, "white", .8); c.stitch([(.10, .02), (.10, .32)], .008, .0014, "white", .8)
    c.logo(.075, .17, .10, .045, "print", mark="ccr", name="Headrest", rot=90); c.done()
    c = Cv(a, "side", .40, .05, lambda h, w: leather(h, w, "black", .24)); c.fill(c.rect(-1, .040, 9, .046), "red", .5); c.done()
    c = Cv(a, "rag", .08, .24, lambda h, w: fabric(h, w, "red", .46, 40)); c.fill(c.rect(-1, .02, 9, .03), "white", .8); c.fill(c.rect(-1, .21, 9, .22), "white", .8); c.scuffs(14, 3, .05, .03, .004); c.done()


def build(m):
    d = m.lod
    # the board and its pads
    m.box((-.48, -.20, Z0), (.48, .20, Z1), "env_black", skip="z")
    m.box((-.46, -.19, Z1), (.30, .19, Z2), "side", regs=dict(Z="deck"), bevel=m.q(.012, .006, 0), skip="z", uvs_for={"Z": lambda ua, va: (ua, 1 - va)})
    m.box((.32, -.17, Z1), (.47, .17, .142), "side", regs=dict(Z="head"), bevel=m.q(.014, .008, 0), skip="z")
    # red tube frame round the board
    k = m.q(3, 2, 1); path = []
    for cx, cy, a0 in ((.45, .16, 0), (-.45, .16, 90), (-.45, -.16, 180), (.45, -.16, 270)):
        for i in range(k + 1): a = math.radians(a0 + 90 * i / k); path.append((cx + .05 * math.cos(a), cy + .05 * math.sin(a), .072))
    m.tube(path, .011, m.q(6, 4, 3), "env_red", closed=True, angle=70)
    # casters: six, or four far away
    for x, y, t in ((-.40, -.15, 20), (-.40, .15, -30), (0, -.15, 70), (0, .15, 10), (.40, -.15, -50), (.40, .15, 35)):
        if d < 2 or x != 0: caster(m, (x, y, Z0), r=.025, w=.020, reg_w="rubber", reg_f="env_chrome", turn=t, seg=8)
    if d < 1:                                                                # a wrench and a shop rag left on it
        with m.at(T(-.37, .02, Z2 + .006) @ R(80, 'Z') @ R(90, 'X')): slab(m, WRENCH, -.003, .003, "env_chrome", "env_chrome", lambda x, z: (.5, .5))
        g = [[(x, y, Z2 + h) for x, h in ((0, .002), (.025, .007), (.05, .003), (.075, .006))] for y in (-.05, .0, .05)]
        with m.at(T(.20, -.10, 0) @ R(-20, 'Z')): skin(m, g, "rag", lambda p: (p[0] / .075, (p[1] + .05) / .10), angle=80)
    m.col_box((-.51, -.22, 0), (.51, .22, .145))
