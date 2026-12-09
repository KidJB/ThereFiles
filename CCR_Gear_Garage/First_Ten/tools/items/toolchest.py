from items.studio import *

KEY = 'toolchest'
LAYOUT = layout(KEY)

def paint(atlases):
    physical_print(KEY,atlases)

def build(m):
    for x in [-.40,.40]:
        for y in [-.18,.18]: caster(m,(x,y,.145),.065,.052,'rubber',turn=18*(1 if x*y>0 else -1))
    block(m,(0,0,.53),(.96,.51,.78),'env_red',m.q(.027,.018,0))
    block(m,(0,0,.93),(1,.55,.055),'carbon',m.q(.012,0,0))
    for i in range(5):
        z=.235+i*.125
        block(m,(0,-.259,z),(.84,.022,.115),'env_dark',m.q(.006,0,0))
        if m.lod<2: block(m,(0,-.279,z+.042),(.79,.025,.014),'env_steel')
    m.card((0,-.273,.735),(.28,.094),'small')
    m.card((.482,0,.52),(.435,.15),'face',n=RT)
    m.card((0,.258,.57),(.50,.18),'face',n=BK)
    if m.lod<2:
        m.tube([(-.47,-.15,.82),(-.54,-.15,.82),(-.55,-.13,.82),(-.55,.15,.82),(-.47,.15,.82)],.018,6,'env_steel')
    for x in [-.445,.445]: block(m,(x,-.261,.52),(.025,.025,.67),'env_steel')
    m.col_box((-.48,-.255,.14),(.48,.255,.96))
    m.col_box((-.43,-.21,0),(.43,.21,.15))