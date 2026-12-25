# "What if you fell into a black hole?"
from hole import *
import importlib.util
from PIL import Image,ImageDraw,ImageFont
def _load(n): q=importlib.util.spec_from_file_location(n+'sets',os.path.join(os.path.dirname(os.path.abspath(__file__)),f'../{n}/shots.py'));m=importlib.util.module_from_spec(q);q.loader.exec_module(m);return m
MR=_load('mars');RG,SU,MO,Z=MR.RG,MR.SU,MR.MO,MR.Z;shotcam,hold,sit,rest,livingroom,spacecam,farcam,suit,screen=MO.shotcam,MO.hold,MO.sit,MO.rest,MO.livingroom,MO.spacecam,RG.farcam,MR.suit,MR.screen
FB='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf';COLD=(.50,.66,1.0);HOT=(1,.62,.30);RES=(810,1440)
def black(): world((0,0,0),0)
def scene(fov,dist=22,tilt=8,look=(0,0),k=1,y=90,off=(0,0),res=RES,**kw):  # camera at the origin side looking along +y with a black hole behind everything
    black();c=farcam((0,-6,0),(0,0,0),fov);c.data.dof.use_dof=False;B=Hole(dist,tilt,fov*1.18,res,look=look,**kw);B.plane(c,y,k,off);return c,B
def warm(p=900,side=1,cool=.35): area((side*1.5,6,.6),(0,0,0),4,p,HOT);sunlight((-.5*side,-1,.5),cool,(.70,.80,1),8);sunlight((.7*side,.9,.12),1.6,HOT,6)
def group(h):  # put a suited person on one handle that can be moved, turned and stretched
    g=empty()
    for o in(h.rig,h.helmet,h.chest): o.parent=g
    return g
def drift(h,post,t,a=1,arms=.0,look_=(0,0),ex=None,hands=None):  # floating about
    h.reset();h.rig.location=(0,0,-1.0);h.rot('root',4*math.sin(t*.9),3*math.sin(t*.7),0);h.spine(5+3*math.sin(t*1.1),0,4*math.sin(t*.8));h.head(-4,0,look_[1]);h.look(look_[0],look_[1]*.4)
    for sd,x in(('L',1),('R',-1)):
        q,g=h.fk('upperarm01.'+sd);w=math.sin(t*1.3+x)
        if not hands or sd not in hands: h.arm(sd,g+V((x*(.34+.04*w),-.22-.05*w,-.24+.10*w+arms)),pole=(x*.5,.6,-.6),fingers=(x*.25,-.6,-.35+.3*w+arms),palm=(-x*.3,-.2,-1));h.curl(sd,26,14)
        f=h.H['foot.'+sd];h.leg(sd,(x*(.16+.02*w),f.y+.12+.05*w,f.z+.10+.05*w*x),pole=(x*.25,-1,.1),foot=(30,0,x*8))
    h.expr(ex or {'calm':1},eye_closure=blink(t,.7));
def A():  # you, falling
    c,B=scene(44,20,9,gal=(.3,.2,0));h,post=suit(visor=.15);g=group(h);warm();D=1.7
    def up(t): B.frame(t*.8);drift(h,post,t);h.apply();post();g.location=(.10,2.2-.35*t,-.62-.10*t);g.rotation_euler=(rad(-24+10*t),rad(16+9*t),rad(178));spacecam(c,(.1-.06*t,-6,.1),(0,0,0),44)
    return up,D
def B_():  # the hole itself
    c,B=scene(40,24,6,k=1.0,res=(1080,1920));D=1.4
    def up(t): B.frame(t*1.0+3);B.o.scale=[1+.16*t]*2+[1];spacecam(c,(0,-6,0),(0,0,0),40)
    return up,D
def C():  # not really a hole
    c,B=scene(46,15,28,k=1.0,res=(1080,1920),roll=-12);D=1.75
    def up(t): B.frame(t*1.0+8);B.o.scale=[1.02+.07*t]*2+[1];spacecam(c,(0,-6,0),(0,0,0),46)
    return up,D
def squeeze(k0,k1,D,flash):
    stars(1.1);c=farcam((0,-7,0),(0,0,0),44);s=sun_ball(1);gl=glare(3.1,(0,1.5,0),(1,.36,.08),1.2,.36,3,rays=.14);r=np.random.default_rng(4);S=(-.7,-1,.5);sunlight(S,4);P=[earth(.20,(0,0,0),sun=S,atm=0,seg=96),mars(.13,(0,0,0),sun=S),moon(.09)];rk=RG.swarm(90,5,((-1,1),(-1,1),(-1,1)),(.012,.07));rk=[(o,V(r.normal(size=3)).normalized(),r.uniform(1.7,3.2),w) for o,h,w,q in rk];bl=ball(1,plain((0,0,0),1),(0,0,0));bl.data.materials[0].node_tree.nodes['Principled BSDF'].inputs['Specular IOR Level'].default_value=0;bl.visible_shadow=False;ri=tube([(math.cos(a),0,math.sin(a)) for a in np.linspace(0,2*math.pi,97)],.035,glow((1,.72,.42),12));fl=glare(3.4,(0,-.6,0),(1,.80,.55),0,0,3,rays=.25)
    def up(t):
        u=t/D;k=lr(k0,k1,sm(u)) if not flash else (lr(k0,k1,sm(t/.95)));sun_time(s,t*.6+5*k0);s.scale=[max(.02,k)]*3;gl.scale=[max(.02,k)]*3;glare_power(gl,1.2+1.6*(1-k))
        for i,o in enumerate(P): a=i*2.1+t*(1.6+2.2*(1-k))+3*(1-k0);R=(1.75+.35*i)*k;o.location=(R*math.cos(a),R*math.sin(a)*.6,R*math.sin(a)*.8);o.scale=[max(.02,min(1,k*1.25))]*3
        for o,d,R,w in rk: q=Matrix.Rotation(t*1.4+2*(1-k),3,'Y')@d;o.location=q*R*k;o.rotation_euler=w*t*3
        done=flash and t>.98;bl.scale=[.17*sm((t-.98)/.5)+.001]*3;bl.hide_render=not done;ri.scale=[.22*sm((t-.98)/.5)+.001]*3;ri.hide_render=not done
        for o in [s,gl]+[o for o,*_ in rk]: o.hide_render=done
        for o in P:
            for q in [o]+list(o.children): q.hide_render=done
        glare_power(fl,7*math.exp(-((t-.98)/.10)**2)+.7*done*math.exp(-(t-.98)*3.6) if flash else 0);spacecam(c,(0,-7.6+.5*u,.2),(0,0,0),lr(46,42,u) if not flash else lr(42,30,sm((t-.7)/1.2)))
    return up,D
