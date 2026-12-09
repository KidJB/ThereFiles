"""Blender 4.5: all eight designs in one tidy project, a collection for each.  -- <set folder> <picture to check it with>"""
import bpy, glob, importlib, math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))


def viewing(m, t, folder, key, pics):
    """A material that shows in Blender what There shows, moving with the timeline. Simple drivers only, so nothing asks for permission."""
    m.use_nodes = True; nt = m.node_tree; nt.nodes.clear(); N, L = nt.nodes.new, nt.links.new

    def pic(i, uv, x, y):
        n = N("ShaderNodeTexImage"); n.image = bpy.data.images.load(os.path.join(folder, pics[i]), check_existing=True); n.image.colorspace_settings.name = 'Non-Color'; n.image.alpha_mode = 'CHANNEL_PACKED'; n.location = (x, y); u = N("ShaderNodeUVMap"); u.uv_map = uv; u.location = (x - 500, y); return n, u
    a, u = pic(t["id"], "UVMap", -600, 200); mv = N("ShaderNodeVectorMath"); mv.operation = 'MULTIPLY_ADD'; mv.label = "Movement"; mv.location = (-850, 200); L(u.outputs[0], mv.inputs[0]); L(mv.outputs[0], a.inputs[0]); sc, of = mv.inputs[1], mv.inputs[2]; sc.default_value = (1, 1, 1); q = t.get("anim"); T = "(frame-1)/24"

    def drive(i, e):
        of.driver_add("default_value", i).driver.expression = e
    if q and q["Type"] == 1:
        v = q["Speed"] / 30 * (-1 if q["Loop"] == 1 else 1); drive(0, f"{-v * math.sin(math.radians(q['Angle'])):.6f}*{T}")
    elif q:
        f, s = q["Frame Count"], q["Strip Count"]; sc.default_value = (1 / f, 1 / s, 1); k = f"floor({q['Speed']:.4f}*{T}+0.0001)"; drive(0, f"fmod({k},{f})/{f}"); drive(1, f"1-1/{s}-fmod(floor({k}/{f}),{s})/{s}")
    c = a.outputs["Color"]
    if t.get("over"):
        o, u2 = pic(t["over"], "UVGloss", -600, -150); L(u2.outputs[0], o.inputs[0]); x = N("ShaderNodeMix"); x.data_type = 'RGBA'; x.label = "Fixed reflections"; x.location = (-250, 100); L(o.outputs["Alpha"], x.inputs[0]); L(c, x.inputs[6]); L(o.outputs["Color"], x.inputs[7]); c = x.outputs[2]
    vc = N("ShaderNodeVertexColor"); vc.layer_name = bpy.data.objects[f"{key}.lod0"].data.color_attributes[0].name; vc.location = (-250, -150); y = N("ShaderNodeMix"); y.data_type = 'RGBA'; y.blend_type = 'MULTIPLY'; y.label = "Baked light"; y.inputs[0].default_value = 1; y.location = (-50, 100); L(c, y.inputs[6]); L(vc.outputs[0], y.inputs[7])
    g = N("ShaderNodeGamma"); g.inputs[1].default_value = 2.2; g.location = (130, 100); L(y.outputs[2], g.inputs[0]); e = N("ShaderNodeEmission"); e.location = (300, 100); L(g.outputs[0], e.inputs[0]); s = e.outputs[0]; out = N("ShaderNodeOutputMaterial"); out.location = (700, 100); m.use_backface_culling = not t.get("two"); b = t.get("blend")
    if b:
        tr = N("ShaderNodeBsdfTransparent"); tr.location = (300, -50); z = N("ShaderNodeMixShader" if b == "blend" else "ShaderNodeAddShader"); z.location = (500, 100); L(tr.outputs[0], z.inputs[1 if b == "blend" else 0]); L(s, z.inputs[2 if b == "blend" else 1]); s = z.outputs[0]; m.surface_render_method = 'BLENDED'
        if b == "blend":
            L(a.outputs["Alpha"], z.inputs[0])
    L(s, out.inputs[0])


