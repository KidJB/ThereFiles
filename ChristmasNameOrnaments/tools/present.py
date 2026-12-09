"""JBD Name Ornaments - presentation pictures. The ornaments are drawn from the exported There files with There's own formula;
only the branch, the lights and the glow round them are added.

  python present.py hero|views|collection|catalog [key,key|all]
"""
import json, os, sys
from concurrent.futures import ThreadPoolExecutor
import numpy as np, cv2
import run, scene
from scene import bezier, Layer, bough, twig, backdrop, over_, fairy, grade, text, font, read, write
OUT = os.path.join(run.SET, "Previews"); TMP = run.TMP
LOOK = dict(royalgold=dict(t=0, tint=("140a12", "3a1c34"), lights=("ffc878", "ffb050", "e8a0d8"), seed=3), emerald=dict(t=0, tint=("04120c", "123c28"), lights=("ffc878", "8ef0b0", "ffe2b0"), seed=5), ruby=dict(t=0, tint=("12060a", "3c1018"), lights=("ffb868", "ff7860", "ffe0b0"), seed=9),
            diamond=dict(t=0, tint=("060a18", "1c2c50"), lights=("cfe4ff", "ffffff", "8ab8ff"), seed=12), midnight=dict(t=0, tint=("080608", "2e2014"), lights=("ffc060", "ffa040", "ffe0a8"), seed=14), winter=dict(t=0, tint=("061226", "1e4a7c"), lights=("cfe8ff", "ffffff", "8cc8ff"), seed=17),
            candycane=dict(t=0, tint=("10180c", "2c4a2c"), lights=("ffc878", "ff6a60", "fff0d8"), seed=20), northstar=dict(t=3.0, az=45, tint=("040818", "142a5c"), lights=("ffc878", "9ac0ff", "ffe2b0"), seed=23))
SUB = dict(royalgold="polished gold  ·  royal crown  ·  jewels", emerald="step-cut emerald  ·  gold ribs  ·  gem drops", ruby="red mercury glass  ·  gold poinsettias  ·  satin bow", diamond="round brilliant  ·  platinum  ·  pavé diamonds", midnight="black lacquer  ·  gold trellis  ·  pearls", winter="frosted glass  ·  silver snowflakes  ·  icicles",
           candycane="giant peppermint  ·  gold pinstripes  ·  candy-cane hook", northstar="limited edition  ·  colours change gold, emerald, ruby, sapphire")


def spec(k, d=None):
    return json.load(open(os.path.join(run.folder_of(k), "specs.json")))                                # the same for every name


def render(job, name):
    os.makedirs(TMP, exist_ok=True); j = os.path.join(TMP, name + ".json"); json.dump(job, open(j, "w")); return run.blender(run.B53, "orender.py", j)


def cam_for(sp, w, h, fill=.80, top=.10, az=0, el=3, lens=85):
    """Camera that puts the top of the cord at `top` and the foot at `top + fill` of the picture height."""
    H = sp["max"][2] - sp["min"][2]; view = H / fill; D = view * lens / 36 * (max(w, h) / h); zc = sp["max"][2] - (.5 - top) * view; return dict(az=az, el=el, dist=D, lens=lens, target=(0, 0, zc)), h / view