D_=lambda:squeeze(1.15,.62,1.9,0)
E=lambda:squeeze(.62,.06,2.1,1)
def minihole(r=.12,loc=(0,0,0),tilt=(12,-14,0),p=2.2):  # a small stage-prop black hole; returns (empty, set(t)); make the camera first
    e=empty(loc);ball(r,plain((0,0,0),1),(0,0,0)).parent=e;m=bpy.data.materials.new('md');m.use_nodes=True;T=NT(m.node_tree);T.N.remove(T.N['Principled BSDF']);tc=T.n('TexCoord');ln=T.n('VectorMath',operation='LENGTH');T.L.new(tc.outputs['Object'],ln.inputs[0]);u=T.m('DIVIDE',T.m('SUBTRACT',T.m('DIVIDE',ln.outputs['Value'],r),1.35),1.65);sx=T.n('SeparateXYZ');T.L.new(tc.outputs['Object'],sx.inputs[0]);an=T.m('ARCTAN2',sx.outputs[1],sx.outputs[0]);cx=T.n('CombineXYZ');T.L.new(T.m('MULTIPLY',u,9.),cx.inputs[0]);T.L.new(T.m('MULTIPLY',T.m('COSINE',an),.8),cx.inputs[1]);T.L.new(T.m('MULTIPLY',T.m('SINE',an),.8),cx.inputs[2]);n=T.n('TexNoise');T.L.new(cx.outputs[0],n.inputs[0]);n.inputs['Scale'].default_value=1.6;n.inputs['Detail'].default_value=6;d=T.m('MULTIPLY',T.m('MULTIPLY',T.ss(u,0.,.06),T.m('POWER',T.m('MAXIMUM',0.,T.m('SUBTRACT',1.,u)),1.6)),T.ss(n.outputs[0],.28,.7,.25,1.5));em=T.n('Emission');T.L.new(T.mix(u,(1,.80,.52,1),(1,.30,.06,1)),em.inputs[0]);T.L.new(T.m('MULTIPLY',d,p*1.8),em.inputs[1]);x=T.n('MixShader');T.L.new(T.m('MINIMUM',.95,T.m('MULTIPLY',d,1.3)),x.inputs[0]);T.L.new(T.n('BsdfTransparent').outputs[0],x.inputs[1]);T.L.new(em.outputs[0],x.inputs[2]);T.L.new(x.outputs[0],T.N['Material Output'].inputs[0]);o=RG.annulus(r*1.35,r*3.0,m,160);o.parent=e;o.rotation_euler=[rad(q) for q in tilt];o.visible_shadow=False
    a=empty();a.parent=e;c=a.constraints.new('TRACK_TO');c.target=bpy.context.scene.camera;c.track_axis='TRACK_Z';c.up_axis='UP_Y';q=tube([(r*1.32*math.cos(b),r*1.32*math.sin(b),0) for b in np.linspace(0,2*math.pi,97)],r*.085,glow((1,.66,.34),p*2.2));q.parent=a;q.visible_shadow=False;g=glare(r*3.4,loc,(1,.46,.16),p*.22,.30,3);g.parent=e;g.location=(0,0,0);l=bpy.data.lights.new('mh','POINT');l.energy=p*r*r*260;l.color=(1,.60,.28);l.shadow_soft_size=r*1.4;lo=link(bpy.data.objects.new('mh',l));lo.parent=e;lo.visible_camera=False
    base=o.rotation_euler.copy()
    def set_(t): o.rotation_euler=(base.to_matrix()@Matrix.Rotation(t*2.4,3,'Z')).to_euler()
    return e,set_,l
def F():  # shopping for a black hole
    RG.study();h=make('guy');h.rig.location=(0,.55,0);c=cam((0,-1.6,1.4),(0,.4,1.2),48,2,3.4);wd=wood((.26,.15,.07),(.14,.07,.035),1,.35);box(1.7,.42,.06,wd,(0,-.02,.92),bev=.01);[box(.06,.36,.90,wd,(x,-.02,.45)) for x in(-.78,.78)];M=[minihole(q,(x,-.02,z),(14,-10,0),2.0) for q,x,z in((.030,-.27,1.08),(.085,.28,1.20))];[cyl(.05+.05*i,.07+.05*i,.05,plain((.05,.05,.055),.3,.6),(x,-.02,.975)) for i,x in enumerate((-.27,.28))]
    for x,s,f in((-.265,'SMALL','bh_s.png'),(.265,'GIANT','bh_g.png')): par([box(.215,.012,.075,plain((.60,.58,.52),.6),(0,.008,0)),pic(.205,.064,MO.sign(f,s,(620,190),(238,230,210),(40,34,30),120),(0,0,0))],empty((x,-.17,.995),(-12,0,0)))
    area((-1.4,-1.3,2.1),(0,.4,1.3),.8,30,(1,.90,.76));area((1.5,-.4,1.9),(0,.5,1.3),.5,12,COLD);D=2.0
    def up(t):
        n=sm((t-.75)/.35);[m[1](t) for m in M];h.reset();h.stand();h.spine(9,0,lr(6,-6,n));h.head(9,lr(-5,5,n),lr(-22,20,n));h.look(9,lr(-8,8,n));f=face_at(h);hold(h,'R',f+V((-.045,-.070,-.200)),pole=(-1,.0,-.9),fingers=(.55,-.05,.8),palm=(.4,.88,-.1));h.curl('R',62,34,each=[40,66,70,72]);h.expr({'confused':.7,'calm':.4},eyebrows_up=.3*n,eye_closure=blink(t,.72));h.apply();shotcam(c,(.10-.06*t,-1.86+.08*t,1.46),(.02,.2,1.24),t,48,(0,.1,1.3),.6,0,1)
    return up,D
def G():  # the small one is mean
    c,B=scene(50,13,4,r0=2.4,r1=6.2,k=.55,disc=1.25,res=(1080,1920));L=RG.swarm(60,4,((-1,1),(-1,1),(-1,1)),(.02,.12));r=np.random.default_rng(3);L=[(o,r.uniform(0,6.28),r.uniform(0,1),r.uniform(-.2,.2),w,q) for o,h,w,q in L];sunlight((.2,.6,.4),2.5,HOT,5);sunlight((-.5,-1,.3),.5,COLD,8);D=3.05
    def up(t):
        B.frame(t*2.6);k=1.15+.45*sm(t/2.8)+.012*math.sin(t*41);B.o.scale=(.80*k,.80*k,1)
        for o,a,ph,z,w,q in L:
            u=(t*.42+ph)%1;R=4.6*(1-u)**.62;b=a+7.5*u**1.4;o.location=(R*math.cos(b),1.2+R*math.sin(b)*.35,z*R+R*math.sin(b)*.25);s=q*(1-u*.55);o.rotation_euler=(0,-b,0);o.scale=(s*(1-.4*u),s,s*(1+2.8*u**2));o.hide_render=R<.95
        spacecam(c,(.012*math.sin(t*37),-6,.012*math.sin(t*43)),(0,0,0),50)
    return up,D
def Hh(close=0):  # feet pulled much harder than the head
    c,B=scene(46,13,5,look=(0,9 if not close else 14),k=1.0);h,post=suit(visor=.15);g=group(h);warm(1100);area((0,-1.5,-3.2),(0,0,-.6),1.2,150,HOT);r=np.random.default_rng(2);AR=[]
    gm=glow((1,.42,.10),5);gs=glow((.55,.75,1),2.5)
    for i in range(12):
        f=i%3;x=r.uniform(-.9,.9);x+=.40*(1 if x>0 else -1);e=par([cyl(.013,.013,.5,gm if f<2 else gs,(0,0,.25),n=10),cyl(.045,0,.12,gm if f<2 else gs,(0,0,-.05),(180,0,0),n=16)],empty());AR.append((e,x*.75,r.uniform(-.2,.5),r.uniform(0,1),1.0 if f<2 else .42))
    D=2.0
    def up(t):
        B.frame(t*1.6+2);k=sm(t/1.9);drift(h,post,t,ex={'worry':.5,'shock':.5*k},look_=(8,0));h.head(14,0,4);h.look(8,0);h.apply();post();s=1+.55*k+(.9*k if close else 0);g.scale=(1-.12*k,1-.12*k,s);sh=.012*math.sin(t*50)*k;g.location=(sh,.2,.55 if not close else .95);g.rotation_euler=(rad(4),rad(5*math.sin(t)),rad(12))
        for e,x,y,p,st in AR: u=(t*(1.5 if st==1 else .55)+p)%1;e.location=(x,y,(lr(-.3,-2.4,u) if st==1 else lr(1.55,.95,u)));e.scale=(st,st,st*(1+.6*u));e.hide_render=u<.04 or u>.94
        spacecam(c,(.2-.15*t,-6 if not close else -4.4,.0),(0,0,-.10 if not close else -.95),46 if not close else 40)
    return up,D
