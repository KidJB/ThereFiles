"""Reader for There.com .model files (the 'SOM ' bit-packed format), written as the exact mirror of the
hmphus exporter's writer (Model/there.py). Prints what it finds and writes one OBJ per LOD.

  python read_model.py <file.model> <out_dir>
"""
import math, os, struct, sys


class Bits:
    def __init__(self, data):
        self.d = data
        self.pos = -1          # current byte (same convention as the writer's marker)
        self.mask = 0

    def align(self):
        self.mask = 0

    def read(self, width):
        v = 0
        for _ in range(width):
            if self.mask == 0:
                self.pos += 1
                self.mask = 128
            v = (v << 1) | (1 if self.d[self.pos] & self.mask else 0)
            self.mask >>= 1
        return v

    def uint(self, width=0, end=0):
        if width == 0:
            width = int(math.ceil(math.log(float(end) + 1.0, 2.0)))
        return self.read(width)

    def flt(self, width, start, end):
        step = (end - start) / (2.0 ** width - 1.0)
        return start + self.read(width) * step

    def text(self, width=7, end=None, length=None):
        if length is None:
            length = self.uint(end=end)
        s = "".join(chr(self.read(width)) for _ in range(length))
        self.align()
        return s

    def half(self):
        sign, exp, man = self.read(1), self.read(4), self.read(11)
        if exp == 0:
            return 0.0
        bits = (sign << 31) | ((exp + 125) << 23) | (man << 12)
        return struct.unpack(">f", struct.pack(">I", bits))[0]

    def byte_len(self):
        """the writer's 16-bit length placeholders: 2 raw bytes, little-endian"""
        lo, hi = self.d[self.pos + 1], self.d[self.pos + 2]
        start = self.pos
        self.pos += 2
        return start + (lo | (hi << 8))           # the block ends at this byte (length counts from before it)


BIG = (-2000000.0, 2000000.0)


