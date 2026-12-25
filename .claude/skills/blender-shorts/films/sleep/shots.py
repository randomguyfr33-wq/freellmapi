# "What if you never slept again?" : every shot is a function that builds its set and returns up(t), length
from kit import *
import numpy as np
TXT=MY
CAST['old']=dict(male=1,age=72,muscle=.4,weight=.52,height=.52,skin='old_caucasian_male',eyes='blue',brow='eyebrow009',browc=(1.7,1.7,1.7),outfit='male_casualsuit06',tex={'male_casualsuit06':'tee_white.jpg'},shoes='shoes01',st=dict(style='back',color=(.46,.46,.45),seed=4,n=9000,scale=.8),d={'eyes/*-eye-scale-incr':.35,'head/head-rectangular':.3,'ears/*-ear-scale-incr':.3})
def A():  # wide awake at 3:07
    world((.10,.16,.32),.10);wd=wood();wl=paint((.10,.16,.20));wall(4.6,2.7,wl,(2.0,-.3,0),-90,(0.55,1.45,1.0,1.25),plain((.6,.59,.55),.5));wall(4.6,2.7,wl,(0,1.32,0),0);floor(5,5,wood((.16,.08,.04),(.08,.035,.017),1,.38,'Y',.13))
    pic(3.4,3.4,TXT+'night.png',(3.6,-1.0,2.0),(90,0,-90),em=1.1);cu=fabric((.20,.24,.30));curtain(.42,2.15,cu,(1.86,-.18,.12),(0,0,90),1);curtain(.42,2.15,cu,(1.86,-1.58,.12),(0,0,90),2);cyl(.013,.013,2.2,plain((.1,.08,.06),.3,1),(1.86,-.85,2.28),(90,0,0))
    bed(wd=wd);stand((1.02,.92,0),wd);lamp((1.16,1.04,.6));c=par([box(.23,.09,.10,plain((.02,.02,.022),.3,0,.4),(0,0,.05),bev=.018,seg=4),pic(.195,.079,TXT+'clock.png',(0,-.0457,.05),em=2.6)],empty((.93,.80,.6),(0,0,-58)))
    frame(.42,.42,TXT+'pic1.png',(0,1.30,1.62));frame(.30,.38,TXT+'pic0.png',(.55,1.30,1.60))
    soft(.68,.44,.19,fabric((.60,.62,.66)),(0,.76,.60),dent=(0,-.02,.055),seed=2)
    h=make('guy');h.rig.rotation_euler=(rad(-90),0,0);h.rig.location=(0,.74-h.eyeh.z-.05,.645)
    def pose(t):
        h.reset();h.spine(0,0,0);r=sm((t-.35)/.75);h.head(9,2*r,lr(0,-40,r));h.look(lr(-6,2,r)+1.0*math.sin(t*9),lr(0,-13,r)+1.5*math.sin(t*6.1))
        for sd,x in(('L',1),('R',-1)):
            g,s=h.fk('upperarm01.'+sd);h.arm(sd,(x*.10,-.215,h.hgt*.62),pole=(x,.35,-.25),fingers=(-x*1,.0,.12),palm=(0,.9,-.2));h.curl(sd,14,8);a=h.H['foot.'+sd];h.leg(sd,(x*.10,a.y,a.z),foot=(28,0,x*14))
        h.expr({'calm':1},eye_opened_up=.75+.25*r,eye_closure=blink(t,.42),eyebrows_up=.25+.45*r,eyebrows_inner_up=.25,mouth_compression=.15);h.apply()
    pose(0);bpy.context.view_layer.update()
    for o in [h.body]+h.parts: o.modifiers['sub'].show_viewport=False
    h.strands.hide_viewport=True;cs=solidcopy([h.body]+h.parts);m=box(1.40,2.0,.24,None,(0,0,.40));m.hide_render=True;cloth(1.95,1.62,fabric((.055,.095,.17),700),(0,-.27,1.00),cs+[m],34)
    for o in cs+[m]: bpy.data.objects.remove(o)
    h.strands.hide_viewport=False
    area((1.75,-.9,1.75),(0,.6,.6),1.0,78,(.50,.68,1.0));area((-1.5,-.5,1.7),(0,.75,.65),.9,17,(.62,.74,1));area((1.2,1.1,1.5),(.1,.75,.65),.35,7,(1,.62,.32))
    c=cam((-.98,.12,1.05),(0,.7,.7),30,1.1,2.4);D=1.55
    def up(t):
        pose(t);k=t/D;p=V((lr(-1.12,-.98,k),lr(-.02,.08,k),lr(1.20,1.12,k)));l=V((.16,.66,.70));hand_cam(c,p,l,t,.6,seed=1);c.data.angle=rad(37);c.data.dof.focus_distance=(p-V((-.02,.73,.75))).length-.03
    return up,D
def kitchen():
    world((.55,.68,.85),.35);wl=paint((.50,.50,.42));tr=plain((.62,.61,.57),.5);wall(5,2.7,wl,(0,1.6,0),0,(.35,1.55,1.3,1.1),tr);wall(4.5,2.7,wl,(-2.3,0,0),90);wall(4.5,2.7,wl,(2.5,0,0),-90);floor(6,5,wood((.22,.12,.06),(.12,.055,.025),1,.35,'X',.12));pic(5,5,TXT+'garden.png',(.6,4.2,1.9),(90,0,0),em=2.3)
    cb=plain((.10,.19,.20),.42);top=wood((.32,.19,.10),(.20,.105,.05),1,.3);k=plain((.45,.32,.12),.28,1)
    box(4.7,.62,.86,cb,(.1,1.27,.45));box(4.75,.66,.04,top,(.1,1.25,.90))
    for i in range(8): x=-1.95+i*.59;box(.54,.02,.56,cb,(x,.955,.36),bev=.01);box(.44,.012,.46,cb,(x,.944,.36),bev=.012);box(.54,.02,.16,cb,(x,.955,.76),bev=.01);cyl(.006,.006,.12,k,(x,.925,.76),(0,90,0))
    for x in(-1.75,-1.15,1.55,2.12): box(.56,.34,.78,cb,(x,1.42,1.95));box(.50,.02,.70,cb,(x,1.245,1.95),bev=.01);box(.40,.012,.60,cb,(x,1.233,1.95),bev=.012)
    for i in range(4): cyl(.045,.045,.13+.03*(i%2),plain([(.5,.47,.4),(.45,.2,.1),(.2,.3,.25),(.5,.4,.2)][i],.3,0,.5),(-1.75+i*.13,1.38,.99+.015*(i%2)))
    lathe([(0,0),(.09,0),(.105,.03),(.09,.12),(.055,.17),(.02,.185),(0,.19)],plain((.55,.10,.06),.18,0,1),(1.05,1.28,.92));tube([(1.0-.03,1.28,1.09),(1.0,1.28,1.19),(1.1,1.28,1.19),(1.13,1.28,1.09)],.008,plain((.03,.03,.03),.4))
    pot=lathe([(0,0),(.05,0),(.065,.11),(.06,.11),(0,.10)],plain((.48,.24,.13),.8),(.72,1.36,.92))
    for i in range(16): a=i*2.4;o=ball(1,plain((.09,.22,.07),.5),(.72+math.cos(a)*.05,1.36+math.sin(a)*.05,1.12),(.016,.004,.10));o.rotation_euler=(.55*math.sin(a),.55*math.cos(a),a)