H=lambda:Hh(0)
I=lambda:Hh(1)
def J():  # like a noodle
    c,B=scene(50,11,10,look=(0,12));h,post=suit(visor=.15);g=group(h);warm(1200);area((0,-1.5,-3.5),(0,0,-.6),1.5,160,HOT);D=2.15
    def up(t):
        B.frame(t*2+5);k=sm(t/1.8);drift(h,post,t*1.6,ex={'shock':1.0},arms=.35*k);h.head(-6,0,6*math.sin(t*4));h.apply();post();s=1.15+1.3*k**1.3;w=1-.40*k;g.scale=(w,w,s);g.location=(.05*math.sin(t*9),.2+.3*k,2.38-1.0*s);g.rotation_euler=(rad(-6),rad(7*math.sin(t*3.2)),rad(10+30*t));spacecam(c,(.1,-6.2,.2),(0,0,-.2),52)
    return up,D
def K():  # lunch
    Z.kitchen();table((0,-.05,0),1.25,.75,.76,wood((.30,.17,.09),(.17,.085,.04),1,.32));h=make('doc');h.rig.location=(0,.62,-.42);pl=lathe([(0,0),(.07,0),(.13,.022),(.150,.045),(.146,.047),(.125,.026),(0,.010)],plain((.60,.60,.57),.22,0,.6),(0,.02,.76));pa=plain((.80,.56,.20),.38,0,.3);r=np.random.default_rng(3);sa=plain((.42,.035,.015),.25,0,.5)
    for i in range(46): a=r.uniform(0,6.28);R=r.uniform(.03,.098);z=.790+r.uniform(0,.032)*(1-R/.12);b=r.uniform(1.5,4);tube([(R*math.cos(a+b*u)*(1+.12*math.sin(u*9+i)),.02+R*math.sin(a+b*u)*(1+.12*math.cos(u*7+i)),z+.006*math.sin(u*8+i)) for u in np.linspace(0,1,12)],.0026,pa)
    meta([(r.uniform(-.03,.03),.02+r.uniform(-.03,.03),.822+r.uniform(0,.008),r.uniform(.014,.024),1,1,.6) for _ in range(9)],sa,.004);sv=plain((.62,.63,.65),.15,1);fk=par([box(.010,.150,.003,sv,(0,.085,0),bev=.0012),box(.024,.030,.0022,sv,(0,-.004,0),bev=.001)]+[box(.0028,.045,.0020,sv,(-.0105+.007*i,-.040,.001),bev=0) for i in range(4)],empty());N_=[]
    for i in range(16): c_=bpy.data.curves.new('n','CURVE');c_.dimensions='3D';c_.bevel_depth=.0025;c_.bevel_resolution=3;s=c_.splines.new('NURBS');s.points.add(8);s.use_endpoint_u=True;s.order_u=4;c_.materials.append(pa);N_.append((link(bpy.data.objects.new('n',c_)),s,r.uniform(0,6.28),r.uniform(.4,1)))
    wr=[tube([(.013*math.cos(a+i),.020*math.sin(a*1.0)*0-.040+.018*(u-.5),.013*math.sin(a+i)) for u,a in zip(np.linspace(0,1,40),np.linspace(0,18,40))],.0026,pa) for i in range(3)];[setattr(w,'parent',fk) for w in wr];area((.5,1.45,1.9),(0,.3,1.1),1.1,55,(.85,.93,1));area((-1.6,-1.0,1.9),(0,.5,1.1),1.0,42,(1,.90,.78));c=cam((0,-1.4,1.3),(0,.5,1.2),30,1.5,2.6);D=2.3
    def up(t):
        k=sm((t-.15)/1.2);p=V((-.02,-.05,lr(.86,1.17,k)));fk.location=p;fk.rotation_euler=(rad(8),0,rad(-4))
        for o,s,a,R in N_:
            for j,q in enumerate(s.points): u=j/8;w=.012+.040*R*u**1.3;q.co=(p.x+w*math.cos(a+u*1.6)+.006*math.sin(t*6+a+u*4)*(1-u)*u*4,p.y-.040*(1-u)+(.055*u)+w*math.sin(a+u*1.6),lr(p.z-.005,.800,u),1)
        h.reset();sit(h);h.spine(7,0,0);h.head(lr(12,0,k),0,2);h.look(lr(8,2,k),0);hold(h,'R',p+V((-.052,.155,.018)),pole=(-1,.4,-.6),fingers=(.70,-.68,.10),palm=(.35,.25,-.90));h.curl('R',44,28);hold(h,'L',(.24,.14,.80),pole=(1,.5,-.5),fingers=(-.6,-.8,0),palm=(0,0,-1));h.curl('L',18,8);h.expr({'smile':.55,'confused':.3},eyebrows_up=.9*sm((t-.9)/.3),eye_closure=blink(t,.6));h.apply();shotcam(c,(.18-.08*t,-1.12+.05*t,1.36),(0,.35,1.12),t,40,(0,.1,1.1),.6,0,3)
    return up,D
def L():  # and down the drain
    c,B=scene(50,12,24,k=.95);h,post=suit(visor=.15);g=group(h);warm(1000);area((-2.5,-3.5,2.5),(0,1,0),1.5,260,(1,.92,.84));D=1.0
    def up(t):
        B.frame(t*2.5+9);u=.18+t*.62;drift(h,post,t*2,ex={'shock':1});h.apply();post();R=2.5*(1-u)**.8;a=2.3+5.2*u;g.location=(R*math.cos(a),1.5+4*u,R*math.sin(a)*.8);g.rotation_euler=(0,-a+rad(60),rad(30));w=.62*(1-.70*u);g.scale=(w*.85,w*.85,w*(1.9+2.2*u));spacecam(c,(0,-6,0),(0,0,0),50)
    return up,D
def M():  # a giant one dwarfs everything
    c,B=scene(40,30,5,k=1.45,off=(9,6),res=(1080,1920));s=MR.ship();s.scale=[.11]*3;sunlight((.6,.7,.4),4,HOT,4);sunlight((-.5,-1,.5),.7,COLD,8);D=1.45
    def up(t): B.frame(t*.45+4);s.location=(-.62+.22*t,0,-1.05+.10*t);s.rotation_euler=(rad(10),rad(38),rad(200));spacecam(c,(0,-6-.1*t,0),(0,0,0),40)
    return up,D
def galpic():
    q=MY+'galaxy.png'
    if os.path.exists(q): return q
    N=2048;y,x=np.mgrid[0:N,0:N]/N*2-1;r=np.hypot(x,y)+1e-6;a=np.arctan2(y,x);n=fbm(x*6,y*6,6,3)*.5+.5;arm=np.zeros((N,N))
    for i,w in((0,1),(1,.65),(2,1),(3,.6)): d=np.angle(np.exp(1j*(a-i*np.pi/2-2.9*np.log(r+.03)*-1)));arm+=w*np.exp(-(d/(.30+.20*r))**2)
    ds=np.exp(-r/.30)*np.clip((1-r)/.25,0,1);bar=np.exp(-((x*.9+y*.42)/.17)**2-((y*.9-x*.42)/.060)**2);co=np.exp(-(r/.075)**1.3);dust=np.clip(1-1.3*np.clip(fbm(x*9+3,y*9,6,8,1),0,1)*(r>.05),.15,1);L=ds*(.16+1.5*arm*n**1.4)*dust;C=np.stack([L*1.0,L*1.05,L*1.35],-1)+(bar*.7+co*2.2)[...,None]*np.array([1.2,.92,.60]);rn=np.random.default_rng(5);P=rn.random((N,N));C+=((P>.9975)*rn.random((N,N))*np.clip(ds*4*(.3+arm),0,1)*1.8)[...,None]*np.array([.9,.95,1.1]);pk=((rn.random((N,N))>.9997)*(arm>.6)*ds*6);from scipy.ndimage import gaussian_filter as gf;C+=gf(pk,1.6)[...,None]*np.array([6,1.6,2.6]);C=1-np.exp(-C*1.5);Image.fromarray((np.clip(C,0,1)**(1/2.2)*255).astype('uint8')).save(q);return q
