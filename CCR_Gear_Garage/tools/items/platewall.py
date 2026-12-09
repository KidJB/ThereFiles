"""CCR-064 Street Plate Wall Collection: six custom CCR club plates screwed a little crooked onto a dark diamond plate board under a red CCR STREET PLATES
header: CCR 001 FOUNDER, NITRO, BOOST 22, V8 LIFE, LAP KING and GEARHEAD, each in its own colours."""
from items.common import *

PLACE = "wall"
SHOT = dict(az=-18, el=6)
CLOSE = (-8, 4, .40, (.10, -.05, .30))
GREEN = [(2, 30, 12), (8, 80, 34), (30, 150, 70), (130, 220, 150), (240, 255, 244)]
PLATES = [("CCR 001", "CAR CLUB RACING", "FOUNDER", ("white", .92), ("blue", .40)), ("NITRO", "CCR STREET", "GEAR GARAGE", ("yellow", .60), ("black", .06)),
          ("BOOST 22", "CCR", "MIDNIGHT CLUB", ("black", .08), ("white", .92)), ("V8 LIFE", "CAR CLUB RACING", "HOT ROD", ("orange", .52), ("black", .06)),
          ("LAP KING", "CCR TRACK DAY", "CHAMPION", (GREEN, .40), ("white", .94)), ("GEARHEAD", "CAR CLUB RACING", "GEAR GARAGE", ("red", .46), ("white", .94))]
SPOT = [(-.37, .38, -3), (0, .385, 2), (.37, .375, -2), (-.37, .165, 2.5), (0, .17, -1.5), (.37, .16, 3)]
LAYOUT = dict(tex=[tex("PlateWall", (256, 256), reg=dict(board=(0, 0, 256, 96), p0=(0, 98, 128, 140), p1=(128, 98, 256, 140), p2=(0, 142, 128, 184), p3=(128, 142, 256, 184),
                                                        p4=(0, 186, 128, 228), p5=(128, 186, 256, 228), env_chrome=(0, 230, 128, 236), env_black=(0, 238, 128, 244), redpaint=(130, 230, 256, 236)))])
BW, BH, PW, PH = .58, .62, .15, .075                                           # board half width and height, plate half width and half height


def paint(A):
    a = A[0]
    fill_std(A, dict(env_chrome=("env", "chrome"), env_black=("env", "black", 1, .30), redpaint=("painted", "red", .46, .06, .01)))
    c = Cv(a, "board", 2 * BW, BH, lambda h, w: diamond(h, w, 26, "steel", .30), key="platewall")
    c.fill(c.rect(-1, BH - .10, 9, 9), "red", .46); c.fill(c.rect(-1, BH - .108, 9, BH - .10), "white", .9); c.fill(c.frame(.006, .006, 2 * BW - .006, BH - .006, .012, .01), "black", .12)
    c.logo(.10, BH - .050, .12, .075, "print", mark="ccr", name="Header"); c.text("STREET PLATES", BW + .05, BH - .050, .056, "white", .95, fnt="race", spacing=.08, maxw=.78); c.done()
    for i, (big, top, bot, (bg, bl), (fg, fl)) in enumerate(PLATES):
        c = Cv(a, f"p{i}", 2 * PW, 2 * PH, lambda h, w, bg=bg, bl=bl: painted(h, w, bg, bl, .06, .01))
        c.fill(c.frame(.006, .006, 2 * PW - .006, 2 * PH - .006, .006, .012), fg, fl)
        for x in (.030, 2 * PW - .030): c.fill(c.disc(x, 2 * PH - .022, .007), "chrome", .75); c.fill(c.disc(x, .022, .007), "chrome", .75)
        c.text(top, PW, 2 * PH - .024, .017, fg, fl, fnt="din", spacing=.2, maxw=.19); c.text(big, PW, PH - .002, .058, fg, fl, fnt="race", spacing=.04, maxw=.25)
        c.text(bot, PW, .022, .014, fg, fl, fnt="din", spacing=.25, maxw=.19); c.done()


def build(m):
    m.box((-BW, -.03, 0), (BW, 0, BH), "env_black", regs=dict(y="board"), skip="Y")
    for i, (x, z, ang) in enumerate(SPOT):
        with m.at(T(x, -.03, z) @ R(ang, 'Y')):
            m.box((-PW, -.006, -PH), (PW, 0, PH), "env_chrome", regs=dict(y=f"p{i}"), skip="Y")
    m.col_box((-BW, -.04, 0), (BW, 0, BH))
