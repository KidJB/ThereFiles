from items.studio import *

KEY = 'racehelmet'
LAYOUT = layout(KEY)

def paint(atlases):
    physical_print(KEY,atlases)

def build(m):
    seg=m.q(18,12,8)
    base=[(.01,.00),(.27,.00),(.29,.025),(.26,.053),(.12,.065),(.09,.078),(.072,.16)]
    with m.at(Sc(1,.86,1)):
        m.lathe(base if m.lod==0 else [(.27,0),(.27,.045),(.09,.07),(.072,.16)],seg,'env_dark')
        disk(m,(0,0,0),.27,seg,'rubber',n=DN)
    # Helmet is lofted around a helmet-specific section, with a projecting chin bar.
    ring=[(.18,.14,.20,-.02),(.22,.205,.24,-.025),(.235,.225,.32,-.018),(.245,.218,.42,.005),(.221,.202,.52,.017),(.166,.166,.594,.025),(.083,.09,.636,.028)]
    if m.lod==2:ring=ring[::2]
    def shell(a,row):
        rx,ry,z,cy=row
        chin=max(0,math.cos(a))**4
        return (rx*math.sin(a),cy-ry*math.cos(a)-chin*.058*max(0,1-abs(z-.25)/.14),z)
    rows=[[shell(TAU*i/seg,r) for i in range(seg)] for r in ring]
    loft(m,rows,'cream',angle=80)
    m.flat(rows[-1],'cream',lambda p:(.5,.5),normal=UP)
    m.flat(rows[0],'rubber',lambda p:(.5,.5),normal=DN)
    # Smoked shield wraps into the temples; side pivots secure it.
    def visor(u,v):
        a=(u-.5)*2.87
        return (.248*math.sin(a),.001-.245*math.cos(a),.342+.126*v+.038*(1-v)*abs(math.sin(a))-.012*v*abs(math.sin(a)))
    m.surf(visor,m.q(16,10,6),1,'blue',angle=85,orient=('from',(0,0,.40)))
    if m.lod==0:
        for v in [0,1]: m.tube([visor(i/12,v) for i in range(13)],.004,3,'env_dark',caps=False)
    for s in [-1,1]:
        disk(m,(s*.25,-.002,.406),.025,m.q(12,8,6),'hub',n=(s,0,0))
        def cheek(u,v):
            a=s*1.56+(u-.5)*1.22
            z=.342-v*.089
            rx=.242-.014*v; ry=.237-.008*v
            return (rx*math.sin(a),-.019-ry*math.cos(a),z)
        m.surf(cheek,m.q(6,4,3),1,'face',orient=('from',(0,0,.31)))
    # Crown stripe follows the shell from brow to the back, with a painted rim.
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
        m.surf(intake,3,1,'env_dark',orient=('from',(0,0,.25)))
    m.card((0,-.231,.028),(.15,.045),'small')
    m.col_pts([p for row in rows[::2] for p in row[::max(1,seg//6)]])
    m.col_box((-.23,-.19,0),(.23,.19,.15))