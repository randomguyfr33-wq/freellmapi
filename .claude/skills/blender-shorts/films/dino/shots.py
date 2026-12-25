# "What if the dinosaurs never died out?"
from dinos import *
from city import _nm
from scans import scan
from nature import *
from nature import _nm
import nature,sets,land
land_earth=nature.earth
CAST['friend']={**CAST['friend'],'brow':'eyebrow009'}
CAST['wo2']={**CAST['woman'],'skin':'young_asian_female','race':{'asian':1},'hair':('toigo_curled_under_bob',(.07,.05,.05)),'eyes':'darkbrown','tex':{'female_casualsuit01':'wtee_rose.jpg'}}
CAST['mum']=dict(male=0,age=34,muscle=.45,weight=.5,height=.5,race={'african':1},skin='young_african_female',eyes='darkbrown',brow='eyebrow010',lash='eyelashes03',outfit='female_casualsuit01',tex={'female_casualsuit01':'wtee_teal.jpg'},shoes='shoes04',hair=('braid01',(.05,.035,.03)),d={**EY})
REX2=dict(c1=(.060,.066,.034),c2=(.155,.145,.070),st=(.026,.026,.013),be=(.30,.27,.17))
def cam_(p,l,f=40,foc=2,fs=5): c=cam(p,l,f,foc,fs);c.data.clip_start=.01;return c
def plain_(seed=0,n=9000,x=9,y=(-1,26),h=.28,gc=((.10,.10,.045),(.17,.14,.075)),grass=((.07,.11,.025),(.22,.22,.075)),w=.008):  # open country with grass
    land.grid(-140,140,-10,420,70,120,lambda X,Y:.25*land.pnoise(X*.12,Y*.12)*np.clip((Y-6)/20,0,1)+7*np.clip((Y-90)/300,0,1)*(1+land.pnoise(X*.018,Y*.018)),land.ground(*gc,1.1,.03));land.far((.09,.11,.05),-.8);rn=np.random.default_rng(seed);u=rn.random(n)**1.6;yy=y[0]+(y[1]-y[0])*u;P=np.stack([rn.uniform(-1,1,n)*(x*.25+x*u),yy,np.zeros(n)],1);return land.blades(P,h,land.grassmat(*grass),w,.35,seed,4)
def forest(seed=0,xs=((-9,9),(-6,15),(5,12),(9,8),(-13,22),(2,30),(14,24),(-3,38),(8,36),(-18,34)),h=17): return [conifer((x,y,0),h*(.8+.05*(i%7)),seed*13+i) for i,(x,y) in enumerate(xs)]
def run(h,u,tt,lean=13):  # running: long quick steps, arms pumping
    walk(h,u,step=.46,lift=.26,arms=.42,lean=lean,drop=.05)
    for sd,x,ph in(('L',1,0),('R',-1,.5)): a=2*math.pi*u+(0 if sd=='L' else math.pi)+.3;g,s=h.fk('upperarm01.'+sd);w=math.sin(a);h.arm(sd,s+V((x*.02,-.10-.26*max(-.4,w),-.20+.16*w)),pole=(x*.5,1,-.3),fingers=(-x*.2,-.8,.5),palm=(-x,0,.1));h.curl(sd,58,40)
def A():  # a street, people running, T. rex behind them
    land.daysky(44,155,.15,3.6,.5);D=avenue(0,0,2,5,cars=1);e,p=trex(1.25,hero=1);area((-1,-3,3),(0,3,1.4),3,260,(1,.93,.82));H=[(n,x,y,ph) for n,x,y,ph in(('guy',.95,2.6,0),('wo2',-1.05,3.6,.4),('mum',2.0,5.0,.7),('friend',-2.3,5.6,.2))];P=[(make(n),x,y,ph) for n,x,y,ph in H];[setattr(h.rig,'location',(x,y,0)) for h,x,y,ph in P];c=cam_((0,-4,1.3),(0,5,2),56,5);T_=2.7
    def up(t):
        k=t/T_;p(t,t*.62+.1,1,.25+.75*sm((t-1.0)/.35),6*math.sin(t*1.7),8+10*sm((t-.8)/.5));e.location=(-.75,18.2-3.5*t,0)
        for i,(h,x,y,ph) in enumerate(P): run(h,t*1.55+ph,t);h.head(4,0,14*math.sin(t*2.4+i*2));h.expr({'shock':.9,'worry':.4},mouth_open=.25);h.rig.location=(x+.05*math.sin(t*3+i),y-1.9*t,0);h.apply()
        q=.05*math.exp(-((t*1.24+.2)%1)*7);shotcam(c,(.15,-3.4-1.5*t,1.18+q),(.10,8,2.75),t,60,(0,2.4-1.9*t,1.4),1.3,0,1)
    return up,T_
def rocklight(): nature.space_world(1.2,20);sun((.75,-.55,.40),5.0,(1,.96,.90),.5)
def B1():  # a rock on its way
    rocklight();sd=(.75,-.55,.40);E_,a,k=land_earth(30,(-13,118,9),sd,12,-75,200);R=skyrock(1.9,(0,0,0));S_=[skyrock(.10,(0,0,0),7+i) for i in range(9)];rn=np.random.default_rng(3);Q=[V(rn.normal(0,1.6,3))+V((2.2,-1.5,1.0)) for _ in S_];c=cam_((0,-12,2),(0,30,0),40,9);D=1.9
    def up(t):
        R.location=(lr(2.7,.75,t/D),lr(-2.5,9,t/D),lr(2.9,.1,t/D));R.rotation_euler=(.5*t+.4,.35*t,.2)
        for i,(s,q) in enumerate(zip(S_,Q)): s.location=R.location+q*(1+.06*t);s.rotation_euler=(t*(1+i*.2),t,i)
        shotcam(c,(0,-12,1.2),(-.9,30,1.2),t,44,R.location,.5,-4+2*t,2)
    return up,D
def B2():  # six miles wide: close past its surface
    rocklight();E_,a,k=land_earth(60,(26,170,-30),(.75,-.55,.40),12,-75,160);R=skyrock(5,(0,8,0),5);area((-9,-6,7),(0,8,0),6,500,(.45,.62,1));c=cam_((0,-8,2),(0,8,0),46,14);D=1.85
    def up(t): R.rotation_euler=(.25+.10*t,.12*t,.5+.16*t);shotcam(c,(-3.0+1.6*t,-7.2+1.0*t,3.2-.5*t),(.1,8,.4),t,50,(0,3.4,1),.6,5-3*t,3)
    return up,D
def B3():  # it hits
    nature.space_world(1.1,20);sd=V((-.8,-.45,.35));sun(sd,4.6,(1,.97,.92),.5);E_,a,k=land_earth(10,(0,0,0),sd,18,-88,256);n=V((.26,-.93,.26)).normalized();imp=n*10.0;R=skyrock(.16,(0,0,0),5);tr=limb([(0,0,0),(0,0,.8),(0,0,2.6)],[.15,.10,.004],glow((1,.45,.12),7),None);fb=suncore(1,(0,0,0),s=16)[0];w=suncore(1,(0,0,0),(1,.30,.05),(1,.65,.25),5,5)[0];c=cam_((0,-33,4),(0,0,0),40,24,8);C0=V((3,-29,5));cd=C0.normalized();hk=(10.45-imp.dot(cd))/(C0-imp).dot(cd);hp=imp+(C0-imp)*hk;h1=halo(1,hp,(3,-29,5),(1,.50,.18),1.5,2.8);h2=halo(1,hp+cd*.05,(3,-29,5),(1,.80,.52),9,4.5);ti=.95;D=2.65
    me=bpy.data.meshes.new('ring');q=n.to_track_quat('Z','Y');m=96;me.from_pydata([(0,0,0)]*(3*m),[],[(r*m+i,r*m+(i+1)%m,(r+1)*m+(i+1)%m,(r+1)*m+i) for r in(0,1) for i in range(m)]);rg=obj(me,glow((1,.62,.30),5),smooth=True);d0=V((.62,-.45,.64)).normalized();tr.rotation_euler=d0.to_track_quat('Z','Y').to_euler()
    def up(t):
        u=t-ti;p=imp+d0*max(0,-u)*9.5;R.location=p;tr.location=p;R.hide_render=tr.hide_render=u>0;tr.scale=[1.0,1.0,1.0]
        g=max(1e-3,u);on=u>0;fb.hide_render=w.hide_render=rg.hide_render=not on;h2.hide_render=h1.hide_render=not on;r=1.35*(1-math.exp(-g*3.2));fb.location=imp-n*.15*r;fb.scale=[r]*3;w.location=imp-n*.75*r;w.scale=[r*1.25]*3;h1.scale=[2+9*(1-math.exp(-g*2.4))]*3;h2.scale=[(7*math.exp(-g*5)+2.2)]*3
        a_=.42*(1-math.exp(-g*1.1))*1.6;V_=[]
        for r_,b in((10.05,-.035),(10.16,0),(10.05,.012)):
            for i in range(m): x=max(.002,a_+b*.42*(1+a_)*math.exp(-g*.75));f=2*math.pi*i/m;V_.append(q@V((math.sin(x)*math.cos(f),math.sin(x)*math.sin(f),math.cos(x)))*r_)
        me.vertices.foreach_set('co',np.array([list(v) for v in V_],np.float32).ravel());me.update();sh=.35*math.exp(-abs(u)*3)*(u>0);shotcam(c,(3+.2*t,-29+1.2*t,5),(1.0,0,1.0),t,42,imp,.6+sh*10,-6,4)
    return up,D
