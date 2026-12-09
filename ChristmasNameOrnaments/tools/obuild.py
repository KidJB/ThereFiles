"""JBD Name Ornaments - builds one edition and exports it for There (Blender 4.5).

  blender -b --factory-startup --python obuild.py -- <edition key> <out folder> [size factor] [file key]

One fresh Blender per run: the exporter only accepts one copy of the There material.
"""
import bpy, bmesh, importlib, json, math, os, re, struct, sys
from mathutils import Vector

HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import omesh
TEMPLATE = os.path.join(HERE, "art", "there_material.blend")
ADDONS = os.path.join(os.environ["APPDATA"], "Blender Foundation/Blender/4.5/scripts/addons")
LOD_DIST = {"LOD0": 75, "LOD1": 200, "LOD2": 700}
#          Shop Config 3C Animated
SPEC = dict(polys=(900, 450, 225), verts=(1600, 800, 400), col=100, pixels=131072, materials=10, textures=10, animated=4, kb=200, size=10.0)


def material(base, t, i, folder, key, pics):
    mat = base if i == 0 else base.copy()
    mat.name = t["name"]
    for k in [k for k in mat.keys() if k.startswith(("Animation", "Angle", "Inset", "Draw"))]:
        del mat[k]
    nt = mat.node_tree
    grp = next(n for n in nt.nodes if n.type == 'GROUP')
    for n in [n for n in nt.nodes if n.type not in ('GROUP', 'OUTPUT_MATERIAL')]:
        nt.nodes.remove(n)

    def image(id_, uvname, y):
        n = nt.nodes.new("ShaderNodeTexImage"); n.image = bpy.data.images.load(os.path.join(folder, pics[id_]), check_existing=True)
        n.location = (-700, y); u = nt.nodes.new("ShaderNodeUVMap"); u.uv_map = uvname; u.location = (-900, y); nt.links.new(u.outputs[0], n.inputs[0]); return n
    tex = image(t["id"], "UVMap", 200)
    nt.links.new(tex.outputs["Color"], grp.inputs["Emission"])              # Emission alone = "Affected by Light" off
    if t.get("blend"):
        nt.links.new(tex.outputs["Alpha"], grp.inputs["Alpha"]); mat.surface_render_method = 'BLENDED'
        mat["Draw Mode"] = dict(blend=2, cutout=4, add=5)[t["blend"]]
    if t.get("over"):                                                        # fixed reflections on the second UV map
        o = image(t["over"], "UVGloss", -200)
        nt.links.new(o.outputs["Color"], grp.inputs["Detail Color"]); nt.links.new(o.outputs["Alpha"], grp.inputs["Detail Alpha"])
    mat.use_backface_culling = not t.get("two", False)
    for k, v in (t.get("anim") or {}).items():
        mat["Animation " + k] = v
        if k in ("Angle", "Inset"):                                          # the exporter only writes these two if the short name is there as well
            mat[k] = v
    return mat


def to_object(name, m, mats, cn, cols):
    me = bpy.data.meshes.new(name); used = sorted({i for f in m.F for i in f["i"]}); ix = {o: k for k, o in enumerate(used)}
    order = sorted(range(len(m.F)), key=lambda k: m.F[k]["mat"])              # solid parts first, then the name, then the sparkles
    F = [m.F[k] for k in order]
    me.from_pydata([m.V[i] for i in used], [], [[ix[i] for i in f["i"]] for f in F]); me.update(calc_edges=True)
    n0 = len(me.loops)
    if me.validate(clean_customdata=False) or len(me.loops) != n0:
        raise RuntimeError(name + ": broken or doubled faces")
    me.uv_layers.new(name="UVMap"); me.uv_layers.new(name="UVGloss"); me.color_attributes.new("Col", 'BYTE_COLOR', 'CORNER')
    a, b, c, nn = [], [], [], []
    for k in order:
        f = m.F[k]
        for u, w, n, q in zip(f["uv"], f["uv2"], cn[k], cols[k]):
            a += u; b += w; c += q; nn.append(n)
    me.uv_layers[0].data.foreach_set("uv", a); me.uv_layers[1].data.foreach_set("uv", b); me.color_attributes[0].data.foreach_set("color", c)
    for x in mats:
        me.materials.append(x)
    me.polygons.foreach_set("material_index", [f["mat"] for f in F]); me.polygons.foreach_set("use_smooth", [True] * len(me.polygons))
    me.normals_split_custom_set(nn); me.update()
    ob = bpy.data.objects.new(name, me); bpy.context.scene.collection.objects.link(ob); return ob