def B_():
    kitchen();table((0,-.05,0),1.25,.75,.76,wood((.30,.17,.09),(.17,.085,.04),1,.32));wd=wood()
    for x in(-.17,.17): box(.035,.035,.48,wd,(x,.86,.72))
    for z in(.72,.82,.92): box(.36,.022,.06,wd,(0,.86,z))
    h=make('guy');h.rig.location=(0,.62,-.42);m=mug();pl=lathe([(0,0),(.06,0),(.10,.012),(.098,.016),(0,.006)],plain((.6,.6,.57),.25,0,.6),(.34,-.12,.76));t0=box(.10,.10,.015,fabric((.42,.24,.10)),(.34,-.12,.785),bev=.006)
    c=cam((0,-1.4,1.3),(0,.5,1.2),30,1.5,1.7);D=2.95
    area((.5,1.45,1.9),(0,.3,1.1),1.1,55,(.85,.93,1));area((-1.6,-1.0,1.9),(0,.5,1.1),1.0,34,(1,.90,.78));area((1.7,-.9,1.3),(0,.5,1.0),1.4,8,(.8,.9,1))
    def up(t):
        h.reset();y=kf(t,(.75,0),(1.25,1),(1.65,1),(2.05,0));ok=sm((t-2.1)/.35)
        h.rot('root',4,0,0);h.spine(lr(13,3,y)-5*ok,1.5,0);h.head(lr(5,-13,y)-13*ok,lr(5,2,y)-6*ok,lr(-7,3,y)+4*ok);h.look(lr(9,3,ok)*(1-y),lr(-4,-2,ok))
        for sd,x in(('L',1),('R',-1)): a=h.H['foot.'+sd];h.leg(sd,(x*.13,-.42,a.z+.42),foot=(0,0,x*6))
        off=V(h.rig.location);mp=V((-.13,.13,.76))+V((0,.06,.10))*kf(t,(0,.0),(.5,0),(2.2,0),(2.6,.35))
        m.location=mp;m.rotation_euler=(0,0,rad(-25));h.arm('R',mp+V((-.072,.085,.055))-off,pole=(-1,.5,-.6),fingers=(.10,-1,.0),palm=(1,.10,-.05));h.curl('R',40,16)
        rest=V((.20,.18,.80))-off;hd=h.fk('head')[1];ey=V((.055,-.115,.075))+hd;h.arm('L',V(rest).lerp(ey+V((.05,-.03,-.10)),y),pole=(1,.4,-.7),fingers=V((-.75,-.6,-.05)).lerp(V((-.55,.10,.8)),y),palm=V((0,0,-1)).lerp(V((-.35,.92,.1)),y));h.curl('L',lr(16,24,y),14)
        h.expr({'tired':.62*(1-ok),'yawn':y*.9,'smile':.62*ok},eye_closure=blink(t,.35,2.62)*.6,eyebrows_up=.45*ok);h.apply()
        k=t/D;p=V((lr(-.34,-.20,k),lr(-1.18,-1.02,k),lr(1.36,1.33,k)));l=V((.02,.55,1.10));hand_cam(c,p,l,t,.7,seed=2);c.data.angle=rad(33);c.data.dof.focus_distance=(p-V((0,.45,1.2))).length
    return up,D
def hall(L=9):
    world((.30,.34,.42),.12);wl=paint((.40,.30,.18));tr=plain((.60,.58,.53),.5);floor(1.7,L,wood((.20,.10,.05),(.10,.045,.02),1,.33,'Y',.12),(0,0,0));ce=box(1.8,L,.1,paint((.55,.54,.5)),(0,0,2.55),bev=0)
    for s in(-1,1):
        box(.1,L,2.6,wl,(s*.90,0,1.3),bev=0);box(.02,L,.13,tr,(s*.84,0,.065));box(.025,L,.05,tr,(s*.838,0,.95));box(.012,L,.82,plain((.30,.33,.30),.6),(s*.846,0,.53),bev=0)
        for i in range(4):
            y=-3.2+i*2.1+(.9 if s>0 else 0);door((s*.845,y,0),90*s if s<0 else -90) if i%2==0 else frame(.34,.44,TXT+f'pic{(i+s)%4}.png',(s*.83,y,1.55),90 if s<0 else -90)
    wall(1.8,2.6,wl,(0,L/2,0),0);door((0,L/2-.03,0),0,(.25,.07,.05));rg=fabric((.26,.055,.045),500);box(.86,L-1.2,.012,rg,(0,0,.006),bev=.003);[box(.03,L-1.25,.014,fabric((.5,.36,.16)),(x,0,.0066),bev=0) for x in(-.37,.37)]
    for y in(-2.4,.4,3.0):
        g=ball(.085,glow((1,.72,.40),4.5),(.0,y,2.36),(1,1,.7));l=bpy.data.lights.new('l','POINT');l.energy=26;l.color=(1,.74,.45);l.shadow_soft_size=.11;o=link(bpy.data.objects.new('l',l));o.location=(0,y,2.22)
def C1():
    hall();h=make('guy');c=cam((0,-3,1.4),(0,0,1.2),30,2.3,1.5);D=2.2
    area((.55,-3.4,2.2),(0,-.6,1.2),.7,26,(.85,.92,1))
    def up(t):
        y=1.6-t*.95;s=math.sin(t*2.9+.4);h.rig.location=(.17*s,y,0);h.rig.rotation_euler=(0,0,rad(9*math.cos(t*2.9+.4)))
        walk(h,t*.86+.1,step=.27,arms=.17,lean=9,sway=s*1.6,wide=.12);h.head(1+5*math.sin(t*3.3),9*s,-7*s);h.look(5,3*s)
        b=sm((t-.9)/.4)*(1-sm((t-1.75)/.4));g,sh=h.fk('upperarm01.L')
        if b>0: q=h.fk('wrist.L')[1];h.arm('L',V(q).lerp(sh+V((.42,-.18,-.02)),b),pole=(.3,.6,-1),fingers=(.45,-.5,.55),palm=(1,-.2,0));h.curl('L',12,6)
        h.expr({'tired':.8},mouth_open=.10+.05*s,eye_closure=blink(t,.6,1.6)*.6);h.apply()
        f=face_at(h);p=V((f.x*.25+.10*math.sin(t*1.7),f.y-2.05,1.42));hand_cam(c,p,(f.x*.72,f.y,f.z-.42),t,1.6,1.8*s,seed=3);c.data.angle=rad(40);c.data.dof.focus_distance=(p-f).length
    return up,D
def C2():
    hall();h=make('guy');c=cam((0,-3,1.4),(0,0,1.2),30,2.3,1.5);D=1.95;area((.6,-1.6,2.1),(0,-.1,1.6),.6,12,(.85,.92,1))
    def up(t):
        y=.55-t*.45;s=math.sin(t*2.5+1.2);h.rig.location=(.05*s,y,0);walk(h,t*.7+.4,step=.2,arms=.12,lean=8,sway=s*1.5,wide=.12);h.head(-4+4*math.sin(t*2.7),12*s,-10*s);r=t*5.2;h.look(3+7*math.sin(r),9*math.cos(r))
        h.expr({'tired':.6,'confused':.35},mouth_open=.16+.06*s,mouth_corner_puller=.25,eye_closure=blink(t,.9)*.6);h.apply();f=face_at(h);p=V((f.x*.55+.10*math.sin(t*1.3),f.y-.98,f.z+.0));hand_cam(c,p,(f.x*.90,f.y,f.z-.085),t,1.8,4.5*math.sin(t*2.1),seed=4);c.data.angle=rad(33);c.data.dof.focus_distance=(p-f).length
    return up,D
def sit(h,x=.13,f=-.42,z=.42,p=4):
    h.rot('root',p,0,0)
    for sd,s in(('L',1),('R',-1)): a=h.H['foot.'+sd];h.leg(sd,(s*x,f,a.z+z),foot=(0,0,s*6))
def hold(h,sd,pw,**k):  # hand to a world point (rig may be moved and turned)
    M=h.rig.rotation_euler.to_matrix().inverted();h.arm(sd,M@(V(pw)-V(h.rig.location)),**k)
def rest(h,x=.24,f=-.30,z=.62):  # hands on thighs when sitting
    for sd,s in(('L',1),('R',-1)): h.arm(sd,V((s*x,f,z))+V((0,0,.42)),pole=(s,.6,-.5),fingers=(-s*.25,-1,-.12),palm=(0,0,-1));h.curl(sd,16,8)
def shotcam(c,p,l,t,fov,foc=None,amt=.8,roll=0,seed=0): hand_cam(c,p,l,t,amt,roll,seed);c.data.angle=rad(fov);c.data.dof.focus_distance=(V(p)-V(foc if foc is not None else l)).length
def nightlight(): world((.06,.09,.18),.12)
def D1():  # too drunk to drive
    nightlight();_,wh=car();h=make('guy');h.rig.location=(0,.24,-.46);bokeh(26,3,(-3,4),(-14,-8),(.6,3.0));B2=bokeh(16,8,(-6,7),(4,12),(.7,2.6),(.06,.14));fl=box(40,40,.1,plain((.01,.012,.016),.4),(0,0,-.1))
    area((.25,-1.35,1.45),(0,.15,1.15),.5,7,(1,.72,.42));area((-1.3,-.4,1.5),(0,.2,1.1),.5,12,(.5,.68,1));area((.5,-.75,.62),(0,.2,1.15),.25,1.5,(1,.35,.25));sw=area((0,-3,1.5),(0,.2,1.15),.5,1,(1,.9,.75));c=cam((0,-1,1),(0,0,1),30,1,2.0);D=1.5
    def up(t):
        h.reset();n=kf(t,(0,.3),(.62,1),(.80,0),(1.5,.35));h.rot('root',-4,0,0);h.spine(4+5*n,3*n,0);h.head(2+24*n,8*n,3);h.look(5,0)
        for sd,s in(('L',1),('R',-1)):
            a=h.H['foot.'+sd];h.leg(sd,(s*.12,-.50,a.z+.44),foot=(-15,0,s*5));q=wh.location+V((s*.155,.02,.10));hold(h,sd,q+V((s*.02,.09,-.02)),pole=(s,.5,-.9),fingers=(-s*.35,-1,.35),palm=(-s*.4,-.3,-1));h.curl(sd,42,22)
        wh.rotation_euler=(rad(-68),0,rad(9*math.sin(t*4)));h.expr({'tired':1.0,'shock':.75*max(0,1-n*2.2)*(t>.6)},eye_closure=.55*n);h.apply();sw.location=(1.6-t*2.6,-3,1.6);sw.data.energy=30*max(0,1-abs(t-.75)/.45)
        for i,b in enumerate(B2): b.location.x+=(-.03 if i%2 else .03)
        p=(.30-.05*t,-.60-.03*t,1.22);f=face_at(h);shotcam(c,(.40-.05*t,-.93,1.25),(.03,.1,1.10),t,46,f,1.4,2*math.sin(t*3),5)
    return up,D