def C1():  # fires
    world((.10,.032,.010),.55);land.grid(-60,60,-6,120,60,80,lambda X,Y:.15*land.pnoise(X*.3,Y*.3),land.ground((.035,.025,.018),(.015,.012,.010),1.2,.05));[conifer((x,y,0),h,i,land.leafmat((.012,.012,.006),(.03,.022,.010)),900) for i,(x,y,h) in enumerate(((-4.5,8,15),(5.5,11,17),(-9,17,18),(2,24,20),(10,22,18),(-3,30,20)))];F=[flamecard(w,h,(x,y,0),(0,-7,1.6),i,s) for i,(w,h,x,y,s) in enumerate(((9,7,-7,14,2.6),(11,9,6,18,2.6),(16,12,-2,34,2.2),(5,3.4,-4.2,7.5,3),(5,4,5.6,9,3),(26,15,3,50,2)))];area((-6,13,3),(0,3,2),5,2600,(1,.38,.10));area((7,15,4),(0,3,2),5,2600,(1,.42,.12));area((0,30,8),(0,3,3),8,3000,(1,.40,.12));e,p=trex(.9,**REX2);e.rotation_euler=(0,0,rad(-62));em=Fall(420,(-6,6),(0,16),(0,9),.016,(1,.4,.1),-1.6,2,.3);em.o.data.materials[0]=glow((1,.42,.10),12);c=cam_((0,-7,1.6),(0,8,3),50,9);D=1.05
    def up(t):
        for i,f in enumerate(F): f.default_value=t*1.0+i*3 if hasattr(f,'default_value') else 0
        em.set(t);p(t,t*.95,1,.55,-10,-4);e.location=(-3.0+4.2*t,9.5-1.2*t,0);shotcam(c,(.2,-7+.4*t,1.5),(.2,9,3.6),t,54,e.location+V((0,-1,2)),1,0,5)
    return up,D
def C2():  # giant waves
    land.daysky(16,120,.13,2.2,.9,col=(1,.80,.62));sS=land.Sea(-1,1,-1,1,8,8,big=6,col=(.03,.22,.23));sm_=sS.mat;sS.o.hide_render=True;pb=sm_.node_tree.nodes['Principled BSDF'];pb.inputs['Emission Color'].default_value=(.05,.34,.34,1);pb.inputs['Emission Strength'].default_value=.22;pb.inputs['Roughness'].default_value=.22;S0=land.Sea(-70,70,0,30,120,60,-.25,(.010,.035,.040),seed=4,big=4);W=140;Hh=80;me=bpy.data.meshes.new('wave');F=[(i*(W+1)+j,i*(W+1)+j+1,(i+1)*(W+1)+j+1,(i+1)*(W+1)+j) for i in range(Hh) for j in range(W)];me.from_pydata([(0,0,0)]*((W+1)*(Hh+1)),[],F);at=me.attributes.new('foam','FLOAT','POINT');o=obj(me,sm_,smooth=True);land.grid(-60,60,-8,9,60,30,lambda X,Y:.4*np.clip((2-Y)/5,-.8,1)+.03*land.pnoise(X,Y),land.ground((.24,.19,.12),(.17,.13,.085),2,.01,wet=1));[land.palm((x,y,.2),h,.9,i,az) for i,(x,y,h,az) in enumerate(((-2.4,2.2,5.2,150),(3.0,3.0,6.0,20),(-5.2,3.6,5.6,200),(5.6,1.6,4.6,-20)))];e,p=trex(.42,**REX2);e.rotation_euler=(0,0,rad(12));s=np.linspace(0,1,Hh+1);px=PC([0,.18,.42,.66,.82,.92,1],[9,3.2,.4,.2,-1.3,-3.3,-4.1]);pz=PC([0,.18,.42,.66,.82,.92,1],[0,1.2,7.2,13.2,16.0,15.4,13.2]);x=np.linspace(-62,62,W+1);c=cam_((0,-7,1.5),(0,10,5),58,9);rn=np.random.default_rng(1);sp=Fall(900,(-26,26),(14,22),(10,22),.07,(.8,.86,.88),1.5,3,.8);sp.o.data.materials[0]=glow((.80,.90,.92),.7);D=1.6
    def up(t):
        S0.set(t+3,.10);X=np.tile(x,(Hh+1,1));wv=.9*np.sin(x*.13+1)+.5*np.sin(x*.31+t);Y=(27-5.0*t)+wv[None]-(-px(s))[:,None]*1.0+np.abs(x)[None]*.10;Z=pz(s)[:,None]*(1+.07*np.sin(x*.17+.6)+.03*np.sin(x*.7+t*2))[None]-.5;N_=land.pnoise(X*.5+3,(s[:,None]*14+0*X)-t*2.2);Y=Y+N_*.30;N2=land.pnoise(X*1.6,(s[:,None]*34+0*X)-t*4);Y=Y+N2*.10;me.vertices.foreach_set('co',np.stack([X,Y,Z],-1).astype(np.float32).ravel());fo=np.clip((s[:,None]-.80)*4+N2*.5+.12*N_-.05,0,1)+np.clip(N2*1.2+N_*.7-.55,0,1)*.7;at.data.foreach_set('value',np.clip(fo,0,1).astype(np.float32).ravel());me.update();sp.o.location.y=-5*t;sp.set(t)
        p(t,t*.9,1,.6,8,-2);e.location=(.55,4.6-1.6*t,.15);shotcam(c,(.0,-6.4,1.25),(.1,9,5.0),t,60,e.location+V((0,0,1)),1.5,0,6)
    return up,D
def C3():  # the sky goes dark
    world((.16,.17,.20),.5);l=sun((-.3,.9,.30),2.0,(1,.72,.50),1.5);l=l if hasattr(l,'data') else [o for o in bpy.data.objects if o.type=='LIGHT'][0];land.grid(-120,120,-10,300,80,100,lambda X,Y:.2*land.pnoise(X*.2,Y*.2)+4*np.clip((Y-60)/200,0,1),land.ground((.075,.068,.060),(.045,.042,.038),1.2,.04));lf=land.leafmat((.028,.026,.020),(.05,.045,.034));[conifer((x,y,0),h,i,lf,1100) for i,(x,y,h) in enumerate(((-7,14,17),(8,20,19),(-13,30,20),(13,34,21)))];e,p=sauropod(.95,(.075,.072,.062),(.15,.14,.12),(.2,.19,.17));e.rotation_euler=(0,0,rad(-38));a_=Fall(1500,(-6,6),(-5,14),(0,11),.018,(.34,.32,.30),.8,1,.25);sm_=halo(9,(-10,70,20),(0,-9,1.7),(1,.55,.30),1.3,2.0);bg=bpy.context.scene.world.node_tree.nodes['Background'];c=cam_((0,-9,1.7),(0,10,5),56,12);D=2.0
    def up(t):
        k=sm((t-.1)/1.5);a_.set(t);p(t,t*.33,1,-.15*k,.15);e.location=(-1.6+.9*t,11.5-.7*t,0);bg.inputs[1].default_value=lr(1.6,.42,k);l.data.energy=lr(2.6,.40,k);sm_.scale=[lr(1,.45,k)]*3;shotcam(c,(.3,-9+.4*t,1.6),(.2,11,5.2),t,58,e.location+V((0,0,3)),.8,0,7)
    return up,D
