from rig import *
EY={'eyes/*-eye-scale-incr':.55,'eyes/*-eye-height2-incr':.25}
CAST=dict(
 guy=dict(male=1,age=26,muscle=.52,weight=.46,height=.55,skin='young_caucasian_male',eyes='brown',brow='eyebrow009',browc=(.75,.5,.36),outfit='male_casualsuit06',tex={'male_casualsuit06':'tee_white.jpg'},shoes='shoes04',st=dict(style='side',color=(.085,.028,.011)),d={**EY,'head/head-oval':.35,'chin/chin-width-decr':.25,'nose/nose-scale-horiz-decr':.3,'mouth/mouth-scale-horiz-incr':.15}),
 randy=dict(male=1,age=20,muscle=.42,weight=.36,height=.5,skin='young_caucasian_male2',eyes='blue',brow='eyebrow001',outfit='male_casualsuit03',shoes='shoes01',st=dict(style='side',color=(.026,.013,.007),seed=4,scale=.85),d={**EY,'head/head-rectangular':.3,'ears/*-ear-scale-incr':.2,'nose/nose-width3-decr':.3,'cheek/*-cheek-volume-decr':.4}),
 doc=dict(male=1,age=58,muscle=.5,weight=.56,height=.56,skin='middleage_caucasian_male',eyes='grey',brow='eyebrow009',browc=(1.6,1.6,1.6),outfit='male_elegantsuit01',shoes='shoes03',st=dict(style='back',color=(.30,.30,.30),seed=7),d={'eyes/*-eye-scale-incr':.35,'head/head-square':.5,'chin/chin-width-incr':.3,'nose/nose-hump-incr':.3}),
 woman=dict(male=0,age=30,muscle=.45,weight=.45,height=.48,skin='young_caucasian_female',eyes='green',brow='eyebrow010',lash='eyelashes03',outfit='female_casualsuit01',tex={'female_casualsuit01':'wtee.jpg'},shoes='shoes04',hair=('toigo_curled_under_bob',(.30,.17,.10)),d={**EY,'mouth/mouth-lowerlip-volume-incr':.25}),
 friend=dict(male=1,age=24,muscle=.62,weight=.52,height=.6,race={'african':1},skin='young_african_male',eyes='darkbrown',brow='eyebrow002',outfit='male_casualsuit04',tex={'male_casualsuit04':'tee_red.jpg'},shoes='shoes01',st=dict(style='crop',color=(.008,.006,.005),seed=11,scale=.6),d={**EY}))
def make(n,**k):
    c={**CAST[n],**k};h=Rig(n,c);
    if c.get('st'): strands(h,**c['st'])
    return h
