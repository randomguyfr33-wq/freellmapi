# rooms and body helpers shared by all films (metres; people face -y, the camera usually looks towards +y)
from kit import *
import numpy as np
TXT=MY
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
def hall(L=9,end=True):
    world((.30,.34,.42),.12);wl=paint((.40,.30,.18));tr=plain((.60,.58,.53),.5);floor(1.7,L,wood((.20,.10,.05),(.10,.045,.02),1,.33,'Y',.12),(0,0,0));ce=box(1.8,L,.1,paint((.55,.54,.5)),(0,0,2.55),bev=0)
    for s in(-1,1):
        box(.1,L,2.6,wl,(s*.90,0,1.3),bev=0);box(.02,L,.13,tr,(s*.84,0,.065));box(.025,L,.05,tr,(s*.838,0,.95));box(.012,L,.82,plain((.30,.33,.30),.6),(s*.846,0,.53),bev=0)
        for i in range(4):
            y=-3.2+i*2.1+(.9 if s>0 else 0);door((s*.845,y,0),90*s if s<0 else -90) if i%2==0 else frame(.34,.44,TXT+f'pic{(i+s)%4}.png',(s*.83,y,1.55),90 if s<0 else -90)
    if end: wall(1.8,2.6,wl,(0,L/2,0),0);door((0,L/2-.03,0),0,(.25,.07,.05))
    rg=fabric((.26,.055,.045),500);box(.86,L-1.2,.012,rg,(0,0,.006),bev=.003);[box(.03,L-1.25,.014,fabric((.5,.36,.16)),(x,0,.0066),bev=0) for x in(-.37,.37)]
    for y in(-2.4,.4,3.0):
        g=ball(.085,glow((1,.72,.40),4.5),(.0,y,2.36),(1,1,.7));l=bpy.data.lights.new('l','POINT');l.energy=26;l.color=(1,.74,.45);l.shadow_soft_size=.11;o=link(bpy.data.objects.new('l',l));o.location=(0,y,2.22)
def livingroom(night=0):
    world((.30,.36,.48),.10 if night else .22);wl=paint((.20,.24,.20) if not night else (.14,.16,.17));wall(5.5,2.7,wl,(0,1.0,0),0,None,plain((.55,.53,.48),.5));wall(5,2.7,wl,(-2.6,-1,0),90);floor(6,5,wood((.18,.09,.045),(.09,.04,.02),1,.38,'X',.12),(0,-1,0));box(2.6,1.8,.02,fabric((.24,.10,.07),420),(0,-1.0,.01));sofa((0,.42,0),0,(.09,.17,.18))
    for i in range(3): frame(.46,.46,TXT+f'pic{i}.png',(-.62+i*.62,.98,1.72))
    stand((1.42,.55,0));lamp((1.42,.55,.6),1.6 if not night else 0)
def sixties(night=0):
    world((.50,.56,.66),.22);wl=paint((.42,.36,.22));wall(5,2.7,wl,(0,1.5,0),0,(-.9,1.6,1.1,1.2),plain((.60,.56,.48),.5));wall(5,2.7,wl,(2.2,0,0),-90);floor(6,5,wood((.24,.13,.06),(.12,.06,.03),1,.35,'X',.10));pic(5,5,TXT+'garden.png',(-1.2,4.2,1.9),(90,0,0),em=2.3);cu=fabric((.46,.36,.20),700,.95,.04);curtain(.34,1.75,cu,(-1.62,1.42,.70),(0,0,0),1);curtain(.34,1.75,cu,(-.18,1.42,.70),(0,0,0),2)
def desk():
    world((.45,.46,.5),.16);box(3,2,.05,wood((.24,.12,.055),(.12,.055,.025),1,.32),(0,0,-.025));bs=[(.10,.04,.03),(.05,.09,.16),(.16,.11,.04)];[box(.30,.21,.045,plain(q,.6),(.46+.01*i,.30,.0225+.046*i),(0,0,12*i-8),bev=.006) for i,q in enumerate(bs)];lamp((-.44,.42,0),1.2)
def nightlight(): world((.06,.09,.18),.12)
def sit(h,x=.13,f=-.42,z=.42,p=4):
    h.rot('root',p,0,0)
    for sd,s in(('L',1),('R',-1)): a=h.H['foot.'+sd];h.leg(sd,(s*x,f,a.z+z),foot=(0,0,s*6))
def hold(h,sd,pw,**k):  # hand to a world point (rig may be moved and turned)
    M=h.rig.rotation_euler.to_matrix().inverted();h.arm(sd,M@(V(pw)-V(h.rig.location)),**k)
def rest(h,x=.24,f=-.30,z=.62):  # hands on thighs when sitting
    for sd,s in(('L',1),('R',-1)): h.arm(sd,V((s*x,f,z))+V((0,0,.42)),pole=(s,.6,-.5),fingers=(-s*.25,-1,-.12),palm=(0,0,-1));h.curl(sd,16,8)
def shotcam(c,p,l,t,fov,foc=None,amt=.8,roll=0,seed=0): hand_cam(c,p,l,t,amt,roll,seed);c.data.angle=rad(fov);c.data.dof.focus_distance=(V(p)-V(foc if foc is not None else l)).length