def C4():  # and cold
    world((.20,.25,.34),.62);sun((-.7,-.4,.55),1.1,(.70,.82,1),6);land.grid(-60,60,-6,140,120,160,lambda X,Y:.10*land.pnoise(X*.6,Y*.6)+.35*land.pnoise(X*.12,Y*.12)*np.clip((Y-3)/6,0,1)-.02,land.ground((.55,.60,.68),(.62,.67,.75),1.2,.02,.6));S_,ms=scan('trex',1.25);S_.location=(.02,.55,-.13);S_.rotation_euler=(rad(-5),rad(-5),rad(24));[conifer((x,y,0),h,i,land.leafmat((.05,.05,.05),(.10,.10,.10)),260) for i,(x,y,h) in enumerate(((-7,16,14),(5,20,16),(11,28,17),(-14,30,16)))];s=Fall(1500,(-3,3),(-3,9),(0,4.5),.0085,(.85,.88,.92),.9,1,.18);area((-1.8,-1.4,2.2),(0,.5,.4),1.2,46,(.85,.92,1));area((2.0,1.8,1.4),(0,.5,.4),1,40,(.5,.68,1));rn=np.random.default_rng(3);c=cam_((0,-2.6,.8),(0,.6,.4),42,3);D=2.0
    def up(t): s.set(t);shotcam(c,(-.5+.22*t,-2.35+.18*t,.62),(.02,.6,.50),t,46,(0,.3,.4),.7,0,8)
    return up,D
def D1():  # three of four species gone
    world((.17,.16,.16),.42);sun((-.5,-.6,.55),2.0,(1,.86,.72),3);land.grid(-80,80,-8,200,80,100,lambda X,Y:.10*land.pnoise(X*.3,Y*.3),land.ground((.12,.105,.09),(.07,.062,.055),1.2,.04));halo(34,(0,120,16),(0,-9,2),(.8,.55,.40),.35,1.6);e1,p1=sauropod(.55,(.09,.085,.065),(.19,.175,.13));e1.location=(3.0,14.5,0);e1.rotation_euler=(0,0,rad(-22));e2,p2=trex(.72);e2.location=(-2.3,8.8,0);e2.rotation_euler=(0,0,rad(20));e3,p3=trex(.30,(.10,.045,.022),(.22,.115,.045),(.03,.018,.012),(.36,.27,.15));e3.location=(1.35,3.9,0);e3.rotation_euler=(0,0,rad(-24));p1(.2,.1,.2);p2(.2,.1,.2);p3(.2,.1,.2);cr,ms=scan('caiman',2.3,60000);cr.location=(-.55,1.0,0);cr.rotation_euler=(0,0,rad(-52));bpy.context.view_layer.update();B=[Burn(kids(e2),5200,.034,(1.1,.1,.6),.9,(.30,.24,.18),1),Burn(kids(e1),5200,.045,(1.2,.1,.6),.7,(.34,.31,.25),2),Burn(kids(e3),3600,.015,(.8,.1,.45),2.0,(.34,.20,.11),3)];area((-3,-3,4),(0,3,1),2.5,240,(1,.88,.72));c=cam_((0,-6,1.7),(0,6,2.1),50,8);T=[1.2,2.0,2.75];D=3.9
    def up(t):
        p2(t,.1,.25,.1,6*math.sin(t),2);p1(t,.1,.2,.05*math.sin(t),.1);p3(t,.1,.3,.1,14*math.sin(t*1.6),4)
        for b,q in zip(B,T): b.set(cl((t-q)/1.25))
        shotcam(c,(.1+.05*t,-5.6+.42*t,1.55-.10*t),(.15,6,2.15-.28*t),t,54,(-.4,1.5+5*(1-sm((t-2.4)/.8)),.8),.7,0,9)
    return up,D
def E1():  # it misses
    rocklight();sd=(.75,-.55,.40);E_,a,k=land_earth(30,(-9,96,-4),sd,12,-75,220);R=skyrock(1.35,(0,0,0));c=cam_((0,-12,2),(0,30,0),42,12,6);D=1.35;rn=np.random.default_rng(3);S_=[skyrock(.07,(0,0,0),7+i) for i in range(7)];Q=[V(rn.normal(0,1.2,3))+V((-2,1,-.5)) for _ in S_]
    def up(t):
        k=t/D;R.location=(lr(-6.5,8.6,k),lr(26,2,k),lr(6.2,3.2,k));R.rotation_euler=(1.2*t,.8*t,.3)
        for i,(s,q) in enumerate(zip(S_,Q)): s.location=R.location+q
        shotcam(c,(0,-12,1.4),(lr(-2.2,.4,k),30,1.8),t,46,R.location,.6,lr(-4,4,k),10)
    return up,D
def E2():  # T. rex watches it go by
    land.daysky(7,60,.10,2.0,.7,col=(1,.70,.45));plain_(3,9000,8,(0,24),.35);forest(2,((-10,24),(9,22),(-15,34),(4,40),(14,38),(-5,46)));e,p=trex(1.0,hero=1);e.location=(1.5,5.6,0);e.rotation_euler=(0,0,rad(-34));area((-3,-2,5),(0,3,3.4),3,520,(1,.80,.58));m=limb([(0,0,0),(0,0,8),(0,0,24)],[.42,.26,.01],glow((1,.62,.28),6));h=halo(4.5,(0,0,0),(0,-3,1.6),(1,.72,.42),5,3.0);c=cam_((0,-3,1.6),(0,5,3.6),54,7);D=1.2
    def up(t):
        k=t/D;q=V((lr(-34,17,k),88,lr(56,50,k)));h.location=q;m.location=q;m.rotation_euler=V((-51,0,6)).to_track_quat('Z','Y').to_euler();p(t,.1,.2,.18,lr(20,-6,sm(k)),-16);shotcam(c,(-.4,-3.6+.2*t,1.45),(.1,5,4.4),t,58,(0,3.4,3.6),.6,0,11)
    return up,D
def F1():  # still ruling the land: a herd
    land.daysky(24,140,.14,3.4,.6,col=(1,.88,.70));plain_(1,12000,11,(-2,30),.34);[land.tree((x,y,0),h,i,leaves=3800) for i,(x,y,h) in enumerate(((-12,30,9),(12,34,10),(17,46,11),(-20,44,11)))];forest(1,((-16,62),(-9,70),(6,66),(15,72),(24,66)));H=[(sauropod(.95),0.8,13,.0),(sauropod(.80,(.11,.09,.065),(.23,.20,.15)),-5.4,23,.35),(sauropod(.42),3.6,8.2,.6),(sauropod(.88),6.5,33,.7)];[setattr(e,'rotation_euler',(0,0,rad(-50))) for (e,p),x,y,ph in H];area((-6,-4,8),(0,10,4),5,260,(1,.88,.70));c=cam_((0,-9,1.6),(0,12,4.6),58,14,8);D=2.0
    def up(t):
        for (e,p),x,y,ph in H: s=e.scale[0];p(t+ph*5,t*.36/s**.5+ph,1,.10*math.sin(t+ph*6),.10);e.location=(x-1.6+.84*t*s,y-.70*t*s,0)
        shotcam(c,(-.6+.25*t,-9.5+.5*t,1.45),(.2,12,4.9),t,60,(0,10,3),.8,0,12)
    return up,D
def F2():  # T. rex comes through the ferns
    land.daysky(38,150,.10,2.6,.6);land.grid(-40,40,-6,90,60,80,lambda X,Y:.08*land.pnoise(X*.5,Y*.5),land.ground((.060,.045,.028),(.05,.065,.022),2,.03));rn=np.random.default_rng(5);P=[(x,y,0) for x,y in zip(rn.uniform(-5,5,110),rn.uniform(-.6,17,110)) if abs(x)>.85+.03*y or y>13];ferns(P,1.05,1);forest(3,((-6.5,10),(6,8),(-9,17),(8.5,16),(3,24),(-4,27),(12,26),(-14,28),(0,36),(7,38)),19);land.far((.04,.07,.03),-.5);e,p=trex(1.0,hero=1);area((-3,-1,5.5),(0,6,3),2.5,420,(1,.92,.75));area((4,12,6),(0,7,3),3,500,(.75,.95,.75));c=cam_((0,-4.2,1.2),(0,6,2.8),52,8);D=2.0
    def up(t): p(t,t*.52+.55,1,.12+.55*sm((t-1.1)/.35),8*math.sin(t*1.4),10);e.location=(0,14.2-2.7*t,0);shotcam(c,(.35-.1*t,-4.0,1.25),(.05,6,2.75),t,54,e.location+V((0,-3.4,3)),.9,0,13)
    return up,D
