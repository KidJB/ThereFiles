"""CCR Gear Garage - builds one item: normals, baked soft shadows, There materials, LODs, collision, export.

  blender -b --factory-startup --python gexport.py -- <set dir> <key>            (Blender 4.5)

Reads tools/items/<key>.py (LAYOUT, build(m)) and the painted textures in the item's folder, and writes
m00_<key>.blend / .model / .preview there. One fresh Blender per item: after the exporter has run, a second template
material would come in as "There BSDF.001", which the exporter rejects.
"""
import bpy, bmesh, importlib, json, math, os, re, sys
from mathutils import Vector
from mathutils.bvhtree import BVHTree

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from gkit import *
import items

KK = "E:/blender_mcp/There FIles/ThereTemplates/Furniture_Builder/Knick_Knack/m00_knickknack.blend"
ADDONS = "C:/Users/justi/AppData/Roaming/Blender Foundation/Blender/4.5/scripts/addons"
ROOT_NAME = "m100pk_wall"
LOD_DIST = {"LOD0": 75, "LOD1": 200, "LOD2": 700}
SPEC = [(900, 1600), (450, 800), (225, 400)]
COL_MAX, PIXEL_BUDGET = 100, 98304


# ------------------------------------------------------------------ shading
def corner_normals(m):
    """Area-weighted normals per face corner, split where faces of a part meet at more than the part's angle."""
    fn, by = [], {}
    for fi, f in enumerate(m.Faces):
        n = m._nrm(f["i"]); fn.append((n.normalized(), n.length))
        for v in f["i"]:
            by.setdefault((f["g"], v), []).append(fi)
    out = []
    for fi, f in enumerate(m.Faces):
        g = m.groups[f["g"]]
        ca = math.cos(rad(g["angle"]))
        cn = []
        for v in f["i"]:
            if g["flat"]:
                cn.append(fn[fi][0]); continue
            acc = Vector()
            for o in by[(f["g"], v)]:
                if fn[fi][0].dot(fn[o][0]) >= ca - 1e-6:
                    acc += fn[o][0] * fn[o][1]
            cn.append(acc.normalized() if acc.length > 1e-12 else fn[fi][0])
        out.append(cn)
    return out


def env_uv(m, cn, centre, size):
    for f, ns in zip(m.Faces, cn):
        if not f["reg"].startswith("env_"):
            continue
        k = m.groups[f["g"]]["k_env"]
        dirs = [(n + (m.V[v] - centre) / size * k).normalized() for v, n in zip(f["i"], ns)]
        mid = sum(dirs, Vector())
        a0 = math.atan2(mid.x, -mid.y) / TAU if math.hypot(mid.x, mid.y) > 1e-4 else 0.0
        uv = []
        for d in dirs:
            a = math.atan2(d.x, -d.y) / TAU if math.hypot(d.x, d.y) > 1e-2 else a0
            a = a0 + ((a - a0 + 0.5) % 1.0 - 0.5)
            uv.append(m.uv(f["reg"], min(1, max(0, (a + 0.75) / 1.5)), min(1, max(0, (1 - d.z) / 2))))
        f["uv"] = uv


