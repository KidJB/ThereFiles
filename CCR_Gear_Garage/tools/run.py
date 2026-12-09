"""CCR Gear Garage - paint, build, export and check items.

  python run.py <key,key|all> [paint] [build] [check]        (no stage named = these three)
  python run.py <key,key|all> catalog                         catalog images and preview sheets (hero, sides or label = only that part)
  python run.py <key,key|all> group <name>                    one picture with all these items together
  python run.py xcrtrophy --name "Speedy Joe"                 a copy with that name engraved, in its own folder (<item>/Named/Speedy_Joe)

Check sheets go to <set dir>/tools/_checks/ (or the folder in the GCHECK environment variable).
"""
import importlib, os, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
SET = os.path.dirname(HERE)
sys.path.insert(0, HERE)
B45 = "C:/Program Files/Blender Foundation/Blender 4.5/blender.exe"
B53 = "C:/Program Files/Blender Foundation/Blender 5.3/blender.exe"
CHECKS = os.environ.get("GCHECK", os.path.join(HERE, "_checks"))


def blender(exe, script, *args):
    r = subprocess.run([exe, "-b", "--factory-startup", "--python-exit-code", "3", "--python", os.path.join(HERE, script), "--", *args],
                       capture_output=True, text=True, errors="replace")
    keep = ("ITEM", "CHECK", "CATALOG", "Error", "Traceback", "  File", "    ", "WARN", "Warning: Mat", "PREVIEW")
    txt = r.stdout + r.stderr
    bad = r.returncode != 0
    for l in txt.splitlines():
        if l.startswith(("ITEM", "CHECK", "CATALOG", "PREVIEW")) or "Error" in l or (bad and (l.startswith(("Traceback", "  File", "    ")))):
            print(l)
    return not bad


def paint(key):
    import gpaint as vp, items
    it = importlib.import_module("items." + key)
    folder = items.folder(SET, key)
    os.makedirs(folder, exist_ok=True)
    A = [vp.Atlas(t) for t in it.LAYOUT["tex"]]
    it.paint(A)
    for i, a in enumerate(A):
        k = a.tex["kind"]
        name = f"t{i:02d}_{key}" + (".jpg" if k == "glass" else ".png")
        op = a.save(os.path.join(folder, name))
        if op is not None:
            op.convert("RGB").save(os.path.join(folder, f"t{i:02d}_{key}_opacity.jpg"), quality=95, subsampling=0)
    print("PAINT", key)


if __name__ == "__main__":
    if "--name" in sys.argv:                                                  # passed on to Blender through the environment
        i = sys.argv.index("--name"); os.environ["GEAR_NAME"] = sys.argv[i + 1]; del sys.argv[i:i + 2]
    import items
    keys = items.pick(sys.argv[1])
    st = sys.argv[2:] or ["paint", "build", "check"]
    os.makedirs(CHECKS, exist_ok=True)
    from concurrent.futures import ThreadPoolExecutor

    def one(k):
        if "build" in st and not blender(B45, "gexport.py", SET, k):
            return
        if "check" in st:
            blender(B53, "gcheck.py", SET, k, CHECKS)
    if {"catalog", "hero", "sides", "group", "label"} & set(st):
        raw = os.path.join(HERE, "_raw"); os.makedirs(raw, exist_ok=True)
        if {"catalog", "hero", "sides"} & set(st):
            with ThreadPoolExecutor(3) as ex:
                list(ex.map(lambda k: blender(B53, "gcatalog.py", SET, k, raw, *[x for x in ("hero", "sides") if x in st]), keys))
        if "group" in st: blender(B53, "gcatalog.py", SET, "@" + (sys.argv[sys.argv.index("group") + 1]) + ":" + ",".join(keys), raw)
        else: subprocess.run([sys.executable, os.path.join(HERE, "glabel.py"), ",".join(keys)])
        sys.exit()
    ok = []
    for k in keys:                      # painting first: its errors show at once
        if "paint" in st:
            try:
                paint(k)
            except Exception:
                import traceback
                traceback.print_exc(); continue
        ok.append(k)
    with ThreadPoolExecutor(4) as ex:
        list(ex.map(one, ok))