def E1():  # knocks the mug over
    kitchen();table((0,-.05,0),1.25,.75,.76,wood((.30,.17,.09),(.17,.085,.04),1,.32));h=make('guy');h.rig.location=(0,.62,-.42);m=mug();c=cam((0,-1.4,1.3),(0,.5,1.2),30,1.5,2.2);D=1.25
    rn=np.random.default_rng(6);RQ=rn.random((60,3));sp=[ball(.0025+.0075*rn.random()**2.5,plain((.05,.018,.006),.12)) for i in range(60)];pud=cyl(1,1,.0016,plain((.045,.016,.006),.16),(0,0,.7612),n=60)
    for v in pud.data.vertices: a=math.atan2(v.co.y,v.co.x);v.co.xy*=1+.13*math.sin(3*a+1)+.07*math.sin(7*a)
    area((.5,1.45,1.9),(0,.3,.9),1.1,55,(.85,.93,1));area((-1.6,-1.0,1.9),(0,.3,.9),1.0,34,(1,.90,.78))
    def up(t):
        h.reset();sit(h);h.spine(12,0,4);h.head(8,0,4);k=sm((t-.22)/.22);f=cl((t-.36)/.34);h.look(8,0)
        mp=V((-.05,-.02,.76));a=rad(92)*f**1.6;m.location=mp+V((.04*math.sin(a)+.05*f,-.01*f,.041*math.sin(a)));m.rotation_euler=(0,a,0)
        hold(h,'R',V((-.36,.10,.84)).lerp(V((.02,.03,.85)),k)+V((0,0,.02*math.sin(math.pi*k))),pole=(-1,.5,-.4),fingers=(.9,-.45,-.15),palm=(.15,-.2,-1));h.curl('R',18,10);hold(h,'L',(.30,.16,.80),pole=(1,.5,-.5),fingers=(-.6,-.8,0),palm=(0,0,-1));h.curl('L',20,10)
        g=max(0,t-.50)
        for i,b in enumerate(sp): r,q,w=RQ[i];x=.10+g*(.25+1.0*w);z=.80+g*(.5+.9*q)-4.9*g*g;b.location=(x,-.03+(r-.5)*.5*g*2,max(.763,z));b.hide_render=g<=0
        s=.001+.15*sm((t-.55)/.6);pud.location=(.13+s*.75,-.04,.7612);pud.scale=(s*1.25,s*.72,1);h.expr({'shock':.8*sm((t-.45)/.15)});h.apply();shotcam(c,(.12,-1.02,1.20),(.05,.10,.975),t,45,(.03,.1,.85),.8,0,6)
    return up,D
def livingroom(night=0):
    world((.30,.36,.48),.10 if night else .22);wl=paint((.20,.24,.20) if not night else (.14,.16,.17));wall(5.5,2.7,wl,(0,1.0,0),0,None,plain((.55,.53,.48),.5));wall(5,2.7,wl,(-2.6,-1,0),90);floor(6,5,wood((.18,.09,.045),(.09,.04,.02),1,.38,'X',.12),(0,-1,0));box(2.6,1.8,.02,fabric((.24,.10,.07),420),(0,-1.0,.01));sofa((0,.42,0),0,(.09,.17,.18))
    for i in range(3): frame(.46,.46,TXT+f'pic{i}.png',(-.62+i*.62,.98,1.72))
    stand((1.42,.55,0));lamp((1.42,.55,.6),1.6 if not night else 0)
def E2():  # everything is annoying: loud chewing next to him
    livingroom();h=make('guy');k=make('friend');h.rig.location=(-.27,.42,-.40);k.rig.location=(.36,.44,-.40);k.rig.rotation_euler=(0,0,rad(-6));bw=lathe([(0,0),(.05,0),(.105,.06),(.11,.075),(.104,.075),(.05,.012),(0,.012)],plain((.10,.22,.42),.25,0,.8));cr=[]
    for i in range(34): a=i*2.4;r=.085*math.sqrt((i+.5)/34);o=box(.036,.03,.003,plain((.62,.36,.07),.7),(r*math.cos(a),r*math.sin(a),.066+.02*(1-r/.085)),(i*37%50-25,i*53%50-25,i*71),bev=.001);cr.append(o)
    par(cr,bw);ch=box(.036,.03,.003,plain((.62,.36,.07),.7),bev=.001);area((-1.5,-1.9,2.0),(0,.3,1.0),1.0,46,(1,.90,.78));area((1.7,-.9,1.7),(0,.3,1.0),.6,16,(.65,.78,1));c=cam((0,-1.4,1.3),(0,.5,1.2),30,1.5,2.0);D=2.55
    def up(t):
        for q in(h,k): q.reset();sit(q,.15,-.46,.40,-6)
        e=(math.sin(t*2*math.pi*2.6)+1)/2;ang=sm((t-.35)/.5);h.spine(6,0,0);h.head(4+2*ang,3*ang,lr(-4,20,ang));h.look(lr(6,-1,ang),lr(0,20,ang));rest(h,.22,-.33,.60);h.expr({'tired':.35,'angry':.95*ang},eye_closure=blink(t,.2),nose_elevation=.5*ang,mouth_depression=.35*ang)
        bp=V((.36,.02,.63));bw.location=bp;g=kf(t,(0,0),(.40,1),(.55,1),(1.0,0),(1.35,0),(1.75,1),(1.9,1),(2.4,0));k.spine(5,0,0);k.head(2-3*g,0,-3);k.look(3,-3);hold(k,'L',bp+V((.13,.06,.045)),pole=(1,.5,-.5),fingers=(-.8,-.5,.0),palm=(-.5,0,.8));k.curl('L',30,14)
        mo=face_at(k)+V((-.02,-.05,-.085));hp=(bp+V((-.03,.05,.16))).lerp(mo+V((-.06,-.05,-.055)),g);hold(k,'R',hp,pole=(-1,.3,-.7),fingers=V((.5,-.35,-.8)).lerp(V((.45,.35,.75)),g),palm=V((.3,.9,-.2)).lerp(V((.3,.8,-.3)),g));k.curl('R',44,24);ch.location=mo+V((-.01,-.012,.0));ch.hide_render=not(.30<t<.55 or 1.66<t<1.9);ch.rotation_euler=(1.2,.2,.3)
        k.expr({'calm':1},mouth_open=.08+.22*e*(1-g)+.42*g,mouth_corner_puller=.25,cheek=0,eyebrows_up=.2);h.apply();k.apply();s=sm((t-1.0)/1.2);shotcam(c,(lr(-.02,-.06,s),lr(-1.78,-1.62,s),1.24),(lr(.07,.05,s),.35,lr(1.02,1.05,s)),t,lr(49,48,s),face_at(h),.7,0,7)
    return up,D
def F1():  # day three, feeling sick, hugging a bucket on the sofa
    livingroom();h=make('guy',tone=(.82,.95,.80));h.rig.location=(0,.40,-.40);bk=lathe([(0,0),(.105,0),(.145,.25),(.15,.255),(.142,.25),(.10,.01),(0,.01)],plain((.55,.10,.05),.35));area((-1.5,-1.9,2.0),(0,.3,1.0),1.0,34,(.90,.95,.86));area((1.7,-.9,1.7),(0,.3,1.0),.6,18,(.65,.80,1));c=cam((0,-1.4,1.3),(0,.5,1.2),30,1.5,2.0);D=2.0
    def up(t):
        h.reset();sit(h,.17,-.44,.40,2);g=kf(t,(0,0),(.7,0),(.95,1),(1.3,.2),(2,.45));sw=math.sin(t*2.6);h.spine(17+9*g,2*sw,0);h.head(6+13*g,4*sw,2);h.look(4,0);b=V((0,-.10,.52));bk.location=b
        for sd,s in(('L',1),('R',-1)): hold(h,sd,b+V((s*.165,.05,.16)),pole=(s,.4,-.7),fingers=(-s*.35,-1,-.15),palm=(-s,.25,0));h.curl(sd,26,14)
        h.expr({'worry':.9,'tired':.75},mouth_compression=.5*g,nose_compression=.3*g,eye_closure=blink(t,.45)*.5);h.apply();shotcam(c,(.16-.05*t,-1.28+.06*t,1.12),(0,.18,.92),t,38,face_at(h),.8,1.5*sw,8)
    return up,D
