"""CCR-032 Rolling Shop Stool: a red tufted vinyl seat with the CCR Gear Garage logo, on a chrome gas column with a foot ring, a five-star base and swivel casters."""
from items.common import *

PLACE = "floor"
SHOT = dict(az=-28, el=16)
CLOSE = (-14, 40, .42, (0, 0, .50))
LAYOUT = dict(tex=[tex("ShopStool", (256, 128), reg=dict(seattop=(0, 0, 128, 128), seatside=(130, 0, 256, 32), env_chrome=(130, 34, 256, 48), env_black=(130, 50, 256, 64), rubber=(130, 66, 256, 80)))])
RS, ZS = .195, .47                                                            # seat radius and the seat's underside
SEAT = [(.180, ZS + .072), (.193, ZS + .066), (.200, ZS + .045), (.196, ZS + .016), (.184, ZS)]   # top first
RL, ZL = .25, .085                                                            # leg reach and the legs' underside


def paint(A):
    a = A[0]
    fill_std(A, dict(env_chrome=("env", "chrome"), env_black=("env", "black", 1, .30), rubber=("rubber", .16)))
    c = Cv(a, "seattop", .40, .40, lambda h, w: painted(h, w, "red", .44, .05, .01), key="shopstool"); o = .20; dd = np.hypot(c.X - o, c.Z - o); an = np.arctan2(c.Z - o, c.X - o)
    for k in range(8):                                                        # tufted pleats: soft seams out from the middle ring
        a0 = TAU * k / 8; seam = (np.abs(np.angle(np.exp(1j * (an - a0)))) * dd < .0025) & (dd > .105) & (dd < .182); c.down(seam.astype(np.float32), .55, .004)
    c.down((np.abs(dd - .105) < .0025).astype(np.float32), .55, .004); c.fill(c.sdf(np.abs(dd - .188) - .004), "white", .9)
    c.logo(o, o, .17, .13, "print", mark="stack", name="Seat, top"); c.done()
    c = Cv(a, "seatside", .40 * math.pi / 4, .09, lambda h, w: painted(h, w, "red", .44, .05, .01)); c.fill(c.rect(-1, .070, 9, .078), "white", .9); c.fill(c.rect(-1, -1, 9, .014), "black", .2)
    c.text("CCR GEAR GARAGE", c.W / 2, .040, .022, "white", .9, fnt="race", spacing=.06, maxw=.27)                # once per quarter of the seat edge
    c.done()


def build(m):
    d = m.lod; sg = m.q(16, 12, 8)
    # seat
    for k in range(4): m.lathe(SEAT if d < 2 else [SEAT[0], SEAT[2], SEAT[4]], sg // 4, "seatside", arc=(90 * k - 45, 90 * k + 45), angle=50)
    disk(m, (0, 0, SEAT[0][1]), SEAT[0][0], sg, "seattop", n=UP, up=(0, 1, 0))
    disk(m, (0, 0, ZS), SEAT[-1][0], m.q(10, 8, 6), "env_black", n=DN)
    if d < 2: m.box((-.075, -.075, ZS - .018), (.075, .075, ZS), "env_black", skip="Z")
    # column, sleeve and foot ring
    cyl(m, (0, 0, .30), (0, 0, ZS - .018), .022, m.q(8, 6, 4), "env_chrome", caps="")
    cyl(m, (0, 0, .12), (0, 0, .30), .034, m.q(10, 6, 5), "env_black", "env_black", "b")
    if d < 2:
        n = m.q(16, 10); m.tube([(.19 * math.sin(TAU * i / n), .19 * math.cos(TAU * i / n), .26) for i in range(n)], .009, m.q(4, 3), "env_chrome", closed=True, angle=60)
        for i in range(3): a_ = TAU * (i + .5) / 3; rod(m, (.03 * math.sin(a_), .03 * math.cos(a_), .24), (.185 * math.sin(a_), .185 * math.cos(a_), .26), .007, "env_chrome", sides=4)
    # five-star base with casters
    cyl(m, (0, 0, ZL - .005), (0, 0, .13), .052, m.q(10, 6, 5), "env_black", "env_black", "b")
    for i in range(5):
        a_ = 360 * i / 5 + 18
        with m.at(R(a_, 'Z')): m.box((-.020, -RL - .012, ZL), (.020, -.03, ZL + .032), "env_black", bevel=m.q(.004, 0, 0), skip="Y" if d else "")
        r = math.radians(a_); p = (RL * math.sin(r), -RL * math.cos(r), ZL)
        caster(m, p, r=.032, w=.024, reg_w="rubber", reg_f="env_chrome", turn=a_ + (25, -40, 60, 0, -15)[i], seg=8)
    m.col_pts([(RL * 1.1 * math.sin(TAU * i / 8), RL * 1.1 * math.cos(TAU * i / 8), z) for i in range(8) for z in (0, .12)]); m.col_box((-RS, -RS, .12), (RS, RS, ZS + .075))
