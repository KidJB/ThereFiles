"""JBD Name Ornaments - strict check of everything that was exported. Reads the .model, .preview and PNG files themselves."""
import glob, json, math, os, re, sys
import numpy as np
from PIL import Image
import read_model
SET = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LIM = dict(polys=(900, 450, 225), verts=(1600, 800, 400), col=100, mats=10, px=131072, anim=4, kb=200, size=10)


def check(pv):
    d = os.path.dirname(pv); t = open(pv, encoding="utf-8").read(); mp = pv[:-8] + ".model"; rm = read_model.read_model(mp); bad = []
    n = [sum(len(x["indices"]) // 3 for x in l["meshes"]) for l in rm["lods"]]; v = [sum(len(x["vertices"]) for x in l["meshes"]) for l in rm["lods"]]
    bad += [f"LOD{i} polys {a}" for i, (a, b) in enumerate(zip(n, LIM["polys"])) if a > b] + [f"LOD{i} verts {a}" for i, (a, b) in enumerate(zip(v, LIM["verts"])) if a > b]
    if os.path.normcase(os.path.normpath(re.search("<Model>(.*?)</Model>", t)[1])) != os.path.normcase(os.path.normpath(mp)): bad.append("preview names another model")
    maps = set(re.findall(r"<(?:\w+map)>([^<]+\.png)</", t)); px = 0
    bad += ["drive letter in a picture path (the Previewer adds its own): " + os.path.basename(m) for m in maps if os.path.splitdrive(m)[0]]; maps = {os.path.join(os.path.splitdrive(os.path.abspath(pv))[0] + os.sep, os.path.splitdrive(m)[1]) for m in maps}
    for m in maps:
        if not os.path.exists(m): bad.append("missing " + m); continue
        if os.path.normcase(os.path.dirname(os.path.normpath(m))) != os.path.normcase(os.path.normpath(d)): bad.append("picture outside its folder: " + m)
        w, h = Image.open(m).size; px += w * h
        if w & (w - 1) or h & (h - 1) or max(w, h) > 512: bad.append(f"size {w}x{h}")
    if px > LIM["px"]: bad.append(f"pixels {px}")
    if t.count("<animtype>") > LIM["anim"] or len(rm["materials"]) > LIM["mats"] or os.path.getsize(mp) > LIM["kb"] * 1024 or not 0 < len(rm["collision"]["polygons"]) <= LIM["col"]: bad.append("count")
    # every picture that travels round must meet itself without a step
    for m in sorted(x for x in maps if os.path.exists(x)):
        b = os.path.basename(m)
        if b[:3] in ("t00", "t02") and "northstar" not in b or b[:3] == "t02":
            a = np.asarray(Image.open(m).convert("RGBA"), np.float32); a = a[..., :3] * a[..., 3:] / 255; step = np.abs(a[:, 0] - a[:, -1]).mean(); usual = np.sort(np.abs(np.diff(a, axis=1)).mean((0, 2)))[-max(1, a.shape[1] // 20)]
            if step > usual * 1.6 + 2: bad.append(f"{b}: seam {step:.1f} against {usual:.1f}")
    # surfaces: no slivers of nothing, shading directions on the right side of each triangle
    P = []
    for li, l in enumerate(rm["lods"]):
        for me in l["meshes"]:
            V = np.array([x["p"] for x in me["vertices"]]); N = np.array([x["n"] for x in me["vertices"]]); I = np.array(me["indices"]).reshape(-1, 3); g = np.cross(V[I[:, 1]] - V[I[:, 0]], V[I[:, 2]] - V[I[:, 0]]); A = np.linalg.norm(g, axis=1) / 2
            s = (g * N[I].mean(1)).sum(1); sg = np.sign(s).sum(); wrong = int((np.sign(s) != np.sign(sg)).sum()); P.append(V)
            if (A < 1e-9).any(): bad.append(f"LOD{li} {int((A < 1e-9).sum())} empty triangles")
            if wrong: bad.append(f"LOD{li} {rm['materials'][me['material']]['name']}: {wrong} triangles face against their shading")
            if not np.isfinite(V).all(): bad.append("bad numbers")
    V = np.concatenate(P); size = np.ptp(V, axis=0)
    if size.max() > LIM["size"]: bad.append("too big")
    return dict(file=os.path.normpath(pv).replace(os.path.normpath(SET), '').replace(os.sep, '/').lstrip('/'), polys=n, verts=v, pixels=px, size=[round(float(x), 2) for x in (size[0], size[2], size[1])], problems=sorted(set(bad)))


if __name__ == "__main__":
    R = [check(p) for p in sorted(glob.glob(os.path.join(SET, sys.argv[1] if len(sys.argv) > 1 else "Editions", "**", "*.preview"), recursive=True))]
    for r in R:
        if r["problems"] or len(R) < 20: print(r["file"], r["polys"], r["verts"], r["pixels"], r["size"], r["problems"] or "OK")
    print(len(R), "checked,", sum(bool(r["problems"]) for r in R), "with problems")
