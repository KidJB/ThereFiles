"""CCR Gear Garage - the pictures behind the catalog images and preview sheets (Blender 5.3, EEVEE).

  blender -b --factory-startup --python gcatalog.py -- <set dir> <key> <raw dir>              one item
  blender -b --factory-startup --python gcatalog.py -- <set dir> @<name>:<key,key,...> <raw dir>   several items together in one garage

Per item: <key>_hero.png (1520 x 1080, in the garage; the wall lights have the colour of its rarity) and
<key>_front / _side / _rear / _close.png (720 x 720, plain studio). glabel.py adds the lettering and makes the sheets.
The items keep There's own colour maths (texture x baked shading), so the pictures show what the textures really hold.
"""
import bpy, math, os, random, sys
from mathutils import Vector, Matrix

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import gcheck, items

RAR = {"Common": (.62, .72, .85), "Uncommon": (.20, 1.0, .35), "Rare": (.12, .42, 1.0), "Epic": (.62, .16, 1.0), "Legendary": (1.0, .52, .06), "Limited Edition": (1.0, .05, .07)}


def mat(name, col, rough=.5, emit=None, metal=0.0, tex=None):
    m = bpy.data.materials.new(name); m.use_nodes = True; b = m.node_tree.nodes["Principled BSDF"]; b.inputs["Base Color"].default_value = (*col, 1); b.inputs["Roughness"].default_value = rough; b.inputs["Metallic"].default_value = metal
    if emit: b.inputs["Emission Color"].default_value = (*col, 1); b.inputs["Emission Strength"].default_value = emit
    if tex: tex(m.node_tree, b)
    return m


def box(lo, hi, m, bev=0.0):
    me = bpy.data.meshes.new("b"); x, y, z = zip(lo, hi); V = [(a, b, c) for a in x for b in y for c in z]; me.from_pydata(V, [], [(0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3)]); me.materials.append(m); o = gcheck.add(bpy.data.objects.new("b", me))
    if bev: q = o.modifiers.new("b", 'BEVEL'); q.width = bev; q.segments = 2
    return o


