"""Photograph release meshes in an isolated studio scene."""
import bpy, sys, math
from pathlib import Path
from mathutils import Vector
import numpy as np

HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
import items,gcheck
ROOT=HERE.parent

def object_new(name,data):
    obj=bpy.data.objects.new(name,data)
    bpy.context.scene.collection.objects.link(obj)
    return obj

def light(name,offset,power,size,target,extent):
    lamp=bpy.data.lights.new(name,'AREA')
    lamp.energy=power*extent**2
    lamp.shape='DISK'; lamp.size=size*extent
    obj=object_new(name,lamp)
    obj.location=target+Vector(offset)*extent
    obj.rotation_euler=(target-obj.location).to_track_quat('-Z','Y').to_euler()

def shoot(key,only=None):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    obs,it=gcheck.append_item(str(ROOT),key)
    ob=obs[0];sc=bpy.context.scene
    pts=[v.co for v in ob.data.vertices]
    lo=Vector([min(p[i] for p in pts) for i in range(3)])
    hi=Vector([max(p[i] for p in pts) for i in range(3)])
    center=(hi+lo)/2; extent=max(hi-lo)
    sc.render.engine='CYCLES';sc.cycles.samples=6;sc.cycles.use_denoising=True
    sc.world=bpy.data.worlds.new('Softbox ambient')
    sc.world.use_nodes=True
    sc.world.node_tree.nodes['Background'].inputs[0].default_value=(.65,.72,.84,1)
    sc.world.node_tree.nodes['Background'].inputs[1].default_value=.55
    bpy.ops.mesh.primitive_plane_add(size=100*extent,location=(0,0,-.001))
    mat=bpy.data.materials.new('Cyclorama');mat.diffuse_color=(.33,.35,.36,1)
    bpy.context.object.data.materials.append(mat)
    light('Key',(-1.5,-2,3),240,2.4,center,extent)
    light('Fill',(2,-1,1.2),130,2,center,extent)
    light('Rim',(0,1.6,2.2),230,1.6,center,extent)
    cam=object_new('Studio camera',bpy.data.cameras.new('Orthographic'))
    cam.data.type='ORTHO';sc.camera=cam
    sc.view_settings.view_transform='AgX'
    folder=ROOT/'Previews'/items.item_id(key);folder.mkdir(exist_ok=True,parents=True)
    hero={'founderscar':(-28,16),'toolchest':(29,16),'floorjack':(-24,19),'racehelmet':(46,14),'v8engine':(-31,23),'slickstack':(-20,15),'neonsign':(-14,9)}.get(key,(-23,14))
    focus={'floorjack':(-.07,0,.23),'toolchest':(0,-.23,.72),'racehelmet':(.03,-.04,.37),'v8engine':(0,0,.48),'championcup':(0,-.02,.49),'founderscar':(-.10,-.11,.22),'neonsign':(0,-.04,.39),'fuelcan':(0,-.13,.37),'oildrum':(0,-.22,.49),'slickstack':(-.03,-.41,.40)}
    for name,az,el in [('product',*hero),('front',0,3),('side',90,3),('rear',180,4),('detail',*hero)]:
        if only and name not in only:continue
        a,e=map(math.radians,(az,el))
        direction=Vector((math.sin(a)*math.cos(e),-math.cos(a)*math.cos(e),math.sin(e)))
        rot=(-direction).to_track_quat('-Z','Y')
        right=rot@Vector((1,0,0));up=rot@Vector((0,1,0))
        xs=[p.dot(right) for p in pts];ys=[p.dot(up) for p in pts]
        mid=center+right*((max(xs)+min(xs))/2-center.dot(right))+up*((max(ys)+min(ys))/2-center.dot(up))
        width=max(max(xs)-min(xs),(max(ys)-min(ys))*1.25)*1.18
        if name=='detail':
            mid=Vector(focus[key]);width*=.62
        cam.location=mid+direction*extent*3;cam.rotation_euler=rot.to_euler();cam.data.ortho_scale=width
        cam.data.clip_start=.005;cam.data.clip_end=extent*100
        sc.render.resolution_x,sc.render.resolution_y=(780,624) if name=='product' else (560,448)
        sc.render.resolution_percentage=100
        sc.render.filepath=str(folder/(name+'.png'))
        bpy.ops.render.render(write_still=True)
    print('PHOTOGRAPHED',key)
if __name__=='__main__':
    args=sys.argv[sys.argv.index('--')+1:]
    shoot(args[0],args[1:])