def read_model(path):
    b = Bits(open(path, "rb").read())
    out = {}
    out["magic"] = b.text(width=8, length=4)
    out["version"] = b.uint(32); b.align()
    out["flags"] = (b.read(1), b.read(1), b.uint(end=8)); b.align()
    out["view"] = [round(b.flt(32, *BIG), 3) for _ in range(6)]; b.align()
    out["ambient"] = [hex(b.uint(32)) for _ in range(2)]; b.align()
    b.uint(32); b.uint(32); b.align()
    lights = []
    for _ in range(1):
        pass
    l1 = (hex(b.uint(32)), b.uint(32), round(b.flt(32, 0, 360), 2))
    l2 = (b.uint(32), hex(b.uint(32)), b.uint(8), round(b.flt(32, 0, 360), 2), round(b.flt(32, 0, 360), 2))
    l3 = (b.uint(32), hex(b.uint(32)), b.uint(8), round(b.flt(32, 0, 360), 2))
    out["lights"] = (l1, l2, l3, b.uint(end=32)); b.align()
    out["col_a"] = hex(b.uint(32)); b.align()
    out["col_b"] = hex(b.uint(32)); b.align()
    nmat = b.uint(end=256)
    nlod, nlod2, one, nnodes = b.uint(32), b.uint(32), b.uint(32), b.uint(32) + 1
    b.align()
    out["counts"] = dict(materials=nmat, lods=nlod, lods2=nlod2, one=one, nodes=nnodes)
    # ---- materials (length-prefixed block, each material length-prefixed too)
    end_all = b.byte_len()
    mats = []
    for i in range(nmat):
        end_m = b.byte_len()
        m = {"name": b.text(end=32)}
        m["a"], m["b"] = b.uint(8), b.uint(8)
        m["bool_mask"], m["float_mask"], m["color_mask"], m["map_mask"], m["bools"] = [b.uint(16) for _ in range(5)]
        if m["float_mask"] & (1 << 5):
            m["specular_power"] = round(b.half(), 3)
        if m["color_mask"] & (1 << 2):
            m["specular_color"] = hex(b.uint(24))
        if m["color_mask"] & (1 << 4):
            m["environment_color"] = hex(b.uint(24))
        maps = []
        for bit, name in ((0, "color"), (1, "opacity"), (2, "cutout"), (3, "lighting/detail"), (4, "gloss"), (5, "emission"), (6, "normal")):
            if m["map_mask"] & (1 << bit):
                maps.append((name, b.text(end=48)))
        m["maps"] = maps
        m["int_mask"] = b.uint(16)
        m["lit"] = bool(m["bools"] & 1)
        m["two_sided"] = bool(m["bools"] & 2)
        b.align()
        if b.pos != end_m:                       # skip anything this reader doesn't know about
            m["unparsed_bytes"] = end_m - b.pos
            b.pos = end_m
        mats.append(m)
    b.pos = end_all
    b.align()
    out["materials"] = mats
    # ---- nodes
    nodes = [{"position": [0, 0, 0]}]
    for _ in range(nnodes - 1):
        nodes.append({"position": [round(b.flt(32, *BIG), 4) for _ in range(3)]}); b.align()
    for n in nodes:
        n["parent"] = b.uint(16); b.align()
    for n in nodes:
        idx = b.read(2)
        vals = [b.flt(24, -1, 1), b.flt(23, -1, 1), b.flt(23, -1, 1)]
        n["orientation"] = (idx, [round(v, 4) for v in vals]); b.align()
    for n in nodes:
        n["name"] = b.text(end=40)
    out["nodes"] = nodes
    # ---- collision
    out["col_version"] = b.uint(16)
    has = b.uint(32)
    col = None
    if has:
        nv, npoly, tot, zero = b.uint(16), b.uint(16), b.uint(32), b.uint(32)
        centre = [b.flt(32, *BIG) for _ in range(3)]
        verts = [[b.flt(32, *BIG) for _ in range(3)] for _ in range(nv)]
        polys = []
        for _ in range(npoly):
            k = b.uint(8)
            polys.append([b.uint(16) for _ in range(k)])
        col = dict(vertices=verts, polygons=polys, centre=centre)
    b.align()
    out["collision"] = col
    # ---- meshes per LOD
    lods = []
    for li in range(nlod):
        nmesh = b.uint(32)
        scale = b.uint(6); b.align()
        sf = 2.0 ** (scale - 32)
        meshes = []
        for _ in range(nmesh):
            h = dict(a=b.uint(end=8), b=b.uint(end=8), node=b.uint(8), pad=[b.uint(8) for _ in range(7)],
                     material=b.uint(end=256), fmt=b.uint(32), fmt2=b.uint(32), seven=b.uint(32),
                     nverts=b.uint(32), nidx=b.uint(32))
            b.align()
            fmt = h["fmt"]
            known = (1 << 0) | (1 << 3) | (1 << 4) | (1 << 5) | (1 << 6) | (1 << 7) | (1 << 8)
            if fmt & ~known:
                raise ValueError(f"unknown vertex format bits {fmt:#x}")
            vs = []
            for _ in range(h["nverts"]):
                v = {}
                if fmt & 1:
                    v["p"] = [b.flt(14, -1.024, 1.023) * sf for _ in range(3)]
                if fmt & 8:
                    v["n"] = [b.flt(6, -1, 1) for _ in range(3)]
                if fmt & 16:
                    v["c"] = b.uint(32)
                if fmt & 32:
                    v["uv"] = [b.flt(18, -256.0, 255.998046875) for _ in range(2)]
                if fmt & 64:
                    v["uv2"] = [b.flt(18, -256.0, 255.998046875) for _ in range(2)]
                if fmt & 128:
                    v["t"] = [b.flt(6, -1, 1) for _ in range(3)]
                if fmt & 256:
                    v["bt"] = [b.flt(6, -1, 1) for _ in range(3)]
                b.align()
                vs.append(v)
            w = max(4, int(math.ceil(math.log(h["nidx"], 2))))
            cnt = b.uint(w); b.align()
            idx = [b.uint(w) for _ in range(h["nidx"])]; b.align()
            h["vertices"], h["indices"], h["index_count_check"] = vs, idx, cnt
            meshes.append(h)
        lods.append(dict(scale=scale, meshes=meshes))
    for li in range(nlod):
        lods[li]["distance"] = round(b.flt(32, 0, 100000), 2)
        lods[li]["index"] = b.uint(32); b.align()
    out["lods"] = lods
    out["bytes_used"] = b.pos + 1
    out["bytes_total"] = len(b.d)
    return out


