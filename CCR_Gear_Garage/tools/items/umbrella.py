"""CCR-076 Pit Wall Umbrella: a big eight-panel pit umbrella in alternating CCR red and white, the red panels printed with the stacked CCR logo, a valance
lettered CCR round the edge, chrome pole and finial, ribs underneath, on a round black water base lettered CCR PIT CREW."""
from items.common import *

PLACE = "floor"
SHOT = dict(az=-24, el=14)
CLOSE = (-16, 18, .45, (0, -.30, 2.05))
LAYOUT = dict(tex=[tex("Umbrella", (256, 256), reg=dict(panelR=(0, 0, 96, 128), panelW=(98, 0, 194, 128), valR=(0, 130, 128, 146), valW=(0, 148, 128, 164), basetop=(130, 130, 226, 226),
                                                       canopyunder=(196, 0, 256, 8), redpaint=(196, 10, 256, 18), env_chrome=(196, 20, 256, 28), env_black=(196, 30, 256, 38), white=(196, 40, 256, 48)))])
NP, RR, RZ, MR, MZ, TZ = 8, 1.0, 2.00, .55, 2.22, 2.30                       # panels; rim radius and height; mid ring; tip
VH = .10                                                                       # valance depth
CH = 2 * RR * math.sin(math.pi / NP)                                           # rim chord
L1, L2 = math.hypot(RR - MR, MZ - RZ), math.hypot(MR, TZ - MZ)
VM, UM = L2 / (L1 + L2), .5 * (MR / RR)                                        # mid ring's v, and half its u width


def paint(A):
    a = A[0]
    fill_std(A, dict(canopyunder=("fabric", "black", .14), redpaint=("painted", "red", .46, .06, .01), env_chrome=("env", "chrome"), env_black=("env", "black", 1, .30), white=("flat", "white", .9)))
    H = L1 + L2
    c = Cv(a, "panelR", CH, H, lambda h, w: fabric(h, w, "red", .46), key="umbrella"); c.logo(CH / 2, L1 * .52, .34, .19, "print", mark="stack", name="Panel"); c.done()
    c = Cv(a, "panelW", CH, H, lambda h, w: fabric(h, w, "white", .88)); c.text("GEAR GARAGE", CH / 2, L1 * .52, .040, "red", .46, fnt="race", spacing=.12, maxw=.40); c.done()
    for reg, rp, lv, txt in (("valR", "red", .46, "CCR"), ("valW", "white", .88, "PIT CREW")):
        c = Cv(a, reg, CH, VH, lambda h, w, rp=rp, lv=lv: fabric(h, w, rp, lv))
        c.fill(c.rect(-1, .008, 9, .018), "white" if rp == "red" else "red", .92 if rp == "red" else .46)
        c.text(txt, CH / 2, .062, .040, "white" if rp == "red" else "red", .95 if rp == "red" else .46, fnt="race", spacing=.1, maxw=.5); c.done()
    c = Cv(a, "basetop", .60, .60, lambda h, w: plastic(h, w, "black", .12)); c.fill(c.ring(.30, .30, .25, .008), "red", .46)
    for i, ch in enumerate("CCR PIT CREW  CCR PIT CREW  "):
        q = math.pi / 2 - TAU * i / 28; c.text(ch, .30 + .205 * math.cos(q), .30 + .205 * math.sin(q), .032, "white", .9, fnt="race", rot=math.degrees(q) - 90)
    c.done()


def build(m):
    d = m.lod
    for k in range(NP):
        a0, a1 = TAU * k / NP, TAU * (k + 1) / NP; reg = "panelR" if k % 2 == 0 else "panelW"
        p = lambda r, z, a: (r * math.cos(a), r * math.sin(a), z)
        P = [p(RR, RZ, a0), p(RR, RZ, a1), p(MR, MZ, a1), p(MR, MZ, a0), (0, 0, TZ)]
        uv = [((0, 1), (1, 1), (.5 + UM, VM), (.5 - UM, VM)), ((.5 - UM, VM), (.5 + UM, VM), (.5, 0))]
        am = (a0 + a1) / 2; n = (math.cos(am) * .45, math.sin(am) * .45, .89)
        m.part(P, [(0, 1, 2, 3), (3, 2, 4)], uv, reg, orient=n, ao=False)
        Q = [(x, y, z - .006) for x, y, z in P]
        m.part(Q, [(3, 2, 1, 0), (4, 2, 3)], [((0, 0), (1, 0), (1, 1), (0, 1)), ((.5, 0), (1, 0), (0, 0))], "canopyunder", orient=(-n[0], -n[1], -n[2]), ao=False)
        # valance: outside and inside
        r0, r1 = p(RR, RZ, a0), p(RR, RZ, a1)
        quad(m, [(r0[0], r0[1], RZ - VH), (r1[0], r1[1], RZ - VH), (r1[0], r1[1], RZ), (r0[0], r0[1], RZ)], "valR" if k % 2 == 0 else "valW", orient=(math.cos(am), math.sin(am), 0), ao=False)
        if d < 2:
            o = .995; quad(m, [(r1[0] * o, r1[1] * o, RZ - VH), (r0[0] * o, r0[1] * o, RZ - VH), (r0[0] * o, r0[1] * o, RZ), (r1[0] * o, r1[1] * o, RZ)], "canopyunder", orient=(-math.cos(am), -math.sin(am), 0), ao=False)
            rod(m, (0, 0, 1.78), (RR * .97 * math.cos(a0), RR * .97 * math.sin(a0), RZ - .01), .008, "env_chrome", sides=3)
    rod(m, (0, 0, .12), (0, 0, TZ + .02), .022, "env_chrome", sides=m.q(8, 6, 4))
    cyl(m, (0, 0, TZ), (0, 0, TZ + .08), .03, m.q(8, 6, 4), "env_chrome", "env_chrome", "b", r2=.008)
    if d < 2: cyl(m, (0, 0, 1.74), (0, 0, 1.80), .04, 8, "env_black", "env_black", "ab")
    cyl(m, (0, 0, 0), (0, 0, .12), .30, m.q(18, 12, 8), "env_black", "basetop", "b", up=Y, angle=50)
    m.col_box((-.30, -.30, 0), (.30, .30, .12)); m.col_box((-.04, -.04, .12), (.04, .04, RZ - VH))
