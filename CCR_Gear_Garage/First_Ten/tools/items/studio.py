"""Physical assemblies share a single atlas layout; each print is drawn at its real aspect ratio."""
from items.common import *

PLACE = 'floor'
REG = dict(face=(2,2,254,92), small=(2,95,166,146), hub=(169,95,254,180),
           env_red=(2,150,83,184), env_steel=(2,188,83,222), env_gold=(2,226,83,254),
           env_dark=(86,150,166,184), carbon=(86,188,166,220), rubber=(86,224,166,254),
           cream=(170,184,254,215), blue=(170,219,254,254))

def layout(key):
    return dict(tex=[tex(key[:16],(256,256),reg=REG)])

def wheel(m,x,y,z,r,w,seg,tyre='rubber',axle=1):
    n=Vector((0,axle,0))
    c=Vector((x,y,z))
    cyl(m,c-n*w/2,c+n*w/2,r,seg,tyre,cap='hub',caps='ab')
    if m.lod==0:
        disk(m,c+n*(w/2+.002),r*.64,seg,'hub',n=n)

def block(m,center,dim,reg,bevel=0,**kw):
    a,b=Vector(center),Vector(dim)*.5
    m.box(a-b,a+b,reg,bevel=bevel,**kw)

def roundbody(m,rings,reg,angle=42):
    # rings are longitudinal cross sections from nose to tail, dimensions in metres
    rows=[]
    for x,width,lo,hi in rings:
        rows.append([(x,-width*.82,lo),(x,-width,lo+.012),(x,-width,hi-.018),
                     (x,-width*.77,hi),(x,width*.77,hi),(x,width,hi-.018),
                     (x,width,lo+.012),(x,width*.82,lo)])
    loft(m,rows,reg,angle=angle)
    for row,n in [(rows[0],LF),(rows[-1],RT)]:
        m.flat(row,reg,lambda p:(.5,.5),normal=n)

def physical_print(key,A):
    from pathlib import Path
    from PIL import Image
    import numpy as np
    from gpaint import fill_std,resize
    fill_std(A,dict(env_red=('env','red',.84),env_steel=('env','steel',.91),
       env_gold=('env','gold',.76),env_dark=('env','graphite',.78),
       carbon=('carbon',16),rubber=('rubber',.48),cream=('painted','white',.78),blue=('env','smoke',.90)))
    for region in ['face','small','hub']:
        img=Image.open(Path(__file__).resolve().parents[2]/'CCR_Branding'/'Item_decals'/key/(region+'.png')).convert('RGB')
        h,w=A[0].dim(region)
        A[0].put(region,np.asarray(img.resize((w,h),Image.Resampling.LANCZOS),dtype=np.float32)/255)