def area(loc, to, size, power, col=(1, 1, 1), sy=None):
    l = bpy.data.lights.new("L", 'AREA'); l.energy = power; l.color = col; l.size = size
    if sy: l.shape = 'RECTANGLE'; l.size_y = sy
    o = gcheck.add(bpy.data.objects.new("L", l)); o.location = loc; o.rotation_euler = (Vector(to) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler(); return o


def fit(cam, pts, az, el, rect, aspect, lens=70):
    """Put the camera so that the points fill rect = (left, right, bottom, top) of the picture, 0..1."""
    cam.data.lens = lens; cam.data.sensor_fit = 'HORIZONTAL'; th = 18 / lens; tv = th / aspect; a, e = math.radians(az), math.radians(el); d = Vector((math.sin(a) * math.cos(e), -math.cos(a) * math.cos(e), math.sin(e))); rot = (-d).to_track_quat('-Z', 'Y'); r, u = rot @ Vector((1, 0, 0)), rot @ Vector((0, 1, 0))
    L, R, B, T = [(2 * v - 1) for v in rect]; c = sum(pts, Vector()) / len(pts); D = 5.0
    for _ in range(40):
        q = [((p - c).dot(r) / (D - (p - c).dot(d)) / th, (p - c).dot(u) / (D - (p - c).dot(d)) / tv) for p in pts]; x0, x1, y0, y1 = min(v[0] for v in q), max(v[0] for v in q), min(v[1] for v in q), max(v[1] for v in q)
        D *= max((x1 - x0) / (R - L), (y1 - y0) / (T - B)) ** .9; c = c + r * ((x0 + x1) / 2 - (L + R) / 2) * D * th + u * ((y0 + y1) / 2 - (B + T) / 2) * D * tv
    cam.location = c + d * D; cam.rotation_euler = rot.to_euler(); cam.data.clip_start = .02; cam.data.clip_end = 200; return c, D


def garage(s, acc, wall_item=False, n=10):
    """The set, sized for an item about s metres across: polished floor, panelled wall with two light lines, a chequered band."""
    def floor_nodes(nt, b):
        tc = nt.nodes.new("ShaderNodeTexCoord"); n = nt.nodes.new("ShaderNodeTexNoise"); n.inputs["Scale"].default_value = 2.5 / s; n.inputs["Detail"].default_value = 8; mr = nt.nodes.new("ShaderNodeMapRange"); mr.inputs[3].default_value = .16; mr.inputs[4].default_value = .42
        br = nt.nodes.new("ShaderNodeTexBrick"); br.offset = 0; br.inputs["Scale"].default_value = 1.0 / s; br.inputs["Mortar Size"].default_value = .006; br.inputs["Brick Width"].default_value = .8; br.inputs["Row Height"].default_value = .8; br.inputs["Color1"].default_value = (.060, .064, .075, 1); br.inputs["Color2"].default_value = (.072, .076, .088, 1); br.inputs["Mortar"].default_value = (.012, .012, .014, 1)
        nt.links.new(tc.outputs["Object"], n.inputs["Vector"]); nt.links.new(tc.outputs["Object"], br.inputs["Vector"]); nt.links.new(n.outputs["Fac"], mr.inputs[0]); nt.links.new(mr.outputs[0], b.inputs["Roughness"]); nt.links.new(br.outputs["Color"], b.inputs["Base Color"])
    fl = mat("floor", (.06, .06, .07), tex=floor_nodes); pan = mat("pan", (.050, .054, .064), .42); pan2 = mat("pan2", (.030, .032, .040), .5); white, black = mat("w", (.55, .56, .58), .5), mat("k", (.02, .02, .022), .5); led = mat("led", acc, emit=2.0); ledw = mat("ledw", (.85, .92, 1.0), emit=3); yb = 0.0 if wall_item else 1.5 * s; w = 9 * s
    box((-w, -w, -.2), (w, yb + .1, -.0006), fl); box((-w, yb + .012 * s, -.2), (w, yb + .4 * s, 8 * s), pan2); pw = .62 * s
    for i in range(-n, n): box((i * pw + .008 * s, yb, .34 * s if not wall_item else -.2), ((i + 1) * pw - .008 * s, yb + .05 * s, 6 * s), pan, .006 * s)
    if not wall_item:
        k = .055 * s
        for i in range(-60, 60):
            for j in range(3): box((i * k, yb - .010 * s, .06 * s + j * k), ((i + 1) * k, yb + .05 * s, .06 * s + (j + 1) * k), white if (i + j) % 2 else black)
        box((-w, yb - .014 * s, .245 * s), (w, yb + .04 * s, .262 * s), led); box((-w, yb - .03 * s, 1.55 * s), (w, yb + .02 * s, 1.585 * s), ledw); box((-w, yb - .05 * s, 1.50 * s), (w, yb + .02 * s, 1.55 * s), black); area((0, yb - .25 * s, .30 * s), (0, yb, .6 * s), 5 * s, 22 * s * s, acc, .06 * s)
    return yb


def studio(s, wall_item):
    g = mat("stu", (.56, .57, .60), .85)
    if wall_item: box((-60, .0005, -60), (60, .2, 60), g)
    else: box((-60, -60, -.2), (60, 60, -.0006), g)


def setup(px, py):
    sc = bpy.context.scene; sc.render.engine = 'BLENDER_EEVEE'; sc.eevee.taa_render_samples = 64; sc.eevee.use_raytracing = True; sc.render.resolution_x, sc.render.resolution_y = px, py; sc.view_settings.view_transform = 'Standard'; sc.render.image_settings.file_format = 'PNG'
    w = bpy.data.worlds.new("W"); w.use_nodes = True; sc.world = w; return sc, w.node_tree.nodes["Background"]


def verts(obs): return [o.matrix_world @ v.co for o in obs for v in o.data.vertices]


def shoot(sc, path): sc.render.filepath = path; bpy.ops.render.render(write_still=True)


def hero(setdir, key, raw):
    bpy.ops.wm.read_factory_settings(use_empty=True); sc, bg = setup(1520, 1080); obs, it = gcheck.append_item(setdir, key, (0,), rough=.42, spec=.35, glow=1.35); wall = it.PLACE == "wall"; sh = dict(az=-32, el=11); sh.update(getattr(it, "SHOT", {})); r = items.BY[key]; acc = RAR[r[4]]
    P = verts(obs); lo, hi = Vector(min(p[i] for p in P) for i in range(3)), Vector(max(p[i] for p in P) for i in range(3)); s = max(hi.x - lo.x, hi.z - lo.z, .8 * (hi.y - lo.y)) * .80; garage(s, acc, wall); c = (lo + hi) / 2; dark = sh.get("dark", 1.0 if not wall else .45)
    bg.inputs[0].default_value = (.55, .62, .75, 1); bg.inputs[1].default_value = .34 * dark; f = sh["az"]; A = lambda a, e, d: tuple(c + Vector((math.sin(math.radians(a)) * math.cos(math.radians(e)), -math.cos(math.radians(a)) * math.cos(math.radians(e)), math.sin(math.radians(e)))) * d * s)
    area(A(f - 38, 42, 2.6), c, 1.5 * s, 108 * s * s * dark, (1, .97, .93)); area(A(f + 58, 24, 2.6), c, 1.2 * s, 62 * s * s * dark, (.86, .92, 1))
    if not wall: area(A(f + 150, 40, 1.9), c, 1.0 * s, 85 * s * s, tuple(.35 + .65 * v for v in acc)); area(A(f, 86, 2.4), c, 1.6 * s, 55 * s * s * dark)
    for x, y, z, col, pw in sh.get("pts", []): l = bpy.data.lights.new("P", 'POINT'); l.energy = pw; l.color = col; l.shadow_soft_size = .1; o = gcheck.add(bpy.data.objects.new("P", l)); o.location = (x, y, z)
    cam = gcheck.add(bpy.data.objects.new("Cam", bpy.data.cameras.new("Cam"))); sc.camera = cam; fit(cam, P, sh["az"], sh["el"], sh.get("rect", (.13, .87, .215, .93)), 1520 / 1080); shoot(sc, os.path.join(raw, key + "_hero.png"))


def sides(setdir, key, raw):
    bpy.ops.wm.read_factory_settings(use_empty=True); sc, bg = setup(720, 720); obs, it = gcheck.append_item(setdir, key, (0,)); wall = it.PLACE == "wall"; dark = getattr(it, "CHECK_DARK", False); studio(1, wall); P = verts(obs); c0 = (Vector(min(p[i] for p in P) for i in range(3)) + Vector(max(p[i] for p in P) for i in range(3))) / 2
    bg.inputs[0].default_value = (.82, .85, .92, 1); bg.inputs[1].default_value = .70 if not dark else .25; sun = gcheck.add(bpy.data.objects.new("S", bpy.data.lights.new("S", 'SUN'))); sun.data.energy = 2.4 if not dark else .8; sun.data.angle = .25; cam = gcheck.add(bpy.data.objects.new("Cam", bpy.data.cameras.new("Cam"))); sc.camera = cam; b = [o for o in bpy.context.scene.objects if o.name.startswith("b")]
    R = (.08, .92, .08, .92); cl = getattr(it, "CLOSE", (-25, 20, .45)); rad = max((p - c0).length for p in P)
    for nm, az, el in (("front", 0, 5), ("side", 90 if not wall else 62, 6), ("rear", 180, 8), ("close", cl[0], cl[1])):
        sun.rotation_euler = (math.radians(46), 0, math.radians(az - 35)); [setattr(o, "hide_render", wall and nm == "rear") for o in b]
        if nm == "close": c = Vector(cl[3]) if len(cl) > 3 else c0; r = rad * cl[2]; Q = [c + Vector((x, y, z)) * r * .62 for x in (-1, 1) for y in (-1, 1) for z in (-1, 1)]; fit(cam, Q, az, el, (0, 1, 0, 1), 1)
        else: fit(cam, P, az, el, R, 1)
        shoot(sc, os.path.join(raw, f"{key}_{nm}.png"))


def group(setdir, name, keys, raw):
    """Several items together: tall ones at the back, the small ones in front, wall pieces on the wall."""
    bpy.ops.wm.read_factory_settings(use_empty=True); sc, bg = setup(2400, 1350); G = []
    for k in keys:
        obs, it = gcheck.append_item(setdir, k, (0,), rough=.42, spec=.35, glow=1.35); P = verts(obs); lo, hi = [Vector(f(p[i] for p in P) for i in range(3)) for f in (min, max)]; G.append([k, obs[0], it, lo, hi])
    walls = [g for g in G if g[2].PLACE == "wall"]; fl = sorted((g for g in G if g[2].PLACE != "wall"), key=lambda g: -(g[4].z - g[3].z)); n = len(fl); nb = (n + 1) // 2; back, front = fl[:nb], fl[nb:]; put = []

    def row(L, y, gap, turn):
        L = [L[i] for i in sorted(range(len(L)), key=lambda i: (i % 2, i if i % 2 == 0 else -i))]; W = [g[4].x - g[3].x for g in L]; tot = sum(W) + gap * (len(L) - 1); x = -tot / 2
        for g, w in zip(L, W):
            cx = x + w / 2; a = math.radians(turn * (cx / max(tot / 2, .1))); g[1].matrix_world = Matrix.Translation((cx, y - (g[3].y + g[4].y) / 2, 0)) @ Matrix.Rotation(a, 4, 'Z') @ Matrix.Translation((-(g[3].x + g[4].x) / 2, 0, 0)); x += w + gap; put.append(g[1])
        return tot
    wb = row(back, .10, .42, -14); wf = row(front, -1.25, .42, -18); top = max(g[4].z for g in back) if back else 1; x = -sum(g[4].x - g[3].x for g in walls) / 2 - .3 * (len(walls) - 1)
    for g in walls: w = g[4].x - g[3].x; g[1].matrix_world = Matrix.Translation((x + w / 2 - (g[3].x + g[4].x) / 2, .898, top + .12)); x += w + .6; put.append(g[1])
    garage(.6, (1, .06, .07), n=22); bpy.context.view_layer.update(); P = verts(put); bg.inputs[0].default_value = (.55, .62, .75, 1); bg.inputs[1].default_value = .42; W = max(wb, wf)
    area((-W * .55, -4.2, 3.6), (0, 0, .6), 2.4, 330, (1, .97, .93)); area((W * .65, -3.6, 2.6), (0, 0, .6), 2.0, 190, (.86, .92, 1)); area((0, -.4, 4.2), (0, -.4, 0), W, 260, sy=1.6);
    cam = gcheck.add(bpy.data.objects.new("Cam", bpy.data.cameras.new("Cam"))); sc.camera = cam; fit(cam, P, 0, 11, (.035, .965, .06, .845), 2400 / 1350, 55); shoot(sc, os.path.join(raw, f"group_{name}.png"))


if __name__ == "__main__":
    a = sys.argv[sys.argv.index("--") + 1:]
    if a[1].startswith("@"): n, k = a[1][1:].split(":"); group(a[0], n, k.split(","), a[2])
    else:
        if len(a) < 4 or "hero" in a[3:]: hero(*a[:3])
        if len(a) < 4 or "sides" in a[3:]: sides(*a[:3])
    print("CATALOG", a[1])
