"""CCR-022 Street Racer Boombox: a retro boombox with chrome-rimmed speakers, a CCR mix tape in the deck, a lit EQ, piano keys, handle and antenna."""
from items.common import *

PLACE = "table"
SHOT = dict(az=-22, el=12)
CLOSE = (-12, 10, .30, (0, -.07, .16))
LAYOUT = dict(tex=[
    tex("Boombox", (256, 128), reg=dict(front=(0, 0, 160, 84), top=(0, 86, 160, 128), speaker=(162, 0, 226, 64), side=(228, 0, 256, 52), back=(228, 54, 256, 128),
                                        env_chrome=(162, 66, 226, 82), env_black=(162, 84, 226, 100), env_red=(162, 102, 226, 118), rubber=(162, 120, 226, 128))),
    tex("BoomboxGlow", (64, 32), "glow", reg=dict(eq=(0, 0, 64, 32)))])
Z0, W, D, H = .012, .25, .07, .26                                             # feet, half width, half depth, body height
SPK = [(-.14, .11), (.14, .11)]                                               # speaker centres (x, height on the front)
EQ = (-.040, .165, .040, .205)


def paint(A):
    a, g = A
    fill_std(A, dict(env_chrome=("env", "chrome"), env_black=("env", "black", 1, .30), env_red=("env", "red", .95), rubber=("flat", "rubber", .22)))
    X = lambda x: x + W
    c = Cv(a, "front", 2 * W, H, lambda h, w: plastic(h, w, "graphite", .30), key="boombox")
    c.fill(c.rect(-1, .212, 9, 9), "red", .48); c.fill(c.rect(-1, .208, 9, .212), "white", .9); c.logo(X(0), .236, .17, .036, "print", mark="wide", name="Boombox front, top band")
    c.text("AM  FM  STEREO", X(-.165), .236, .010, "white", .9, fnt="din", spacing=.2); c.text("TURBO BASS", X(.165), .236, .010, "white", .9, fnt="din", spacing=.2)
    for x, z in SPK: c.fill(c.disc(X(x), z, .092), "black", .06)
    c.fill(c.rect(X(-.046), .158, X(.046), .212 - .004, .004), "black", .05)
    c.fill(c.rect(X(-.042), .058, X(.042), .150, .005), "steel", .50); c.fill(c.rect(X(-.036), .070, X(.036), .140, .003), "smoke", .16)
    c.fill(c.rect(X(-.030), .086, X(.030), .124, .003), "white", .88); c.fill(c.rect(X(-.030), .110, X(.030), .124), "red", .48); c.text("CCR MIX TAPE", X(0), .117, .0065, "white", .95, fnt="din")
    for x in (-.014, .014): c.fill(c.disc(X(x), .097, .008), "black", .1); c.fill(c.disc(X(x), .097, .003), "white", .9)
    c.text("GEAR GARAGE", X(0), .040, .010, "red", .55, fnt="din", spacing=.15)
    for x, t in ((-.030, "VOL"), (.030, "BASS")): c.fill(c.disc(X(x), .020, .007), "chrome", .75); c.text(t, X(x), .007, .0055, "white", .85, fnt="din")
    c.done()
    c = Cv(a, "top", 2 * W, 2 * D, lambda h, w: plastic(h, w, "graphite", .30), key="boombox"); c.fill(c.rect(-1, .116, 9, .124), "red", .48)
    c.text("CCR  PIT RADIO", X(-.165), .070, .014, "white", .85, fnt="din", spacing=.15); c.text("REC  PLAY  REW  FF  STOP  EJECT", X(.150), .060, .007, "white", .7, fnt="din", maxw=.14); c.done()
    c = Cv(a, "speaker", .176, .176, lambda h, w: flatc(h, w, "black", .10), key="boombox"); o = .088; r = np.hypot(c.X - o, c.Z - o)
    holes = (((np.mod(c.X, .008) - .004) ** 2 + (np.mod(c.Z, .008) - .004) ** 2) > .0022 ** 2) * (r < .080) * (r > .036); c.fill(holes.astype(np.float32), "graphite", .34)
    c.fill(c.ring(o, o, .080, .003), "chrome", .70); c.up(c.disc(o, o, .034), "red", .48, .006); c.logo(o, o, .052, .022, "print", mark="ccr", name="Speaker centres"); c.done()
    c = Cv(a, "side", .14, .26, lambda h, w: plastic(h, w, "graphite", .30), key="boombox"); c.fill(c.rect(-1, .212, 9, 9), "red", .48)
    for z in np.arange(.06, .19, .018): c.down(c.rect(.03, z, .11, z + .006, .003), .5, .003)
    c.done()
    c = Cv(a, "back", .50, .26, lambda h, w: plastic(h, w, "graphite", .26)); c.fill(c.rect(-1, .212, 9, 9), "red", .48); c.fill(c.rect(-1, .208, 9, .212), "white", .9)      # the back is a narrow strip: bands only
    for z in np.arange(.05, .18, .02): c.down(c.rect(.06, z, .44, z + .007, .003), .5, .003)
    c.done()
    c = Cv(g, "eq", .08, .04, lambda h, w: flatc(h, w, "black", .02)); hs = [.4, .7, .9, .6, .8, 1, .75, .5, .65, .35]
    for i, k in enumerate(hs):
        x = .006 + i * .0072
        for j in range(int(k * 6)): c.fill(c.rect(x, .003 + j * .0042, x + .0052, .003 + j * .0042 + .0030), "lime" if j < 3 else "amber" if j < 5 else "red", .70)
    c.fill(c.rect(.004, .033, .076, .0345), "amber", .55); c.fill(c.rect(.046, .030, .0475, .038), "red", .75); c.done()


def build(m):
    d = m.lod
    m.box((-W, -D, Z0), (W, D, Z0 + H), "side", regs=dict(y="front", Z="top", Y="back"), bevel=m.q(.010, .006, 0), skip="z")
    for x, z in SPK: cyl(m, (x, -D + .002, Z0 + z), (x, -D - .012, Z0 + z), .088, m.q(14, 10, 8), "env_chrome", "speaker", "b", up=Z)
    quad(m, [(EQ[0], -D - .001, Z0 + EQ[1]), (EQ[2], -D - .001, Z0 + EQ[1]), (EQ[2], -D - .001, Z0 + EQ[3]), (EQ[0], -D - .001, Z0 + EQ[3])], "eq", orient=FR, ao=False)
    zt = Z0 + H
    m.tube([(-.17, 0, zt - .002), (-.16, 0, zt + .035), (-.13, 0, zt + .052), (.13, 0, zt + .052), (.16, 0, zt + .035), (.17, 0, zt - .002)] if d < 2 else [(-.17, 0, zt), (-.14, 0, zt + .05), (.14, 0, zt + .05), (.17, 0, zt)], .011, m.q(6, 5, 4), "env_chrome", caps=False, angle=70)
    if d < 2:
        for i in range(6): x = -.090 + i * .030; m.box((x + .002, -D + .008, zt - .002), (x + .026, -D + .036, zt + .010 - (.004 if i == 1 else 0)), "env_chrome" if i % 2 else "env_black", skip="z")
        rod(m, (.205, .045, zt - .004), (.300, .070, zt + .240), .004, "env_chrome", sides=4)
        if d < 1: m.bead((.300, .070, zt + .244), .008, "env_chrome")
        for x in (-W + .03, W - .03):
            for y in (-D + .02, D - .02): m.box((x - .018, y - .012, 0), (x + .018, y + .012, Z0), "rubber", skip="z")
    m.col_box((-W, -D - .012, 0), (W, D, zt + .055))
