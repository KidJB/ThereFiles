from pathlib import Path
D=Path(__file__).resolve().parent
def update(name,src,dst):
    path=D/name
    t=path.read_text(encoding='utf-8')
    assert src in t,(name,src)
    path.write_text(t.replace(src,dst),encoding='utf-8')
update('gexport.py','    sys.path.insert(0, ADDONS)','''    for image in bpy.data.images:
        if image.filepath and image.source == 'FILE':
            image.filepath = '//' + os.path.basename(bpy.path.abspath(image.filepath))
    bpy.context.preferences.filepaths.save_version = 0
    bpy.ops.wm.save_as_mainfile(filepath=blend, relative_remap=False)
    sys.path.insert(0, ADDONS)
    sys.path.insert(0, os.path.abspath(os.path.join(HERE, '..', '..', '..', 'ThereTools')))''')
update('items/slickstack.py','around("RACING SLICK"','around("CCR RACING"')
update('items/floorjack.py','m.q(12,8,6),axle=s','m.q(12,8,5),axle=s')
update('items/racehelmet.py','seg=m.q(24,16,10)','seg=m.q(18,12,8)')
update('items/racehelmet.py','(.249*math.sin(a),.001-.244*math.cos(a),.355+.114*v+.024*(1-v)*abs(math.sin(a)))','(.248*math.sin(a),.001-.245*math.cos(a),.342+.126*v+.038*(1-v)*abs(math.sin(a))-.012*v*abs(math.sin(a)))')
update('items/racehelmet.py','    if m.lod<2:\n        for v in [0,1]:','    if m.lod==0:\n        for v in [0,1]:')
update('items/racehelmet.py',"m.card((s*.224,.02,.295),(.118,.042),'face',n=(s,0,0))",'''def cheek(u,v):
            a=s*1.56+(u-.5)*1.22
            z=.342-v*.089
            rx=.242-.014*v; ry=.237-.008*v
            return (rx*math.sin(a),-.019-ry*math.cos(a),z)
        m.surf(cheek,m.q(6,4,3),1,'face',orient=('from',(0,0,.31)))''')
update('items/racehelmet.py',"    m.card((0,-.230,.274),(.16,.055),'small')",'''    # Crown stripe follows the shell from brow to the back, with a painted rim.
    if m.lod<2:
        for s in [-1,1]:
            path=[(0,-.169,.54),(0,-.125,.60),(0,-.060,.637),(0,.027,.638),(0,.109,.637),(0,.189,.59),(0,.220,.51),(0,.226,.45)]
            L=[(s*.012,y,z+.005) for _,y,z in path]
            Rr=[(s*.037,y,z+.004) for _,y,z in path]
            strip(m,L,Rr,'env_red',orient=('from',(0,0,.41)))
    def brow(u,v):
        a=(u-.5)*1.42
        return (.243*math.sin(a),-.004-.224*math.cos(a),.497-v*.043)
    m.surf(brow,m.q(8,5,4),1,'small',orient=('from',(0,0,.43)))
    for s in [-1,1]:
        def intake(u,v):
            a=s*.45+(u-.5)*.43
            return (.235*math.sin(a),-.025-.261*math.cos(a),.301-v*.028)
        m.surf(intake,3,1,'env_dark',orient=('from',(0,0,.25)))''')
update('items/v8engine.py','m.q(6,4,3),\'env_steel\',caps=False','m.q(5,3,3),\'env_steel\',caps=False')
update('items/v8engine.py','for i,x in enumerate([-.19,-.064,.064,.19]):','for i,x in enumerate([-.19,-.064,.064,.19] if m.lod==0 else [-.16,0,.16] if m.lod==1 else [-.15,.15]):')
update('items/v8engine.py','for x in [-.086,0,.086]:','for x in ([-.086,0,.086] if m.lod<2 else [0]):')
update('items/v8engine.py',"m.q(.025,0,0))","0)")
update('items/championcup.py','seg=m.q(24,14,8)','seg=m.q(16,11,7)')
update('items/championcup.py','m.q(7,5,3)','m.q(5,4,3)')
update('items/championcup.py','for k in range(12):','for k in range(6):')
update('items/championcup.py','a=k*TAU/12','a=k*TAU/6')
update('items/championcup.py','if m.lod==1: bowl=',"if m.lod==0: bowl=[bowl[i] for i in [0,2,3,4,6,8,9,11,13]]\n    if m.lod==1: bowl=")
update('items/founderscar.py','m.q(16,10,6)','m.q(16,9,5)')
update('items/founderscar.py','    roundbody(m,[(-.437','    shell=[(-.437')
update('items/founderscar.py',"(.403,.123,.150,.215)],'env_red')","(.403,.123,.150,.215)]\n    roundbody(m,shell if m.lod<2 else [shell[i] for i in [0,2,4,5]],'env_red')")
update('items/founderscar.py','    roundbody(m,[(-.129','    roof=[(-.129')
update('items/founderscar.py',"(.164,.126,.241,.265)],'blue')","(.164,.126,.241,.265)]\n    roundbody(m,roof if m.lod<2 else [roof[i] for i in [0,2,3]],'blue')")