SET, shot = sys.argv[sys.argv.index("--") + 1:]; bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene; sc.name = "Name Ornaments"
for i, d in enumerate(sorted(glob.glob(os.path.join(SET, "Editions", "*")))):
    key = os.path.basename(next(f for f in glob.glob(os.path.join(d, "m00_*.blend")) if "_tree" not in f))[4:-6]; col = bpy.data.collections.new(os.path.basename(d)); sc.collection.children.link(col)
    far = bpy.data.collections.new(f"{key} far versions and collision"); col.children.link(far); n0 = set(bpy.data.materials)
    with bpy.data.libraries.load(os.path.join(d, f"m00_{key}.blend"), link=False) as (a, b):
        b.objects = a.objects
    for o in b.objects:
        base = o.name.split(".")[0]; (col if base in ("master", "lod0") else far).objects.link(o); o.name = f"{key}.{base}"
        if o.data:
            o.data.name = o.name
        if base == "master":
            o.location = ((i % 4 - 1.5) * 3.0, 0, 2.6 - 4.9 * (i // 4)); o.empty_display_size = .25
        elif base != "lod0":
            o.hide_set(True); o.hide_render = True
    for m in set(bpy.data.materials) - n0:
        n = m.name.split('.')[0]; ed = importlib.import_module("editions." + key); t = next((t for t in ed.TEX if t["name"] == n), None)
        if t:
            m.name = f"{key}.{n}"; m.use_fake_user = False; viewing(m, t, d, key, {i: f"t{j:02d}_{key}.png" for j, i in enumerate([q["id"] for q in ed.TEX] + list(ed.EXTRA))})
bpy.ops.outliner.orphans_purge(do_recursive=True)
for im in bpy.data.images:
    im.name = os.path.basename(im.filepath)
tx = bpy.data.texts.new("READ ME"); tx.write("All eight name ornaments, one collection for each.\nPress Space (Rendered or Material Preview view) to see the names travel, the bodies turn and the star change colour.\nThis file is for looking and for trying changes. To export for There, open Editions/<design>/m00_<design>.blend:\nthose files have There's own materials and the object called 'master' that the exporter needs.\n"); sc.render.fps = 24; sc.frame_start, sc.frame_end = 1, 576; cam = bpy.data.objects.new("Camera", bpy.data.cameras.new("Camera")); sc.collection.objects.link(cam); sc.camera = cam; cam.location = (0, -40, .1); cam.rotation_euler = (1.5708, 0, 0); cam.data.lens = 110
w = bpy.data.worlds.new("Backdrop"); sc.world = w; w.use_nodes = True; w.node_tree.nodes["Background"].inputs[0].default_value = (.012, .03, .022, 1); sc.render.engine = 'BLENDER_EEVEE_NEXT'; sc.view_settings.view_transform = 'Standard'; sc.render.resolution_x, sc.render.resolution_y = 1400, 1100
out = os.path.join(SET, "Name Ornaments Collection.blend"); bpy.ops.wm.save_as_mainfile(filepath=out, relative_remap=True); bpy.ops.file.make_paths_relative(); bpy.ops.wm.save_as_mainfile(filepath=out)
if os.path.exists(out + "1"):
    os.remove(out + "1")
sc.frame_set(73); sc.render.filepath = shot; bpy.ops.render.render(write_still=True)
for c in sc.collection.children:
    print("COLL", c.name, [o.name for o in c.all_objects], [l.name for o in c.objects if o.type == 'MESH' for l in o.data.uv_layers], sorted({m.name for o in c.objects if o.type == 'MESH' for m in o.data.materials}))
print("COLL missing", [im.filepath for im in bpy.data.images if not os.path.exists(bpy.path.abspath(im.filepath))], "absolute", [im.filepath for im in bpy.data.images if not im.filepath.startswith("//")], len(bpy.data.images), "pictures")