def N():  # the middle of our galaxy
    stars(.45);c=farcam((0,-6,3),(0,0,0),44);o=pic(8,8,galpic(),(0,0,0),(0,0,0));m=o.data.materials[0];T=NT(m.node_tree);tx=next(n for n in T.N if n.type=='TEX_IMAGE');e=T.n('Emission');e.inputs[1].default_value=2.2;T.L.new(tx.outputs[0],e.inputs[0]);ad=T.n('AddShader');T.L.new(T.n('BsdfTransparent').outputs[0],ad.inputs[0]);T.L.new(e.outputs[0],ad.inputs[1]);T.L.new(ad.outputs[0],next(n for n in T.N if n.type=='OUTPUT_MATERIAL').inputs[0]);glare(.9,(0,0,.03),(1,.78,.50),2.4,0,3);cr=par([tube([(math.cos(a),0,math.sin(a)) for a in np.linspace(0,2*math.pi,65)],.03,glow((1,.40,.10),5))],empty((0,0,.05)));D=2.05
    def up(t): u=sm(t/2.0);o.rotation_euler=(0,0,rad(t*10));p=V((.3,-7.6,5.6)).lerp(V((.02,-1.35,1.0)),u**1.2);c.location=p;c.rotation_euler=(V((0,0,0))-p).to_track_quat('-Z','Y').to_euler();c.data.angle=rad(46);s=max(.001,sm((t-1.05)/.35));cr.rotation_euler=(c.rotation_euler.x-rad(90),0,0);cr.scale=[.16*s*(1+.06*math.sin(t*12))]*3;cr.hide_render=t<1.05
    return up,D
def O():  # calm, for now
    c,B=scene(40,40,4,look=(-7,3),k=1.35);h,post=suit(visor=.12);g=group(h);warm(700,-1);area((-1.2,-3,1.2),(0,0,.6),1,40,(1,.95,.9));D=2.5
    def up(t):
        B.frame(t*.4+7);n=sm((t-.75)/.4)-sm((t-1.75)/.35)*.9;q=None;drift(h,post,t*.8,ex={'smile':.8*n+.2,'worry':.7*sm((t-1.7)/.3)},look_=(0,lr(0,14,sm((t-1.7)/.3))),hands=('R',));G_=h.fk('upperarm01.R')[1];h.arm('R',G_+V((-.34,-.22,-.24)).lerp(V((-.10,-.44,-.16)),n),pole=(-1,.4,-.8),fingers=V((-.25,-.6,-.35)).lerp(V((.90,-.42,.06)),n),palm=V((.3,-.2,-1)).lerp(V((.42,.90,0)),n));h.curl('R',lr(26,86,n),lr(14,-14,n));h.apply();post();g.location=(.12,-.6,-.42+.03*math.sin(t));g.rotation_euler=(rad(-4),rad(-8+3*math.sin(t*.8)),rad(-14));spacecam(c,(.1,-3.55+.12*t,.10),(.02,0,.08),42)
    return up,D
def P():  # towards the edge
    c,B=scene(46,13,6,k=1.0,res=(1080,1920));h,post=suit();g=group(h);warm(900);D=1.6
    def up(t): B.frame(t*1.2+3);u=t/D;B.o.scale=[1+.22*u]*2+[1];drift(h,post,t);h.apply();post();s=lr(.62,.34,u);g.scale=(s,s,s);g.location=(.02,3,.34-.10*u);g.rotation_euler=(rad(-16),rad(8*math.sin(t)),rad(180));spacecam(c,(0,-6,0),(0,0,0),46)
    return up,D
def Q():  # the event horizon: a line you cannot see, drawn so we can
    stars(1.3,(20,40,0));c=farcam((0,-6,0),(0,0,0),46);h,post=suit(visor=.12);g=group(h);bl=ball(6,plain((0,0,0),1),(0,3.4,-7.0));bl.visible_shadow=False;m=bpy.data.materials.new('hz');m.use_nodes=True;T=NT(m.node_tree);T.N.remove(T.N['Principled BSDF']);geo=T.n('NewGeometry');f=T.m('POWER',T.m('SUBTRACT',1.,T.m('ABSOLUTE',T.dot(geo.outputs['Normal'],geo.outputs['Incoming']))),5.);tc=T.n('TexCoord');s_=T.n('SeparateXYZ');T.L.new(tc.outputs['Object'],s_.inputs[0]);la=T.m('ARCSINE',T.m('DIVIDE',s_.outputs[2],6.05));lo=T.m('ARCTAN2',s_.outputs[1],s_.outputs[0]);gr=lambda v,n:T.ss(T.m('ABSOLUTE',T.m('SUBTRACT',T.m('FRACT',T.m('MULTIPLY',v,n)),.5)),.485,.496);gd=T.m('MAXIMUM',gr(la,7.6),gr(lo,7.6394));e=T.n('Emission');e.inputs[0].default_value=(1,.52,.18,1);T.L.new(T.m('ADD',T.m('MULTIPLY',f,2.6),T.m('MULTIPLY',gd,.55)),e.inputs[1]);ad=T.n('AddShader');T.L.new(T.n('BsdfTransparent').outputs[0],ad.inputs[0]);T.L.new(e.outputs[0],ad.inputs[1]);T.L.new(ad.outputs[0],T.N['Material Output'].inputs[0]);sh=globe(6.05,m,192);sh.location=(0,3.4,-7.0);sh.visible_shadow=False;area((-1.6,-3,2.4),(0,0,.3),1,80,(1,.95,.88));area((1.6,1.4,-.4),(0,0,.2),1,120,HOT);rp=tube([(math.cos(a),math.sin(a),0) for a in np.linspace(0,2*math.pi,65)],.02,glow((1,.72,.38),8));rp.visible_shadow=False;D=2.75
    def up(t):
        z=lr(1.25,-.75,sm(t/2.6));drift(h,post,t*.9,ex={'shock':.35,'calm':.6},look_=(6,0));h.apply();post();g.scale=[.62]*3;g.location=(0,-.2,z);g.rotation_euler=(rad(6),rad(6*math.sin(t)),rad(16));k=cl((t-1.15)/1.1);rp.location=(0,-.2,-.62-.02);rp.rotation_euler=(rad(-34),0,0);rp.scale=[.15+1.3*k]*3;rp.hide_render=k<=0 or k>=1;rp.data.bevel_depth=.02*(1-k)+.001;spacecam(c,(.3-.2*t,-6.2,1.0),(0,0,-.15),44)
    return up,D
