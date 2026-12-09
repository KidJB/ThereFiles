import sys,bpy,json
from pathlib import Path
D=Path(__file__).resolve().parent
sys.path.insert(0,str(D))
import items
for k in items.BY:
    path=Path(items.folder(D.parent,k))
    bpy.ops.wm.open_mainfile(filepath=str(path/f'm00_{k}.blend'))
    tri=[];vert=[]
    for i in range(3):
        mesh=bpy.data.objects[f'lod{i}.{k}'].data
        mesh.calc_loop_triangles()
        tri.append(len(mesh.loop_triangles))
        vert.append(len(mesh.vertices))
    print('SOURCE',k,tri,vert,flush=True)