def collision(pts, root):
    bm = bmesh.new()
    for p in pts:
        bm.verts.new(p)
    r = bmesh.ops.convex_hull(bm, input=bm.verts)
    bad = {g for g in r["geom_interior"] + r["geom_unused"] if isinstance(g, bmesh.types.BMVert)}
    if bad:
        bmesh.ops.delete(bm, geom=list(bad), context='VERTS')
    bmesh.ops.triangulate(bm, faces=bm.faces); me = bpy.data.meshes.new("col"); bm.to_mesh(me); bm.free()
    ob = bpy.data.objects.new("col", me); bpy.context.scene.collection.objects.link(ob); ob.parent = root; ob.display_type = 'WIRE'; ob.hide_render = True
    return len(me.polygons)


def pictures(ed, key):
    """File name per picture: t00_, t01_ ... in the order of the edition's list, then the fixed reflections."""
    ids = [t["id"] for t in ed.TEX] + [k for k in ed.EXTRA]
    return {id_: f"t{i:02d}_{key}.png" for i, id_ in enumerate(ids)}


def build(edkey, folder, scale=1.0, key=None):
    key = key or edkey
    ed = importlib.import_module("editions." + edkey); pics = pictures(ed, edkey)                       # both sizes use the same pictures
    bpy.ops.wm.read_factory_settings(use_empty=True)
    with bpy.data.libraries.load(TEMPLATE, link=False) as (src, dst):
        dst.materials = [src.materials[0]]
    mats = [material(dst.materials[0], t, i, folder, edkey, pics) for i, t in enumerate(ed.TEX)]
    for im in list(bpy.data.images):
        if im.users == 0:
            bpy.data.images.remove(im)
    root = bpy.data.objects.new("master", None); bpy.context.scene.collection.objects.link(root)
    for k, v in LOD_DIST.items():
        root[k] = v
    st, obs = dict(key=key, edition=edkey, scale=scale), []
    for lvl in range(3):
        m = omesh.Mesh(ed.TEX, lvl); ed.build(m)
        cn = omesh.corner_normals(m); omesh.env_uv(m, cn); cols = omesh.bake(m, cn, **getattr(ed, "BAKE", {}))
        if lvl == 0:
            st["parts"] = {i: m.tris(i) for i in m.ids}
        for v in m.V:
            v *= scale
        ob = to_object(f"lod{lvl}.{key}", m, mats, cn, cols); ob.parent = root; obs.append(ob)
        if lvl == 0:
            lo = [min(v[i] for v in m.V) for i in range(3)]; hi = [max(v[i] for v in m.V) for i in range(3)]
            collision([p * scale for p in m.hull], root)
            st["min"], st["max"], st["size"] = [round(x, 3) for x in lo], [round(x, 3) for x in hi], [round(b - a, 2) for a, b in zip(lo, hi)]
    obs[1].hide_set(True); obs[2].hide_set(True)
    blend = os.path.join(folder, f"m00_{key}.blend")
    bpy.ops.wm.save_as_mainfile(filepath=blend, relative_remap=True)
    if os.path.exists(blend + "1"):
        os.remove(blend + "1")
    sys.path.insert(0, ADDONS); there_model = importlib.import_module("there_model")
    try:
        there_model.register()
    except ValueError:
        pass
    for o in bpy.context.scene.objects:
        o.hide_set(False)
    bpy.context.view_layer.objects.active = root
    out = os.path.join(folder, f"m00_{key}.model"); res = bpy.ops.export_scene.model(filepath=out, save_preview=True)
    pv = os.path.splitext(out)[0] + ".preview"; t = open(pv, encoding="utf-8").read()
    t = re.sub(r"<(\w+map)>([^<]*\.[^<]*?)</\1>", lambda q: f"<{q[1]}>" + os.path.splitdrive(os.path.normpath(os.path.join(folder, os.path.basename(q[2].replace(chr(92), '/')))))[1] + f"</{q[1]}>", t)      # no drive letter: the Previewer adds its own
    t = re.sub(r"(<Model>)(.*?)(</Model>)", lambda q: q[1] + os.path.normpath(out) + q[3], t); open(pv, "w", encoding="utf-8").write(t)
    # read the exported file back: these are the numbers There sees
    import read_model
    rm = read_model.read_model(out); px = {}
    for f in pics.values():
        px[f] = struct.unpack(">II", open(os.path.join(folder, f), "rb").read(24)[16:24])
    st["tris"] = [sum(len(x["indices"]) // 3 for x in l["meshes"]) for l in rm["lods"]]; st["verts"] = [sum(len(x["vertices"]) for x in l["meshes"]) for l in rm["lods"]]
    st["lod_m"] = [l["distance"] for l in rm["lods"]]; st["col_polys"] = len(rm["collision"]["polygons"]); st["pictures"] = {k: list(v) for k, v in sorted(px.items())}
    st["pixels"] = sum(a * b for a, b in px.values()); st["kb"] = round(os.path.getsize(out) / 1024, 1); st["animated"] = t.count("<animtype>")
    st["materials"] = [dict(name=x["name"], lit=x["lit"], two_sided=x["two_sided"], maps=[q[0] for q in x["maps"]]) for x in rm["materials"]]
    A = SPEC; bad = []
    bad += [f"LOD{i} {st['tris'][i]} polys > {A['polys'][i]}" for i in range(3) if st["tris"][i] > A["polys"][i]]
    bad += [f"LOD{i} {st['verts'][i]} verts > {A['verts'][i]}" for i in range(3) if st["verts"][i] > A["verts"][i]]
    bad += ["collision"] * (not 0 < st["col_polys"] <= A["col"]) + [f"pixels {st['pixels']}"] * (st["pixels"] > A["pixels"]) + ["file size"] * (st["kb"] > A["kb"])
    bad += ["materials"] * (len(rm["materials"]) > A["materials"]) + ["animated"] * (st["animated"] > A["animated"]) + ["too big"] * (max(st["size"]) > A["size"])
    bad += ["root outside the box"] * (not (st["min"][0] < .02 and st["max"][0] > -.02 and st["min"][1] < .02 and st["max"][1] > -.02 and -2.0 <= st["min"][2] <= .02))
    for q in ed.TEX:                                                          # every moving surface must have left the exporter with its settings
        if q.get("anim"):
            b = re.search(r"<Name>" + q["name"] + r"</Name>.*?</Material>", t, re.S)[0]; want = q["anim"]
            got = {k: float((re.search(f"<{x}>([^<]*)<", b) or [0, "nan"])[1]) for k, x in (("Type", "animtype"), ("Loop", "animloop"), ("Speed", "animspeed"), ("Angle", "animarg"))}
            bad += [f"{q['name']}: {k} not written" for k in got if k in want and abs(got[k] - want[k]) > .002 or k in want and got[k] != got[k]]
    bad += ["power of two"] * any(a & (a - 1) or b & (b - 1) or max(a, b) > 512 for a, b in px.values()) + ["export"] * (res != {'FINISHED'} or rm["bytes_used"] != rm["bytes_total"])
    st["problems"] = bad; st["ok"] = not bad
    json.dump(st, open(os.path.join(folder, "specs.json" if key == edkey else f"specs_{key[len(edkey) + 1:]}.json"), "w"), indent=1)
    print("ITEM", key, "OK" if not bad else "**" + "; ".join(bad) + "**", "tris", st["tris"], "verts", st["verts"], "col", st["col_polys"], "px", st["pixels"], "size", st["size"], "z", st["min"][2], st["max"][2], "parts", st["parts"])


if __name__ == "__main__":
    a = sys.argv[sys.argv.index("--") + 1:]
    build(a[0], a[1], float(a[2]) if len(a) > 2 else 1.0, a[3] if len(a) > 3 else None)
