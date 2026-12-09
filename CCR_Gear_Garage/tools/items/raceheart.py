"""CCR-052 Valentines 2027 Racing Heart (Limited Edition): a heart-shaped wall sign whose border is a race track, with red and white curbs, a dashed
centre line and a little red race car on it, BE MY PIT CREW in the middle, the CCR Gear Garage logo, and a glowing pink neon tube round the edge."""
from items.common import *

PLACE = "wall"
SHOT = dict(az=-18, el=6)
CLOSE = (-8, 4, .45, (0, -.04, .38))
LAYOUT = dict(tex=[tex("RaceHeart", (256, 256), reg=dict(heart=(0, 0, 256, 224), env_black=(0, 226, 128, 236), pinkpaint=(0, 238, 128, 248), env_chrome=(128, 226, 256, 236))),
                   tex("RaceHeartNeon", (16, 16), "glow", reg=dict(neon=(0, 0, 16, 16))),
                   tex("RaceHeartHalo", (128, 128), "halo", reg=dict(halo=(0, 0, 128, 128)))])
PINK = [(70, 0, 30), (170, 20, 80), (240, 80, 150), (255, 170, 210), (255, 245, 250)]
HW, HT = .80, .025                                                             # heart width, plate thickness


def heart(n, k=1.0, cx=0.0, cz=0.0):
    """The heart outline, n points, k times full size, (x, z) with the bottom tip at z = 0."""
    pts = []
    for i in range(n):
        t = TAU * i / n; x = 16 * math.sin(t) ** 3; z = 13 * math.cos(t) - 5 * math.cos(2 * t) - 2 * math.cos(3 * t) - math.cos(4 * t)
        pts.append((x, z))
    s = HW / 32; zmin = 17 * s                                                  # the curve spans x -16..16 and z -17..~12
    return [(cx + k * x * s, cz + k * (z * s + zmin) + (1 - k) * .36) for x, z in pts]


BOX = heart(200)
X0, X1, Z0, Z1 = min(p[0] for p in BOX), max(p[0] for p in BOX), min(p[1] for p in BOX), max(p[1] for p in BOX)


def paint(A):
    a, ng, hl = A
    fill_std(A[:1], dict(env_black=("env", "black", 1, .30), pinkpaint=("painted", PINK, .55, .06, .01), env_chrome=("env", "chrome")))
    c = Cv(a, "heart", X1 - X0, Z1 - Z0, lambda h, w: painted(h, w, PINK, .30, .10, .01), key="raceheart")
    loc = lambda P: [(x - X0, z - Z0) for x, z in P]
    track = loc(heart(160, .86)); kerb_o = loc(heart(160, .86 + .088)); kerb_i = loc(heart(160, .86 - .088))
    c.fill(c.line(track, .072, closed=True), "graphite", .22)
    for K_ in (kerb_o, kerb_i):                                                # red and white curbs along both edges
        for i in range(0, len(K_), 1): c.fill(c.line([K_[i], K_[(i + 1) % len(K_)]], .012), "red" if (i // 4) % 2 else "white", .5 if (i // 4) % 2 else .92)
    for i in range(0, len(track), 6): c.fill(c.line([track[i], track[(i + 2) % len(track)]], .006), "white", .9)
    # the little race car on the left lobe, nose along the track
    i = 112; (x0, z0), (x1, z1) = track[i], track[i + 3]; ang = math.atan2(z1 - z0, x1 - x0); ca, sa = math.cos(ang), math.sin(ang)
    car = lambda pts: [(x0 + px * ca - pz * sa, z0 + px * sa + pz * ca) for px, pz in pts]
    c.fill(c.poly(car([(-.045, -.018), (.040, -.014), (.052, 0), (.040, .014), (-.045, .018)])), "red", .5); c.fill(c.poly(car([(-.010, -.010), (.012, -.008), (.012, .008), (-.010, .010)])), "black", .1)
    for px, pz in ((-.030, -.021), (-.030, .021), (.028, -.019), (.028, .019)): c.fill(c.poly(car([(px - .010, pz - .004), (px + .010, pz - .004), (px + .010, pz + .004), (px - .010, pz + .004)])), "black", .08)
    c.logo(-X0, .515 - Z0, .17, .095, "print", mark="stack", name="Heart")
    c.text("BE MY", -X0, .418 - Z0, .036, "white", .96, fnt="race", spacing=.10, maxw=.30); c.text("PIT CREW", -X0, .355 - Z0, .046, "white", .96, fnt="race", spacing=.06, maxw=.36)
    c.text("VALENTINE'S 2027", -X0, .292 - Z0, .019, "white", .9, fnt="din", spacing=.25, maxw=.26); c.done()
    h, w = ng.dim("neon"); ng.put("neon", np.ones((h, w, 3), np.float32) * np.array([1.0, .40, .72], np.float32))
    h, w = hl.dim("halo"); yy, xx = np.mgrid[0:h, 0:w]; S = 1.0                                  # the halo quad spans 1 m square round the heart
    px, pz = (xx + .5) / w * S - S / 2, (1 - (yy + .5) / h) * S - S / 2 + (Z1 + Z0) / 2
    P = np.array(heart(90)); dist = np.min(np.hypot(px[..., None] - P[:, 0], pz[..., None] - P[:, 1]), -1)
    al = np.exp(-(dist / .045) ** 2) * .70
    hl.put("halo", np.concatenate([np.ones((h, w, 3), np.float32) * np.array([1.0, .35, .65], np.float32), al[..., None].astype(np.float32)], -1))


def build(m):
    d = m.lod; n = m.q(40, 28, 18)
    m.prism(heart(n), -HT, 0, "heart", side_reg="pinkpaint", back_reg="env_black", bevel=m.q(.006, 0, 0), angle=40)
    zc = (Z1 + Z0) / 2
    quad(m, [(-.5, -.002, zc - .5), (.5, -.002, zc - .5), (.5, -.002, zc + .5), (-.5, -.002, zc + .5)], "halo", orient=FR, ao=False)
    path = [(x, -HT - .014, z) for x, z in heart(m.q(36, 24, 14), 1.0)]
    m.tube(path, .010, m.q(5, 4, 3), "neon", closed=True, caps=False, angle=80, ao=False)
    if d < 2:
        for x, z in ((-.26, .60), (.26, .60), (0, .10)): cyl(m, (x, -HT, z), (x, -HT - .020, z), .006, 4, "env_chrome", "env_chrome", "b")   # standoffs holding the tube
    m.col_box((X0, -HT - .03, Z0), (X1, 0, Z1))
