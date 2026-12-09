"""CCR-023 Pit Crew Headset Stand: a pit crew radio headset with red CCR ear cups, boom mic and coiled cord, hung on a chrome stand with a weighted base."""
from items.common import *

PLACE = "table"
SHOT = dict(az=-30, el=14)
CLOSE = (-40, 10, .26, (-.08, -.02, .17))
LAYOUT = dict(tex=[tex("Headset", (256, 128), reg=dict(basetop=(0, 0, 96, 96), cupcap=(98, 0, 162, 64), band=(164, 0, 256, 24), env_chrome=(164, 26, 256, 42), env_black=(164, 44, 256, 60),
                                                       env_red=(164, 62, 256, 78), leather=(0, 98, 64, 128), foam=(66, 98, 128, 128)))])
K = 1.3                                                                      # a little bigger than life, so it reads on a table
CB, RB, RS, ZC = .175, .090, .074, .120                                       # arc centre height, headband radius, saddle radius, ear cup height
YAW = 30


def paint(A):
    a = A[0]
    fill_std(A, dict(env_chrome=("env", "chrome"), env_black=("env", "black", 1, .30), env_red=("env", "red", .95)))
    c = Cv(a, "basetop", .15, .15, lambda h, w: rubber(h, w, .26), key="headset"); o = .075; dd = np.hypot(c.X - o, c.Z - o)
    c.fill(c.sdf(np.abs(dd - .058) - .0025), "red", .5); c.fill(c.sdf(np.abs(dd - .072) - .0015), "red", .5)
    for i, ch in enumerate("CCR PIT CREW  GEAR GARAGE  "):
        an = TAU * i / 27; c.fill(c.text_m(ch, o + .065 * math.sin(an), o + .065 * math.cos(an), .0085, "din", rot=-math.degrees(an)), "white", .9)
    c.logo(o, o - .030, .060, .026, "print", mark="wide", name="Stand base, in front of the post"); c.done()
    c = Cv(a, "cupcap", .104, .104, lambda h, w: painted(h, w, "red", .50, .06), key="headset"); o = .052
    c.fill(c.sdf(np.abs(np.hypot(c.X - o, c.Z - o) - .044) - .002), "white", .9); c.logo(o, o + .006, .066, .028, "print", mark="ccr", name="Ear cups, outside")
    c.text("PIT CREW", o, o - .022, .0085, "white", .92, fnt="din", spacing=.15); c.done()
    c = Cv(a, "band", .30, .07, lambda h, w: leather(h, w, "black", .26)); c.fill(c.rect(-1, .028, 9, .042), "red", .48)
    c.stitch([(0, .012), (.30, .012)], .006, .0014, "red", .6); c.stitch([(0, .058), (.30, .058)], .006, .0014, "red", .6); c.done()
    h, w = a.dim("leather"); a.put("leather", leather(h, w, "black", .22)); h, w = a.dim("foam"); a.put("foam", fabric(h, w, "red", .42, 60))


def arc(r, a0, a1, n, zc=CB): return [(r * math.sin(math.radians(a)), 0, zc + r * math.cos(math.radians(a))) for a in np.linspace(a0, a1, n + 1)]


def build(m):
    d = m.lod; sg = m.q(14, 10, 8)
    with m.at(Sc(K)):
        m.lathe([(.075, .020), (.080, .014), (.080, 0)], sg, "env_black", angle=50)
        disk(m, (0, 0, .020), .075, sg, "basetop", n=UP, up=(0, 1, 0))
        cyl(m, (0, 0, .020), (0, 0, .250), .009, m.q(8, 6, 4), "env_chrome", caps="")
        with m.at(R(YAW, 'Z')):                                           # the headset turns on the post so a logo faces the front
            if d < 2: m.tube(arc(RS, -35, 35, m.q(6, 4)), .010, m.q(6, 4), "env_black", caps=True, angle=70)       # saddle the band rests on
            m.tube(arc(RB, -105, 105, m.q(12, 8, 5)), .011, m.q(6, 5, 4), "band", caps=True, angle=60)
            for s in (-1, 1):
                cyl(m, (s * .070, 0, ZC), (s * .105, 0, ZC), .052, m.q(12, 8, 6), "env_black", "cupcap", "b", up=Z)
                if d < 2: cyl(m, (s * .058, 0, ZC), (s * .070, 0, ZC), .046, m.q(12, 8), "leather", "leather", "a", up=Z)
                if d < 1:
                    for y in (-.054, .054): rod(m, (s * .090, y, ZC), (s * .087, 0, .160), .0035, "env_chrome", sides=4)
            if d < 2:                                                            # boom mic off the left cup
                m.tube([(-.098, -.035, .125), (-.092, -.085, .110), (-.065, -.120, .095), (-.030, -.132, .088)] if d < 1 else [(-.098, -.035, .125), (-.070, -.118, .096), (-.030, -.132, .088)], .004, 4, "env_black", caps=False, angle=80)
                m.sphere((-.020, -.133, .087), .014, m.q(8, 6), m.q(5, 4), "foam", scale=(1.5, 1, 1))
            if d < 1:                                                            # coiled cord down to the base
                P0, P1 = Vector((-.088, .010, .068)), Vector((-.040, .040, .021)); ax = (P1 - P0).normalized(); e1 = ax.cross(Z).normalized(); e2 = ax.cross(e1); N = 18
                m.tube([tuple(P0 + (P1 - P0) * (i / N) + (e1 * math.cos(6 * math.pi * i / N) + e2 * math.sin(6 * math.pi * i / N)) * .010) for i in range(N + 1)], .0032, 3, "env_black", caps=False, angle=80)
            elif d < 2: m.tube([(-.088, .010, .068), (-.070, .030, .040), (-.040, .040, .021)], .004, 3, "env_black", caps=False)
    m.col_pts([pol(45 * i + 22.5, .080 * K, z * K) for i in range(8) for z in (0, .02)]); m.col_pts([tuple((R(YAW, 'Z') @ Vector((x, y, z))) * K) for x in (-.106, .106) for y in (-.055, .055) for z in (.066, .277)])
