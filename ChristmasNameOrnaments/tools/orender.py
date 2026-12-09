"""JBD Name Ornaments - pictures of the exported files, drawn the way There draws them (Blender 5.3).

  blender -b --factory-startup --python orender.py -- <job.json>

Reads the finished .model and .preview, not the Blender project, so a picture shows what was really exported. The maths is
There's own unlit surface (its ubershader.fx): picture, fixed reflections laid over it, times the vertex colour, all in screen values.
Moving surfaces are set to the moment `t` (seconds) by There's own formulas (ImpMaterialAnimation in the Previewer).

job: {"w":, "h":, "samples":, "shots": [{"out":, "t":, "bg": picture or [r,g,b], "cam": {"az","el","dist","target","lens"} , "items": [{"dir":, "key":, "at": [x,y,z], "rot": deg, "lod": 0, "scale": 1}]}]}
"""
import bpy, json, math, os, re, sys
from mathutils import Vector, Matrix, Euler
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import read_model

cache = {}


def preview(path):
    out = {}
    for m in re.findall(r"<Material>(.*?)</Material>", open(path, encoding="utf-8").read(), re.S):
        d = dict(re.findall(r"<(\w+)>([^<]*)</\1>", m)); out[d["Name"]] = d
    return out


def anim(d, t):
    """Scale and shift of the picture at time t -> (su, sv, ou, ov) in There's own sense (v down)."""
    ty = int(d.get("animtype", 0) or 0); sp = float(d.get("animspeed", 0) or 0); loop = int(d.get("animloop", 0) or 0)
    nf, ns = max(1, int(d.get("numframes", 0) or 0)), max(1, int(d.get("numstrips", 0) or 0)); a1, a2 = float(d.get("animarg", 0) or 0), float(d.get("animarg2", 0) or 0)
    if ty == 1:                                                     # scrolling: speed / 30 pictures a second
        v = sp / 30 * (-1 if loop == 1 else 1); return 1, 1, -v * t * math.sin(math.radians(a1)), -v * t * math.cos(math.radians(a1))
    if ty == 7:                                                     # swaying
        s = math.sin(math.tau * sp * t) * (a2 * .5 if a2 > 0 else .25); return 1, 1, s * math.sin(math.radians(a1)), s * math.cos(math.radians(a1))
    if ty == 3:                                                     # all strips: `speed` frames a second
        k = int(math.floor(sp * t)) % (nf * ns); return 1 / nf, 1 / ns, (k % nf) / nf, (k // nf) / ns
    return 1, 1, 0, 0


def load(dir_, key, lod=0):
    k = (dir_, key, lod)
    if k in cache:
        return cache[k]
    p = os.path.join(dir_, f"m00_{key}"); rm = read_model.read_model(p + ".model"); pv = preview(p + ".preview"); obs = []
    for mi, me in enumerate(rm["lods"][lod]["meshes"]):
        name = rm["materials"][me["material"]]["name"]; V = me["vertices"]; I = me["indices"]; d = pv[name]
        m = bpy.data.meshes.new(f"{key}.{name}")
        m.from_pydata([(-v["p"][0], v["p"][2], v["p"][1]) for v in V], [], [(I[i], I[i + 1], I[i + 2]) for i in range(0, len(I), 3)]); m.update()
        for ln, uk in (("uv", "uv"), ("uv2", "uv2")):
            if uk in V[0]:
                l = m.uv_layers.new(name=ln); l.data.foreach_set("uv", [c for x in m.loops for c in (V[x.vertex_index][uk][0], 1 - V[x.vertex_index][uk][1])])
        ca = m.color_attributes.new("Col", 'FLOAT_COLOR', 'POINT')
        ca.data.foreach_set("color", [c for v in V for q in (v.get("c", 0xFFFFFFFF),) for c in (((q >> 16) & 255) / 255, ((q >> 8) & 255) / 255, (q & 255) / 255, (q >> 24) / 255)])
        o = bpy.data.objects.new(m.name, m); m.materials.append(mat(name, d, dir_, key)); obs.append((o, d))
    cache[k] = obs
    return obs


def img(path):
    im = bpy.data.images.load(path, check_existing=True); im.colorspace_settings.name = 'Non-Color'; im.alpha_mode = 'CHANNEL_PACKED'; return im


def mat(name, d, dir_, key):
    m = bpy.data.materials.new(f"{key}.{name}"); m.use_nodes = True; nt = m.node_tree; nt.nodes.clear(); N, L = nt.nodes.new, nt.links.new
    out = N("ShaderNodeOutputMaterial"); col = N("ShaderNodeVertexColor"); col.layer_name = "Col"
    u = N("ShaderNodeUVMap"); u.uv_map = "uv"; mp = N("ShaderNodeVectorMath"); mp.operation = 'MULTIPLY_ADD'; mp.name = "anim"; L(u.outputs[0], mp.inputs[0]); mp.inputs[1].default_value = (1, 1, 1)
    t = N("ShaderNodeTexImage"); t.image = img(os.path.join(dir_, os.path.basename(d["colormap"].replace("\\", "/")))); L(mp.outputs[0], t.inputs[0]); c = t.outputs["Color"]
    if d.get("detailmap"):
        u2 = N("ShaderNodeUVMap"); u2.uv_map = "uv2"; o = N("ShaderNodeTexImage"); o.image = img(os.path.join(dir_, os.path.basename(d["detailmap"].replace("\\", "/")))); L(u2.outputs[0], o.inputs[0])
        x = N("ShaderNodeMix"); x.data_type = 'RGBA'; L(o.outputs["Alpha"], x.inputs[0]); L(c, x.inputs[6]); L(o.outputs["Color"], x.inputs[7]); c = x.outputs[2]
    y = N("ShaderNodeMix"); y.data_type = 'RGBA'; y.blend_type = 'MULTIPLY'; y.inputs[0].default_value = 1; L(c, y.inputs[6]); L(col.outputs["Color"], y.inputs[7])
    e = N("ShaderNodeEmission"); L(y.outputs[2], e.inputs[0]); dm = int(d.get("drawmode", 0) or 0); m.use_backface_culling = d.get("twosided") != "1"; s = e.outputs[0]
    if dm in (2, 4):
        tr = N("ShaderNodeBsdfTransparent"); mx = N("ShaderNodeMixShader"); a = t.outputs["Alpha"]
        if dm == 4:
            g = N("ShaderNodeMath"); g.operation = 'GREATER_THAN'; g.inputs[1].default_value = .502; L(a, g.inputs[0]); a = g.outputs[0]
        L(a, mx.inputs[0]); L(tr.outputs[0], mx.inputs[1]); L(s, mx.inputs[2]); s = mx.outputs[0]; m.surface_render_method = 'BLENDED' if dm == 2 else 'DITHERED'
    if dm == 5:
        tr = N("ShaderNodeBsdfTransparent"); ad = N("ShaderNodeAddShader"); L(tr.outputs[0], ad.inputs[0]); L(s, ad.inputs[1]); s = ad.outputs[0]; m.surface_render_method = 'BLENDED'
    L(s, out.inputs[0]); return m


def main(job):
    sc = bpy.context.scene
    for o in list(bpy.data.objects):
        bpy.data.objects.remove(o)
    sc.render.engine = 'BLENDER_EEVEE' if 'BLENDER_EEVEE' in [e.identifier for e in sc.render.bl_rna.properties['engine'].enum_items] else 'BLENDER_EEVEE_NEXT'
    sc.eevee.taa_render_samples = job.get("samples", 32); sc.render.resolution_x, sc.render.resolution_y = job["w"], job["h"]; sc.render.image_settings.file_format = 'PNG'
    sc.view_settings.view_transform = 'Raw'; sc.render.film_transparent = False; sc.render.dither_intensity = 0
    w = bpy.data.worlds.new("w"); sc.world = w; w.use_nodes = True; bgn = w.node_tree.nodes["Background"]
    cam = bpy.data.objects.new("cam", bpy.data.cameras.new("cam")); sc.collection.objects.link(cam); sc.camera = cam
    pm = bpy.data.meshes.new("bg"); pm.from_pydata([(-.5, -.5, 0), (.5, -.5, 0), (.5, .5, 0), (-.5, .5, 0)], [], [(0, 1, 2, 3)]); pm.uv_layers.new(name="uv").data.foreach_set("uv", [0, 0, 1, 0, 1, 1, 0, 1])
    plane = bpy.data.objects.new("bg", pm); plane.parent = cam; sc.collection.objects.link(plane); bm = bpy.data.materials.new("bg"); bm.use_nodes = True; pm.materials.append(bm)
    nt = bm.node_tree; nt.nodes.clear(); o = nt.nodes.new("ShaderNodeOutputMaterial"); e = nt.nodes.new("ShaderNodeEmission"); ti = nt.nodes.new("ShaderNodeTexImage"); nt.links.new(ti.outputs[0], e.inputs[0]); nt.links.new(e.outputs[0], o.inputs[0])
    for sh in job["shots"]:
        c = sh["cam"]; a, el = math.radians(c.get("az", 0)), math.radians(c.get("el", 0)); tg = Vector(c.get("target", (0, 0, 0))); cam.data.lens = c.get("lens", 70); cam.data.sensor_width = 36
        cam.location = tg + Vector((math.sin(a) * math.cos(el), -math.cos(a) * math.cos(el), math.sin(el))) * c["dist"]; cam.rotation_euler = (tg - cam.location).to_track_quat('-Z', 'Y').to_euler(); cam.data.clip_end = 500
        bg = sh.get("bg", [.5, .5, .5]); plane.hide_render = not isinstance(bg, str)
        if isinstance(bg, str):
            ti.image = img(bg); D = c.get("bgdist", c["dist"] * 3); k = max(job["w"], job["h"]); wd = D * 36 / cam.data.lens; plane.location = (0, 0, -D); plane.scale = (wd * job["w"] / k, wd * job["h"] / k, 1)
        else:
            bgn.inputs[0].default_value = (*bg, 1)
        live = []
        for it in sh["items"]:
            for ob, d in load(it["dir"], it["key"], it.get("lod", 0)):
                x = ob.copy(); sc.collection.objects.link(x); live.append(x); s = it.get("scale", 1)
                x.matrix_world = Matrix.Translation(it.get("at", (0, 0, 0))) @ Euler([math.radians(v) for v in it.get("tilt", (0, 0, 0))]).to_matrix().to_4x4() @ Matrix.Rotation(math.radians(it.get("rot", 0)), 4, 'Z') @ Matrix.Scale(s, 4)
                su, sv, ou, ov = anim(d, sh.get("t", 0) + it.get("dt", 0)); n = ob.data.materials[0].node_tree.nodes["anim"]
                n.inputs[1].default_value = (su, sv, 1); n.inputs[2].default_value = (ou, 1 - sv - ov, 0)
        sc.render.filepath = sh["out"]; bpy.ops.render.render(write_still=True)
        for x in live:
            bpy.data.objects.remove(x)
    print("RENDERED", len(job["shots"]))


if __name__ == "__main__":
    main(json.load(open(sys.argv[sys.argv.index("--") + 1], encoding="utf-8")))
