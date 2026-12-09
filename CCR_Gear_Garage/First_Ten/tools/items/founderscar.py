from items.studio import *

KEY = 'founderscar'
LAYOUT = layout(KEY)

def paint(atlases):
    physical_print(KEY,atlases)

def build(m):
    block(m,(0,0,.028),(.99,.47,.056),'carbon',m.q(.022,.014,0))
    m.card((0,-.236,.030),(.149,.048),'small')
    for s in [-1,1]:
        for x in [-.28,.26]:wheel(m,x,s*.151,.151,.095,.065,m.q(16,9,5),axle=s)
    shell=[(-.437,.118,.132,.195),(-.37,.153,.129,.232),(-.20,.157,.126,.250),(.13,.151,.126,.248),(.32,.148,.134,.229),(.403,.123,.150,.215)]
    roundbody(m,shell if m.lod<2 else [shell[i] for i in [0,2,4,5]],'env_red')
    roof=[(-.129,.121,.241,.261),(-.049,.110,.245,.335),(.072,.104,.245,.341),(.164,.126,.241,.265)]
    roundbody(m,roof if m.lod<2 else [roof[i] for i in [0,2,3]],'blue')
    block(m,(.012,0,.342),(.13,.157,.012),'cream',m.q(.004,0,0))
    for s in [-1,1]:
        m.card((.004,s*.1585,.188),(.295,.104),'face',n=(0,s,0))
        if m.lod<2:
            rod(m,(.066,s*.123,.247),(.052,s*.102,.336),.006,'cream',4)
            rod(m,(-.09,s*.135,.253),(-.113,s*.18,.272),.006,'env_dark',4)
            block(m,(-.113,s*.18,.274),(.036,.022,.018),'cream')
    # Twin racing stripes follow the hood slope.
    for y in ([-.030,.030] if m.lod<2 else []):
        quad(m,[(-.368,y-.018,.234),(-.20,y-.018,.252),(-.20,y+.018,.252),(-.368,y+.018,.234)],'cream',orient=UP)
    if m.lod!=2:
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
        m.card((.007,0,.350),(.10,.035),'small',n=UP,up=Y)
    for s in ([-1,1] if m.lod<2 else [0]):
        rod(m,(.302,s*.096,.231),(.327,s*.096,.297),.011,'env_dark',4)
    block(m,(.331,0,.301),(.092,.37,.017),'env_dark',m.q(.004,0,0))
    m.col_box((-.495,-.235,0),(.495,.235,.056))
    m.col_box((-.44,-.184,.056),(.407,.184,.34))