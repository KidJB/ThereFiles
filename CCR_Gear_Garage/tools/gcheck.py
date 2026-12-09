"""CCR Gear Garage - check sheets: every side of an item, its LODs and its size beside a There avatar.

  blender -b --factory-startup --python gcheck.py -- <set dir> <key> <out dir> [tile px]        (Blender 5.3, EEVEE)

Uses the same colour maths as There: texture x vertex shading in display space, no shine, glow as painted.
"""
import bpy, importlib, math, os, sys
import numpy as np
from mathutils import Vector, Matrix

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import items
GUIDE = "E:/blender_mcp/There FIles/ThereTemplates/Prop_Builder/Guide/m00_femaleguide.blend"


def there_material(mat, kind, folder, key, i, tex_name, alpha_name, glow=1.0, rough=0.6, spec=0.15, halo=1.0, cull=False):
    """Rebuild a material for rendering so that it looks as it does in There."""
    mat.use_nodes = True
    nt = mat.node_tree
    nt.nodes.clear()
    out = nt.nodes.new("ShaderNodeOutputMaterial")
    tex = nt.nodes.new("ShaderNodeTexImage")
    tex.image = bpy.data.images.load(os.path.join(folder, tex_name), check_existing=True)
    mat.use_backface_culling = cull
    if kind in ("glow", "halo"):
        em = nt.nodes.new("ShaderNodeEmission")
        nt.links.new(tex.outputs["Color"], em.inputs["Color"])
        em.inputs["Strength"].default_value = glow if kind == "glow" else halo
        if kind == "halo":
            tr = nt.nodes.new("ShaderNodeBsdfTransparent"); ad = nt.nodes.new("ShaderNodeAddShader")
            nt.links.new(em.outputs[0], ad.inputs[0]); nt.links.new(tr.outputs[0], ad.inputs[1])
            nt.links.new(ad.outputs[0], out.inputs["Surface"])
            mat.surface_render_method = 'BLENDED'
        else:
            nt.links.new(em.outputs[0], out.inputs["Surface"])
        return
    col = nt.nodes.new("ShaderNodeVertexColor"); col.layer_name = "Col"
    gm = nt.nodes.new("ShaderNodeGamma"); gm.inputs[1].default_value = 2.2
    mx = nt.nodes.new("ShaderNodeMix"); mx.data_type = 'RGBA'; mx.blend_type = 'MULTIPLY'; mx.inputs[0].default_value = 1.0
    nt.links.new(col.outputs["Color"], gm.inputs[0])
    nt.links.new(tex.outputs["Color"], mx.inputs[6]); nt.links.new(gm.outputs[0], mx.inputs[7])
    b = nt.nodes.new("ShaderNodeBsdfPrincipled")
    b.inputs["Roughness"].default_value = rough
    b.inputs["Specular IOR Level"].default_value = spec
    nt.links.new(mx.outputs[2], b.inputs["Base Color"])
    if kind == "cutout":
        th = nt.nodes.new("ShaderNodeMath"); th.operation = 'GREATER_THAN'; th.inputs[1].default_value = 0.5
        nt.links.new(tex.outputs["Alpha"], th.inputs[0]); nt.links.new(th.outputs[0], b.inputs["Alpha"])
        mat.surface_render_method = 'DITHERED'        # There's cutout is an alpha test with depth, not a blend: faces must sort by depth
    if kind == "glass":
        ta = nt.nodes.new("ShaderNodeTexImage")
        ta.image = bpy.data.images.load(os.path.join(folder, alpha_name), check_existing=True)
        ta.image.colorspace_settings.name = 'Non-Color'
        nt.links.new(ta.outputs["Color"], b.inputs["Alpha"])
        mat.surface_render_method = 'BLENDED'
    nt.links.new(b.outputs[0], out.inputs["Surface"])


def append_item(setdir, key, lods=(0,), **kw):
    it = importlib.import_module("items." + key)
    folder = items.folder(setdir, key)
    names = [f"lod{l}.{key}" for l in lods]
    with bpy.data.libraries.load(os.path.join(folder, f"m00_{key}.blend"), link=False) as (src, dst):
        dst.objects = names
    obs = []
    for ob in dst.objects:
        bpy.context.scene.collection.objects.link(ob)
        ob.parent = None
        ob.matrix_world = Matrix()
        ob.hide_set(False); ob.hide_viewport = False; ob.hide_render = False
        obs.append(ob)
    seen = set()
    for ob in obs:
        for i, (slot, t) in enumerate(zip(ob.material_slots, it.LAYOUT["tex"])):
            if slot.material.name in seen:
                continue
            seen.add(slot.material.name)
            tn = f"t{i:02d}_{key}" + (".jpg" if t["kind"] == "glass" else ".png")
            there_material(slot.material, t["kind"], folder, key, i, tn, f"t{i:02d}_{key}_opacity.jpg", **kw)
    return obs, it


def add(ob):
    bpy.context.scene.collection.objects.link(ob); return ob


