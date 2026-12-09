from items.studio import *

KEY = 'championcup'
LAYOUT = layout(KEY)

def paint(atlases):
    physical_print(KEY,atlases)

def build(m):
    seg=m.q(16,10,6)
    block(m,(0,0,.041),(.62,.49,.082),'env_dark',m.q(.025,.017,0))
    block(m,(0,0,.121),(.54,.43,.095),'carbon',m.q(.021,0,0))
    block(m,(0,0,.179),(.49,.39,.027),'env_gold',m.q(.008,0,0))
    m.card((0,-.216,.121),(.242,.086),'face')
    foot=[(.16,.193),(.17,.21),(.14,.234),(.081,.257),(.057,.31),(.058,.36),(.082,.38)]
    bowl=[(.075,.366),(.099,.385),(.132,.400),(.178,.439),(.212,.496),(.238,.583),(.247,.676),(.260,.692),(.256,.709),(.237,.709),(.227,.671),(.205,.553),(.15,.466),(.065,.431)]
    if m.lod==0: bowl=[bowl[i] for i in [0,2,3,4,6,8,9,11,13]]
    if m.lod==1: bowl=[bowl[i] for i in [0,2,4,6,8,9,11,13]]
    if m.lod==2:
        foot=[foot[i] for i in [0,2,4,6]]
        bowl=[bowl[i] for i in [0,3,6,8,9,12,13]]
    m.lathe(foot,seg,'env_gold',angle=50)
    m.lathe(bowl,seg,'env_gold',angle=72)
    disk(m,(0,0,.431),.065,seg,'env_dark')
    for s in [-1,1]:
        path=[(s*x,0,z) for x,z in [(.236,.644),(.29,.685),(.347,.679),(.37,.645),(.363,.60),(.33,.551),(.269,.506),(.211,.493),(.17,.467)]]
        m.tube(path if m.lod==0 else path[::2],m.q(.018,.018,.017),m.q(5,4,3),'env_gold',caps=False,angle=90)
    # Enamel medallion is deliberately proud of the chalice.
    cyl(m,(0,-.205,.578),(0,-.256,.578),.064,m.q(14,8,6),'env_gold',cap='hub',caps='b')
    if m.lod==0:
        for k in range(6):
            a=k*TAU/6
            rod(m,(.15*math.sin(a),.15*math.cos(a),.424),(.215*math.sin(a),.215*math.cos(a),.512),.007,'env_steel',4)
    m.col_box((-.31,-.245,0),(.31,.245,.193))
    m.col_pts([(r*math.sin(i*TAU/8),r*math.cos(i*TAU/8),z) for r,z in [(.065,.192),(.26,.708)] for i in range(8)])