def noteswall():
    world((.5,.52,.55),.25);wl=paint((.36,.33,.27));wall(4,2.7,wl,(0,0,0),0);N=[(0,-.20,1.66,-5),(1,.03,1.71,4),(2,-.06,1.50,-3),(3,.25,1.55,7),(4,-.30,1.40,5),(5,.18,1.34,-6)]
    for i,x,z,a in N: o=pic(.19,.19,TXT+f'note{i}.png',(x,-.006,z),(84,0,0));o.rotation_euler=(rad(86),rad(a),0)
def F2():
    noteswall();area((-1.2,-1.2,2.2),(0,0,1.5),.4,26,(1,.88,.72));c=cam((0,-1,1.5),(0,0,1.5),30,1,2.8);D=1.4
    def up(t): k=t/D;shotcam(c,(lr(.10,.0,k),lr(-.98,-.70,k),1.50),(lr(.02,-.03,k),0,1.525),t,36,(0,0,1.52),.8,1,9)
    return up,D
def F3():
    noteswall();h=make('guy',tone=(.9,.97,.9));h.rig.location=(0,-.62,0);h.rig.rotation_euler=(0,0,rad(0));area((-1.1,-1.9,2.2),(0,-.6,1.5),.8,34,(1,.90,.78));area((1.4,-.9,1.9),(0,-.6,1.5),.5,18,(.7,.82,1));c=cam((0,-2,1.6),(0,-.6,1.5),30,1.2,2.0);D=1.85
    def up(t):
        h.reset();h.stand();q=math.sin(t*5.5);h.spine(3,3,0);h.head(-2,-7+2*q*.2,lr(-10,12,sm((t-.7)/.5)));h.look(lr(-6,1,sm(t/.8)),lr(-14,9,sm((t-.6)/.35)));hd=face_at(h);hold(h,'R',hd+V((-.135,.015,.035+.012*q)),pole=(-1,-.35,-.75),fingers=(.45,.30,.80),palm=(.85,.15,-.45));h.curl('R',34+8*q,14)
        h.expr({'confused':1.1,'tired':.35},eyebrows_inner_up=.3,eye_closure=blink(t,.62));h.apply();shotcam(c,(.06,-1.86+.05*t,1.60),(-.05,-.62,1.535),t,38,hd,.7,0,10)
    return up,D
def G1():  # the brain switches off
    world((.02,.03,.06),.5);e,b=brain((0,0,0),.10);area((-.5,-.55,.5),(0,0,0),.35,9,(1,.78,.66));area((.55,.35,.3),(0,0,0),.25,16,(.40,.62,1));area((.5,-.5,-.35),(0,0,0),.4,1.5,(.5,.6,1));rn=np.random.default_rng(2);S_=[]
    for i in range(46):
        a=rn.uniform(0,6.28);z=rn.uniform(-.35,.95);r=math.sqrt(max(0,1-z*z));n=V((r*math.cos(a)*.80,r*math.sin(a)*1.02,z*.76))*.101;m,_,g=newmat('sp');g.inputs['Emission Color'].default_value=(1,.62,.22,1);g.inputs['Base Color'].default_value=(.45,.16,.15,1);S_.append((ball(.0030,m,n),g,rn.uniform(0,6.28),rn.uniform(.6,1.9)));S_[-1][0].parent=e
    c=cam((0,-.6,.1),(0,0,0),30,.5,2.8);D=2.5
    def up(t):
        for o,g,ph,off in S_: v=max(0,math.sin(t*14+ph))**2 if t<off else 0;g.inputs['Emission Strength'].default_value=26*v+.02;o.scale=[.25+1.2*v]*3
        b.inputs['Emission Strength'].default_value=.16*(1-sm((t-.7)/1.1))*(1 if t<1.5 else .4+.6*(math.sin(t*50)>0));e.rotation_euler=(rad(4),0,rad(118+t*16));shotcam(c,(0,-.62+.03*t,.13),(0,0,-.020),t,32,(0,-.08,.03),.25,0,11)
    return up,D
def faceclose(tight,D,who='guy'):
    livingroom();h=make(who,tone=(.88,.96,.88),hi=1);h.rig.location=(0,.40,-.40);key=area((-1.1,-1.3,1.7),(0,.25,1.15),.6,17,(1,.90,.80));area((1.2,-.3,1.5),(0,.3,1.15),.5,15,(.55,.74,1));c=cam((0,-1.4,1.3),(0,.5,1.2),30,1.5,2.0)
    def up(t):
        h.reset();sit(h,.15,-.46,.40,0);rest(h,.22,-.33,.60);n=sm((t-.35)/.9)
        if tight: h.spine(6,0,0);h.head(4+3*math.sin(t*1.2),2,4);h.look(-1,-3+2*n);h.expr({'tired':.25},eye_opened_up=.22,eye_closure=max(0,.30*math.sin(t*2.2)));h.apply();f=face_at(h);e=f+V((.033,-.01,.0));shotcam(c,(f.x+.05,f.y-lr(.40,.25,t/D),f.z+.012),e,t,24,e,.35,0,12)
        else: h.spine(6+5*n,2*n,0);h.head(2+10*n,5*n,3);h.look(2-9*n,0);h.expr({'tired':.55},mouth_open=.14*n,eye_closure=-.0+blink(t,.22)*.7);h.apply();f=face_at(h);shotcam(c,(f.x+.10,f.y-1.0+.07*t,f.z+.03),(f.x+.01,f.y,f.z-.075),t,31,f,.6,0,13)
    return up,D
def H1():
    nightlight();livingroom(1);h=make('guy',tone=(.88,.96,.88));h.rig.location=(0,.40,-.40);area((-1.4,-1.0,1.5),(0,.25,1.15),.6,24,(.45,.64,1));area((1.0,-1.6,1.1),(0,.3,1.15),.4,5,(1,.70,.45));c=cam((0,-1.4,1.3),(0,.5,1.2),30,1.5,1.8);D=1.0
    def up(t):
        h.reset();sit(h,.15,-.46,.40,4);rest(h,.20,-.34,.61);n=sm((t-.12)/.3);h.spine(4-5*n,0,0);h.head(5-7*n,0,lr(12,-7,n));h.look(lr(4,-1,n),lr(6,-6,n));h.expr({'tired':.5*(1-n),'shock':.72*n},mouth_open=.02);h.apply();f=face_at(h);shotcam(c,(f.x-.16,f.y-1.02+.14*t,f.z-.02),(f.x,f.y,f.z-.07),t,33,f,.8,0,14)
    return up,D
def H2():  # somebody at the end of the hall ... nobody
    hall();S=bpy.context.scene;S.world.node_tree.nodes['Background'].inputs[1].default_value=.03
    L=[o for o in bpy.data.objects if o.type=='LIGHT'];G_=[o for o in bpy.data.objects if o.type=='MESH' and o.data.materials and o.data.materials[0].name.startswith('g')]
    h=make('friend',st=None);h.rig.location=(0,2.75,0);h.stand(out=.09);h.head(3,14,0);h.apply();dk=plain((.004,.004,.005),.9);P=[o for o in bpy.data.objects if o.parent==h.rig]
    for o in P:
        for i in range(len(o.data.materials)): o.data.materials[i]=dk
    ey=[ball(.011,glow((1,.95,.85),7),face_at(h)+V((s*.033,-.03,.0))) for s in(-1,1)];area((0,4.1,1.9),(0,2.5,1.2),.8,26,(.45,.62,1));c=cam((0,-2.5,1.5),(0,3,1.3),30,3,4.0);D=2.2
    def up(t):
        on=.62<t<1.45;fk=(t<.30 or .40<t<.48 or .70<t<1.32 or t>1.56);e=(9 if fk else 1.2)*(1-.12*(math.sin(t*61)>.3))
        for o in L:
            if o.data.type=='POINT': o.data.energy=e
        for o in P+ey: o.hide_render=not on
        glow((1,.72,.40),4.5).node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=4 if fk else .3
        shotcam(c,(.05,-1.2+.42*t,1.50),(0,3,1.22),t,30,(0,2.7,1.4),1.6,1.2*math.sin(t*2),15)
    return up,D
