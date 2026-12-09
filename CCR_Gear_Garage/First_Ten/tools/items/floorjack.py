from items.studio import *

KEY = 'floorjack'
LAYOUT = layout(KEY)

def paint(atlases):
    physical_print(KEY,atlases)

def build(m):
    for s in [-1,1]:
        outline=[(-.50,.06),(.48,.06),(.51,.13),(.37,.24),(.18,.28),(-.08,.22),(-.38,.16),(-.50,.14)]
        m.prism(outline,s*.15-.018,s*.15+.018,'env_red',bevel=m.q(.009,0,0))
        m.card((.18,s*.170,.165),(.34,.12),'face',n=(0,s,0))
        wheel(m,-.38,s*.188,.083,.083,.065,m.q(12,8,5),axle=s)
        wheel(m,.38,s*.185,.058,.058,.053,m.q(10,6,5),axle=s)
    block(m,(0,0,.115),(.88,.24,.075),'env_dark')
    cyl(m,(.31,0,.21),(-.15,0,.27),.05,m.q(10,7,5),'env_steel',caps='ab')
    for s in [-1,1]:
        m.prism([(-.36,.25),(-.29,.34),(.28,.19),(.32,.14),(.26,.12)],s*.069-.013,s*.069+.013,'env_dark')
    cyl(m,(-.31,0,.28),(-.31,0,.34),.093,m.q(12,8,6),'env_steel',cap='hub')
    rod(m,(.33,0,.19),(.62,0,.98),.019,'env_steel',m.q(9,6,4),True)
    rod(m,(.565,0,.82),(.625,0,.985),.025,'rubber',m.q(9,6,4),True)
    if m.lod==0:
        for x,z in [(.28,.17),(-.30,.12)]:
            for s in [-1,1]: disk(m,(x,s*.171,z),.023,8,'hub',n=(0,s,0))
    m.col_box((-.49,-.2,0),(.48,.2,.25))
    m.col_pts([(.30+x,y,.17) for x in [-.025,.025] for y in [-.025,.025]]+[(.61+x,y,.98) for x in [-.025,.025] for y in [-.025,.025]])