def R():  # reaching back
    stars(.9,(20,40,0));c=farcam((0,-2,0),(0,0,0),50,1.6,3.0);h,post=suit(visor=.10);g=group(h);area((-1.0,-2.2,1.2),(0,0,.6),.8,34,(1,.94,.86));area((.6,1.6,-1.2),(0,0,.3),1.2,120,HOT);B=Hole(16,6,62,(810,1440),gal=(.4,0,0));B.plane(c,60);D=2.0
    def up(t):
        B.frame(t+4);n=sm(t/.5);u=t/D;h.reset();h.rig.location=(0,0,-1.0);h.spine(8,0,8);h.head(-9,0,4);h.look(-2,0);G_=h.fk('upperarm01.R')[1];h.arm('R',G_+V((-.10,-.62,.02)),pole=(-1,.2,-.7),fingers=(.10,-1,.35),palm=(.1,-.45,-1));h.curl('R',12+8*math.sin(t*5),6,6);G_=h.fk('upperarm01.L')[1];h.arm('L',G_+V((.34,.05,-.20)),pole=(1,.5,-.5),fingers=(.5,-.3,-.3),palm=(-.2,-.3,-1));h.curl('L',24,12)
        for sd,x in(('L',1),('R',-1)): f=h.H['foot.'+sd];h.leg(sd,(x*.14,f.y+.35,f.z+.20),pole=(x*.2,-1,.1),foot=(30,0,x*8))
        h.expr({'shock':.6,'worry':.6},eye_closure=blink(t,1.1));h.apply();post();g.location=(.04,.15+2.6*u**2.0,-.55-.10*u);g.rotation_euler=(rad(-6),rad(6*math.sin(t*1.5)),rad(4));shotcam(c,(0,-1.75,.05),(0,0,.0),t,56,(0,.1+2.2*u**2,.05),.8,3*math.sin(t*1.5),4)
    return up,D
def S():  # light cannot get out: the beams bend back in
    stars(1.0,(20,40,0));c=farcam((0,-9,0),(0,0,0),44);e,sp,l=minihole(1.0,(.35,0,-1.0),(74,-8,0),1.5);h,post=suit(visor=.12);g=group(h);g.scale=[.62]*3;area((-3,-3,3),(-1,0,1.6),1.2,150,(1,.95,.88));sunlight((.6,-.3,-.7),1.2,HOT,6);src=V((-.62,-.1,1.28));C0=V((.35,0,-1.0));bm=[]
    for i,a in enumerate(np.linspace(-34,20,9)):
        d0=(C0-src);d0.y=0;d=Matrix.Rotation(rad(a),3,'Y')@d0.normalized();q=src-C0;v=d.copy();hh=q.cross(v).length_squared;P=[src.copy()]
        for _ in range(900):
            r=q.length;dt=.03*max(.4,r*.5);a_=-1.5*hh*q/(r**5)*1.0;v=v+a_*dt;q=q+v*dt
            if _%4==0: P.append(q+C0)
            if q.length<1.0 or q.length>7: break
        k=tube(P,.014,glow((.75,.90,1),7));k.visible_shadow=False;bm.append((k,len(P)))
    tq=par([cyl(.03,.03,.20,plain((.05,.05,.055),.4,.5),(0,0,-.06)),cyl(.045,.03,.06,plain((.05,.05,.055),.4,.5),(0,0,.07),(180,0,0)),cyl(.038,.038,.004,glow((.9,.96,1),20),(0,0,.102))],empty(src-(C0-src).normalized()*.12));tq.rotation_euler=(C0-src).to_track_quat('Z','Y').to_euler();D=1.95
    def up(t):
        sp(t);drift(h,post,t*.7,ex={'worry':.6,'shock':.3},look_=(8,8),hands=('R',));loc=V((-1.02,.05,1.55));rz=rad(-52);g.location=loc;g.rotation_euler=(0,0,rz);M=Matrix.Rotation(rz,3,'Z').inverted();w=(M@(V(tq.location)-(C0-src).normalized()*.05-loc))/.62;h.arm('R',V(w)-V(h.rig.location)+V((-.05,.06,.0)),pole=(-1,.4,-.7),fingers=(.35,-.85,-.30),palm=(.7,.2,-.5));h.curl('R',62,34);h.apply();post();u=sm((t-.10)/1.25)
        for k,n in bm: k.data.bevel_factor_end=max(.001,u);k.hide_render=u<=0
        spacecam(c,(.2-.15*t,-9,.2),(0,0,.05),lr(43,41,t/D))
    return up,D
def T_():  # the sky closes up above you
    black();c=farcam((0,-6,0),(0,0,0),70);c.data.dof.use_dof=False;B=Hole(1.6,0,80,(540,960),out=1,disc=0,sky=2.6,gal=(.5,.9,0),glow_=0);B.plane(c,60);st=B;h,post=suit(visor=.10);g=group(h);k1=area((-1.4,-1.2,1.6),(0,0,-.6),1.4,90,(.75,.86,1));k2=sunlight((.3,-1,-.2),.25,HOT,8);D=2.35
    def up(t):
        u=t/D;d=1.010+.11*(1-u)**1.7;b=Hole(d,0,80,(540,960),out=1,disc=0,sky=lr(3.5,8.0,u),gal=(.5,.9,0),glow_=0);b.im=1;b.node=B.node;b.frame(0);drift(h,post,t*.8,ex={'shock':.6});h.head(-20,0,0);h.apply();post();g.scale=[.5]*3;g.location=(0,.8+.8*u,-.95-.05*t);g.rotation_euler=(rad(-34),rad(5*math.sin(t)),rad(180));k1.data.energy=lr(170,90,u);spacecam(c,(0,-6,0),(0,0,0),70)
    return up,D
def U():  # every way is down
    c,B=scene(56,14,50,k=1.0);h,post=suit(visor=.12);g=group(h);area((-1.8,-3.4,2.8),(0,0,.4),1.2,120,(1,.94,.88));area((0,2.5,-1),(0,0,0),1.4,120,HOT);r=np.random.default_rng(5);m=glow((.62,.80,1),4);AR=[];C0=V((0,15,-.4))
    for i in range(20): e=par([cyl(.024,.024,1.5,m,(0,0,.75),n=10),cyl(.085,0,.24,m,(0,0,-.08),(180,0,0),n=18)],empty());a=i*2*math.pi/20;S0=V((3.0*math.cos(a),-1.2+r.uniform(-.4,.4),4.6*math.sin(a)));e.rotation_euler=(C0-S0).to_track_quat('-Z','Y').to_euler();AR.append((e,S0,r.uniform(0,1)))
    D=1.6
    def up(t):
        B.frame(t*1.3+4);drift(h,post,t*1.2,ex={'shock':.8});h.head(10,0,0);h.apply();post();s=.62-.10*t;g.scale=[s]*3;g.location=(.05,.2+1.1*t,.30-.12*t);g.rotation_euler=(rad(26),rad(10*math.sin(t*2)),rad(14+20*t))
        for e,S0,p in AR: u=(t*.55+p)%1;e.location=S0.lerp(C0,u**1.2*.93);k=sm(u/.12);e.scale=(k,k,k*(1+.6*u))
        spacecam(c,(.2-.15*t,-6.2,.1),(0,0,-.1),52)
    return up,D
def ring_window(z=1.45,r=.62,y=0):
    w=plain((.42,.42,.41),.45,0,.3);k=plain((.05,.052,.056),.5);P=[lathe([(r,-.10),(r+.13,-.10),(r+.13,.05),(r+.02,.07),(r,.05)],w)]+[cyl(.022,.022,.03,k,((r+.075)*math.cos(a),(r+.075)*math.sin(a),-.105)) for a in np.linspace(0,2*math.pi,17)[:16]];e=empty((0,y,z),(-90,0,0));par(P,e);me=bpy.data.meshes.new('hull');n=64;v=[];f=[]
    for i in range(n+1): a=2*math.pi*i/n;v+=[((r+.06)*math.cos(a),y,z+(r+.06)*math.sin(a)),(4*math.cos(a),y,z+4*math.sin(a))]
    for i in range(n): f.append((2*i,2*i+1,2*i+3,2*i+2))
    me.from_pydata(v,[],f);obj(me,w);return e