def bake(m, cn, kinds, floor=True, wall=False, rays=80, reach=0.45, strength=1.0):
    """Soft contact shadows per corner: (r, g, b) multipliers, slightly cool in the dark parts."""
    V, polys = [v.copy() for v in m.V], [list(f["i"]) for f in m.Faces if kinds[f["mat"]] in ("lit", "cutout") and m.groups[f["g"]]["ao"] is not None]
    size = max(max(v[i] for v in m.V) - min(v[i] for v in m.V) for i in range(3))
    s = size * 3
    if floor:
        b = len(V); V += [Vector((-s, -s, -1e-3)), Vector((s, -s, -1e-3)), Vector((s, s, -1e-3)), Vector((-s, s, -1e-3))]; polys.append([b, b + 1, b + 2, b + 3])
    if wall:
        b = len(V); V += [Vector((-s, 1e-3, -s)), Vector((s, 1e-3, -s)), Vector((s, 1e-3, s)), Vector((-s, 1e-3, s))]; polys.append([b, b + 1, b + 2, b + 3])
    bvh = BVHTree.FromPolygons(V, polys)
    D = []
    for i in range(rays):
        r = math.sqrt((i + 0.5) / rays); a = i * 2.399963
        D.append(Vector((r * math.cos(a), r * math.sin(a), math.sqrt(max(0.0, 1 - r * r)))))
    dist, cache, res = size * reach, {}, []
    for f, ns in zip(m.Faces, cn):
        g = m.groups[f["g"]]
        lit = kinds[f["mat"]] in ("lit", "cutout") and g["ao"]
        c = sum((m.V[i] for i in f["i"]), Vector()) / len(f["i"])
        row = []
        for v, n in zip(f["i"], ns):
            if not lit:
                k = g["shade"] if kinds[f["mat"]] in ("lit", "cutout") else 1.0
                row.append((k, k, k)); continue
            key = (f["g"], v, round(n.x, 2), round(n.y, 2), round(n.z, 2))
            if key not in cache:
                P = m.V[v] + (c - m.V[v]) * 0.05 + n * size * 0.004
                fr = frame((0, 0, 0), n).to_3x3()
                o = 0.0
                for d in D:
                    h = bvh.ray_cast(P, fr @ d, dist)
                    if h[0] is not None:
                        o += (1 - h[3] / dist) ** 0.8
                cache[key] = (max(0.0, min(1.0, (1 - o / rays * strength) * 1.10)), 0.94 + 0.06 * n.z - 0.02 * n.y)
            ao, hemi = cache[key]
            s_, t = g["shade"] * hemi, g["tint"] or (1, 1, 1)
            if isinstance(t, dict): t = t[v]
            row.append(tuple(min(1.0, (lo + (1 - lo) * ao ** p) * s_ * t[i]) for i, (lo, p) in enumerate(((0.34, 1.02), (0.35, 1.00), (0.39, 0.95)))))
        res.append(row)
    return res


def to_object(name, m, mats, cn, cols):
    me = bpy.data.meshes.new(name)
    used = sorted({i for f in m.Faces for i in f["i"]})
    ix = {o: k for k, o in enumerate(used)}
    me.from_pydata([m.V[i] for i in used], [], [[ix[i] for i in f["i"]] for f in m.Faces])
    me.update(calc_edges=True)
    n0 = len(me.loops)
    if me.validate(clean_customdata=False) or len(me.loops) != n0:
        raise RuntimeError(f"{name}: bad geometry (duplicate or broken faces)")
    me.uv_layers.new(name="UVMap")
    me.color_attributes.new("Col", 'BYTE_COLOR', 'CORNER')
    uvl, ca = me.uv_layers[0], me.color_attributes[0]          # fetch after both exist: adding a layer moves the others
    uv, col, nn = [], [], []
    for f, ns, cs in zip(m.Faces, cn, cols):
        for u, n, c in zip(f["uv"], ns, cs):
            uv += [u[0], u[1]]; col += [*c, 1.0]; nn.append(n)
    uvl.data.foreach_set("uv", uv)
    ca.data.foreach_set("color", col)
    for mt in mats:
        me.materials.append(mt)
    me.polygons.foreach_set("material_index", [f["mat"] for f in m.Faces])
    me.polygons.foreach_set("use_smooth", [True] * len(me.polygons))
    me.normals_split_custom_set(nn)
    me.update()
    ob = bpy.data.objects.new(name, me)
    bpy.context.scene.collection.objects.link(ob)
    return ob


# ------------------------------------------------------------------ collision
def collision(cols, root):
    out = bmesh.new()
    for pts in cols:
        hb = bmesh.new()
        for p in {tuple(round(c, 4) for c in p) for p in pts}:
            hb.verts.new(p)
        res = bmesh.ops.convex_hull(hb, input=hb.verts)
        loose = {g for g in res["geom_interior"] + res["geom_unused"] if isinstance(g, bmesh.types.BMVert)}
        if loose:
            bmesh.ops.delete(hb, geom=list(loose), context='VERTS')
        bmesh.ops.dissolve_limit(hb, angle_limit=0.02, verts=hb.verts, edges=hb.edges)
        bmesh.ops.triangulate(hb, faces=hb.faces)
        tmp = bpy.data.meshes.new("tmp"); hb.to_mesh(tmp); hb.free()
        out.from_mesh(tmp); bpy.data.meshes.remove(tmp)
    me = bpy.data.meshes.new("col"); out.to_mesh(me); out.free()
    ob = bpy.data.objects.new("col", me); bpy.context.scene.collection.objects.link(ob)
    ob.parent = root; ob.display_type = 'WIRE'; ob.hide_render = True
    return len(me.polygons)