def sixties(night=0):
    world((.50,.56,.66),.22);wl=paint((.42,.36,.22));wall(5,2.7,wl,(0,1.5,0),0,(-.9,1.6,1.1,1.2),plain((.60,.56,.48),.5));wall(5,2.7,wl,(2.2,0,0),-90);floor(6,5,wood((.24,.13,.06),(.12,.06,.03),1,.35,'X',.10));pic(5,5,TXT+'garden.png',(-1.2,4.2,1.9),(90,0,0),em=2.3);cu=fabric((.46,.36,.20),700,.95,.04);curtain(.34,1.75,cu,(-1.62,1.42,.70),(0,0,0),1);curtain(.34,1.75,cu,(-.18,1.42,.70),(0,0,0),2)
def I1():
    sixties();wd=wood((.26,.14,.06),(.14,.07,.03),1,.3);table((0,-.05,0),1.3,.70,.76,wd);chair((0,.72,0),0,wd);h=make('randy');h.rig.location=(0,.62,-.42);bs=[box(.24,.17,.035,plain(q,.5),(-.40+.01*i,.05,.778+.036*i),(0,0,8*i-10),bev=.004) for i,q in enumerate([(.30,.05,.04),(.06,.14,.24),(.32,.22,.07)])]
    lathe([(0,0),(.05,0),(.052,.02),(.018,.05),(.014,.12),(.05,.17),(.052,.20),(0,.20)],plain((.40,.42,.44),.2,1),(.44,.10,.76));nb=box(.30,.21,.012,plain((.62,.60,.54),.8),(.03,-.08,.766),(0,0,-4));pe=cyl(.004,.004,.16,plain((.60,.36,.03),.4));frame(.50,.62,TXT+'cal0.png',(.62,1.48,1.62))
    area((-1.0,1.3,1.8),(0,.4,1.1),1.1,45,(1,.93,.80));area((-1.5,-1.3,1.9),(0,.4,1.1),1.0,30,(1,.88,.70));area((1.7,-.9,1.4),(0,.4,1),1.2,7,(.75,.86,1));c=cam((0,-1.4,1.3),(0,.5,1.2),30,1.5,1.9);D=2.7
    def up(t):
        h.reset();sit(h);n=sm((t-1.2)/.45);h.spine(lr(15,4,n),0,0);h.head(lr(16,-3,n),0,lr(3,-4,n));h.look(lr(12,1,n),lr(4,-3,n));w=math.sin(t*17)*(1-n);hp=V((-.07+.012*w+.03*t*(1-n),.0+.004*w,.815));hold(h,'R',hp+V((-.045,.07,.0)),pole=(-1,.5,-.5),fingers=(.65,-.75,-.12),palm=(.35,.1,-.9));h.curl('R',42,26);pe.location=hp+V((.055,-.005,.032));pe.rotation_euler=(rad(28),rad(-22),0);hold(h,'L',(.20,.06,.80),pole=(1,.5,-.5),fingers=(-.7,-.7,0),palm=(0,0,-1));h.curl('L',16,8)
        h.expr({'smile':.75*n,'calm':1-n},eyebrows_up=.45*n,eye_closure=blink(t,.7,1.35));h.apply();k=t/D;shotcam(c,(lr(-.30,-.14,k),lr(-1.22,-1.02,k),1.34),(.01,.5,1.12),t,34,face_at(h),.6,0,16)
    return up,D
def I2():
    sixties();table((0,.55,0),1.7,.70,.76,wood((.30,.17,.08),(.17,.09,.04),1,.35));bd=par([box(1.02,.02,.78,plain((.55,.48,.36),.8),(0,.012,0)),pic(.98,.735,TXT+'fair.png',(0,0,0))],empty((.17,.72,1.20),(-6,0,0)));h=make('randy');h.rig.location=(-.46,.08,0);h.rig.rotation_euler=(0,0,rad(20));area((-1.6,-1.6,2.1),(0,.2,1.3),1.0,48,(1,.90,.74));area((1.6,-.9,2.0),(0,.4,1.2),.8,18,(.75,.86,1));c=cam((0,-1.4,1.3),(0,.5,1.2),30,1.5,3.2);D=3.0
    def up(t):
        h.reset();h.stand();g=sm((t-.5)/.45);h.spine(0,0,-3);h.head(-2,3,lr(-14,4,sm((t-1.4)/.4)));h.look(0,lr(-6,2,g));q=h.fk('wrist.L')[1];M=h.rig.rotation_euler.to_matrix();qw=V(h.rig.location)+M@q;hold(h,'L',qw.lerp(V((-.10,.40,1.27)),g),pole=(.8,-.1,-1),fingers=V((0,-.1,-1)).lerp(V((.85,.45,.18)),g),palm=V((-1,0,0)).lerp(V((-.2,.5,.9)),g));h.curl('L',10,6)
        h.expr({'smile':.9},mouth_open=.10*max(0,math.sin(t*11))*(t>.6),eye_closure=blink(t,1.3));h.apply();k=t/D;shotcam(c,(lr(-.10,-.16,k),lr(-1.90,-1.74,k),1.46),(lr(-.05,-.09,k),.4,1.20),t,50,face_at(h)+V((0,.1,0)),.6,0,17)
    return up,D
def J():  # days crossed off
    world((.5,.52,.55),.2);wall(4,2.7,paint((.42,.36,.22)),(0,0,0),0);im=[bpy.data.images.load(TXT+f'cal{i}.png') for i in range(12)];o=pic(.50,.611,TXT+'cal0.png',(0,-.012,1.5),(90,0,0));nd=next(n for n in o.data.materials[0].node_tree.nodes if n.type=='TEX_IMAGE');mats=[]
    os_=[]
    for i in range(12): q=pic(.50,.611,TXT+f'cal{i}.png',(0,-.012,1.5),(90,0,0));os_.append(q)
    bpy.data.objects.remove(o);cyl(.008,.008,.02,metal_(),(0,-.02,1.79),(90,0,0));area((-1.1,-1.0,2.3),(0,0,1.5),.4,22,(1,.88,.72));sd=area((.9,-1.3,1.6),(0,0,1.5),.5,6,(.7,.82,1));c=cam((0,-1,1.5),(0,0,1.5),30,1,2.8);D=2.0
    def up(t):
        n=min(11,int(cl((t-.12)/1.35)*11.01))
        for i,q in enumerate(os_): q.hide_render=i!=n
        k=t/D;shotcam(c,(lr(.13,.02,k),lr(-1.05,-.86,k),1.52),(0,0,1.475),t,50,(0,0,1.5),.7,lr(2,0,k),18)
    return up,D
metal_=lambda:plain((.5,.36,.12),.25,1)
def K1():  # basketball at night to stay awake
    world((.22,.34,.62),.30);floor(30,30,paint((.10,.105,.11),.85,.6,60));hoop((0,2.6,0));wall(9,3.2,paint((.30,.32,.30)),(0,3.4,0),0,None,plain((.5,.5,.47),.5));[box(9,.02,.012,plain((.18,.19,.18),.9),(0,3.39,.2+i*.2)) for i in range(15)];box(2.6,.06,2.2,plain((.46,.45,.41),.5),(-2.6,3.38,1.1))
    h=make('randy');k=make('friend');bl=bball();area((-2.6,-2.2,3.4),(0,.4,1.2),1.2,150,(1,.84,.60));area((-.6,-3.0,1.6),(0,.2,1.1),1.2,38,(1,.9,.78));area((2.8,2.4,3.0),(0,.4,1.2),.8,150,(.45,.65,1));c=cam((0,-3,1.3),(0,.4,1.2),30,2.5,2.0);D=1.85;h.rig.location=(-.28,-.05,0);h.rig.rotation_euler=(0,0,rad(22));k.rig.location=(.52,.72,0);k.rig.rotation_euler=(0,0,rad(-32))
    def up(t):
        for q,s0 in((h,1),(k,-1)):
            q.reset();b=math.sin(t*2*math.pi*1.7+(0 if s0>0 else 1))*.02;q.loc=V((0,0,-.15+b));q.rot('root',14,0,0);q.spine(9,0,0)
            for sd,s in(('L',1),('R',-1)): a=q.H['foot.'+sd];q.leg(sd,(s*.20,a.y+s*s0*.13,a.z),pole=(s*.25,-1,0),foot=(0,0,s*16))
        u=(t*1.9+.12)%1;hi=.78;z=.13+(hi-.13)*abs(2*((u+.5)%1)-1)**.62;z=.13+(hi-.13)*(1-(2*u-1)**2) if 0 else .13+(hi-.13)*(1-(1-abs(2*u-1))**1.6);bp=V((-.63,-.42,z));bl.location=bp;bl.rotation_euler=(t*9,.3,0)
        hz=max(z+.135,.80+.05*math.sin(t*12));hold(h,'R',(bp.x,bp.y+.13,min(hz,.93)),pole=(-1,.8,.1),fingers=(.05,-1,-.10),palm=(0,-.1,-1));h.curl('R',14,8,3);hold(h,'L',(.06,-.45,1.10),pole=(1,.4,-.5),fingers=(-.5,-.7,.35),palm=(.2,-.7,-.6));h.curl('L',22,10)
        h.head(-14,0,-12);h.look(2,-10);h.expr({'grin':.55,'tired':.55},eye_closure=blink(t,.9)*.5);w=math.sin(t*8)
        hold(k,'L',(.78,.12+.03*w,1.42+.05*w),pole=(1,.4,-.4),fingers=(-.15,-.35,1),palm=(-.2,-1,-.2));hold(k,'R',(.14,.22,1.18-.05*w),pole=(-1,.3,-.5),fingers=(-.4,-.6,.7),palm=(0,-1,-.4));k.curl('L',12,6,4);k.curl('R',12,6,4);k.head(-12,0,8);k.look(3,6);k.expr({'grin':1});h.apply();k.apply();shotcam(c,(-.40+.12*t,-2.65+.12*t,1.02),(-.13,.2,1.10),t,50,face_at(h),1.6,-2,19)
    return up,D