def Vv():  # friends watch from the ship
    black();sunlight((-.5,-1,.4),.25,COLD,8);c=farcam((0,-2,1.45),(0,0,1.45),40,1.9,3.2);ring_window(1.45,.60,-.1);h=make('friend');k=make('woman');h.rig.location=(-.21,.46,-.12);k.rig.location=(.23,.40,.02);h.rig.rotation_euler=(0,0,rad(8));k.rig.rotation_euler=(0,0,rad(-10));area((-.9,-2.0,1.8),(0,.4,1.5),1.2,75,HOT);area((0,1.6,2.4),(0,.4,1.5),.6,20,(.70,.84,1));wall(4,3,plain((.10,.11,.13),.6),(0,1.6,0),0);[box(.5,.04,.05,glow((.6,.8,1),2),(x,1.55,2.05),bev=.01) for x in(-.8,0,.8)];D=1.55
    def up(t):
        n=sm((t-.55)/.35)
        for q,s in((h,1),(k,-1)): q.reset();q.stand();q.spine(5+2*n,0,0);q.head(1,3*s*n,s*lr(-6,3,n));q.look(1,0);q.expr({'worry':.55+.3*n,'shock':.35*n},eye_closure=blink(t,.4 if s>0 else .8));q.apply()
        shotcam(c,(.14-.10*t,-1.95+.10*t,1.45),(0,0,1.46),t,41,(0,.35,1.5),.6,0,5)
    return up,D
def W():  # what they see
    black();c=farcam((0,-2,1.5),(0,0,1.5),46);B=Hole(20,7,54,(810,1440));B.plane(c,90,1.0,(0,3));ring_window(1.52,.80,.9);h=make('friend');k=make('woman');h.rig.location=(-.40,-.10,-.16);k.rig.location=(.42,-.10,-.02)
    for q,a in((h,176),(k,186)): q.rig.rotation_euler=(0,0,rad(a))
    s,post=suit(visor=.15);g=group(s);sunlight((.4,.7,.3),2.0,HOT,6);area((0,1.4,1.6),(0,0,1.5),1.2,18,HOT);area((-1.2,-1.6,2.6),(0,0,1.5),1,5,COLD);D=1.8
    def up(t):
        B.frame(t*.6+3);drift(s,post,t*lr(1.2,.3,t/D),ex={'calm':1});s.apply();post();z=lr(.40,.26,sm(t/D));g.scale=[z]*3;g.location=(.06,3.4,1.92-.05*t);g.rotation_euler=(rad(-12),rad(20),rad(20))
        for q,x in((h,1),(k,-1)): q.reset();q.stand();q.head(-1,0,x*-6);q.expr({'calm':1});q.apply()
        shotcam(c,(.10-.08*t,-2.0+.12*t,1.50),(0,1,1.55),t,47,(0,0,1.5),.5,0,6);c.data.dof.use_dof=False
    return up,D
def X():  # slower, frozen, redder, gone
    c,B=scene(40,15,5,k=1.32,off=(0,-4),res=(1080,1920));h,post=suit(visor=.15);g=group(h);K=[area((-1.5,-4,1.5),(0,0,.2),1.4,95,(1,.95,.88)),area((1.6,2.0,.2),(0,0,.2),1.2,120,HOT)];bw=sunlight((-.3,-1,.3),.5,(1,1,1),8);D=3.1
    def up(t):
        tau=1.0-math.exp(-t*1.5);B.frame(t*.7+3);drift(h,post,1.6*tau,ex={'shock':.5},look_=(2,4));h.apply();post();s=.92-.22*tau;g.scale=[s]*3;g.location=(0,.8,.18-.25*tau);g.rotation_euler=(rad(6),rad(10*tau),rad(8+22*tau));r=sm((t-.75)/1.0);f=1-sm((t-1.75)/1.1);q=(1,lr(.95,.10,r),lr(.88,.02,r))
        for l,e in((K[0],95),(K[1],120)): l.data.color=q if l is K[0] else (1,lr(.62,.08,r),lr(.30,.01,r));l.data.energy=e*f*(1+.6*r)
        bw.data.color=q;bw.data.energy=.5*f
        for o in [g]+[o for o in bpy.data.objects if o.parent in(g,h.rig,h.helmet,h.chest)]: o.hide_render=f<.02
        spacecam(c,(0,-6+.12*t,0),(0,0,0),40)
    return up,D
def Y():  # but for you it is over in a flash
    black();c=farcam((0,-6,0),(0,0,0),58);h,post=suit(visor=.10);g=group(h);area((0,-3,2.2),(0,0,0),1.4,110,(1,.92,.84));area((0,3,0),(0,0,0),1.6,200,HOT);r=np.random.default_rng(6);S_=[]
    for i in range(170): m=glow([(1,.60,.25),(1,.34,.08),(.75,.86,1),(1,.85,.6)][i%4],r.choice([3,6,11]));k=cyl(.012,.012,1,m,(0,0,0),(90,0,0),n=6);k.visible_shadow=False;a=r.uniform(0,6.28);R=r.uniform(.9,4.2);S_.append((k,R*math.cos(a),R*math.sin(a),r.uniform(0,40),r.uniform(1.2,4.5),a,R))
    co=glare(3.2,(0,34,0),(1,.60,.28),2.0,0,3);D=2.7
    def up(t):
        for k,x,z,ph,l,a,R in S_: y=((ph-t*(30+16*t))%42)-5;b=a+.035*y+t*.9;q=R*(1-.018*max(0,y));k.location=(q*math.cos(b),y,q*math.sin(b));k.scale=(1,1,l)
        drift(h,post,t*2.2,ex={'shock':1.0},arms=.2);h.head(-6,0,0);h.apply();post();g.scale=[.80,.80,.80*(1+.5*sm((t-1.4)/1.2))];g.location=(.10*math.sin(t*5),.4+1.0*t,.10*math.sin(t*4.1)-.05);g.rotation_euler=(rad(-66),rad(24*math.sin(t*2.4)),rad(30*t));glare_power(co,2.0+1.2*t);spacecam(c,(.04*math.sin(t*33),-5.2,.04*math.sin(t*39)),(0,0,0),58)
    return up,D