def hero(k, w=1500, h=2000, title=True, d=None, out=None):
    L, sp = LOOK[k], spec(k, d); q = np.random.default_rng(L["seed"]); bg = backdrop(w, h, L["tint"], L["seed"], L["lights"]); c, s = cam_for(sp, w, h, .735, .115, L.get("az", 0)); top = .115 * h; cx = w / 2
    if k == "candycane":
        cx += .21 * s; top += .05 * s                                                                    # the cane hooks over the branch, so its bend sits there
    P = bezier([(-.10 * w, top - .075 * h), (.22 * w, top - .015 * h), (cx, top + .035 * h), (.80 * w, top + .060 * h), (1.02 * w, top + .13 * h)], 40); b = Layer(w, h); bough(b, P, h * .058, q, .95, 1.0); bg = over_(bg, b.out())
    pb = os.path.join(TMP, f"bg_{k}.png"); write(pb, bg); pr = os.path.join(TMP, f"hero_{k}.png"); render(dict(w=w, h=h, samples=64, shots=[dict(out=pr, t=L["t"], bg=pb, cam=c, items=[dict(dir=d or run.folder_of(k), key=k)])]), "hero_" + k); im = read(pr)
    f = Layer(w, h); i = int(np.argmin(np.abs(P[:, 0] - cx)))                                                                       # a few needles in front of the cord
    for a in (-1, 1):
        for _ in range(3):
            st = P[i + a * int(q.integers(0, 3))] + [0, h * .004]; e = st + [a * h * q.uniform(.06, .11), h * q.uniform(-.01, .030)]; twig(f, bezier([st, (st + e) / 2 - [0, h * .006], e], 10), h * .044, q, 1.08)
    im = over_(im, f.out()); pt = [(P[j][0] + q.normal(0, w * .012), P[j][1] + q.normal(0, h * .012)) for j in (4, 9, 14, 27, 32, 37)]; im = fairy(im, pt, h * .0042, L["lights"][0]); im = grade(im)
    if title:
        im = text(im, (w / 2, h * .925), run.edition(k).TITLE, font("title", int(h * .037)), track=h * .0015); im = text(im, (w / 2, h * .955), SUB[k], font("text", int(h * .0145)), "e4d8c4", track=h * .0012)
    write(out or os.path.join(OUT, f"{run.edition(k).FOLDER}_hero.png"), im); print("HERO", k, flush=True)


def studio_bg(w, h, tint):
    from opaint import rgb
    y, x = np.mgrid[0:h, 0:w].astype(np.float32); g = np.exp(-(((x / w - .5) * 1.5) ** 2 + ((y / h - .42) * 1.5) ** 2) * 2.2)[..., None]; a, b = rgb(tint[0]), rgb(tint[1]); return np.clip((a * .9 + .03) * (1 - g) + (b * 1.15 + .05) * g, 0, 1)