# ------------------------------------------------------------------ materials
def tex_name(key, i, t):
    return f"t{i:02d}_{key}" + (".jpg" if t["kind"] == "glass" else ".png")


def alpha_name(key, i):
    return f"t{i:02d}_{key}_opacity.jpg"


def tex_pixels(layout):
    return sum(t["size"][0] * t["size"][1] * (2 if t["kind"] == "glass" else 1) for t in layout["tex"])


def load_mats(layout, folder, key):
    with bpy.data.libraries.load(KK, link=False) as (src, dst):
        dst.materials = ["hula"]
    base = dst.materials[0]
    mats = [base] + [base.copy() for _ in layout["tex"][1:]]
    for i, (mat, t) in enumerate(zip(mats, layout["tex"])):
        mat.name = t["name"]
        nt, k = mat.node_tree, t["kind"]
        tex = next(n for n in nt.nodes if n.type == 'TEX_IMAGE')
        grp = next(n for n in nt.nodes if n.type == 'GROUP')
        tex.image = bpy.data.images.load(os.path.join(folder, tex_name(key, i, t)))
        tex.interpolation = 'Linear'
        mat.use_backface_culling = not t.get("twosided", True)
        if k in ("glow", "halo"):                              # Emission only = There's "Affected by Light" off
            for l in list(nt.links):
                if l.to_node == grp:
                    nt.links.remove(l)
            nt.links.new(tex.outputs["Color"], grp.inputs["Emission"])
        if k in ("halo", "cutout"):                            # PNG alpha + Blended = ChromaKey; "draw mode" 5 = Additive
            nt.links.new(tex.outputs["Alpha"], grp.inputs["Alpha"])
            mat.surface_render_method = 'BLENDED'
        if k == "halo":
            mat["draw mode"] = 5
        if k == "glass":                                       # separate opacity JPG, like the Glass_Table template
            ta = nt.nodes.new("ShaderNodeTexImage")
            ta.image = bpy.data.images.load(os.path.join(folder, alpha_name(key, i)))
            nt.links.new(ta.outputs["Color"], grp.inputs["Alpha"])
            mat.surface_render_method = 'BLENDED'
    for im in list(bpy.data.images):
        if im.users == 0:
            bpy.data.images.remove(im)
    return mats