def F3():  # and they already had, for over a hundred million years
    land.daysky(5,8,.16,2.6,.7,col=(1,.60,.32));land.grid(-200,200,-10,500,90,120,lambda X,Y:.3*land.pnoise(X*.1,Y*.1)+10*np.clip((Y-150)/300,0,1)*(1+land.pnoise(X*.012,Y*.012)),land.ground((.05,.035,.022),(.075,.055,.03),1.0,.03));forest(5,((-12,34),(13,42),(-20,52),(19,58),(-7,64)),19);halo(26,(6,170,18),(0,-10,1.6),(1,.55,.22),1.6,2.2);H=[(sauropod(1.0),-6,26,0),(trex(.95),4.4,17,.4),(sauropod(.62),5.5,38,.5)];[setattr(e,'rotation_euler',(0,0,rad(-84))) for (e,p),x,y,ph in H];rn=np.random.default_rng(2);land.blades(np.stack([rn.uniform(-6,6,7000),rn.uniform(-6,8,7000),np.zeros(7000)],1),.45,land.grassmat((.035,.03,.012),(.09,.07,.025)),.010,.4,2,4);c=cam_((0,-10,1.6),(0,20,5),52,18,8);D=2.35
    def up(t):
        for (e,p),x,y,ph in H: p(t+ph*4,t*(.36 if ph!=.4 else .62)+ph,1);e.location=(x+(.95 if ph!=.4 else 2.7)*t,y,0)
        shotcam(c,(0,-10,1.3),(.3,20,5.0),t,56,(0,20,3),.6,0,14)
    return up,D
def G1():  # T. rex, close
    land.daysky(30,140,.09,2.4,.5);plain_(4,2500,6,(4,24),.4);forest(4,((-6,14),(5,16),(-10,22),(9,24),(0,30),(15,30)));e,p=trex(1.0,hero=1);e.location=(0,3.4,0);area((-2.6,-2.8,5.2),(0,0,3.6),1.6,330,(1,.86,.66));area((3.2,2.6,4.6),(0,0,3.6),1.5,380,(.55,.75,1));c=cam_((0,-4,3.4),(0,0,3.6),36,4,4);D=2.25
    def up(t): p(t,.1,.12,.10+.10*math.sin(t*1.5),lr(46,18,sm((t-.3)/1.1)),4);shotcam(c,(-.5+.15*t,-3.9+.25*t,3.05),(.10,0,3.52),t,42,(0,-.4,3.6),.7,0,15)
    return up,D
def G2():  # ... and you
    land.daysky(30,140,.09,2.4,.5);plain_(4,2500,6,(4,24),.4);forest(4,((-6,14),(5,16),(-10,22),(9,24),(0,30),(15,30)));e,p=trex(.80,hero=1);e.location=(1.14,3.6,-1.15);e.rotation_euler=(0,0,rad(-16));h=make('guy',hi=1);h.rig.location=(-.075,0,0);area((-1.6,-1.8,2.3),(0,0,1.5),1.0,85,(1,.90,.76));area((2.2,1.4,2.4),(0,.4,1.6),1,90,(.60,.78,1));c=cam_((0,-1.9,1.5),(0,0,1.55),40,2,4);D=1.15
    def up(t): k=sm((t-.18)/.3);p(t,.1,.1,.10,-4+4*math.sin(t*2),2);h.reset();h.stand();h.head(lr(0,-6,k),0,lr(4,46,k));h.look(0,lr(4,16,k));h.expr({'calm':1-k,'shock':.75*k},eyebrows_up=.8*k,mouth_open=.18*k,eye_closure=blink(t,.15));h.apply();shotcam(c,(.02,-1.66+.05*t,1.52),(.10,0,1.56),t,50,face_at(h),.7,0,16)
    return up,D
def G3():  # Stegosaurus, long gone by then
    land.daysky(34,150,.13,3.0,.6);land.grid(-60,60,-6,140,70,80,lambda X,Y:.08*land.pnoise(X*.4,Y*.4),land.ground((.080,.060,.036),(.065,.075,.028),2,.03));land.far((.05,.08,.03),-.5);rn=np.random.default_rng(6);ferns([(x,y,0) for x,y in zip(rn.uniform(-7,7,95),rn.uniform(-2.4,18,95)) if not(-4.6<x<4.6 and 1.2<y<9)],.85,2);forest(6,((-9,16),(8,15),(-4,24),(4,26),(13,24),(-15,26),(0,34)),18);e,p=steg(1.0);e.rotation_euler=(0,0,rad(-58));area((-4,-3,5),(0,4,2),3,520,(1,.90,.72));c=cam_((0,-7,1.6),(0,4,2),52,9,6);D=1.65
    def up(t): p(t,t*.42,1,-.15,.10*math.sin(t*2));e.location=(.15+.50*t,6.1-.32*t,0);shotcam(c,(-.5+.25*t,-6.6+.3*t,1.45),(.1,4,1.95),t,58,(-1.4,2.8,1.4),.7,0,17)
    return up,D
def H1():  # smarter
    sets.desk();wall(5,2.7,paint((.10,.16,.15)),(0,1.9,-1),0);[box(.05+.02*((i*7)%3),.20,.26+.03*((i*5)%4),plain([(.22,.05,.04),(.05,.10,.18),(.20,.15,.05),(.07,.15,.10)][i%4],.7),(-1.1+i*.075,1.72,.76),bev=.004) for i in range(30)];box(2.6,.26,.03,wood(),(0,1.74,.60));e,p=trex(.36,hero=1);e.location=(0,1.28,-.86);HD=trexhead(e);gm=plain((.015,.013,.012),.25,0,1);gl=newmat('gl');gl[2].inputs['Base Color'].default_value=(.9,.95,1,1);gl[2].inputs['Roughness'].default_value=.02;gl[2].inputs['Alpha'].default_value=.05;G=empty((0,-1.12,.335));G.parent=HD;R_=.235
    for s in(-1,1): t_=tube([(s*.265+R_*math.cos(a),0,R_*math.sin(a)) for a in np.linspace(0,2*math.pi,33)],.022,gm);t_.parent=G;tube([(s*.49,0,.05),(s*.47,.30,.08),(s*.40,.62,.02)],.018,gm).parent=G
    tube([(-.05,0,.05),(0,-.02,.085),(.05,0,.05)],.022,gm).parent=G;EB=[]
    for s in(-1,1): eb=ball(.120,plain((.86,.80,.62),.12,0,1),(s*.235,-.80,.325));eb.parent=HD;pu=ball(.062,plain((.03,.018,.008),.05,0,1),(s*.235,-.893,.325),(1,.6,1));pu.parent=HD;EB.append((pu,s))
    ld_=land.ground((.10,.08,.045),(.15,.12,.065),6,.01);LD=[land.meta([(s*.235,-.79,.375,.135,1,1,.62)],ld_,.02) for s in(-1,1)];[setattr(o,'parent',HD) for o in LD]
    bk=par([box(.235,.32,.024,plain((.70,.66,.56),.9),(s*.119,0,.018),(0,s*-5,0),bev=.004) for s in(-1,1)]+[box(.25,.335,.008,plain((.25,.04,.03),.6),(s*.124,0,.002),(0,s*-3,0),bev=.002) for s in(-1,1)]+[box(.185-(.07 if i in(4,9,13) else .004*(i%3)),.0035,.001,plain((.10,.10,.10),.9),(s*.122,.12-.018*i,.0315),(0,s*-5,0),bev=0) for s in(-1,1) for i in range(14)],empty((0,-.06,0),(0,0,4)));m=mug(plain((.10,.24,.27),.3,0,.5));m=m[0] if isinstance(m,tuple) else m;m.location=(.40,.06,m.location.z);area((-1.1,-1.0,1.3),(0,.4,.35),.7,34,(1,.80,.55));area((1.2,.9,1.0),(0,.4,.4),.6,26,(.45,.68,1));area((0,-.9,.15),(0,.3,.35),.5,5,(1,.92,.8));c=cam_((0,-1.5,.6),(0,.4,.36),38,1.7,4);D=2.15
    def up(t): k=sm((t-1.15)/.35);p(t,.1,.0,.05+.05*max(0,math.sin(t*7))*(t<1.1),lr(6*math.sin(t*2.6),0,k),lr(24,3,k),lr(.12,0,k)*.3);shotcam(c,(.18-.07*t,-1.42+.10*t,.50),(0,.35,.40),t,45,(0,.1,.38),.6,0,18)
    return up,D
