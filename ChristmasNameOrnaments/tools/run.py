"""JBD Name Ornaments - paint, build and check the editions.

  python run.py <key,key|all> [paint] [build] [check]
"""
import importlib, json, os, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
import numpy as np
from PIL import Image, ImageDraw, ImageFont
HERE = os.path.dirname(os.path.abspath(__file__)); SET = os.path.dirname(HERE); sys.path.insert(0, HERE)
import opaint, oname
B45 = "C:/Program Files/Blender Foundation/Blender 4.5/blender.exe"; B53 = "C:/Program Files/Blender Foundation/Blender 5.3/blender.exe"
TREE = .36                                                            # the small size: about 70 cm across, for a 5 m tree
KEYS = ["royalgold", "emerald", "ruby", "diamond", "midnight", "winter", "candycane", "northstar"]
import tempfile
TMP = os.path.join(tempfile.gettempdir(), "jbd_ornaments")            # check pictures only; nothing here is needed later


def blender(exe, script, *args):
    r = subprocess.run([exe, "-b", "--factory-startup", "--python-exit-code", "3", "--python", os.path.join(HERE, script), "--", *map(str, args)], capture_output=True, text=True, errors="replace")
    for l in (r.stdout + r.stderr).splitlines():
        if l.startswith(("ITEM", "RENDERED")) or "Error" in l or (r.returncode and l.startswith(("Traceback", "  File", "    "))):
            print(l, flush=True)
    return r.returncode == 0


def edition(k):
    return importlib.import_module("editions." + k)


def pics(ed, key):
    return {i: f"t{n:02d}_{key}.png" for n, i in enumerate([t["id"] for t in ed.TEX] + list(ed.EXTRA))}


def name_picture(ed, name, font=None):
    kw = dict(ed.NAME); f = oname.pick_font(name, font or kw.pop("font", "auto")); kw.pop("font", None)
    return oname.paint_name(name, f, **kw)[0]


def paint(k, folder, name="Jaybeh", key=None, only_name=False, font=None):
    ed = edition(k); os.makedirs(folder, exist_ok=True); P = pics(ed, key or k)
    if not only_name:
        for i, a in ed.paint().items():
            opaint.save(os.path.join(folder, P[i]), a)
    opaint.save(os.path.join(folder, P["name"]), name_picture(ed, name, font))


def folder_of(k):
    return os.path.join(SET, "Editions", edition(k).FOLDER)


def sheet(files, cols, out, labels=None, pad=0):
    ims = [Image.open(f).convert("RGB") for f in files]; w, h = ims[0].size; rows = -(-len(ims) // cols); S = Image.new("RGB", (cols * w, rows * h))
    f = ImageFont.truetype("C:/Windows/Fonts/segoeui.ttf", 20)
    for i, im in enumerate(ims):
        S.paste(im, (i % cols * w, i // cols * h))
        if labels:
            ImageDraw.Draw(S).text((i % cols * w + 10, i // cols * h + 6), labels[i], font=f, fill=(255, 255, 255), stroke_width=2, stroke_fill=(0, 0, 0))
    S.save(out)


def check(k):
    d = folder_of(k); sp = json.load(open(os.path.join(d, "specs.json"))); zc = (sp["min"][2] + sp["max"][2]) / 2; H = sp["max"][2] - sp["min"][2]; os.makedirs(TMP, exist_ok=True)
    V = [("front t0", 0, 4, 0, 0, 1), ("t 3 s, above", 25, 28, 3, 0, 1), ("t 7 s, side", 90, 2, 7, 0, 1), ("below", 200, -32, 11, 0, 1), ("close", 12, 8, 5, 0, .52), ("top close", 20, 30, 5, 0, .40), ("LOD1", 0, 4, 0, 1, 1), ("LOD2", 0, 4, 0, 2, 1)]
    sh = [dict(out=os.path.join(TMP, f"{k}_{i}.png"), t=t, bg=[.36, .42, .46] if i % 2 else [.20, .25, .24], cam=dict(az=az, el=el, dist=H * 2.45 * z, lens=80, target=(0, 0, (zc if z == 1 else (.05 if i == 4 else .95)))), items=[dict(dir=d, key=k, lod=l)])
          for i, (n, az, el, t, l, z) in enumerate(V)]
    j = os.path.join(TMP, k + ".json"); json.dump(dict(w=560, h=700, samples=24, shots=sh), open(j, "w"))
    if blender(B53, "orender.py", j):
        sheet([s["out"] for s in sh], 4, os.path.join(TMP, f"check_{k}.png"), [v[0] for v in V])


if __name__ == "__main__":
    keys = [k for k in KEYS if os.path.exists(os.path.join(HERE, "editions", k + ".py"))] if sys.argv[1] == "all" else sys.argv[1].split(","); st = sys.argv[2:] or ["paint", "build", "check"]

    def one(k):
        if "build" in st and not (blender(B45, "obuild.py", k, folder_of(k)) and blender(B45, "obuild.py", k, folder_of(k), TREE, k + "_tree")):
            return
        if "check" in st:
            check(k)
    if "paint" in st:
        for k in keys:
            paint(k, folder_of(k)); print("PAINT", k, flush=True)
    with ThreadPoolExecutor(4) as ex:
        list(ex.map(one, keys))