def Z_():  # the simulation room
    world((.16,.20,.30),.12);wl=paint((.10,.12,.15));wall(6,3,wl,(0,3.0,0),0);wall(6,3,wl,(-2.6,0,0),90);wall(6,3,wl,(2.6,0,0),-90);floor(7,8,plain((.09,.095,.10),.35),(0,0,0));box(6,7,.1,wl,(0,0,3.0),bev=0);B=Hole(18,9,40,(900,1200));im=bpy.data.images.new('scr',900,1200,float_buffer=True);im.colorspace_settings.name='Linear Rec.709';B.im=im;me=bpy.data.meshes.new('q');W_,H_=1.65,2.2;me.from_pydata([(-W_/2,0,-H_/2),(W_/2,0,-H_/2),(W_/2,0,H_/2),(-W_/2,0,H_/2)],[],[(0,1,2,3)]);l=me.uv_layers.new();[setattr(l.data[i],'uv',u) for i,u in enumerate([(0,0),(1,0),(1,1),(0,1)])];m,t2,b=newmat('scr');a=t2.nodes.new('ShaderNodeTexImage');a.image=im;B.node=a;t2.links.new(a.outputs[0],b.inputs['Emission Color']);b.inputs['Emission Strength'].default_value=.9;b.inputs['Base Color'].default_value=(0,0,0,1);o=obj(me,m,(0,2.90,1.62));k=plain((.03,.032,.036),.4,.3);box(1.80,.08,2.34,k,(0,2.965,1.62),bev=.02);pic(1.0,.15,screen('simu.png',[('SIMULATION',500,75,96,(255,190,120))],(6,8,12),(1000,150)),(0,2.88,.70),em=1.4);area((0,2.6,1.6),(0,0,1.3),1.6,42,HOT);area((-1.8,-1.6,2.6),(0,.4,1.2),1.0,16,COLD)
    h=make('doc');q=make('woman',outfit='toigo_female_double-breasted_suit',tex={});h.rig.location=(-.52,.62,0);q.rig.location=(.55,.55,0);h.rig.rotation_euler=(0,0,rad(168));q.rig.rotation_euler=(0,0,rad(196));c=farcam((0,-2.2,1.6),(0,2.4,1.5),48,3,4);D=2.4
    for i in(-1,1): box(.9,.45,.05,k,(i*1.05,1.75,.80),bev=.01);pic(.50,.30,screen('graph.png',[('bar',60,520-70*0,(60,60),(90,200,255)),('bar',160,440,(60,140),(90,200,255)),('bar',260,330,(60,250),(90,200,255)),('bar',360,230,(60,350),(255,160,80)),('bar',460,120,(60,460),(255,120,60))]),(i*1.05,1.66,1.03),(80,0,0),em=1.2);box(.52,.02,.32,k,(i*1.05,1.68,1.03),(-10,0,0),bev=.005)
    def up(t):
        B.frame(t*1.5+2);h.reset();q.reset();h.stand();q.stand();n=sm((t-.5)/.4);h.head(-4,0,-6);w=h.fk('wrist.R')[1];h.arm('R',V(w).lerp(V((-.30,-.42,1.38)),n),pole=(-1,.3,-.7),fingers=V((0,-.1,-1)).lerp(V((-.155,-.953,.18)),n),palm=V((1,0,0)).lerp(V((.6,0,-.8)),n));h.curl('R',22,14,each=[lr(20,3,n),lr(20,9,n),lr(20,12,n),lr(20,15,n)]);q.head(-4,0,8);[p.expr({'calm':1}) for p in(h,q)];h.apply();q.apply();shotcam(c,(.18-.12*t,-2.1+.18*t,1.62),(0,2.5,1.50),t,48,(0,2,1.6),.6,0,7)
    return up,D
def Aa():  # 12.8 seconds
    c,B=scene(44,20,8,k=1.75,off=(0,22),res=(1080,1920));k=plain((.03,.032,.036),.35,.4);P=[box(2.5,.30,1.15,k,(0,0,0),bev=.12,seg=5),box(2.28,.04,.93,plain((.008,.008,.009),.15,0,1),(0,-.145,0),bev=.03)];e=empty((0,0,-.35));par(P,e);S_=[]
    for i in range(18):
        v=f'{12.8-i*.1:.1f}';q=MY+f'bh{v}.png'
        if not os.path.exists(q): im=Image.new('RGB',(900,360),(5,4,4));d=ImageDraw.Draw(im);f=ImageFont.truetype(FB.replace('Sans-Bold','SansMono-Bold'),300);d.text((450,170),'88.8',font=f,fill=(24,9,7),anchor='mm');d.text((450,170),v,font=f,fill=(255,62,30),anchor='mm');im.save(q)
        o=pic(2.15,.86,q,(0,-.170,0),em=2.4);o.parent=e;S_.append(o)
    area((-2,-3,2),(0,0,-.3),1.2,60,(1,.92,.84));area((0,-1.6,-.4),(0,-2,-2),1,20,(1,.2,.1));sunlight((.5,.8,.6),2,HOT,6);D=2.6
    def up(t):
        B.frame(t*1.2+6);n=max(0,min(17,int((t-.85)*10)))
        for i,o in enumerate(S_): o.hide_render=i!=n
        e.rotation_euler=(rad(4),0,rad(-10+6*t));p=.03*max(0,1-((t*10)%1)*3)*(t>.85);e.scale=[1+p*.4]*3;spacecam(c,(0,-6.4+.2*t,.1),(0,0,.12),44)
    return up,D
def Ab():  # phew
    livingroom();h=make('guy');h.rig.location=(0,.40,-.40);area((-1.3,-1.5,1.9),(0,.3,1.1),.8,38,(1,.90,.78));area((1.4,-.6,1.6),(0,.3,1.1),.6,14,(.6,.78,1));c=cam((0,-1.4,1.3),(0,.5,1.2),30,1.5,2.2);D=1.2
    def up(t): h.reset();sit(h,.15,-.46,.40,-3);rest(h,.22,-.33,.60);n=sm((t-.1)/.35);h.spine(4-4*n,0,0);h.head(2-4*n,3*n,lr(6,-2,n));h.look(0,0);h.expr({'worry':.7*(1-n),'smile':.8*n},eyebrows_up=.4*n,eye_closure=blink(t,.15,.9));h.apply();f=face_at(h);shotcam(c,(f.x+.08,f.y-1.12+.08*t,f.z),(f.x,f.y,f.z-.08),t,35,f,.6,0,8)
    return up,D
def label3(f,s,w,h_,loc,col=(255,226,190),em=1.6):
    q=MY+f
    if not os.path.exists(q): im=Image.new('RGBA',(int(w*300),int(h_*300)),(0,0,0,0));fs=int(h_*190);ImageDraw.Draw(im).text((im.size[0]/2,im.size[1]/2),s,font=ImageFont.truetype(FB,fs),fill=(*col,255),anchor='mm');im.save(q)
    o=pic(w,h_,q,loc,em=em);m=o.data.materials[0];t=next(n for n in m.node_tree.nodes if n.type=='TEX_IMAGE');m.node_tree.links.new(t.outputs['Alpha'],m.node_tree.nodes['Principled BSDF'].inputs['Alpha']);m.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value=(0,0,0,1);[m.node_tree.links.remove(l) for l in list(m.node_tree.nodes['Principled BSDF'].inputs['Base Color'].links)];o.visible_shadow=False;return o
def Ac():  # home, and a very long dotted line
    S=(-.8,-.8,.5);stars(1.4,galaxy(0,12,50));sunlight(S,5);e=earth(sun=S);e.location=(-.35,0,-1.15);c=farcam((0,-6,0),(0,0,0),46);a=V((.12,.2,-.16));b=V((1.05,60,20));m=glow((1,.72,.38),4);dt=[];D=1.9
    for i in range(34): u=(i/34)**2.4;o=ball(.020+.16*u,m,a.lerp(b,u));o.visible_shadow=False;dt.append((o,i/34))
    def up(t):
        e.rotation_euler=face(-95-5*t,25)
        for o,u in dt: s=sm((t*1.0-.15-u*.9)/.15);o.scale=[max(.001,s)]*3
        spacecam(c,(.0,-5.4+.3*t,.25),(.05,0,.10),46)
    return up,D
def Ad():  # over 1,500 light-years
    stars(2.0,galaxy(0,8,58));c=farcam((0,-6,0),(0,0,0),46);e_,sp,l=minihole(.20,(0,8,.9),(68,-14,0),1.7);r=np.random.default_rng(3);C_=[(1,.86,.70),(.75,.85,1),(1,1,1),(1,.7,.5)];S_=[(ball(r.uniform(.004,.010),glow(C_[i%4],r.choice([8,16,30]))),r.uniform(-4,4),r.uniform(-6,6),r.uniform(0,60)) for i in range(240)];ri=tube([(math.cos(a),0,math.sin(a)) for a in np.linspace(0,2*math.pi,97)],.022,glow((1,.55,.20),5));t1=label3('ly1.png','OVER 1,500',3.0,.55,(0,7.6,-.75));t2=label3('ly2.png','LIGHT-YEARS AWAY',3.0,.38,(0,7.6,-1.20),(255,190,120));D=2.8
    def up(t):
        sp(t);v=math.exp(-t*1.7)
        for o,x,z,p in S_: y=((p-34*(1-v))%60)-5;o.location=(x*(1+.05*max(0,y)),y,z*(1+.05*max(0,y)));o.scale=(1,1+18*v,1);o.hide_render=6<y<9 and abs(x)<1.6 and -1.7<z<1.8
        k=sm((t-.05)/1.2);e_.location=(0,lr(60,8,k**.6),lr(3,.9,k));n=sm((t-.95)/.3);ri.location=(0,7.8,.9);ri.scale=[.78*(1.5-.5*n)]*3;ri.hide_render=n<=0;[setattr(o,'hide_render',t<x) for o,x in((t1,.95),(t2,1.35))];spacecam(c,(0,-1.2,.1),(0,8,.12),46)
    return up,D
