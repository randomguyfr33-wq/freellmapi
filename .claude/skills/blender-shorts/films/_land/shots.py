from land import *
def beach(snow=0,el=35,az=-60,**k):
    s,b=daysky(el,az,**k);sand=ground((.52,.40,.26),(.40,.30,.19),2,.012,snow=snow);g=grid(-40,40,-6,60,260,260,lambda X,Y:np.where(Y<30,.55-.085*(Y+2)+.05*fbm(X*.35,Y*.35,4,2),-2.5)+0*X,sand);return s,b,sand,g
def P1():
    beach();S=Sea(-60,60,4,240,200,300,near=2.2,big=5);palm((-1.6,3.6,.05),5.5,1.2,1,20);palm((2.4,6,-.1),6.5,-1.2,2,10);c=cam((0,-3.5,1.7),(0,8,2.4),52)
    return (lambda t:S.set(t,.25)),2
def P2():
    beach();e,p=crab(1.0);e.location=(0,-1,.47);c=cam((.05,-1.42,.62),(0,-1,.50),30,.45,2.8);bpy.context.view_layer.update();h=bpy.context.scene.ray_cast(bpy.context.evaluated_depsgraph_get(),(0.4,-1,3),(0,0,-1))[1];e.location.z=h.z
    return (lambda t:p(t,1,.7)),2
def P3():
    beach();e,p=shorebird();c=cam((-.1,-1.6,.66),(0,-1,.58),30,.6,2.8);bpy.context.view_layer.update();h=bpy.context.scene.ray_cast(bpy.context.evaluated_depsgraph_get(),(0.4,-1,3),(0,0,-1))[1];e.location=(0,-1,h.z)
    return (lambda t:p(t,sm(t),0)),2
def P4():
    daysky(30,-50);grid(-20,20,-4,40,150,150,lambda X,Y:.6*fbm(X*.12,Y*.12,4,3),ground((.07,.10,.03),(.05,.06,.02)));e,p=penguin();r=np.random.default_rng(1);P=np.stack([r.uniform(-4,4,60000),r.uniform(-2,8,60000)],1);z=.6*fbm(P[:,0]*.12,P[:,1]*.12,4,3);blades(np.c_[P,z],.10,grassmat());e.location=(0,0,.6*float(fbm(np.zeros(1),np.zeros(1),4,3)[0]));tree((-3,9,0),6,2);cam((.3,-2.4,.8),(0,0,.55),36,2.4,2.8)
    return (lambda t:p(t,.3,t)),2
def P5():
    stars(2.5);sunlight((.3,1,.35),1.2,(.6,.75,1));S=Sea(-60,60,0,240,220,320,near=2.0,big=16);c=cam((0,-3,2.6),(0,20,2.2),48)
    return (lambda t:S.set(t,1.0-.5*t)),2
FN=dict(P1=P1,P2=P2,P3=P3,P4=P4,P5=P5);SPEED=1;CUTS=[(k,i*2,0) for i,k in enumerate(FN)]