def H2():  # bigger
    land.daysky(17,120,.15,3.0,.7,col=(1,.80,.58));avenue(0,0,6,6,cars=1,far=0);nature.haze if 0 else None;e,p=trex(13.5,hero=0,fine=1);hz=plain((.42,.42,.44),1);[box(rn_,8,h,hz,(x,190+y,h/2),bev=0) for x,y,rn_,h in((-60,0,20,60),(-34,30,18,85),(34,20,20,72),(62,0,22,58),(14,50,20,95),(-12,60,18,70))];H=[(make(n),x,y,rz) for n,x,y,rz in(('guy',-.75,1.2,186),('wo2',.75,1.7,172))];[(setattr(h.rig,'location',(x,y,0)),setattr(h.rig,'rotation_euler',(0,0,rad(rz)))) for h,x,y,rz in H];area((-3,-3,4),(0,2,1),2,140,(1,.88,.70));c=cam_((0,-2.4,1.0),(0,20,14),64,30,8);D=2.05
    def up(t):
        p(t,t*.24+.35,.62,.15+.85*sm((t-.7)/.4),10*math.sin(t*1.1),16);e.location=(0,128-7*t,0);q=.10*math.exp(-abs(t-.55)*9)
        for i,(h,x,y,rz) in enumerate(H): h.reset();h.stand();h.spine(-4,0,0);h.head(-20,0,(-1)**i*6);a=h.fk('wrist.R')[1];h.apply()
        shotcam(c,(0,-2.6+.3*t,.95+q),(0,20,8.6),t,66,(0,60,12),.8,0,19)
    return up,D
def H3():  # we can only guess
    sets.livingroom();h=make('wo2',hi=1);h.rig.location=(0,-.7,0);area((-1.3,-2.4,2.2),(0,-.7,1.45),.8,48,(1,.88,.72));area((1.4,.0,2.0),(0,-.7,1.45),.6,30,(.55,.75,1));c=cam_((0,-2.4,1.5),(0,-.7,1.35),40,1.7,2.4);D=1.4
    def up(t):
        k=sm((t-.05)/.28)*(1-.65*sm((t-.95)/.35));h.reset();h.stand();h.head(-4*k,9*k,4*math.sin(t*2));h.look(-6*k,10*math.sin(t*3)*k)
        for sd,s in(('L',1),('R',-1)): h.rot('clavicle.'+sd,0,0,0);a=h.fk('wrist.'+sd)[1];h.arm(sd,V(a).lerp(V((s*.33,-.28,1.14)),k),pole=(s*.4,1,-.8),fingers=V((0,-.1,-1)).lerp(V((s*.62,-.70,.18)),k),palm=V((-s,0,0)).lerp(V((0,-.18,1)),k));h.curl(sd,lr(22,12,k),lr(14,8,k),6*k)
        h.expr({'confused':.8*k,'smile':.35*k},eyebrows_up=.8*k,eye_closure=blink(t,.75));h.apply();shotcam(c,(.05,-2.42+.05*t,1.46),(0,-.7,1.30),t,50,face_at(h),.7,0,20)
    return up,D
def night(): world((.045,.070,.14),.8);sun((.5,.55,.6),.55,(.55,.70,1),2)
def soil(): return land.ground((.060,.040,.025),(.030,.021,.014),24,.006,fine=300)
def den(open_=1):  # a burrow mouth in a bank, at true size: the hole is 9 cm wide
    m=soil();rn=np.random.default_rng(2);n=150;xs=np.linspace(-.75,.75,n);zs=np.linspace(-.02,.62,90);X,Z=np.meshgrid(xs,zs);r=np.hypot(X/.050,(Z-.040)/.046);Y=.02+.30*np.clip(Z,0,1)**1.2+.018*land.pnoise(X*16,Z*16)+.03*land.pnoise(X*5+3,Z*5);Y=Y-.012*np.exp(-((r-1.25)/.28)**2)+.34*(1-np.clip((r-.82)/.30,0,1)**.7*1.0)*(r<1.12);me=bpy.data.meshes.new('bk');me.from_pydata(np.stack([X,Y,Z],-1).reshape(-1,3).tolist(),[],[(i*n+j,i*n+j+1,(i+1)*n+j+1,(i+1)*n+j) for i in range(89) for j in range(n-1)]);obj(me,m,smooth=True);land.grid(-1.2,1.2,-1.0,.10,160,90,lambda X,Y:.006*land.pnoise(X*14,Y*14)+.002*land.pnoise(X*50,Y*50)-.002,m);gm=land.grassmat((.05,.07,.02),(.14,.15,.05));P=[]
    for _ in range(1500):
        x=rn.uniform(-.7,.7);z=rn.uniform(.10,.60)
        if abs(x)>.07 or z>.12: P.append((x,.0+.30*z**1.2,z))
    land.blades(np.array(P),.10,gm,.0020,.8,1,5);land.blades(np.array([(x,rn.uniform(-.55,.0),0) for x in rn.uniform(-.7,.7,520) if abs(x)>.13]),.07,gm,.0018,.5,2,5);[land.rock(rn.uniform(.008,.026),(rn.uniform(-.4,.4),rn.uniform(-.45,-.02),.004),i) for i in range(20)];rt=land.ground((.12,.08,.05),(.06,.04,.025),40,.002);[tube([(x,.06,.115),(x+a,.00,.095),(x+a*1.6,.005,.070-b)],.0016,rt) for x,a,b in((-.03,.006,.004),(.012,-.008,.0),(.034,.004,.012))];return m
def I1():  # and our ancestors? something looks out
    night();den();e,p=quad('shrew');area((-.30,-.60,.36),(0,.02,.05),.16,7,(.62,.78,1));area((.36,-.30,.22),(0,.02,.05),.12,4.5,(1,.70,.42));c=cam_((0,-.5,.10),(0,0,.045),34,.5,5);D=1.45;p(0,0,0)
    def up(t): k=sm((t-.15)/.55);e.location=(0,.135-.085*k,.0);p(t,t*1.5*(k<1),k*(1-k)*3,lr(0,22*math.sin(t*2.6),k),4*math.sin(t*13)*k,0,.04);shotcam(c,(.07-.03*t,-.47+.04*t,.085),(0,.02,.052),t,33,(0,.0,.04),.18,0,21)
    return up,D
def I2():  # tiny, furry
    night();m=den();e,p=quad('shrew',1.4);p(0,0,0);e.rotation_euler=(0,0,rad(-52));e.location=(-.012,-.13,.0);rn=np.random.default_rng(5);[land.leafmesh(np.array([(x,y,.004)]),np.array([(a,b,.12)]),.045,land.leafmat((.10,.06,.025),(.17,.10,.04)),i,.5) for i,(x,y,a,b) in enumerate(rn.uniform((-.16,-.24,-1,-1),(.16,-.03,1,1),(16,4)))];area((-.30,-.60,.35),(0,-.1,.03),.14,6,(.68,.82,1));area((.28,.06,.26),(0,-.12,.04),.10,7,(1,.74,.46));c=cam_((0,-.45,.05),(0,-.13,.035),26,.35,5.6);D=1.9
    def up(t): p(t,.0,0,16*math.sin(t*2.2),7*math.sin(t*17)*(.5+.5*math.sin(t*3)),0,.03*math.sin(t*4)**2);shotcam(c,(-.10+.02*t,-.44+.02*t,.066),(-.040,-.14,.036),t,31,(-.075,-.180,.040),.12,0,22)
    return up,D
def I3():  # hiding: a foot the size of a car door comes down
    night();rn=np.random.default_rng(7);m=soil();land.grid(-9,9,-1,24,130,170,lambda X,Y:.04*land.pnoise(X*1.4,Y*1.4)*np.clip(Y-.4,0,1)+.004*land.pnoise(X*20,Y*20),m);land.blades(np.stack([rn.uniform(-3,3,5200),.35+7*rn.random(5200)**1.5,np.zeros(5200)],1),.13,land.grassmat((.05,.07,.02),(.14,.15,.05)),.003,.5,1,5);ferns([(x,y,0) for x,y in((-1.6,2.6),(1.9,2.9),(-2.6,4.4),(2.9,5),(0.4,7),(-3.6,7),(4.4,8))],.8,3);[conifer((x,y,0),15,i,None,700) for i,(x,y) in enumerate(((-4,11),(5,13),(0,19),(-9,18),(10,20)))];s,p=quad('shrew',1.3);p(0,0,0);s.rotation_euler=(0,0,rad(150));e,q=trex(1.0);area((-.5,-.35,.5),(0,.1,.04),.2,9,(1,.74,.48));area((-3,1,4),(0,2.8,.8),2,900,(.55,.72,1));area((3.5,6,4),(0,3,1),2,900,(.45,.65,1));c=cam_((0,-.32,.06),(0,1.4,.35),52,.5,8);du=[(ball(1,land.ground((.10,.07,.045),(.06,.04,.025),9,.02),(0,0,0)),rn.uniform(0,6.28),rn.uniform(.4,1.5),rn.uniform(.6,1.9),rn.uniform(.006,.026)) for _ in range(70)];tl=.62;D=1.45
    def up(t):
        u=.62+.38*cl(t/tl);u=u if t<tl else 1.0+.10*(t-tl);q(t,u,1);e.location=(.62,3.75,0);k=sm((t-tl)/.18);s.location=(-.055-.03*k,.17,0+.018*math.sin(math.pi*cl((t-tl)/.2)));p(t,0,0,10*math.sin(t*5),4,0,.10*k);g=t-tl;f=V((.62-.5,3.75-1.15,.02))
        for o,a,v,w,r in du: o.hide_render=g<=0;g_=max(0,g);o.location=f+V((math.cos(a)*(.30+v*g_),math.sin(a)*(.42+v*g_*.7),max(.0,w*g_-3.2*g_*g_)));o.scale=[r]*3
        shotcam(c,(.05,-.30,.075+.018*math.exp(-max(0,g)*7)*math.sin(g*50)*(g>0)),(.02,1.6,.36),t,56,(-.05,.17,.03),.15,0,23)
    return up,D