# ------------------------------------------------------------------ build one item
def build(setdir, key):
    it = importlib.import_module("items." + key)
    folder = items.folder(setdir, key)
    bpy.ops.wm.read_factory_settings(use_empty=True)
    mats = load_mats(it.LAYOUT, folder, key)
    kinds = [t["kind"] for t in it.LAYOUT["tex"]]
    root = bpy.data.objects.new(ROOT_NAME, None)
    root.empty_display_type = 'PLAIN_AXES'
    bpy.context.scene.collection.objects.link(root)
    for k, v in LOD_DIST.items():
        root[k] = v
    wall = it.PLACE == "wall"
    st, ok, lods = {"key": key, "place": it.PLACE}, True, []
    for lvl in range(3):
        m = Mesh(it.LAYOUT, lvl)
        it.build(m)
        if lvl == 0:                                           # stand exactly on the floor; wall pieces touch the wall
            shift = Vector((0, -max(v.y for v in m.V) if wall else 0, -min(v.z for v in m.V)))
        for v in m.V:
            v += shift
        m.cols = [[p + shift for p in c] for c in m.cols]
        cn = corner_normals(m)
        lo = Vector(min(v[i] for v in m.V) for i in range(3)); hi = Vector(max(v[i] for v in m.V) for i in range(3))
        env_uv(m, cn, (lo + hi) / 2, max(hi - lo))
        cols = bake(m, cn, kinds, floor=not wall, wall=wall, **getattr(it, "BAKE", {}))
        ob = to_object(f"lod{lvl}.{key}", m, mats, cn, cols)
        ob.parent = root
        lods.append(ob)
        if lvl == 0:
            st["collision"] = collision(m.cols, root)
            ok &= 0 < st["collision"] <= COL_MAX
            st["min"], st["max"] = [round(c, 3) for c in lo], [round(c, 3) for c in hi]
            st["size"] = [round(c, 2) for c in (hi - lo)]
    st["pixels"] = tex_pixels(it.LAYOUT)
    ok &= st["pixels"] <= PIXEL_BUDGET
    # root inside the model's box, as the Previewer wants; nothing under the floor or behind the wall
    ok &= all(st["min"][i] - 0.02 <= 0 <= st["max"][i] + 0.02 for i in (0, 1)) and -0.005 <= st["min"][2] <= 0.02
    if wall:
        ok &= st["max"][1] <= 0.0005
    lods[1].hide_set(True); lods[2].hide_set(True)
    blend = os.path.join(folder, f"m00_{key}.blend")
    bpy.ops.wm.save_as_mainfile(filepath=blend, relative_remap=True)
    if os.path.exists(blend + "1"):
        os.remove(blend + "1")
    for image in bpy.data.images:
        if image.filepath and image.source == 'FILE':
            image.filepath = '//' + os.path.basename(bpy.path.abspath(image.filepath))
    bpy.context.preferences.filepaths.save_version = 0
    bpy.ops.wm.save_as_mainfile(filepath=blend, relative_remap=False)
    sys.path.insert(0, ADDONS)
    sys.path.insert(0, os.path.abspath(os.path.join(HERE, '..', '..', '..', 'ThereTools')))
    there_model = importlib.import_module("there_model")
    try:
        there_model.register()
    except ValueError:
        pass
    for o in bpy.context.scene.objects:
        o.hide_set(False)
    bpy.context.view_layer.objects.active = root
    out = os.path.join(folder, f"m00_{key}.model")
    res = bpy.ops.export_scene.model(filepath=out, save_preview=True)
    pv = os.path.splitext(out)[0] + ".preview"
    t = open(pv, encoding="utf-8").read()
    t = re.sub(r"<(\w+map)>([^<]*?)</\1>", lambda q: f"<{q.group(1)}>" + (os.path.normpath(os.path.join(folder, os.path.basename(q.group(2).replace(chr(92), '/')))) if "." in q.group(2) else q.group(2)) + f"</{q.group(1)}>", t)
    t = re.sub(r"(<Model>)(.*?)(</Model>)", lambda q: q.group(1) + os.path.normpath(out) + q.group(3), t)
    open(pv, "w", encoding="utf-8").write(t)
    # read the exported file back: these are the numbers There will see
    sys.path.insert(0, os.path.join(HERE, "..", "..", "ThereTools"))
    import read_model
    rm = read_model.read_model(out)
    st["tris"] = [sum(len(x["indices"]) // 3 for x in l["meshes"]) for l in rm["lods"]]
    st["verts"] = [sum(len(x["vertices"]) for x in l["meshes"]) for l in rm["lods"]]
    st["lod_m"] = [l["distance"] for l in rm["lods"]]
    st["col_polys"] = len(rm["collision"]["polygons"])
    st["materials"] = [dict(name=x["name"], lit=x["lit"], maps=[q[0] for q in x["maps"]]) for x in rm["materials"]]
    for i in range(3):
        ok &= st["tris"][i] <= SPEC[i][0] and st["verts"][i] <= SPEC[i][1]
    ok &= rm["bytes_used"] == rm["bytes_total"] and res == {'FINISHED'}
    st["kb"] = round(os.path.getsize(out) / 1024, 1); ok &= st["kb"] <= 200
    ok &= len(st["materials"]) <= 10 and all(a <= 10 for a in st["size"])
    st["ok"] = bool(ok)
    json.dump(st, open(os.path.join(folder, "specs.json"), "w"), indent=1)
    print("ITEM", key, "OK" if ok else "**OVER/BAD**", "tris", st["tris"], "verts", st["verts"], "col", st["collision"], st["col_polys"], "px", st["pixels"], "size", st["size"], "min", st["min"], "max", st["max"])


if __name__ == "__main__":
    a = sys.argv[sys.argv.index("--") + 1:]
    build(a[0], a[1])
