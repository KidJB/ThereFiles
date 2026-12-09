"""Write Master_Catalog/CCR_Gear_Garage_Master_Catalog.csv: one row per item, from the register, the catalog words and each export's specs.json.
python gmaster.py"""
import csv, json, os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import items
from items.info import INFO

SET = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
OUT = os.path.join(SET, "Master_Catalog", "CCR_Gear_Garage_Master_Catalog.csv")
# What has been seen in There's own tools. Nothing is marked tested unless someone has done it.
TESTED = {}          # key: "Previewer OK 2026-12-xx" and so on, filled in by hand after a real test


def rel(p): return os.path.relpath(p, SET).replace("\\", "/")


def row(key):
    _, n, name, s, rarity, cat = items.BY[key]; I = INFO[key]; f = items.folder(SET, key); sp = os.path.join(f, "specs.json")
    S = json.load(open(sp)) if os.path.exists(sp) else {}
    files = sorted(os.listdir(f)) if os.path.isdir(f) else []
    tex = [x for x in files if x.startswith("t") and x.endswith((".png", ".jpg"))]
    sheet = os.path.join(SET, "Previews", f"{items.item_id(key)}_{name}.png")
    have = lambda ext: any(x.endswith(ext) for x in files)
    return {
        "Item ID": items.item_id(key), "Name": name.replace("_", " "), "Name in There": I["name"], "Collection": items.collection(key), "Series": f"S{s} {items.SERIES[s]}",
        "Category": cat, "Rarity": rarity, "Placement": S.get("place", ""), "Size W x D x H (m)": " x ".join(f"{v:.2f}" for v in S.get("size", [])),
        "Triangles LOD0/1/2": "/".join(str(v) for v in S.get("tris", [])), "Texture pixels": S.get("pixels", ""), "Export size (KB)": S.get("kb", ""),
        "CCR Branding": I["brand"], "Blender File": rel(os.path.join(f, f"m00_{key}.blend")) if have(".blend") else "",
        "Texture Files": "; ".join(tex), "Export Format": "There .model + .preview (Shop Config 3C, 3 LODs)" if have(".model") and have(".preview") else "not exported",
        "Modeled": "Yes" if have(".blend") else "No", "Exported": "Yes" if have(".model") else "No",
        "Limits check (script)": ("Pass" if S.get("ok") else "FAIL") if S else "not run",
        "Tested in There tools": TESTED.get(key, "Not yet (Previewer and in-world tests still to do)"),
        "Acquisition": I["earn"], "What shows the rarity": I["show"], "Description": I["desc"],
        "Preview Sheet": rel(sheet) if os.path.exists(sheet) else "",
    }


if __name__ == "__main__":
    rows = [row(r[0]) for r in items.ITEMS]
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w", newline="", encoding="utf-8-sig") as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
    print("MASTER", OUT, len(rows), "rows", sum(r["Limits check (script)"] == "Pass" for r in rows), "pass")