def J1():  # out into the light
    land.daysky(20,-150,.12,3.0,.4,col=(1,.80,.55));den();e,p=quad('shrew',1.3);p(0,0,1);area((-.4,-.7,.45),(0,-.1,.04),.2,9,(1,.86,.64));c=cam_((0,-.5,.08),(0,0,.045),36,.45,5.6);D=2.15
    def up(t): k=sm((t-.15)/1.3);w=min(1,8*k*(1-k));e.location=(-.012*k,.12-.25*k,0);e.rotation_euler=(0,0,rad(-20*k));p(t,t*2.6*(k<.999),w,14*math.sin(t*2)*k,-14*k+3*math.sin(t*14)*k,0,0);shotcam(c,(-.10+.02*t,-.56+.03*t,.085),(.0,-.05,.062),t,38,V(e.location)+V((0,-.05,.035)),.18,0,24)
    return up,D
def J2():  # the giants were gone
    land.daysky(26,-155,.14,3.2,.6,col=(1,.84,.62));plain_(8,8000,3.4,(.9,16),.16,w=.0045);S_,ms=scan('trex',1.25);S_.location=(.02,.85,-.04);S_.rotation_euler=(rad(3),0,rad(34));e,p=quad('shrew',1.3);p(0,0,0);e.scale=[1.35]*3;e.rotation_euler=(0,0,rad(-150));area((-1.2,-1.2,1.3),(0,.4,.3),.7,26,(1,.88,.68));[land.tree((x,y,0),h,i,leaves=3000) for i,(x,y,h) in enumerate(((-7,20,6),(6,24,7),(13,30,8)))];c=cam_((0,-.8,.16),(0,.6,.34),46,1,7);D=2.0
    def up(t): p(t,.0,0,10*math.sin(t*2.1),-16+3*math.sin(t*12));e.location=(-.075,.02,0);shotcam(c,(-.08+.05*t,-.72-.10*t,.13+.03*t),(.0,.8,.33),t,52,(-.06,.05+.30*sm((t-.7)/.6),.05),.3,0,25)
    return up,D
def K1():  # no elephants
    land.daysky(22,140,.14,3.2,.5,col=(1,.84,.62));plain_(9,9000,9,(-1,26),.40,((.17,.12,.06),(.23,.17,.09)),((.20,.15,.05),(.40,.31,.13)));[land.tree((x,y,0),h,i,leaves=3200,crown=.5) for i,(x,y,h) in enumerate(((-10,30,6),(9,36,7),(18,44,7)))];e,p=elephant();e.location=(.35,3.6,0);e.rotation_euler=(0,0,rad(-20));p(.3,.4);b=Burn(kids(e),7000,.026,(1.2,.0,.55),1.0,(.30,.26,.22),4);area((-4,-3,4.5),(0,3,1.8),2.5,420,(1,.88,.70));c=cam_((0,-5,1.6),(0,3,1.8),50,7,6);D=1.75
    def up(t): p(t,.4);b.set(cl((t-.75)/1.15));shotcam(c,(-.4+.2*t,-5.0+.25*t,1.45),(.1,3,1.78),t,52,(0,2,2),.7,0,26)
    return up,D
def murk(y,top):  # far water: bright under the surface, fading into the deep
    m,t,b=newmat('murk');N=t.nodes;L=t.links;tc=N.new('ShaderNodeTexCoord');x=N.new('ShaderNodeSeparateXYZ');L.new(tc.outputs['Object'],x.inputs[0]);k=N.new('ShaderNodeMapRange');k.interpolation_type='SMOOTHSTEP';k.inputs[1].default_value=-46;k.inputs[2].default_value=0;L.new(x.outputs[2],k.inputs[0]);q=N.new('ShaderNodeValToRGB');q.color_ramp.elements[0].color=(.008,.045,.080,1);q.color_ramp.elements[1].color=(.17,.46,.54,1);L.new(k.outputs[0],q.inputs[0]);e=N.new('ShaderNodeEmission');L.new(q.outputs[0],e.inputs[0]);L.new(e.outputs[0],N['Material Output'].inputs[0]);me=bpy.data.meshes.new('mk');me.from_pydata([(-160,0,-160),(160,0,-160),(160,0,0),(-160,0,0)],[],[(0,1,2,3)]);o=obj(me,m);o.location=(0,y,top);return o
def K2():  # no whales
    world((.010,.055,.095),1.0);sun((.15,.25,1),2.6,(.65,.92,1),3);sheet(lambda U,W_:((U-.5)*160,-20+W_*150,16+0*U),2,2,glow((.16,.44,.52),1.1),False);murk(75,17);hm_=halo(70,(0,90,10),(0,-12,0),(.10,.36,.46),.55,1.4);e,p=whale();e.rotation_euler=(rad(-8),0,rad(-48));p(.2);b=Burn(kids(e),7000,.05,(.5,.0,.9),.5,(.30,.36,.40),5);area((-6,-6,9),(0,8,1),6,2400,(.65,.90,1));area((8,14,3),(0,8,0),5,1200,(.25,.60,.85));fl=Fall(420,(-7,7),(-8,14),(-7,9),.018,(.5,.7,.72),-.12,2,.2);c=cam_((0,-12,-1),(0,8,0),50,18,8);D=1.2
    def up(t): p(t*1.5+.4);e.location=(.9+.5*t,8-.5*t,1.2+.1*t);fl.set(t);b.set(cl((t-.45)/1.0));shotcam(c,(-.5,-10.5+.3*t,-1.4),(.2,8,.9),t,56,(0,6,1),.6,3,27)
    return up,D
def K3():  # no you
    land.daysky(28,140,.12,2.8,.5);avenue(0,0,8,5,cars=1);h=make('guy',hi=1);h.rig.location=(-1.6,0,0);area((-3.1,-1.9,2.3),(-1.6,0,1.45),1.0,80,(1,.89,.74));area((.2,1.2,2.2),(-1.6,0,1.45),.8,60,(.6,.78,1));c=cam_((-1.6,-2,1.5),(-1.6,0,1.4),40,1.9,2.8);D=2.4;b=None;X=[None]
    def pose(t):
        k=sm((t-.10)/.40);h.reset();h.stand();h.head(lr(0,20,k)-12*sm((t-1.05)/.2),0,-8*k*(1-sm((t-1.05)/.2)));h.look(lr(0,12,k)*(1-sm((t-1.0)/.15)),0);a=h.fk('wrist.R')[1];h.arm('R',V(a).lerp(V((-.10,-.36,1.27)),k),pole=(-1,.3,-.8),fingers=V((0,-.1,-1)).lerp(V((.16,-.16,1)),k),palm=V((1,0,0)).lerp(V((.05,1,.12)),k));h.curl('R',lr(22,10,k),lr(14,8,k),5*k);h.expr({'confused':.6*k*(1-sm((t-.95)/.2)),'shock':.95*sm((t-.95)/.2)},eyebrows_up=.7*k,mouth_open=.20*sm((t-.95)/.2),eye_closure=blink(t,.35));h.apply()
    pose(1.1);X[0]=Burn(kids(h.rig),12000,.0042,(.55,-.10,.40),5.5,(.55,.42,.33),6,.55)
    def up(t): pose(min(t,1.25));X[0].set(cl((t-1.12)/1.15));shotcam(c,(-1.52+.03*t,-1.68+.05*t,1.50),(-1.58,0,1.42),t,44,(-1.6,-.10,1.5),.7,0,28)
    return up,D
