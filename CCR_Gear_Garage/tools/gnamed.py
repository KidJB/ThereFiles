"""CCR Gear Garage - catalog pictures for engraved copies (system Python).

  python gnamed.py <key> <names.txt>          names one per line, exactly as they are engraved

Run run.py <key> --name "..." paint build for each name first. For each copy this renders its hero picture (Blender 5.3, gcatalog.py)
into its own folder under _raw/named/, so copies can render side by side, then writes c00_<key>.jpg and c00_<key>_large.png into the
copy's folder (<item>/Named/<Name>) with the winner's name across the bottom.
"""
import os, subprocess, sys
from concurrent.futures import ThreadPoolExecutor

HERE = os.path.dirname(os.path.abspath(__file__)); SET = os.path.dirname(HERE); sys.path.insert(0, HERE)
B53 = "C:/Program Files/Blender Foundation/Blender 5.3/blender.exe"


def one(key, name):
    import items
    raw = os.path.join(HERE, "_raw", "named", key, items.safe(name)); os.makedirs(raw, exist_ok=True)
    env = dict(os.environ, GEAR_NAME=name)
    r = subprocess.run([B53, "-b", "--factory-startup", "--python-exit-code", "3", "--python", os.path.join(HERE, "gcatalog.py"), "--", SET, key, raw, "hero"],
                       capture_output=True, text=True, errors="replace", env=env)
    if r.returncode or not os.path.exists(os.path.join(raw, key + "_hero.png")):
        return f"FAILED {name}: " + (r.stdout + r.stderr)[-800:]
    r = subprocess.run([sys.executable, "-c", f"import sys; sys.path.insert(0, {HERE!r}); import glabel; glabel.RAW = {raw!r}; glabel.catalog({key!r})"],
                       capture_output=True, text=True, errors="replace", env=env)
    return f"NAMED {name}" if r.returncode == 0 else f"FAILED {name}: " + r.stderr[-800:]


if __name__ == "__main__":
    key = sys.argv[1]; names = [l.strip() for l in open(sys.argv[2], encoding="utf-8") if l.strip()]
    with ThreadPoolExecutor(3) as ex:
        for line in ex.map(lambda n: one(key, n), names): print(line, flush=True)