def popcorn():
    q=MY+'pop.png'
    if not os.path.exists(q): im=Image.new('RGB',(800,400),(228,222,208));d=ImageDraw.Draw(im);[d.rectangle((i*100,0,i*100+50,400),fill=(180,34,28)) for i in range(8)];im.save(q)
    m,t,b=newmat('pb');a=t.nodes.new('ShaderNodeTexImage');a.image=bpy.data.images.load(q,check_existing=True);t.links.new(a.outputs[0],b.inputs['Base Color']);b.inputs['Roughness'].default_value=.6;n=48;v=[];f=[];uv=[]
    for i in range(n+1): a_=2*math.pi*i/n;v+=[(.062*math.cos(a_),.062*math.sin(a_),0),(.088*math.cos(a_),.088*math.sin(a_),.16)]
    for i in range(n): f.append((2*i,2*i+2,2*i+3,2*i+1));uv+=[(i/n,0),((i+1)/n,0),((i+1)/n,1),(i/n,1)]
    me=bpy.data.meshes.new('pc');me.from_pydata(v,[],f);l=me.uv_layers.new();l.data.foreach_set('uv',[c for q in uv for c in q]);o=obj(me,m,smooth=True);r=np.random.default_rng(2);pm=plain((.80,.72,.50),.8);L=[]
    k=meta([(r.normal(0,.0055),r.normal(0,.0055),r.normal(0,.0055),r.uniform(.005,.008)) for _ in range(7)],pm,.0016)
    for i in range(70): a_=r.uniform(0,6.28);R=.078*math.sqrt(r.random());p=k if i==0 else link(bpy.data.objects.new('pk',k.data));p.location=(R*math.cos(a_),R*math.sin(a_),.155+.022*(1-R/.08)+r.uniform(0,.010));p.rotation_euler=r.uniform(0,6.28,3);L.append(p)
    return par([o,cyl(.062,.062,.004,pm,(0,0,.002))]+L,empty()),k
def sofa_scene(hole_):
    livingroom();h=make('guy');h.rig.location=(0,.40,-.40);b,k=popcorn();area((-1.4,-1.6,2.0),(0,.3,1.1),.9,34 if hole_ else 40,(1,.90,.78));area((1.5,-.8,1.7),(0,.3,1.1),.6,12,(.6,.78,1));c=cam((0,-1.4,1.3),(0,.4,1.1),44,1.6,3.0);b.location=(.10,-.02,.60);return h,b,k,c
def arms_pop(h,b,u,mo):  # left hand round the bucket, right hand between bucket and mouth
    hold(h,'L',V(b.location)+V((.145,.06,.075)),pole=(1,.5,-.5),fingers=(-.80,-.62,.05),palm=(-.55,.80,0));h.curl('L',30,16);p=V((b.location.x-.055,b.location.y+.03,.86)).lerp(mo+V((-.075,-.055,-.075)),u);hold(h,'R',p,pole=(-1,.3,-.7),fingers=V((.45,-.55,-.65)).lerp(V((.50,.30,.72)),u),palm=V((.3,.4,-.8)).lerp(V((.35,.85,-.2)),u));h.curl('R',44,26)
def Ae():  # safe on the sofa
    h,b,k,c=sofa_scene(0);D=1.6
    def up(t): u=kf(t,(0,.1),(.45,1),(.60,1),(1.05,0),(1.6,.5));ch=(math.sin(t*2*math.pi*2.4)+1)/2;h.reset();sit(h,.17,-.46,.40,-5);h.spine(3,0,0);h.head(1,0,3*math.sin(t*1.5));h.look(1,0);f=face_at(h);arms_pop(h,b,u,f+V((0,-.03,-.075)));h.expr({'smile':.6},mouth_open=.06+.22*max(0,u-.5)*2*(t<.6)+.10*ch*(t>.6),eye_closure=blink(t,.9));h.apply();shotcam(c,(.10-.05*t,-1.42+.05*t,1.24),(0,.3,.98),t,44,face_at(h),.6,0,9)
    return up,D
def Af():  # ... for now
    h,b,k,c=sofa_scene(1);e,sp,l=minihole(.105,(.40,.62,1.62),(16,-12,0),2.0);r=np.random.default_rng(4);PK=[(link(bpy.data.objects.new('fp',k.data)),r.uniform(0,1),r.uniform(0,6.28)) for _ in range(16)];D=2.8
    def up(t):
        n=sm((t-1.0)/.35);g=sm(t/.8);sp(t*1.4);e.scale=[max(.01,g*(1+.05*math.sin(t*9)))]*3;e.location=(.40,.62,1.60+.025*math.sin(t*2.2));l.energy=2.0*.105**2*260*g*6;C0=V(e.location);B0=V(b.location)+V((0,0,.17))
        for o,p,a in PK: u=((t-.35)*.75+p)%1;on=t>.35+.3*p;q=B0.lerp(C0,u**1.6);s=math.sin(math.pi*u);o.location=q+V((.10*s*math.cos(a+u*7),.10*s*math.sin(a+u*7)-.10*s,.05*s));o.scale=(1-.5*u,1-.5*u,1+1.6*u*u);o.rotation_euler=((C0-q).to_track_quat('Z','Y')).to_euler();o.hide_render=not on or u>.93
        h.reset();sit(h,.17,-.46,.40,-5);h.spine(3,0,4*n);h.head(1-4*n,-3*n,lr(0,34,n));h.look(-3*n,14*n);arms_pop(h,b,0,face_at(h));h.expr({'smile':.5*(1-n),'shock':.95*n},eye_closure=blink(t,.55));h.apply();shotcam(c,(-.10+.04*t,-1.42+.06*t,1.28),(.10,.35,1.18),t,52,face_at(h),.7,0,10)
    return up,D
FN=dict(A=A,B=B_,C=C,D=D_,E=E,F=F,G=G,H=H,I=I,J=J,K=K,L=L,M=M,N=N,O=O,P=P,Q=Q,R=R,S=S,T=T_,U=U,V=Vv,W=W,X=X,Y=Y,Z=Z_,Aa=Aa,Ab=Ab,Ac=Ac,Ad=Ad,Ae=Ae,Af=Af)
SPEED=1.0
CUTS=[('A',0,0),('B',1.60,0),('C',2.92,0),('D',4.60,0),('E',6.42,0),('F',8.42,0),('G',10.36,0),('H',13.44,0),('I',15.32,0),('J',16.90,0),('K',19.00,0),('L',21.22,0),('M',22.08,0),('N',23.42,0),('O',25.40,0),('P',27.84,0),('Q',29.34,0),('R',31.98,0),('S',33.90,0),('T',35.74,0),('U',38.02,0),('V',39.50,0),('W',40.96,0),('X',42.66,0),('Y',45.76,0),('Z',48.34,0),('Aa',50.64,0),('Ab',53.14,0),('Ac',54.24,0),('Ad',56.00,0),('Ae',58.74,0),('Af',60.22,0)]