def main(setdir, key, outdir, px=470):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    sc = bpy.context.scene
    obs, it = append_item(setdir, key, (0, 1, 2), cull=bool(os.environ.get("GCULL")))
    with bpy.data.libraries.load(GUIDE, link=False) as (src, dst):
        dst.objects = ["Avatar"]
    av = add(dst.objects[0])
    av.parent = None; av.matrix_world = Matrix()
    am = bpy.data.materials.new("av"); am.use_nodes = True
    am.node_tree.nodes["Principled BSDF"].inputs[0].default_value = (0.32, 0.34, 0.40, 1)
    av.data.materials.clear(); av.data.materials.append(am)
    bpy.context.view_layer.update()
    az = min(v.co.z for v in av.data.vertices)
    for v in av.data.vertices:
        v.co.z -= az
    az = 0.0
    bb = [Vector(c) for c in obs[0].bound_box]
    lo, hi = Vector(min(b[i] for b in bb) for i in range(3)), Vector(max(b[i] for b in bb) for i in range(3))
    wall = it.PLACE == "wall"
    lift = 1.0 if wall else 0.0
    av.location = (lo.x - 0.65, -0.2 if not wall else -0.5, -az)
    w = bpy.data.worlds.new("W"); w.use_nodes = True; sc.world = w
    w.node_tree.nodes["Background"].inputs[0].default_value = (0.80, 0.82, 0.88, 1)
    w.node_tree.nodes["Background"].inputs[1].default_value = 0.62
    sun = add(bpy.data.objects.new("Sun", bpy.data.lights.new("Sun", 'SUN'))); sun.data.energy = 2.3; sun.data.angle = 0.15
    gm = bpy.data.materials.new("g"); gm.use_nodes = True
    dark = getattr(it, "CHECK_DARK", False)
    gm.node_tree.nodes["Principled BSDF"].inputs[0].default_value = (0.05, 0.045, 0.06, 1) if dark else (0.34, 0.33, 0.36, 1)
    gm.node_tree.nodes["Principled BSDF"].inputs["Roughness"].default_value = 0.9
    if dark:
        w.node_tree.nodes["Background"].inputs[1].default_value = 0.18; sun.data.energy = 0.9
    me = bpy.data.meshes.new("floor")
    e = 60
    if wall:
        me.from_pydata([(-e, 0.002, -e), (e, 0.002, -e), (e, 0.002, e), (-e, 0.002, e)], [], [(0, 1, 2, 3)])
    else:
        me.from_pydata([(-e, -e, -0.002), (e, -e, -0.002), (e, e, -0.002), (-e, e, -0.002)], [], [(0, 1, 2, 3)])
    me.materials.append(gm)
    fl = add(bpy.data.objects.new("floor", me))
    cam = add(bpy.data.objects.new("Cam", bpy.data.cameras.new("Cam"))); sc.camera = cam
    cam.data.lens = 60
    sc.render.engine = 'BLENDER_EEVEE'
    sc.eevee.taa_render_samples = 24
    sc.render.resolution_x = sc.render.resolution_y = px
    sc.view_settings.view_transform = 'Standard'
    sc.render.image_settings.file_format = 'PNG'
    c0 = (lo + hi) / 2
    rad_ = (hi - lo).length / 2
    wide = 1.25 if (hi.x - lo.x) > 1.8 * (hi.z - lo.z) else 1.0
    # azimuth (0 = front), elevation, lod, with avatar
    views = [(0, 6, 0, 0), (-38, 16, 0, 0), (90, 8, 0, 0), (180, 8, 0, 0), (142, 20, 0, 0),
             (25, 52, 0, 0), (-38, 16, 1, 0), (-38, 16, 2, 0), (-12, 8, 0, 1), None]
    if wall:
        views[3] = (180, 4, 0, 0)
    tiles = []
    for k, vw in enumerate(views):
        if vw is None:
            if len(tiles) < 10:
                d = getattr(it, "CLOSE", (-25, 20, 0.45))
                vw = (d[0], d[1], 0, 2)
        a, el, lod, avatar = vw
        for i, o in enumerate(obs):
            o.hide_render = i != lod
            o.location.z = 0
        av.hide_render = avatar != 1
        c, r = c0.copy(), rad_
        if avatar == 1:
            pts = [Vector((lo.x - 1.0, 0, 0)), Vector((hi.x, 0, max(hi.z + lift, 2.1))), Vector((lo.x - 1.0, 0, 2.1)), Vector((hi.x, lo.y, 0))]
            obs[0].location.z = lift
            c = sum(pts, Vector()) / 4; r = max((p - c).length for p in pts) * 1.15
        if avatar == 2:
            t = getattr(it, "CLOSE", (-25, 20, 0.45))
            r = rad_ * t[2]
            if len(t) > 3:
                c = Vector(t[3])
        fl.hide_render = wall and (a in (180, 142))
        d = Vector((math.sin(math.radians(a)) * math.cos(math.radians(el)), -math.cos(math.radians(a)) * math.cos(math.radians(el)), math.sin(math.radians(el))))
        dist = r * 0.97 * (wide if avatar == 0 else 1) / math.sin(math.atan(18 / 60))
        cam.location = c + d * dist
        cam.rotation_euler = (-d).to_track_quat('-Z', 'Y').to_euler()
        cam.data.clip_start = dist * 0.02; cam.data.clip_end = dist * 10 + 100
        sun.rotation_euler = (math.radians(48), 0, math.radians(a - 35))
        p = os.path.join(outdir, f"_tile_{key}_{k}.png")
        sc.render.filepath = p
        bpy.ops.render.render(write_still=True)
        im = bpy.data.images.load(p); arr = np.array(im.pixels[:], np.float32).reshape(px, px, 4); bpy.data.images.remove(im); os.remove(p)
        tiles.append(arr)
    sheet = np.concatenate([np.concatenate(tiles[5:], 1), np.concatenate(tiles[:5], 1)], 0)       # bottom row first (Blender images are bottom-up)
    im = bpy.data.images.new("sheet", sheet.shape[1], sheet.shape[0])
    im.pixels.foreach_set(sheet.ravel())
    im.filepath_raw = os.path.join(outdir, f"check_{key}.png"); im.file_format = 'PNG'; im.save()
    print("CHECK", key)


if __name__ == "__main__":
    a = sys.argv[sys.argv.index("--") + 1:]
    main(a[0], a[1], a[2], int(a[3]) if len(a) > 3 else 470)