def arcade():
    world((.30,.16,.42),.10);wall(5,2.7,paint((.16,.07,.10)),(0,1.35,0),0);wall(5,2.7,paint((.16,.07,.10)),(-2,0,0),90);wall(5,2.7,paint((.16,.07,.10)),(2,0,0),-90);floor(5,6,wood((.12,.06,.04),(.06,.03,.02),1,.3,'Y',.12));[box(.05,.03,.9,glow(q,5),(x,1.32,1.9),(0,30*s,0),bev=.01) for q,x,s in(((1,.15,.35),-1.2,1),((.2,.55,1),-1.0,1),((1,.6,.15),1.15,-1))]
def pinupd(g,t):
    x=.10*math.sin(t*5.1)+.05*math.sin(t*11);y=.05+.33*math.sin(t*3.7+.6);g['ball'].location=(x,y,.118)
    for i,b in enumerate(g['bump']): b.inputs['Emission Strength'].default_value=1+16*max(0,math.sin(t*13+i*1.9))**6
    for i,e in enumerate(g['fl']): s=1 if i else -1;k=max(0,math.sin(t*9+i*2.2))**4;e.rotation_euler=(0,0,rad(s*(24-52*k)))
def K2():
    arcade();_,g=pinball((0,0,0),0,0);area((-.8,-.9,2.0),(0,0,1),.5,20,(1,.80,.60));area((.9,.2,1.8),(0,0,1),.4,14,(.4,.55,1));c=cam((0,-1,1.6),(0,0,1),30,1,2.4);D=.95
    def up(t): pinupd(g,t+.3);shotcam(c,(.13-.05*t,-.86,1.40),(0,-.10,.98),t,42,(0,-.12,1.0),1,3,20)
    return up,D
def L1():  # Randy beats the scientist
    arcade();_,g=pinball((0,0,0),0,1);h=make('randy');k=make('doc');h.rig.location=(0,1.02+.0,0);area((-1.2,-1.0,2.1),(0,-.9,1.4),.7,30,(1,.80,.62));area((1.4,-.2,1.9),(0,-.9,1.4),.5,30,(.42,.55,1));area((0,-.35,1.15),(0,-.9,1.5),.4,5,(1,.45,.6));h.rig.location=(-.05,-1.12,0);h.rig.rotation_euler=(0,0,rad(180));k.rig.location=(.47,-1.10,0);k.rig.rotation_euler=(0,0,rad(196));c=cam((0,0,1.6),(0,-1,1.4),30,1.2,2.2);D=1.95
    def up(t):
        pinupd(g,t);h.reset();k.reset();h.stand();k.stand();w=sm((t-.95)/.25);h.spine(lr(13,-3,w),0,0);h.head(lr(6,-6,w),0,lr(0,-6,w));h.look(lr(9,0,w),lr(0,-5,w))
        for sd,s in(('L',-1),('R',1)): a=V((s*.33-.0,-.68,.93+.006*math.sin(t*30+s)));b=face_at(h)+V((s*.20,.03,.27));hold(h,sd,a.lerp(b,w),pole=(-s*-1*0+(1 if sd=='L' else -1),.5,-.5),fingers=V((0,-1,-.1)).lerp(V((0,.1,1)),w),palm=V((-1 if sd=='L' else 1,0,-.2)).lerp(V((0,-1,0)),w));h.curl(sd,lr(30,82,w),lr(14,40,w))
        h.expr({'grin':1.0*w,'tired':.4*(1-w)},mouth_open=.38*w,mouth_compression=.4*(1-w));k.spine(5,0,0);k.head(4,0,lr(20,12,w));k.look(5,lr(14,4,w));hd=face_at(k);k.expr({'shock':.8*w,'worry':.5*(1-w)});h.apply();k.apply();shotcam(c,(.22,.42-.05*t,1.60),(.150,-1.05,1.40),t,59,face_at(h),1.0,0,21)
    return up,D
def L2():
    arcade();_,g=pinball((0,0,0),0,1);area((-.8,-.9,2.2),(0,.5,1.4),.5,12,(1,.80,.60));c=cam((0,-1,1.6),(0,.6,1.4),30,1,2.6);D=1.85;fx=[box(.018,.018,.002,plain([(.8,.1,.1),(.9,.7,.1),(.1,.4,.9),(.1,.7,.3)][i%4],.4),bev=0) for i in range(60)];rn=np.random.default_rng(7);F=[(rn.uniform(-.45,.45),rn.uniform(-.25,.42),rn.uniform(1.7,3.1),rn.uniform(.5,.9),rn.uniform(0,6)) for _ in fx]
    def up(t):
        pinupd(g,t)
        for o,(x,y,z,v,r) in zip(fx,F): o.location=(x+.03*math.sin(t*5+r),y,z-v*t);o.rotation_euler=(t*6+r,t*4+r,r)
        k=t/D;shotcam(c,(lr(-.10,.02,k),lr(-.72,-.58,k),1.56),(0,.55,1.41),t,48,(0,.52,1.43),.8,lr(-3,0,k),22)
    return up,D
def M():  # barely think straight
    sixties();wd=wood((.26,.14,.06),(.14,.07,.03),1,.3);table((.0,-.02,0),1.3,.70,.76,wd);chair((-.32,.75,0),0,wd);h=make('randy',tone=(.9,.95,.9));k=make('doc');h.rig.location=(-.32,.62,-.42);k.rig.location=(.48,.56,-.42);k.rig.rotation_euler=(0,0,rad(-34));cb=par([box(.23,.012,.31,wood((.30,.17,.07),(.18,.09,.03)),(0,0,0),bev=.003),box(.205,.003,.27,plain((.66,.65,.61),.8),(0,-.008,-.01),bev=0),box(.08,.014,.02,plain((.6,.6,.62),.2,1),(0,-.01,.145))],empty())
    area((-1.0,1.3,1.8),(0,.4,1.1),1.1,38,(1,.93,.80));area((-1.5,-1.3,1.9),(0,.4,1.1),1.0,28,(1,.88,.70));area((1.7,-.9,1.4),(0,.4,1),1.2,8,(.75,.86,1));c=cam((0,-1.4,1.3),(0,.5,1.2),30,1.5,2.0);D=2.4
    def up(t):
        for q in(h,k): q.reset();sit(q)
        s=math.sin(t*2.0);n=kf(t,(0,.0),(1.2,.75),(1.45,.0),(2.4,.55));h.spine(5+5*n,4*s,0);h.head(-4+13*n,7*s,-3);h.look(5-4*n,4*math.sin(t*1.3));hold(h,'L',(-.06,.10,.80),pole=(1,.5,-.5),fingers=(-.6,-.8,0),palm=(0,0,-1));hold(h,'R',(-.54,.10,.80),pole=(-1,.5,-.5),fingers=(.6,-.8,0),palm=(0,0,-1));h.curl('L',18,8);h.curl('R',18,8);h.expr({'tired':1.0+.15*n},mouth_open=.12+.10*n)
        cp=V((.36,.10,1.0));cb.location=cp;cb.rotation_euler=(rad(-32),0,rad(150));hold(k,'L',cp+V((.13,.05,-.07)),pole=(1,.5,-.6),fingers=(-.8,-.3,.35),palm=(-.3,-.6,.8));k.curl('L',34,16);w=math.sin(t*16)*(t<1.3);hold(k,'R',cp+V((-.03+.012*w,.10,.02)),pole=(-1,.4,-.4),fingers=(.4,-.75,-.4),palm=(.5,.2,-.8));k.curl('R',44,26);m=sm((t-1.3)/.3);k.spine(6,0,0);k.head(lr(15,2,m),0,lr(4,-26,m));k.look(lr(12,2,m),lr(0,-10,m));k.expr({'worry':.9*m,'calm':1-m},eye_closure=blink(t,1.25));h.apply();k.apply();f=face_at(h);p=t/D;shotcam(c,(lr(.02,-.02,p),lr(-1.60,-1.46,p),1.30),(lr(.08,.04,p),.45,1.03),t,53,f,.7,1.5*s,23)
    return up,D
