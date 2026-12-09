from items.studio import *

KEY = 'v8engine'
LAYOUT = layout(KEY)

def paint(atlases):
    physical_print(KEY,atlases)

def build(m):
    block(m,(0,0,.036),(.77,.58,.072),'carbon',m.q(.028,.018,0))
    for x in [-.23,.23]:
        for y in [-.17,.17]: rod(m,(x,y,.06),(x,y*.68,.23),.026,'env_steel',m.q(6,4,3))
    block(m,(0,0,.29),(.53,.23,.20),'env_dark',0)
    for s in [-1,1]:
        with m.at(T(0,s*.115,.365) @ R(-s*34,'X')):
            block(m,(0,0,.017),(.54,.17,.21),'env_steel',m.q(.014,0,0))
            block(m,(0,0,.143),(.56,.19,.080),'env_red',m.q(.021,.013,0))
            m.card((0,0,.184),(.43,.148),'face',n=UP,up=Y)
        for i,x in enumerate([-.19,-.064,.064,.19] if m.lod==0 else [-.16,0,.16] if m.lod==1 else [-.15,.15]):
            path=[(x,s*.182,.395),(x,s*.275,.393),(x+.018,s*.305,.33),(x+.06,s*.284,.265),(x+.12,s*.237,.24)]
            m.tube(path if m.lod==0 else [path[0],path[2],path[-1]],m.q(.021,.022,.019),m.q(5,3,3),'env_steel',caps=False,angle=100)
        rod(m,(-.13,s*.24,.24),(.34,s*.24,.24),.033,'env_dark',m.q(8,5,4),True)
    block(m,(0,0,.551),(.37,.15,.115),'env_steel',0)
    block(m,(0,0,.63),(.29,.18,.067),'env_red',m.q(.024,.014,0))
    for x in ([-.086,0,.086] if m.lod<2 else [0]):
        cyl(m,(x,0,.66),(x,0,.715),.037,m.q(9,6,4),'env_steel',cap='hub')
    if m.lod==0:
        for z,r in [(.299,.074),(.535,.056)]:
            cyl(m,(-.275,0,z),(-.297,0,z),r,m.q(12,7,5),'rubber',cap='hub')
        for y in [-.058,.058]: rod(m,(-.29,y,.30),(-.29,y*.8,.535),.010,'rubber',4)
    m.card((0,-.291,.041),(.21,.064),'small')
    m.col_box((-.38,-.29,0),(.38,.29,.08))
    m.col_box((-.30,-.275,.08),(.31,.275,.71))