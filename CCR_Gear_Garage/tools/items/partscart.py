"""CCR-075 Rolling Parts Cart: a red three-tray shop cart on casters with a push handle, diamond plate trays with CCR GEAR GARAGE lettered lips, carrying
a drilled brake rotor with a red CCR caliper and a box of CCR brake pads up top, CCR spark plug boxes in the middle and a CCR race battery below."""
from items.common import *

PLACE = "floor"
SHOT = dict(az=-28, el=16)
CLOSE = (-20, 20, .42, (-.05, -.05, .90))
LAYOUT = dict(tex=[tex("PartsCart", (256, 256), reg=dict(rotor=(0, 0, 96, 96), partsbox=(98, 0, 226, 40), partsbox2=(98, 42, 226, 82), trayside=(98, 84, 256, 94), battery=(0, 98, 96, 164),
                                                        trayfloor=(98, 96, 226, 166), redpaint=(0, 168, 256, 176), env_black=(0, 178, 256, 186), env_chrome=(0, 188, 256, 196),
                                                        rubber=(0, 198, 256, 206), alu=(0, 208, 256, 216), cardbox=(0, 218, 256, 226)))])
CX, CY = .42, .23                                                              # cart half length, half width
TRAYS = (.18, .50, .82)                                                        # tray floors


def paint(A):
    a = A[0]
    fill_std(A, dict(redpaint=("painted", "red", .46, .06, .01), env_black=("env", "black", 1, .30), env_chrome=("env", "chrome"), rubber=("rubber", .14), alu=("brushed", "alu", .60, .14),
                     cardbox=("flat", "white", .88)))
    c = Cv(a, "rotor", .32, .32, lambda h, w: brushed(h, w, "steel", .55, .14), key="partscart"); r = np.hypot(c.X - .16, c.Z - .16); an = np.arctan2(c.Z - .16, c.X - .16)
    for k in range(3): c.dark(((np.abs(r - (.10 + k * .02)) < .002)).astype(np.float32), .3)
    for k in range(24):
        q = TAU * k / 24; rr = .105 + .02 * (k % 3); c.dark(c.disc(.16 + rr * math.cos(q), .16 + rr * math.sin(q), .006), .1)
    c.fill(c.disc(.16, .16, .065), "graphite", .35); c.fill(c.disc(.16, .16, .028), "black", .1)
    for k in range(5): q = TAU * k / 5; c.fill(c.disc(.16 + .045 * math.cos(q), .16 + .045 * math.sin(q), .007), "chrome", .7)
    c.done()
    c = Cv(a, "partsbox", .28, .165, lambda h, w: flatc(h, w, "white", .90)); c.fill(c.rect(-1, .11, 9, 9), "red", .46)
    c.text("CCR RACE PARTS", .14, .138, .024, "white", .95, fnt="race", spacing=.06, maxw=.25); c.text("BRAKE PADS", .14, .072, .030, "black", .08, fnt="race", spacing=.05, maxw=.24)
    c.text("STAGE 3  HIGH TEMP", .14, .030, .013, "red", .46, fnt="din", spacing=.2, maxw=.24); c.done()
    c = Cv(a, "partsbox2", .20, .12, lambda h, w: flatc(h, w, "black", .10)); c.fill(c.rect(-1, -1, .045, 9), "red", .46)
    c.text("CCR", .12, .080, .040, "white", .95, fnt="race", spacing=.05, maxw=.13); c.text("SPARK PLUGS", .12, .035, .018, "red", .55, fnt="din", spacing=.15, maxw=.14); c.done()
    c = Cv(a, "trayside", 2 * CX, .05, lambda h, w: painted(h, w, "red", .46, .06, .01)); c.text("CCR GEAR GARAGE", CX, .025, .030, "white", .95, fnt="race", spacing=.15, maxw=.70); c.done()
    c = Cv(a, "battery", .30, .205, lambda h, w: plastic(h, w, "black", .12)); c.fill(c.rect(.02, .05, .28, .16, .01), "red", .46)
    c.text("CCR", .085, .105, .044, "white", .95, fnt="race", spacing=.05, maxw=.11); c.text("RACE CELL", .215, .118, .018, "white", .9, fnt="din", spacing=.12, maxw=.10)
    c.text("12V", .215, .085, .020, "white", .9, fnt="race"); c.done()
    c = Cv(a, "trayfloor", 2 * CX, 2 * CY, lambda h, w: diamond(h, w, 14, "alu", .45)); c.done()


def build(m):
    d = m.lod
    for i, z in enumerate(TRAYS):
        m.box((-CX, -CY, z), (CX, CY, z + .015), "redpaint", regs=dict(Z="trayfloor"))
        if d < 2:
            m.box((-CX, -CY - .004, z), (CX, -CY + .006, z + .06), "redpaint", regs=dict(y="trayside") if i == 2 else None, skip="z")
        if d == 0:
            m.box((-CX, CY - .006, z), (CX, CY + .004, z + .06), "redpaint", skip="z")
            for x0, x1 in ((-CX - .004, -CX + .006), (CX - .006, CX + .004)): m.box((x0, -CY, z), (x1, CY, z + .06), "redpaint", skip="z")
    for x in (-CX + .01, CX - .01):
        for y in (-CY + .01, CY - .01):
            rod(m, (x, y, .10), (x, y, TRAYS[2] + .06), .015, "redpaint", sides=4)
            if d == 0: m.box((x - .02, y - .025, .055), (x + .02, y + .025, .10), "env_black", skip="z")
            cyl(m, (x - .015, y, .05), (x + .015, y, .05), .05, m.q(8, 6, 4), "rubber", "env_chrome", "ab", angle=50)
    m.tube([(CX - .01, -CY + .03, TRAYS[2] + .06), (CX + .08, -CY + .03, .98), (CX + .08, CY - .03, .98), (CX - .01, CY - .03, TRAYS[2] + .06)], .016, m.q(6, 4, 3), "env_black", caps=False)
    # top: rotor, caliper and a box of pads
    zt = TRAYS[2] + .015
    cyl(m, (-.20, 0, zt), (-.20, 0, zt + .028), .16, m.q(18, 12, 8), "alu", "rotor", "b", up=Y, angle=40)
    m.box((-.07, -.06, zt), (.0, .06, zt + .11), "redpaint", bevel=m.q(.012, .006, 0), skip="z")
    m.box((.08, -.14, zt), (.36, .14, zt + .165), "cardbox", regs=dict(y="partsbox"), skip="z")
    # middle: spark plug boxes
    zm = TRAYS[1] + .015
    for i, (x, h) in enumerate(((-.30, .12), (-.08, .12), (.14, .12))):
        m.box((x, -.10, zm), (x + .20, .10, zm + h), "env_black", regs=dict(y="partsbox2"), skip="z")
    if d < 2: m.box((-.19, -.10, zm + .12), (.01, .10, zm + .24), "env_black", regs=dict(y="partsbox2"), skip="z")
    # bottom: the battery and its terminals
    zb = TRAYS[0] + .015
    m.box((-.30, -.11, zb), (.0, .11, zb + .205), "env_black", regs=dict(y="battery", Y="battery"), skip="z")
    if d < 2:
        for x, reg in ((-.25, "redpaint"), (-.05, "env_black")): cyl(m, (x, .04, zb + .205), (x, .04, zb + .235), .018, 6, reg, reg, "b")
    m.col_box((-CX, -CY, 0), (CX + .09, CY, 1.00))