def bedroom(who,blank=(.055,.095,.17),wallc=(.10,.16,.20),lampon=0,D=2,frames=34,clk=True,by=-.27):
    world((.10,.16,.32),.10);wd=wood();wl=paint(wallc);wall(4.6,2.7,wl,(2.0,-.3,0),-90,(0.55,1.45,1.0,1.25),plain((.6,.59,.55),.5));wall(4.6,2.7,wl,(0,1.32,0),0);floor(5,5,wood((.16,.08,.04),(.08,.035,.017),1,.38,'Y',.13));pic(3.4,3.4,TXT+'night.png',(3.6,-1.0,2.0),(90,0,-90),em=1.1);bed(wd=wd);stand((1.02,.92,0),wd);lp=lamp((1.16,1.04,.6),lampon)
    if clk: par([box(.23,.09,.10,plain((.02,.02,.022),.3,0,.4),(0,0,.05),bev=.018,seg=4),pic(.195,.079,TXT+'clock.png',(0,-.0457,.05),em=2.6)],empty((.93,.80,.6),(0,0,-58)))
    soft(.68,.44,.19,fabric((.60,.62,.66)),(0,.76,.60),dent=(0,-.02,.055),seed=2);h=make(who);h.rig.rotation_euler=(rad(-90),0,0);h.rig.location=(0,.74-h.eyeh.z-.05,.645)
    def base():
        h.reset()
        for sd,x in(('L',1),('R',-1)): h.arm(sd,(x*.10,-.215,h.hgt*.62),pole=(x,.35,-.25),fingers=(-x*1,.0,.12),palm=(0,.9,-.2));h.curl(sd,14,8);a=h.H['foot.'+sd];h.leg(sd,(x*.10,a.y,a.z),foot=(28,0,x*14))
    base();h.head(9,0,0);h.apply();bpy.context.view_layer.update()
    for o in [h.body]+h.parts: o.modifiers['sub'].show_viewport=False
    h.strands.hide_viewport=True;cs=solidcopy([h.body]+h.parts);m=box(1.40,2.0,.24,None,(0,0,.40));m.hide_render=True;bl=cloth(1.95,1.62,fabric(blank,700),(0,by,1.00),cs+[m],frames)
    for o in cs+[m]: bpy.data.objects.remove(o)
    h.strands.hide_viewport=False;return h,base,lp,bl
def breathe(bl): 
    bl.shape_key_add(name='Basis');k=bl.shape_key_add(name='br');n=len(k.data);a=np.zeros(n*3,np.float32);k.data.foreach_get('co',a);a=a.reshape(-1,3);a[:,2]+=.013*np.exp(-(a[:,0]/.22)**2-((a[:,1]-(.35))/.32)**2)*(a[:,2]>.0);k.data.foreach_set('co',a.ravel());k.value=0;return k
def N1():  # fourteen hours
    h,base,_,bl=bedroom('randy',(.26,.10,.05),(.24,.20,.13),0,clk=False);br=breathe(bl);area((1.75,-.9,1.75),(0,.6,.6),1.0,75,(1,.86,.62));area((-1.5,-.5,1.7),(0,.75,.65),.9,10,(.72,.80,1));c=cam((-.98,.12,1.05),(0,.7,.7),30,1.1,2.4);D=2.45
    def up(t):
        base();s=math.sin(t*2.3);h.head(8+.6*s,3,-26);h.expr({'sleep':1},mouth_open=.05+.03*s);h.apply();br.value=.5+.5*s;k=t/D;shotcam(c,(lr(-1.02,-.92,k),lr(.0,.12,k),1.16),(.12,.64,.72),t,37,(-.03,.70,.77),.4,0,24)
    return up,D
def N2():  # the hours fly by
    world((.5,.5,.5),.2);wall(4,2.7,paint((.30,.24,.15)),(0,0,0),0);rim=lathe([(.205,0),(.235,.004),(.24,.03),(.225,.045),(.205,.04)],plain((.32,.18,.05),.25,1,.4),(0,-.002,1.5));rim.rotation_euler=(rad(90),0,0);me=pic(.42,.42,TXT+'face.png',(0,-.018,1.5));bm=bmesh.new();bmesh.ops.create_circle(bm,cap_ends=True,radius=.208,segments=64);uv=bm.loops.layers.uv.new()
    for f in bm.faces:
        for l in f.loops: l[uv].uv=(l.vert.co.x/.42+.5,l.vert.co.y/.42+.5)
    m0=me.data.materials[0];bm.to_mesh(me.data);bm.free();bk=plain((.02,.02,.022),.35);H=par([box(.013,.006,.125,bk,(0,0,.05),bev=.003)],empty((0,-.026,1.5)));M_=par([box(.009,.006,.185,bk,(0,0,.08),bev=.003)],empty((0,-.034,1.5)));c_=cyl(.011,.011,.02,plain((.32,.18,.05),.25,1),(0,-.034,1.5),(90,0,0));lt=area((-1.0,-1.1,2.3),(0,0,1.5),.35,20,(1,.86,.66));c=cam((0,-1,1.5),(0,0,1.5),30,1,3);D=1.45
    def up(t):
        hr=9+14*sm(t/1.3);H.rotation_euler=(0,rad(hr*30),0);M_.rotation_euler=(0,rad(hr*360),0);g=.5-.5*math.cos(hr/12*math.pi*2);lt.data.energy=8+16*g;lt.location.x=-1.1+2.0*sm(t/1.4);shotcam(c,(.10,-.92+.08*t,1.52),(0,0,1.485),t,35,(0,0,1.5),.5,0,25)
    return up,D
def N3():  # decades later, wide awake again
    h,base,_,bl=bedroom('old',(.10,.13,.12),(.16,.18,.17),0);br=breathe(bl);area((1.75,-.9,1.75),(0,.6,.6),1.0,58,(.50,.68,1.0));area((-1.5,-.5,1.7),(0,.75,.65),.9,11,(.62,.74,1));area((1.2,1.1,1.5),(.1,.75,.65),.35,5,(1,.62,.32));c=cam((-.98,.12,1.05),(0,.7,.7),30,1.1,2.4);D=3.25
    def up(t):
        base();r=sm((t-1.3)/.7);s=math.sin(t*1.9);h.head(9,2,lr(-6,-36,r));h.look(lr(-4,2,r),lr(0,-11,r)+1.2*math.sin(t*5));h.expr({'worry':.8,'tired':.25},eye_opened_up=.35,eye_closure=blink(t,.7,1.45,2.5));h.apply();br.value=.5+.5*s;k=t/D;shotcam(c,(lr(-1.10,-.94,k),lr(.0,.14,k),lr(1.20,1.12,k)),(.14,.66,.70),t,37,(-.02,.70,.78),.5,0,26)
    return up,D
def desk():
    world((.45,.46,.5),.16);box(3,2,.05,wood((.24,.12,.055),(.12,.055,.025),1,.32),(0,0,-.025));bs=[(.10,.04,.03),(.05,.09,.16),(.16,.11,.04)];[box(.30,.21,.045,plain(q,.6),(.46+.01*i,.30,.0225+.046*i),(0,0,12*i-8),bev=.006) for i,q in enumerate(bs)];lamp((-.44,.42,0),1.2)
def O1():
    desk();b=empty((0,0,0),(0,0,-7));P=[box(.31,.43,.045,plain((.62,.58,.48),.8),(.004,0,.024),bev=.004),box(.32,.44,.005,plain((.02,.075,.06),.4,0,.3),(0,0,.0025),bev=.002),box(.32,.44,.005,plain((.02,.075,.06),.4,0,.3),(0,0,.0495),bev=.002),box(.012,.44,.05,plain((.02,.075,.06),.4,0,.3),(-.157,0,.025),bev=.005),pic(.31,.43,TXT+'book.png',(0,0,.0525),(0,0,0),r=.35)];par(P,b);area((.8,-.6,1.2),(0,0,0),.6,14,(1,.90,.76));area((-.9,.7,.9),(0,0,0),.4,9,(.7,.82,1));c=cam((0,-.6,.6),(0,0,0),30,.8,2.6);D=2.15
    def up(t): k=sm(t/.55);b.location=(0,.0,.34*(1-k)**2);b.rotation_euler=(rad(14*(1-k)),0,rad(-7+10*(1-k)));shotcam(c,(.05-.03*t,-.60+.05*t,.62-.03*t),(0,-.01,.04),t,38,(0,-.05,.05),.5+2*max(0,1-abs(t-.6)/.15),0,27)
    return up,D