def views(k, d=None, out=None):
    """Front, side, back, from below and two close looks."""
    L, sp = LOOK[k], spec(k, d); D = d or run.folder_of(k); W, H, hd = 620, 1180, 150; P = []; A = L.get("az", 0); star = k == "northstar"
    full = [("front", A, 3, L["t"]), ("side", A + 90, 3, L["t"] + (5 if star else 2)), ("back", A + 180, 3, L["t"] + (7.5 if star else 3.5)), ("from below", A + 25, -34, 10 if star else 5)]; b1, b2 = os.path.join(TMP, f"v1_{k}.png"), os.path.join(TMP, f"v2_{k}.png"); write(b1, studio_bg(W, H, L["tint"])); write(b2, studio_bg(860, H // 2 - 10, L["tint"]))
    f1 = [dict(out=os.path.join(TMP, f"{k}_v{i}.png"), t=t, bg=b1, cam=cam_for(sp, W, H, .86, .07, az, el)[0], items=[dict(dir=D, key=k)]) for i, (n, az, el, t) in enumerate(full)]
    up = sp["max"][2] - .95; f2 = [dict(out=os.path.join(TMP, f"{k}_c{i}.png"), t=L["t"] + q, bg=b2, cam=dict(az=A + az, el=el, dist=ds, lens=85, target=(0, 0, z)), items=[dict(dir=D, key=k)]) for i, (az, el, z, ds, q) in enumerate([(8, 5, -.02, 3.9, .5), (-24, 24, up - .18, 3.5, 0)])]
    render(dict(w=W, h=H, samples=48, shots=f1), "v1_" + k); render(dict(w=860, h=H // 2 - 10, samples=48, shots=f2), "v2_" + k); g = 20; TW = 4 * W + 860 + 6 * g; S = np.ones((H + hd + 2 * g + 40, TW, 3), np.float32) * (np.array(studio_bg(8, 8, L["tint"])[0, 0]) * .55)
    for i, q in enumerate(f1):
        S[hd:hd + H, g + i * (W + g):g + i * (W + g) + W] = grade(read(q["out"]), .25, .18)
    for i, q in enumerate(f2):
        y = hd + i * (H // 2 + 10); S[y:y + H // 2 - 10, 5 * g + 4 * W:5 * g + 4 * W + 860] = grade(read(q["out"]), .25, .18)
    S = text(S, (g + 6, 100), run.edition(k).TITLE, font("title", 66), anchor="l", track=3)
    for i, q in enumerate(full):
        S = text(S, (g + i * (W + g) + W / 2, hd + H - 26), q[0], font("text", 27), "e4d8c4", track=1)
    S = text(S, (g + 6, H + hd + 42), f"{sp['tris'][0]} / {sp['tris'][1]} / {sp['tris'][2]} polygons   ·   {sp['pixels']:,} texture pixels   ·   {sp['size'][0]:.1f} m across, {sp['size'][2]:.1f} m with cord   ·   Config 3C, animated", font("text", 25), "c8bca8", anchor="l", track=1)
    write(out or os.path.join(OUT, f"{run.edition(k).FOLDER}_views.png"), S); print("VIEWS", k, flush=True)


def catalog(k, d=None, out=None, n=2):
    """The two catalog pictures: the whole ornament and, beside it, the name. n = how often the name is on its picture; a wide name (1) faces the camera an eighth of a turn away from where a narrow one (2) does."""
    L, sp, D = LOOK[k], spec(k, d), d or run.folder_of(k); L = L if n == 2 else dict(L, az=0) if L.get("az") else dict(L, t=L["t"] + 3)
    w, h = 1520, 1080; q = np.random.default_rng(L["seed"]); bg = backdrop(w, h, L["tint"], L["seed"], L["lights"], 34, 4); b = Layer(w, h, 1); bough(b, bezier([(-.05 * w, -.02 * h), (.3 * w, .03 * h), (.62 * w, -.01 * h), (1.05 * w, .035 * h)], 40), h * .075, q, .9); bg = over_(bg, b.out())
    c, s = cam_for(sp, w, h, .90, .045, L.get("az", 0)); a = np.radians(L.get("az", 0)); rt = np.array([np.cos(a), np.sin(a), 0]); tg = np.array(c["target"]); pb, p1, p2 = (os.path.join(TMP, f"cat{i}_{k}.png") for i in range(3)); write(pb, bg); c = dict(c, target=list(tg + rt * .305 * w / s))
    render(dict(w=w, h=h, samples=64, shots=[dict(out=p1, t=L["t"], bg=pb, cam=c, items=[dict(dir=D, key=k)])]), "cat1_" + k); c2 = dict(az=L.get("az", 0) + (6 if n == 2 else 0), el=7, dist=7.3, lens=85, target=list(-rt * .50 + np.array([0, 0, .06]))); render(dict(w=w, h=h, samples=64, shots=[dict(out=p2, t=L["t"] + (.4 if n == 2 else 0), bg=p1, cam=c2, items=[dict(dir=D, key=k)])]), "cat2_" + k)
    im = grade(read(p2), .30, .22); o = out or D; big = cv2.resize(im, (760, 540), interpolation=cv2.INTER_AREA); write(os.path.join(o, f"c00_{k}_large.png"), big); sm = cv2.resize(im, (190, 135), interpolation=cv2.INTER_AREA); write(os.path.join(o, f"c00_{k}.jpg"), np.clip(sm + .35 * (sm - cv2.GaussianBlur(sm, (0, 0), .8)), 0, 1), quality=95, subsampling=0); print("CATALOG", k, flush=True)


# ------------------------------------------------------------------ all eight together
class Collection:
    def __init__(s, w=2960, h=2400, tag="col", sc=1.0):
        s.w, s.h, s.tag = w, h, tag; r = np.random.default_rng(41); s.view = 10.35; s.px = h / s.view; s.lens = 260; s.dist = s.view * s.lens / 36 * max(w, h) / h; DX, s.row = 2.92, [(.076, run.KEYS[:4]), (.558, run.KEYS[4:])]; bg = backdrop(w, h, ("081410", "1c3a2c"), 8, ("ffc878", "ffb050", "ffe2b0", "ff8a70"), 70, 7); s.items, s.lab, s.front, s.bulbs = [], [], Layer(w, h, 1 if w < 2000 else 2), []
        b = Layer(w, h, 1 if w < 2000 else 2)
        for ri, (ty, ks) in enumerate(s.row):
            for side in (0, 1):
                P = bezier([(-.04 * w, ty * h - .020 * h), (.16 * w, ty * h + .035 * h), (.34 * w, ty * h + .012 * h), (.54 * w, ty * h + .030 * h)], 60); P = P if side == 0 else np.stack([w - P[:, 0], P[:, 1] + .002 * h], 1); bough(b, P, h * .030, r, .98, .9, 1.0); s.bulbs += [tuple(P[j] + r.normal(0, h * .006, 2)) for j in range(4, 58, 9)]
            for i, k in enumerate(ks):
                sp = spec(k); x = (i - 1.5) * DX; z = s.view * (.5 - ty) - sp["max"][2]; s.items.append(dict(dir=run.folder_of(k), key=k, at=[x, 0, z], scale=1, rot=0, dt=0)); cx, cy = w / 2 + x * s.px, ty * h; s.lab.append((cx, ty * h + .4275 * h, run.edition(k).TITLE))
                for a in (-1, 1):
                    st = np.array([cx + a * h * .004, cy + h * .020]); e = st + [a * h * .046, h * r.uniform(-.002, .012)]; twig(s.front, bezier([st, (st + e) / 2 - [0, h * .003], e], 8), h * .021, r, 1.05)
        s.pb = os.path.join(TMP, f"bg_{tag}.png"); write(s.pb, over_(bg, b.out())); s.fr = s.front.out()

    def shot(s, out, t):
        return dict(out=out, t=t, bg=s.pb, cam=dict(az=0, el=0, dist=s.dist, lens=s.lens, target=(0, 0, 0)), items=s.items)

    def finish(s, im):
        im = fairy(over_(im, s.fr), s.bulbs, s.h * .0023, "ffd890"); im = grade(im, .28, .22); f = font("title", int(s.h * .0158))
        for x, y, n in s.lab:
            im = text(im, (x, y), n, f, track=s.h * .0006)
        return im


def collection(_=None):
    c = Collection(); p = os.path.join(TMP, "col.png"); render(dict(w=c.w, h=c.h, samples=64, shots=[c.shot(p, 3.0 if 0 else 0)]), "col"); write(os.path.join(OUT, "0_Collection.png"), c.finish(read(p))); print("COLLECTION", flush=True)


def movie(_=None, secs=12, fps=24, w=1184, h=960):
    """Twelve seconds of the whole collection: the names run two steps round, the bodies turn, the star changes colour."""
    c = Collection(w, h, "mov"); d = os.path.join(TMP, "mov"); os.makedirs(d, exist_ok=True); n = secs * fps; F = [c.shot(os.path.join(d, f"r{i:04d}.png"), i / fps) for i in range(n)]
    with ThreadPoolExecutor(3) as ex:
        list(ex.map(lambda q: render(dict(w=w, h=h, samples=12, shots=F[q::3]), f"mov{q}"), range(3)))
        list(ex.map(lambda i: write(os.path.join(d, f"f{i:04d}.png"), c.finish(read(F[i]["out"]))), range(n)))
    print("FRAMES", n, flush=True)


if __name__ == "__main__":
    what = sys.argv[1]; keys = run.KEYS if len(sys.argv) < 3 or sys.argv[2] == "all" else sys.argv[2].split(",")
    if what in ("collection", "movie"):
        globals()[what](); sys.exit()
    with ThreadPoolExecutor(3) as ex:
        list(ex.map(globals()[what], keys))