def L1():  # here's the twist
    sets.livingroom(1);h=make('doc',hi=1);h.rig.location=(0,-.7,0);area((-1.3,-2.3,2.1),(0,-.7,1.5),.7,46,(1,.84,.64));area((1.4,.0,2.0),(0,-.7,1.5),.6,36,(.45,.68,1));c=cam_((0,-2.4,1.55),(0,-.7,1.5),38,1.6,2.4);D=1.4
    def up(t): k=sm((t-.05)/.30);e=max(0,math.sin((t-.05)*2*math.pi/.36))*(t<1.15);h.reset();h.stand();h.spine(9*k,0,0);h.head(4,5*k,-6+3*math.sin(t*4));h.look(0,-3);a=h.fk('wrist.R')[1];h.arm('R',V(a).lerp(V((-.185,-.34,1.49)),k),pole=(-1,.3,-.7),fingers=V((0,-.1,-1)).lerp(V((.05,-.12,1)),k),palm=V((1,0,0)).lerp(V((.25,-1,0)),k));h.curl('R',0,0,each=[lr(16,2,k),lr(16,78,k),lr(16,82,k),lr(16,84,k)]);h.expr({'talk':.9*e,'grin':.45*k},eyebrows_up=.7*k,eye_closure=blink(t,.6));h.apply();shotcam(c,(.03,-2.30+.12*t,1.62),(-.035,-.7,1.585),t,46,face_at(h),.7,0,29)
    return up,D
def L2():  # a dove, and the shadow it throws
    world((.30,.30,.32),.10);wall(7,4,paint((.50,.44,.36),.9,.5,60),(0,1.0,-.8),0);box(3,.42,.10,land.ground((.36,.33,.29),(.27,.25,.22),6,.004),(0,.05,-.05),bev=.012);d,ms=scan('dove',.34,60000);d.location=(-.03,0,-.034);e,p=trex(.046);e.rotation_euler=(0,0,rad(-90));p(.2,.1,.1,.5,0,-2);[setattr(o,'visible_camera',False) for o in kids(e)];[setattr(o,'visible_glossy',False) for o in kids(e)];[setattr(o,'visible_diffuse',False) for o in kids(e)]
    for o in ms: o.visible_shadow=False
    l=bpy.data.lights.new('l','SPOT');l.energy=330;l.color=(1,.84,.62);l.shadow_soft_size=.012;l.spot_size=rad(70);l.spot_blend=.6;o=link(bpy.data.objects.new('l',l));o.location=(0,-3.2,.42);o.rotation_euler=V((0,4.2,.26)).to_track_quat('-Z','Y').to_euler();area((-1.0,-.9,.9),(0,0,.15),.35,9,(1,.88,.70));area((.9,-.2,.8),(0,0,.15),.3,8,(.5,.7,1));c=cam_((0,-1.8,.34),(0,.3,.40),40,1.8,5.6);D=2.05
    def up(t): p(t*1.4,.1,.06,.25+.55*max(0,math.sin(t*2.6)),0,-3+4*math.sin(t*2));e.location=(.16,-1.45,.262);shotcam(c,(.05-.03*t,-1.78+.10*t,.33),(.0,.4,.47),t,42,(0,-.02,.17),.4,0,30)
    return up,D
def birdset(seed=0): land.daysky(34,140,.10,2.4,.5);land.far((.07,.10,.045),-1.2);[halo(2.4+.5*(i%3),(x,7+.6*i,z),(x*.3,-1,.3),cc,.45,1.2) for i,(x,z,cc) in enumerate(((-2.2,1.2,(.20,.32,.12)),(1.8,2.0,(.28,.36,.16)),(.2,.4,(.12,.22,.08)),(3.0,.2,(.24,.28,.12)),(-3.4,2.8,(.30,.40,.24))))]
def M1():  # the face of a dinosaur
    land.daysky(32,140,.08,2.2,.5);land.far((.10,.15,.06),.3);[halo(9+2*(i%3),(x,34+i,z),(0,-2,3),cc,.5,1.2) for i,(x,z,cc) in enumerate(((-9,4,(.10,.20,.07)),(7,7,(.18,.26,.10)),(0,1,(.07,.13,.05)),(12,2,(.16,.18,.08)),(-13,10,(.22,.30,.18))))];e,p=trex(1.0,hero=1);e.rotation_euler=(0,0,rad(-74));e.location=(3.45,1.2,-.1);area((-1.8,-3.6,5.2),(1,0,3.6),1.4,300,(1,.88,.68));area((3.6,2.0,4.8),(1,0,3.6),1.3,300,(.55,.75,1));c=cam_((0,-4,3.5),(0,0,3.6),34,4,4);D=1.05
    def up(t): p(t,.1,.05,.12,lr(-8,2,sm(t/.8)),0);shotcam(c,(.55,-3.9+.2*t,3.50),(.55,0,3.58),t,50,(.6,.4,3.7),.6,0,31)
    return up,D
def M2():  # and of a living one
    birdset(1);e,ms=scan('raven',.46);e.rotation_euler=(0,0,0);area((-.6,-1.0,.9),(0,0,.28),.4,15,(1,.88,.70));area((.7,.5,.7),(0,0,.28),.35,14,(.55,.75,1));c=cam_((0,-1.0,.30),(0,0,.28),30,1,4);D=1.65
    def up(t): shotcam(c,(.20-.05*t,-.92+.10*t,.40),(.095,0,.355),t,31,(.09,-.03,.42),.25,0,32)
    return up,D
def greyish(ms,c=(.30,.34,.41)):  # city-pigeon grey over a white dove
    for m in {q for o in ms for q in o.data.materials if q}:
        t=m.node_tree;b=[n for n in t.nodes if n.type=='BSDF_PRINCIPLED'][0];i=b.inputs['Base Color'];x=t.nodes.new('ShaderNodeMix');x.data_type='RGBA';x.blend_type='MULTIPLY';x.inputs['Factor'].default_value=1;x.inputs[7].default_value=(*c,1)
        if i.links: t.links.new(i.links[0].from_socket,x.inputs[6])
        t.links.new(x.outputs[2],i)
def M3():  # every pigeon
    land.daysky(40,150,.14,3.2,.5);avenue(0,0,9,4,cars=0);d,ms=scan('dove',.34,70000);greyish(ms);D_=[d]
    for x,y,r in((-.42,.75,140),(.50,1.05,-60),(.16,1.7,30),(-.75,1.9,-100)): k=empty((x,y,.128),(0,0,r));[setattr(link(bpy.data.objects.new('d',o.data)),'parent',k) for o in ms];D_.append(k)
    d.location=(0,.1,.128);d.location.x=-8;[setattr(k.location,'x',k.location.x-8) for k in D_[1:]];area((-9,-1.0,1.3),(-8,.2,.3),.5,18,(1,.90,.74));c=cam_((-8,-1,.4),(-8,.1,.3),40,1,4);D=1.15
    def up(t):
        for i,k in enumerate(D_): k.rotation_euler=(rad(2.5*math.sin(t*7+i*2)),0,rad([0,140,-60,30,-100][i]+6*math.sin(t*3+i)))
        shotcam(c,(-7.92-.05*t,-.88+.05*t,.36),(-8.0,.3,.36),t,44,(-8,0,.34),.3,0,33)
    return up,D
def M4():  # every penguin
    land.daysky(24,140,.16,3.0,.5);land.grid(-60,60,-4,160,90,120,lambda X,Y:.05*land.pnoise(X*.7,Y*.7)+4*np.clip((Y-40)/80,0,1)*(1+land.pnoise(X*.05,Y*.05)),land.ground((.62,.68,.76),(.70,.75,.82),1.5,.02,.5));P=[(land.penguin(s),x,y,i) for i,(x,y,s) in enumerate(((0,.55,1),(-.68,1.35,.94),(.72,1.6,.97),(-1.5,3.0,1),(1.7,3.4,.96),(.1,3.6,1),(-.7,5.0,.95)))];area((-1.4,-1.5,2.0),(0,.6,.7),1,50,(1,.93,.82));c=cam_((0,-2,.8),(0,.6,.6),44,2.4,4);D=1.15
    def up(t):
        for (e,p),x,y,i in P: e.location=(x,y,0);p(t*1.3+i*1.7,math.sin(t*2.4+i*1.9),(.6 if i in(0,2) else .15)*max(0,math.sin(t*2.8)));
        shotcam(c,(.08-.05*t,-1.75+.12*t,.80),(0,.6,.66),t,48,(0,.45,.85),.5,0,34)
    return up,D
