from items.studio import *

KEY = 'neonsign'
LAYOUT = layout(KEY)

def paint(atlases):
    physical_print(KEY,atlases)

def build(m):
    outline=[(-.72,.19),(-.61,.09),(.58,.09),(.72,.20),(.72,.57),(.61,.69),(-.60,.69),(-.72,.56)]
    m.prism(outline,-.052,.045,'env_dark','env_steel',bevel=m.q(.022,.012,0))
    face=[(x*.965,-.055,.39+(z-.39)*.95) for x,z in outline]
    m.flat(face,'face',lambda p:(.5+p[0]/1.59,.5-(p[2]-.39)/.567),normal=FR)
    if m.lod<2:
        path=[(x*.97,-.060,.39+(z-.39)*.96) for x,z in outline]
        m.tube(path,.008,m.q(6,4,3),'env_steel',closed=True,caps=False)
    for x in [-.52,.52]:
        block(m,(x,0,.059),(.115,.21,.118),'env_dark',m.q(.014,0,0))
        if m.lod<2: block(m,(x,.065,.378),(.052,.048,.48),'env_steel')
    block(m,(0,.080,.34),(.49,.070,.17),'env_dark',m.q(.012,0,0))
    m.card((0,.117,.34),(.40,.125),'small',n=BK)
    if m.lod==0:
        m.tube([(.19,.09,.31),(.23,.12,.24),(.31,.12,.21),(.38,.10,.24),(.45,.08,.30)],.009,5,'rubber')
        for x in [-.63,.63]:
            for z in [.18,.59]:disk(m,(x,-.055,z),.014,8,'hub',n=FR)
    m.col_box((-.72,-.054,.09),(.72,.115,.69))
    m.col_box((-.58,-.105,0),(.58,.105,.09))