def write_obj(model, out_dir, stem):
    for li, lod in enumerate(model["lods"]):
        path = os.path.join(out_dir, f"{stem}_lod{li}.obj")
        with open(path, "w") as f:
            f.write(f"mtllib {stem}.mtl\n")
            base = 1
            for mi, m in enumerate(lod["meshes"]):
                f.write(f"o mesh{mi}_mat{m['material']}\nusemtl mat{m['material']}\n")
                for v in m["vertices"]:
                    x, y, z = v["p"]                       # There (x, y-up, z) -> Blender (-x, z, y)
                    f.write(f"v {-x:.5f} {z:.5f} {y:.5f}\n")
                for v in m["vertices"]:
                    u, vv = v.get("uv", (0, 0))
                    f.write(f"vt {u:.5f} {1 - vv:.5f}\n")
                for v in m["vertices"]:
                    nx, ny, nz = v.get("n", (0, 0, 1))
                    f.write(f"vn {-nx:.3f} {nz:.3f} {ny:.3f}\n")
                ix = m["indices"]
                for t in range(0, len(ix) - 2, 3):
                    a, b_, c = ix[t] + base, ix[t + 1] + base, ix[t + 2] + base
                    f.write(f"f {a}/{a}/{a} {c}/{c}/{c} {b_}/{b_}/{b_}\n")
                base += len(m["vertices"])
    with open(os.path.join(out_dir, f"{stem}.mtl"), "w") as f:
        for mi, m in enumerate(model["materials"]):
            f.write(f"newmtl mat{mi}\n")


if __name__ == "__main__":
    src, out_dir = sys.argv[1], sys.argv[2]
    m = read_model(src)
    stem = os.path.splitext(os.path.basename(src))[0]
    for k in ("magic", "version", "flags", "counts", "col_version", "bytes_used", "bytes_total"):
        print(k, m[k])
    for i, mat in enumerate(m["materials"]):
        print("material", i, {k: v for k, v in mat.items()})
    for n in m["nodes"]:
        print("node", n["name"], n["position"], "parent", n["parent"])
    c = m["collision"]
    print("collision", None if c is None else (len(c["vertices"]), "verts", len(c["polygons"]), "polys"))
    for li, lod in enumerate(m["lods"]):
        tris = sum(len(x["indices"]) // 3 for x in lod["meshes"])
        verts = sum(len(x["vertices"]) for x in lod["meshes"])
        print(f"LOD{li} distance {lod['distance']} scale {lod['scale']} meshes {len(lod['meshes'])} tris {tris} verts {verts}")
        for x in lod["meshes"]:
            ps = [v["p"] for v in x["vertices"]]
            mn = [round(min(p[i] for p in ps), 3) for i in range(3)]
            mx = [round(max(p[i] for p in ps), 3) for i in range(3)]
            print(f"   mesh mat {x['material']} node {x['node']} fmt {x['fmt']:#x} verts {x['nverts']} idx {x['nidx']} "
                  f"(check {x['index_count_check']}) bbox {mn}..{mx}")
    write_obj(m, out_dir, stem)
    print("OBJ written")