def M5():  # every chicken
    land.daysky(30,145,.13,3.0,.5);rn=np.random.default_rng(1);land.grid(-20,20,-2,50,70,90,lambda X,Y:.02*land.pnoise(X*2,Y*2),land.ground((.17,.115,.065),(.11,.075,.045),6,.01));land.blades(np.stack([rn.uniform(-2.5,2.5,5200),rn.uniform(.5,8,5200),np.zeros(5200)],1),.09,land.grassmat(),.003,.4,1,5);land.fence(-4,4,4.5,None,1.1);[land.tree((x,12,0),6,i,leaves=3000) for i,x in enumerate((-5,1,6))];H=[(hen(),0,0,30),(hen(1.0,(.42,.40,.36),(.62,.60,.55)),-.52,.95,40),(hen(.95,(.05,.045,.045),(.10,.09,.085)),.55,1.5,-50)];area((-.7,-1.0,1.0),(0,0,.3),.4,15,(1,.90,.72));c=cam_((0,-1,.4),(0,0,.28),36,1,4);D=1.2
    def up(t):
        for i,((e,p),x,y,r) in enumerate(H): e.location=(x,y,0);e.rotation_euler=(0,0,rad(r));q=t+i*.7;p(t,[lr(38,-4,sm((t-.35)/.12)),20*math.sin(q*3),0][i],0 if i!=2 else sm((t-.3)/.2)*(1-sm((t-.8)/.2)),[0,-5,0][i])
        shotcam(c,(.05-.05*t,-.86+.07*t,.36),(0,.1,.285),t,42,(0,-.10,.36),.3,0,35)
    return up,D
def dinner():
    sets.kitchen();table((0,-.05,0),1.25,.75,.76,wood((.30,.17,.09),(.17,.085,.04),1,.32));h=make('guy',hi=1);h.rig.location=(0,.62,-.42);[box(.035,.035,.48,wood(),(x,.86,.72)) for x in(-.17,.17)];pl=lathe([(0,0),(.07,0),(.125,.014),(.122,.018),(.07,.006),(0,.006)],plain((.62,.62,.6),.2,0,.8),(0,-.06,.76),64)
    for i,(k,x,y,r) in enumerate((('sauro',-.045,-.045,20),('steg',.045,-.075,-30),('trex',.02,-.015,200),('steg',-.045,-.115,80))): o=nugget(k,seed=i);o.location=(x,y-.01,.776+.002*i);o.rotation_euler=(0,0,rad(r))
    area((.5,1.45,1.9),(0,.3,1.1),1.1,55,(.85,.93,1));area((-1.6,-1.0,1.9),(0,.5,1.1),1.0,42,(1,.90,.78));return h
def tip(h,f,sd='R'):  # fingertip in the world
    b=f'finger{f}-3.{sd}';q,p=h.fk(b);return V(h.rig.location)+h.rig.rotation_euler.to_matrix()@(p+q@(h.T[b]-h.H[b]))
def pinch(h,n,at,rz=0):  # nugget held between thumb and two fingers, its centre at the point `at`
    w=V(at)+V((-.02,.01,-.11))
    for _ in range(3):
        hold(h,'R',w,pole=(-1,.25,-.8),fingers=(.25,.12,1),palm=(.9,.45,0));h.curl('R',0,0,each=[40,44,50,56]);g=(tip(h,1)+tip(h,2)*.6+tip(h,3)*.4)/2+V((-.004,-.016,.034));w=w+V(at)-g
    n.location=g;n.rotation_euler=(rad(84),rad(12),rad(rz))
def N1():  # you've probably eaten
    h=dinner();n=nugget('trex',seed=8);c=cam_((0,-1.4,1.3),(0,.5,1.2),40,1.5,2.8);D=2.25
    def up(t):
        k=sm((t-.15)/.55);b=max(0,math.sin((t-.95)*2*math.pi/.42))*(t>.95);h.reset();sit(h);h.spine(9,0,0);h.head(lr(12,2,k),0,2*math.sin(t*2));h.look(lr(14,2,k),0);h.apply();m=V(face_at(h))+V((0,-.112,-.070));g=k*(1-.55*sm((t-1.0)/.4));pinch(h,n,V((-.09,.03,.835)).lerp(m,g)+V((0,-.05*math.sin(math.pi*g),0)),14);hold(h,'L',(.25,.06,.80),pole=(1,.5,-.5),fingers=(-.35,-.95,0),palm=(0,0,-1));h.curl('L',14,8);h.expr({'smile':.5},mouth_open=max(.42*sm((t-.42)/.2)*(1-sm((t-.84)/.10)),.10*b),eye_closure=blink(t,1.5));h.apply();shotcam(c,(.10-.04*t,-1.02+.03*t,1.30),(0,.35,1.12),t,40,face_at(h),.6,0,36)
    return up,D
def N2():  # dinosaur nuggets
    world((.42,.42,.44),.22);box(2,1.6,.05,wood((.30,.17,.09),(.17,.085,.04),1,.32),(0,.2,-.025));wall(4,2.7,paint((.20,.26,.24)),(0,1.3,-.4),0);lathe([(0,0),(.09,0),(.155,.016),(.152,.021),(.09,.007),(0,.007)],plain((.62,.62,.6),.2,0,.8),(0,0,0),72);kt=plain((.42,.012,.006),.12,0,1);lathe([(0,0),(.030,0),(.040,.026),(.0375,.027),(.030,.018),(0,.018)],plain((.70,.70,.68),.2,0,.8),(.070,.050,.007),56);cyl(.0345,.0345,.004,kt,(.070,.050,.027),n=56);N=[]
    for i,(k,x,y,r) in enumerate((('trex',-.055,-.030,8),('sauro',.040,-.050,-14),('steg',-.030,.048,16),('sauro',-.095,.028,70),('trex',.005,.095,190))): o=nugget(k,.032,seed=i);o.location=(x,y,.0165);o.rotation_euler=(0,0,rad(r));N.append(o)
    st=nugget('trex',.032,11);area((-.35,-.35,.45),(0,0,.02),.22,5.5,(1,.86,.66));area((.40,.30,.35),(0,0,.02),.2,4.5,(.65,.82,1));c=cam_((0,-.3,.2),(0,0,.02),34,.35,6);D=1.5
    def up(t): k=sm(t/.42);st.location=(.066,.046,lr(.13,.052,k)-.004*math.sin(math.pi*cl((t-.42)/.2)));st.rotation_euler=(rad(90),0,rad(-14));shotcam(c,(-.05+.035*t,-.255+.012*t,.165-.008*t),(.008,.012,.026),t,38,(.0,-.02,.02),.12,0,37)
    return up,D
def N3():  # real ones
    h=dinner();n=nugget('trex',seed=8);hn,p=hen();c=cam_((0,-1.4,1.3),(0,.5,1.2),44,1.5,3.2);D=2.9;hn.location=(.36,.02,.76);hn.rotation_euler=(0,0,rad(-108))
    def up(t):
        k=sm((t-.55)/.28);b=max(0,math.sin(t*2*math.pi/.42))*(t<.50);h.reset();sit(h);h.spine(7,0,0);h.head(2,0,lr(0,34,k));h.look(lr(0,5,k),lr(0,16,k));h.apply();pinch(h,n,V((-.10,.12,1.03)),10);hold(h,'L',(.17,.16,.80),pole=(1,.5,-.5),fingers=(-.35,-.95,0),palm=(0,0,-1));h.curl('L',14,8);h.expr({'smile':.45*(1-k),'shock':.9*k},mouth_open=.10*b+.10*k,eyebrows_up=.8*k,eye_closure=blink(t,.45,1.75));h.apply();p(t,lr(0,10,sm((t-1.5)/.1))-24*sm((t-2.1)/.10),0,14*sm((t-1.5)/.1));shotcam(c,(.10,-1.16+.05*t,1.26),(.10,.32,1.10),t,44,face_at(h),.6,0,38)
    return up,D
FN=dict(A=A,B1=B1,B2=B2,B3=B3,C1=C1,C2=C2,C3=C3,C4=C4,D1=D1,E1=E1,E2=E2,F1=F1,F2=F2,F3=F3,G1=G1,G2=G2,G3=G3,H1=H1,H2=H2,H3=H3,I1=I1,I2=I2,I3=I3,J1=J1,J2=J2,K1=K1,K2=K2,K3=K3,L1=L1,L2=L2,M1=M1,M2=M2,M3=M3,M4=M4,M5=M5,N1=N1,N2=N2,N3=N3)
SPEED=1.0
CUTS=[('A',0,0),('B1',2.6,0),('B2',4.5,0),('B3',6.25,0),('C1',8.82,0),('C2',9.84,0),('C3',11.36,0),('C4',13.28,0),('D1',15.2,0),('E1',19.0,0),('E2',20.28,0),('F1',21.4,0),('F2',23.3,0),('F3',25.24,0),('G1',27.54,0),('G2',29.72,0),('G3',30.72,0),('H1',32.25,0),('H2',34.32,0),('H3',36.3,0),('I1',37.6,0),('I2',38.98,0),('I3',40.84,0),('J1',42.2,0),('J2',44.3,0),('K1',46.18,0),('K2',47.88,0),('K3',49.02,0),('L1',51.34,0),('L2',52.6,0),('M1',54.5,0),('M2',55.5,0),('M3',57.0,0),('M4',58.0,0),('M5',59.12,0),('N1',60.2,0),('N2',62.38,0),('N3',63.8,0)]
