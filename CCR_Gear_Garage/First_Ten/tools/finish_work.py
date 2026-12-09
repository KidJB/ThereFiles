from pathlib import Path
D=Path(__file__).resolve().parent
def edit(name,old,new):
    p=D/name
    t=p.read_text()
    assert old in t,old
    p.write_text(t.replace(old,new),encoding='utf-8')
edit('items/v8engine.py','if m.lod<2:', 'if m.lod==0:')
edit('items/founderscar.py','    for y in [-.030,.030]:','    for y in ([-.030,.030] if m.lod<2 else []):')
edit('items/founderscar.py',"    m.card((-.438,0,.167),(.175,.052),'small',n=LF)",'''    if m.lod!=2:
        m.card((-.438,0,.167),(.175,.052),'small',n=LF)
    if m.lod==0:
        for s in [-1,1]:
            # Headlight nacelles follow the leading edge of the fenders.
            block(m,(-.38,s*.112,.218),(.068,.051,.026),'env_dark',.006)
            disk(m,(-.415,s*.112,.218),.017,8,'cream',n=LF)
            block(m,(.405,s*.075,.184),(.009,.069,.024),'env_dark')
            m.card((.411,s*.075,.184),(.057,.014),'env_red',n=RT)
            for dx in [0,.019,.038]:
                block(m,(.184+dx,s*.149,.211),(.008,.009,.028),'env_dark')
        m.card((.007,0,.350),(.10,.035),'small',n=UP,up=Y)''')
edit('items/founderscar.py','for s in [-1,1]:\n        rod(m,(.302','for s in ([-1,1] if m.lod<2 else [0]):\n        rod(m,(.302')
edit('items/championcup.py',"disk(m,(0,-.231,.578),.073,m.q(18,12,8),'hub',n=FR)",'''cyl(m,(0,-.205,.578),(0,-.256,.578),.064,m.q(14,8,6),'env_gold',cap='hub',caps='b')''')
edit('items/championcup.py','seg=m.q(16,11,7)','seg=m.q(16,10,6)')
edit('items/neonsign.py',"    m.card((0,-.055,.389),(1.34,.479),'face')",'''    face=[(x*.965,-.055,.39+(z-.39)*.95) for x,z in outline]
    m.flat(face,'face',lambda p:(.5+p[0]/1.59,.5-(p[2]-.39)/.567),normal=FR)
    if m.lod<2:
        path=[(x*.97,-.060,.39+(z-.39)*.96) for x,z in outline]
        m.tube(path,.008,m.q(6,4,3),'env_steel',closed=True,caps=False)''')
edit('decals.py',"    brand(im,200,198,140,56)","""    if key=='championcup':
        d.ellipse((15,15,385,385),fill='#b1874c',outline='#513c2c',width=8)
        d.ellipse((34,34,366,366),fill='#241f21',outline='#f0cf86',width=9)
        text(d,200,100,'CHAMPION',34,'#f5d08a')
        brand(im,200,193,235,92,'#f5d08a')
        for x in [145,200,255]:text(d,x,275,'★',28,'#f5d08a','seguisym')
    else:brand(im,200,198,140,56)""")