def O2():
    desk();a=pic(.42,.546,TXT+'page.png',(0,0,.004),(0,0,4),r=.8);b=pic(.42,.546,TXT+'page2.png',(0,0,.0042),(0,0,4),r=.8);st=par([lathe([(0,.10),(.022,.10),(.030,.14),(.018,.19),(.028,.23),(.03,.25),(0,.262)],wood((.30,.12,.05),(.16,.06,.02),1,.25)),box(.30,.13,.04,wood((.30,.12,.05),(.16,.06,.02),1,.25),(0,0,.085)),box(.29,.12,.06,plain((.10,.02,.02),.7),(0,0,.035))],empty());area((.8,-.6,1.2),(0,0,0),.6,15,(1,.90,.76));area((-.9,.7,.9),(0,0,0),.4,9,(.7,.82,1));c=cam((0,-.6,.6),(0,0,0),30,.8,3);D=2.1
    def up(t):
        z=kf(t,(0,.34),(.30,.34),(.46,.0),(.62,.0),(.95,.5));st.location=(0+.35*sm((t-.62)/.35),.0,z+.004);st.rotation_euler=(0,0,rad(18));b.hide_render=t<.47;a.hide_render=not b.hide_render;j=3*max(0,1-abs(t-.52)/.12);k=t/D;shotcam(c,(.04,lr(-.50,-.42,k),lr(.66,.60,k)),(0,-.01,0),t,48,(0,0,.0),.5+j,lr(-2,1,k),28)
    return up,D
def P1():  # phone glow in bed -> phone down -> asleep, lamp off
    h,base,lp,bl=bedroom('guy',(.055,.095,.17),(.10,.16,.20),1.5,clk=False,by=-.50);br=breathe(bl);area((1.75,-.9,1.75),(0,.6,.6),1.0,34,(.50,.68,1.0));area((-1.5,-.5,1.7),(0,.75,.65),.9,7,(.62,.74,1));wm=area((1.1,1.0,1.35),(0,.72,.7),.4,14,(1,.66,.36));ph=par([box(.076,.158,.009,plain((.02,.02,.022),.2,0,.6),(0,0,0),bev=.004),pic(.071,.152,TXT+'phone.png',(0,0,-.0048),(180,0,0),em=1.6)],empty());gl=area((0,.62,1.02),(0,.70,.75),.10,1.6,(.60,.75,1));fl=area((-1.2,-.4,1.5),(-.1,.45,.95),.5,5,(1,.86,.74));c=cam((-.98,.12,1.05),(0,.7,.7),30,1.1,2.4);SHD=[m for m in bpy.data.materials if m.name.startswith('shade')];pt=[o for o in bpy.data.objects if o.type=='LIGHT' and o.data.type=='POINT'];D=5.2;t2=2.35
    def up(t):
        base();n=sm((t-1.9)/.55);s=math.sin(t*2.1);h.head(lr(17,8,n),3*n,lr(-6,-30,n));h.look(lr(11,2,n),0);pp=V((-.02,.50,1.02)).lerp(V((-.30,.20,.80)),n);ph.location=pp;ph.rotation_euler=(rad(lr(-38,0,n)),0,rad(180));off=n>.6;ph.hide_render=False
        q=V((0,.616,-.788));f0=V((.42,.72,.56)).normalized();w=(V(pp)-f0*.092-q*.030).lerp(V(pp)+V((-.045,-.10,-.02)),n);M=h.rig.rotation_euler.to_matrix().inverted();h.arm('R',M@(w-V(h.rig.location)),pole=(-1,.2,-.6),fingers=M@f0.lerp(V((.25,.9,.25)),n),palm=M@q.lerp(V((.5,-.1,.6)),n));h.curl('R',lr(14,34,n),20);fl.data.energy=5*(1-n)
        on=t<3.35;[setattr(o.data,'energy',13.5 if on else 0) for o in pt];[m.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].__setattr__('default_value',1.5 if on else 0) for m in SHD];wm.data.energy=14 if on else 0;gl.data.energy=1.6*(1-n)
        y=kf(t,(0,0),(1.5,0),(2.4,.65),(2.9,1),(6,1));h.expr({'tired':.5*(1-y),'smile':.35*n},eye_closure=y+blink(t,.8)*(1-y),mouth_open=.04*n);h.apply();br.value=.5+.5*s;k=t/D;shotcam(c,(lr(-1.06,-.95,k),lr(.0,.10,k),lr(1.22,1.14,k)),(.11,.62,.76),t,39,(-.02,.70,.78),.5,0,29)
    return up,D
def phonescreen():  # the phone shows this very film
    import glob;from PIL import Image;f=TXT+'phone2.png';g=sorted(glob.glob(os.path.expanduser('~/shorts/films/sleep/draft/A_0028.png')))
    if not g: return f if os.path.exists(f) else TXT+'phone.png'
    a=Image.open(TXT+'phone.png').convert('RGB');b=Image.open(g[0]).convert('RGB');w,h=a.size;k=max(w/b.width,h/b.height);b=b.resize((int(b.width*k)+1,int(b.height*k)+1));b=b.crop(((b.width-w)//2,(b.height-h)//2,(b.width-w)//2+w,(b.height-h)//2+h));m=a.crop((0,int(h*.90),w,h));b=b.point(lambda v:min(255,int(v*1.35)));q=Image.new('RGB',(w,h));q.paste(b,(0,0));q.paste(m,(0,int(h*.90)));q.save(f);return f
def P2():  # phone insert: finish this video
    nightlight();soft(1.6,1.4,.30,fabric((.055,.095,.17),700),(0,.2,-.32),wr=.05,seed=5);h=make('guy',st=None);h.rig.location=(-.02,-.52,-1.36);ph=par([box(.076,.158,.009,plain((.02,.02,.022),.2,0,.6),(0,0,0),bev=.004),pic(.071,.152,phonescreen(),(0,0,.0048),(0,0,0),em=1.35)],empty());area((-.6,.5,.7),(0,0,0),.4,5,(1,.66,.36));area((.7,.6,.7),(0,0,0),.4,6,(.45,.62,1));c=cam((0,-.4,.4),(0,0,0),30,.5,2.8);D=.95;h.rig.rotation_euler=(0,0,rad(180))
    def up(t):
        h.reset();ph.location=(0,.02,.03);ph.rotation_euler=(rad(34),0,rad(4));hold(h,'R',(.040,-.018,-.096),pole=(-1,.4,-.7),fingers=(.06,-1,.66),palm=(.05,.55,.83));h.curl('R',0,34,0,(34,38,42,46));h.apply();shotcam(c,(.0,-.26+.02*t,.29),(.004,.02,.022),t,40,(0,.02,.03),.6,1,30)
    return up,D

FN=dict(A=A,B=B_,C1=C1,C2=C2,D1=D1,E1=E1,E2=E2,F1=F1,F2=F2,F3=F3,G1=G1,G2=lambda:faceclose(0,2.3),G3=lambda:faceclose(1,1.8),H1=H1,H2=H2,I1=I1,I2=I2,J=J,K1=K1,K2=K2,L1=L1,L2=L2,M=M,N1=N1,N2=N2,N3=N3,O1=O1,O2=O2,P1=P1,P2=P2)
SPEED=.9   # shot time per second of film
# (shot, start in film seconds, first frame inside the shot)
CUTS=[('A', 0.0, 0), ('B', 2.25, 0), ('C1', 5.0, 0), ('C2', 7.542, 0), ('D1', 9.5, 0), ('E1', 11.0, 0), ('E2', 12.333, 0), ('F1', 15.0, 0), ('F2', 16.0, 0), ('F3', 17.042, 0), ('G1', 18.917, 0), ('G2', 21.292, 0), ('G3', 23.292, 0), ('H1', 25.167, 0), ('H2', 26.125, 0), ('I1', 28.667, 0), ('I2', 31.667, 0), ('J', 34.958, 0), ('K1', 37.625, 0), ('K2', 39.958, 0), ('L1', 41.0, 0), ('L2', 42.875, 0), ('M', 44.958, 0), ('N1', 48.083, 0), ('N2', 50.875, 0), ('N3', 52.083, 0), ('O1', 55.792, 0), ('O2', 58.625, 0), ('P1', 60.958, 0), ('P2', 62.75, 0), ('P1', 64.125, 47)]
