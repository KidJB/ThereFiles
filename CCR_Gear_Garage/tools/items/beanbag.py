"""CCR-083 Checkered Bean Bag: a big slouchy lounge bean bag in black and white checkered fabric with a raised backrest, a red seat top edged in white
piping, red CCR GEAR GARAGE patches on the front and back, and a black carry handle on the back."""
from items.common import *

PLACE = "floor"
SHOT = dict(az=-28, el=14)
CLOSE = (-14, 10, .55, (0, -.20, .40))
LAYOUT = dict(tex=[tex("BeanBag", (256, 256), reg=dict(bag=(0, 0, 256, 204), env_black=(0, 206, 128, 212), redpaint=(0, 214, 128, 220), handle=(130, 206, 256, 222)))])
PROF = [(.001, .40), (.14, .42), (.28, .50), (.40, .57), (.47, .50), (.51, .34), (.49, .18), (.43, .07), (.30, .015), (.001, 0)]
RISE, SQ = .24, 12                                                             # backrest rise, checker squares round half the bag


def plen(P):
    return sum(math.hypot(b[0] - a[0], b[1] - a[1]) for a, b in zip(P, P[1:]))


def deform(a, r, z):
    """a in degrees (0 = front); the back rises into a backrest and the front slumps a little."""
    ca = math.cos(math.radians(a)); h = min(max((z - .18) / .40, 0), 1)
    return r * (1 + .05 * math.cos(math.radians(2 * a)) * min(z / .1, 1)), z + RISE * max(0, -ca) ** 1.6 * h - .05 * max(0, ca) * h


def paint(A):
    fill_std(A, dict(env_black=("env", "black", 1, .30), redpaint=("fabric", "red", .46), handle=("fabric", "black", .12)))
    a = A[0]; W, H = math.pi * .46, plen(PROF)
    c = Cv(a, "bag", W, H, lambda h, w: fabric(h, w, "white", .90), key="beanbag"); s = W / SQ
    c.fill((((np.floor(c.X / s) + np.floor(c.Z / s)) % 2) == 0).astype(np.float32), "black", .07)
    top = H - .34; c.fill(c.rect(-1, top, 9, 9), "red", .46); c.fill(c.rect(-1, top - .012, 9, top + .006), "white", .92)
    c.fill(c.rect(W / 2 - .19, top - .34, W / 2 + .19, top - .10, .03), "red", .46); c.fill(c.frame(W / 2 - .19, top - .34, W / 2 + .19, top - .10, .010, .03), "white", .92)
    c.text("CCR", W / 2, top - .19, .11, "white", .95, fnt="race", spacing=.06, maxw=.30); c.text("GEAR GARAGE", W / 2, top - .295, .030, "white", .95, fnt="race", spacing=.15, maxw=.30)
    c.done()


def build(m):
    d = m.lod; seg = m.q(20, 14, 10); per = seg // 2; turn = -90
    P = PROF if d == 0 else [PROF[i] for i in ((0, 2, 3, 4, 5, 7, 9) if d == 1 else (0, 3, 5, 7, 9))]
    L = [0.0]
    for p0, p1 in zip(P, P[1:]): L.append(L[-1] + math.hypot(p1[0] - p0[0], p1[1] - p0[1]))
    G = [l / L[-1] for l in L]; pts, fs, uu = [], [], []
    for r, z in P:
        for i in range(seg):
            ang = turn + 360 * i / seg; r2, z2 = deform(ang, r, z); pts.append(pol(ang, r2, z2))
    for k in range(len(P) - 1):
        for i in range(seg):
            j, f0 = (i + 1) % seg, (i % per) / per; f1 = f0 + 1 / per
            fs.append((k * seg + i, k * seg + j, (k + 1) * seg + j, (k + 1) * seg + i)); uu.append(((f0, G[k]), (f1, G[k]), (f1, G[k + 1]), (f0, G[k + 1])))
    m.part(pts, fs, uu, "bag", angle=75)
    if d < 2:
        r2, z2 = deform(180, .44, .53); y = r2 + .02
        m.tube([(-.07, y - .03, z2 - .03), (-.06, y + .02, z2 + .01), (.06, y + .02, z2 + .01), (.07, y - .03, z2 - .03)], .012, m.q(4, 3), "handle", caps=False, angle=60)
    m.col_box((-.50, -.48, 0), (.50, .50, .45)); m.col_box((-.40, .15, .45), (.40, .50, .80))
