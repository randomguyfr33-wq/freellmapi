# "What if Earth had rings like Saturn?"
from land import *
from money import instances,stash
import importlib.util
from PIL import Image,ImageDraw,ImageFont
def _load(n): q=importlib.util.spec_from_file_location(n+'sets',os.path.join(os.path.dirname(os.path.abspath(__file__)),f'../{n}/shots.py'));m=importlib.util.module_from_spec(q);q.loader.exec_module(m);return m
SU=_load('sun');MO,Z=SU.MO,SU.Z;shotcam,hold,sit,rest,livingroom,spacecam,beanie,onhead,scarf,onneck,desk=MO.shotcam,MO.hold,MO.sit,MO.rest,MO.livingroom,MO.spacecam,MO.beanie,MO.onhead,MO.scarf,MO.onneck,MO.desk
FB='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf';RL=3000.;COLD=(.50,.66,1.0);RINGL=(1,.93,.80)
def bands(T,u):  # brightness and thickness of the ring at u = 0 (inner edge) .. 1
    cx=T.n('CombineXYZ');T.L.new(T.m('MULTIPLY',u,9.),cx.inputs[0]);n=T.n('TexNoise');T.L.new(cx.outputs[0],n.inputs[0]);n.inputs['Scale'].default_value=1.7;n.inputs['Detail'].default_value=9;n.inputs['Roughness'].default_value=.72;gap=T.m('SUBTRACT',1.,T.m('MULTIPLY',.93,T.m('EXPONENT',T.m('MULTIPLY',-1.,T.m('POWER',T.m('DIVIDE',T.m('ABSOLUTE',T.m('SUBTRACT',u,.66)),.022),2.)))));gap2=T.m('SUBTRACT',1.,T.m('MULTIPLY',.75,T.m('EXPONENT',T.m('MULTIPLY',-1.,T.m('POWER',T.m('DIVIDE',T.m('ABSOLUTE',T.m('SUBTRACT',u,.885)),.008),2.)))));e=T.m('MULTIPLY',T.ss(u,0.,.07),T.ss(u,1.,.975));d=T.m('MULTIPLY',T.m('MULTIPLY',T.ss(n.outputs[0],.22,.62,.18,1.),T.m('MULTIPLY',gap,gap2)),e);return T.m('MULTIPLY',d,T.ss(u,0.,.30,.40,1.)),n.outputs[0]
def annulus(r0,r1,mat,n=512,k=1):
    a=np.linspace(0,2*np.pi,n+1);R=np.linspace(r0,r1,k+1);v=[(r*math.cos(q),r*math.sin(q),0) for r in R for q in a];f=[(j*(n+1)+i,j*(n+1)+i+1,(j+1)*(n+1)+i+1,(j+1)*(n+1)+i) for j in range(k) for i in range(n)];me=bpy.data.meshes.new('an');me.from_pydata(v,[],f);return obj(me,mat)
def skyring(lat=28,power=.75,sun=None,r0=1.35,r1=2.25,tint=(1,.93,.82)):  # the ring seen from the ground, arch towards +y; returns setpow(p), setsun_(d)
    m=bpy.data.materials.new('skyr');m.use_nodes=True;T=NT(m.node_tree);T.N.remove(T.N['Principled BSDF']);tc=T.n('TexCoord');ln=T.n('VectorMath',operation='LENGTH');T.L.new(tc.outputs['Object'],ln.inputs[0]);u=T.m('DIVIDE',T.m('SUBTRACT',T.m('DIVIDE',ln.outputs['Value'],RL),r0),r1-r0);d,n=bands(T,u);g=T.n('NewGeometry');z=T.n('SeparateXYZ');T.L.new(g.outputs['Incoming'],z.inputs[0]);fade=T.ss(T.m('MULTIPLY',z.outputs[2],-1.),.0,.22,.12,1.)
    P=T.n('VectorMath',operation='ADD');T.L.new(g.outputs['Position'],P.inputs[0]);P.inputs[1].default_value=(0,0,RL);s=T.n('CombineXYZ');s.name='sun';al=T.dot(P.outputs[0],s.outputs[0]);l2=T.dot(P.outputs[0],P.outputs[0]);pr=T.m('SQRT',T.m('MAXIMUM',0.,T.m('SUBTRACT',l2,T.m('MULTIPLY',al,al))));sh=T.m('MAXIMUM',T.ss(pr,RL*.97,RL*1.05),T.ss(al,-.02*RL,.02*RL));sh=T.m('MAXIMUM',sh,.035)
    pw=T.n('Value');pw.name='power';pw.outputs[0].default_value=power;e=T.n('Emission');T.L.new(T.mix(n,(*[q*.86 for q in tint],1),(1,.97,.92,1)),e.inputs[0]);T.L.new(T.m('MULTIPLY',T.m('MULTIPLY',T.m('MULTIPLY',d,fade),sh),pw.outputs[0]),e.inputs[1]);x=T.n('AddShader');T.L.new(T.n('BsdfTransparent').outputs[0],x.inputs[0]);T.L.new(e.outputs[0],x.inputs[1]);T.L.new(x.outputs[0],T.N['Material Output'].inputs[0]);o=annulus(RL*r0,RL*r1,m);o.location=(0,0,-RL);o.rotation_euler=V((0,-math.cos(rad(lat)),math.sin(rad(lat)))).to_track_quat('Z','Y').to_euler();o.visible_shadow=False;o.visible_diffuse=False
    def sset(q):
        q=V(q).normalized()
        for i in range(3): s.inputs[i].default_value=q[i]
    sset(sun or (.3,-.6,.7));return (lambda p:setattr(pw.outputs[0],'default_value',p)),sset
def far_(): c=bpy.context.scene.camera;c.data.clip_end=3e4;c.data.dof.use_dof=False;return c
def farcam(*a,**k): c=cam(*a,**k);c.data.clip_end=3e4;return c
def ringsp(sun,r0=1.38,r1=2.30,parent=None,glow_=.10):  # the ring in space: lit by the sun, throws and takes real shadows
    m,t,b=newmat('rsp');T=NT(t);tc=T.n('TexCoord');ln=T.n('VectorMath',operation='LENGTH');T.L.new(tc.outputs['Object'],ln.inputs[0]);u=T.m('DIVIDE',T.m('SUBTRACT',ln.outputs['Value'],r0),r1-r0);d,n=bands(T,u);T.L.new(T.mix(n,(.62,.52,.40,1),(.96,.90,.80,1)),b.inputs['Base Color']);T.L.new(T.m('MULTIPLY',d,.96),b.inputs['Alpha']);b.inputs['Roughness'].default_value=1;b.inputs['Specular IOR Level'].default_value=0;b.inputs['Emission Color'].default_value=(1,.90,.76,1);b.inputs['Emission Strength'].default_value=glow_;v=T.n('Value');v.name='show';v.outputs[0].default_value=1;L=b.inputs['Alpha'].links[0].from_socket;T.L.new(T.m('MULTIPLY',L,v.outputs[0]),b.inputs['Alpha']);o=annulus(r0,r1,m,384);o.parent=parent;return o
def ringed(S,tilt=(18,0,0),lon=-60,power=5,**k):  # Earth with its ring; returns (turn(lon), empty, ring)
    sunlight(S,power);h=empty((0,0,0),tilt);e=earth(sun=S,**k);r=ringsp(S);r.parent=h;Q=h.rotation_euler.to_matrix()
    def turn(l): e.rotation_euler=(Q@face(l,0).to_matrix()).to_euler()
    turn(lon);return turn,e,r
def A():  # Earth, but with rings
    S=(-.9,-.75,.62);stars(1.1);t_,e,r=ringed(S,(20,-14,0),-50);c=farcam((0,-8,1),(0,0,0),40);D=1.75
    def up(t): t_(-50-7*t);spacecam(c,(.6-.3*t,-10.2+.5*t,1.5),(0,0,0),lr(41,37,t/D))
    return up,D
def B():  # Saturn for comparison
    S=(-.9,-.8,.5);stars(1.1);sunlight(S,5);h=empty((0,0,0),(22,-20,0));m,t,b=newmat('sat');T=NT(t);tc=T.n('TexCoord');z=T.n('SeparateXYZ');T.L.new(tc.outputs['Object'],z.inputs[0]);n=T.n('TexNoise');T.L.new(tc.outputs['Object'],n.inputs[0]);n.inputs['Scale'].default_value=4;w=T.m('ADD',z.outputs[2],T.m('MULTIPLY',T.m('SUBTRACT',n.outputs[0],.5),.02));cx=T.n('CombineXYZ');T.L.new(T.m('MULTIPLY',w,5.),cx.inputs[0]);q=T.n('TexNoise');T.L.new(cx.outputs[0],q.inputs[0]);q.inputs['Scale'].default_value=1.6;q.inputs['Detail'].default_value=5;T.L.new(T.ramp(q.outputs[0],(.30,(.42,.28,.14)),(.45,(.66,.49,.28)),(.58,(.82,.66,.42)),(.72,(.90,.78,.56))),b.inputs['Base Color']);b.inputs['Roughness'].default_value=.9;b.inputs['Specular IOR Level'].default_value=.05;o=globe(1,m);o.scale=(1,1,.91);o.parent=h;ringsp(S,1.25,2.27,h);c=farcam((0,-8,1),(0,0,0),40);D=1.05
    def up(t): spacecam(c,(.3*t,-9.4,1.2),(0,0,0),lr(40,38,t/D))
    return up,D
def meadow(el=40,az=-62,cloud=.45,lat=28,power=.75,**k):
    l,b=SU.park(el,az,cloud=cloud,**k);sp=skyring(lat,power,l.matrix_basis.to_quaternion()@V((0,0,1)) if 0 else (math.sin(rad(az))*math.cos(rad(el)),math.cos(rad(az))*math.cos(rad(el)),math.sin(rad(el))));return l,b,sp
def C():  # he walks out, looks up
    c=None;SU.park(seed=5,trees=((-6,16),(6,18)));house((-3.2,9,0),6,8,7,lit=(0,));h=make('guy');c=farcam((0,-2,1.5),(0,0,1.4),36,1.6,3.0);D=1.5
    def up(t):
        y=.45-.75*min(t,.75);h.rig.location=(0,y,0)
        n=sm((t-.55)/.40)
        if t<.75: walk(h,t*.8+.2,step=.25,arms=.18,lean=0)
        else: h.reset();h.stand(.085)
        h.head(lr(0,-19,n),0,3);h.look(lr(0,-10,n),0);h.expr({'calm':1-n,'shock':.55*n,'smile':.45*n},eyebrows_up=.4*n,eye_closure=blink(t,.45));h.apply();f=face_at(h);shotcam(c,(.12,y-1.50,1.38),(-.01,y,1.45),t,38,f,.9,0,1)
    return up,D
def D_():  # a bright arch over everything
    l,b,sp=meadow(42,-75,cloud=.35,lat=27,power=1.0,seed=7);h=make('guy');h.rig.location=(-.05,1.0,0);h.rig.rotation_euler=(0,0,rad(180));c=farcam((0,-2.2,.8),(0,8,4.5),62,3,8);D=2.3
    def up(t): h.reset();h.stand(.12);h.head(-20,0,6*math.sin(t*1.4));h.expr({'smile':1});h.apply();shotcam(c,(.25-.15*t,-2.3+.18*t,.85),(0,10,6.6+.5*t),t,66,(0,1,1.4),.7,0,2);c.data.dof.use_dof=False
    return up,D
def lake(lat=27,power=1.0,night=0,el=38,az=-70,seed=3):
    if night: stars(.9,galaxy(150,40,50),.12)
    else: l,b=daysky(el,az,cloud=.45,seed=seed,power=4.2);b.inputs[1].default_value=.115
    fn=lambda X,Y:np.maximum(-1.5,(fbm(X*.012,Y*.012,5,4)+.05)*70*np.clip((Y-90)/110,0,1)+(fbm(X*.10,Y*.10,4,6)-.15)*2.2*np.clip((np.abs(X)-3-Y*.10)/6,0,1)*np.clip((40-Y)/40,0,1)-.25);gm=ground((.055,.085,.03),(.075,.07,.05),.35,.10) if not night else ground((.04,.06,.03),(.05,.05,.04),.35,.10);grid(-260,260,-8,420,320,320,fn,gm);S=Sea(-90,90,-8,200,200,260,near=1.8,big=2.0);r=np.random.default_rng(2)
    for i in range(26):
        s=1 if i%2 else -1;y=r.uniform(10,60);x=s*(5+y*.14+r.uniform(0,7));z=float(fn(np.array([x]),np.array([y]))[0])
        if z>.05: pine((x,y,z-.1),r.uniform(5,9),i)
    return S,skyring(lat,power,None if not night else (.2,-.35,-.75))
@once
def pinemat(): return leafmat((.018,.045,.022),(.035,.075,.035))
def pine(loc,h=7,seed=0):
    r=np.random.default_rng(seed);n=1500;u=r.random(n)**.8;a=r.uniform(0,6.28,n);q=(1-u)*h*.20*(.55+.45*np.abs(np.sin(u*h*2.2)));k=r.random(n)**.5;P=np.stack([np.cos(a)*q*k,np.sin(a)*q*k,h*(.10+.90*u)],1);D=np.stack([np.cos(a),np.sin(a),-.35+0*a],1);return par([cyl(h*.016,h*.004,h,ground((.09,.055,.03),(.05,.03,.018),8,.02),(0,0,h/2),n=8),leafmesh(P,D,h*.060,pinemat(),seed,.42)],empty(loc))
def E():  # over a mountain lake
    S,sp=lake();c=farcam((0,-6,2.2),(0,30,9),62);D=2.1
    def up(t): S.set(t,.05);shotcam(c,(.4-.35*t,-6+.5*t,2.4),(0,40,17),t,63,(0,20,3),.4,0,3);c.data.dof.use_dof=False
    return up,D
def F():  # from the beach
    MO.shore(36,-60,cloud=.4);S=Sea(-60,60,4,240,200,300,near=2.2,big=4);palm((-2.6,4.2,.05),5.5,1.1,1,170);skyring(27,1.0,(-.7,.4,.6));h=make('woman');k=make('friend');h.rig.location=(-.05,1.2,MO.gz(-.05,1.2)-.01);k.rig.location=(.60,1.3,MO.gz(.6,1.3)-.01);h.rig.rotation_euler=(0,0,rad(176));k.rig.rotation_euler=(0,0,rad(188));c=farcam((0,-2.6,1.4),(0,10,5),60);D=1.75
    def up(t):
        for q,s in((h,1),(k,-1)): q.reset();q.stand(.10);q.head(-14,0,s*5*math.sin(t*1.5));q.expr({'smile':1});q.apply()
        p=sm((t-.25)/.4);M=k.rig.rotation_euler.to_matrix();w0=V(k.rig.location)+M@k.fk('wrist.R')[1];hold(k,'R',w0.lerp(V((.96,1.55,2.12)),p),pole=(-1,.3,-.5),fingers=V((0,-.1,-1)).lerp(V((-.2,-.45,.85)),p),palm=V((1,0,0)).lerp(V((.3,-.3,-.6)),p));k.curl('R',22,14,each=[lr(20,0,p),lr(20,58,p),lr(20,62,p),lr(20,64,p)]);k.apply();S.set(t,.12);shotcam(c,(.2-.15*t,-2.4+.12*t,1.75),(0,12,6.6),t,64,(0,1.2,1.6),.6,0,4);c.data.dof.use_dof=False
    return up,D
def G():  # from school
    l,b,sp=meadow(40,-50,cloud=.35,trees=((-9,22),(10,24)),n=30000);bw=ground((.30,.10,.06),(.22,.07,.045),5,.012);k=plain((.66,.65,.60),.5);dk=plain((.05,.08,.12),.08,0,1);box(16,7,4.6,bw,(-1.5,17,2.3),bev=.02);box(16.6,7.6,.35,k,(-1.5,17,4.75),bev=.04)
    for f in(0,1):
        for i in range(7): x=-7.9+i*2.13;(f==0 and abs(x+1.5)<1.0) or (box(1.5,.06,1.15,k,(x,13.48,1.35+f*2.0),bev=0),box(1.3,.06,.95,dk,(x,13.45,1.35+f*2.0),bev=0),box(.05,.07,.95,k,(x,13.44,1.35+f*2.0),bev=0))
    box(2.4,.9,.18,k,(-1.5,13.1,2.75),bev=.02);box(1.7,.08,2.3,dk,(-1.5,13.46,1.15),bev=0);sg=MO.sign('school.png','SCHOOL',(1100,220),(44,62,92),(238,234,222),150);box(3.4,.10,.68,k,(-1.5,13.42,4.35),bev=.01);pic(3.3,.62,sg,(-1.5,13.36,4.35));box(3.2,14,.03,plain((.40,.39,.37),.9),(-.6,6.4,.0),bev=0)
    h=make('randy');q=make('woman');h.rig.location=(-.35,1.6,0);q.rig.location=(.38,2.0,0);h.rig.rotation_euler=(0,0,rad(182));q.rig.rotation_euler=(0,0,rad(175));bp=fabric((.05,.10,.28),400);bk=par([box(.31,.15,.42,bp,(0,0,0),bev=.06,seg=5),box(.24,.06,.20,bp,(0,.095,-.07),bev=.025,seg=4)],empty((-.35,1.42,1.24)));c=farcam((0,-2,1.3),(0,10,5),60);D=1.15
    def up(t):
        for p,s in((h,1),(q,-1)): y0=1.6 if s>0 else 2.0;p.rig.location.y=y0+.5*t;walk(p,t*.75+(.3 if s<0 else 0),step=.22,arms=.12,lean=0);p.head(-12,0,s*4);p.expr({'smile':1});p.apply()
        bk.location=(-.35,1.6+.5*t-.215,1.27+.012*math.sin(t*9));shotcam(c,(.15,-2.0+.4*t,1.25),(-.2,12,6.2),t,63,(0,1.5,1.4),.7,0,5);c.data.dof.use_dof=False
    return up,D
def H():  # from your own bedroom
    stars(.8,galaxy(150,40,50),.05);skyring(27,3.4,(.25,-.35,-.70));wl=paint((.12,.15,.20));wall(4.2,2.7,wl,(0,1.6,0),0,(.15,1.55,1.9,1.55),plain((.62,.61,.57),.5));wall(4,2.7,wl,(-1.9,0,0),90);wall(4,2.7,wl,(2.1,0,0),-90);floor(5,5,wood((.16,.08,.04),(.08,.035,.017),1,.38,'X',.13));cu=fabric((.20,.24,.34));curtain(.5,2.2,cu,(-1.10,1.42,.30),(0,0,0),1);curtain(.5,2.2,cu,(1.40,1.42,.30),(0,0,0),2);e=bed((0,-.15,-.02),1.5,2.0);e.rotation_euler=(0,0,rad(180));soft(1.52,1.5,.20,fabric((.10,.16,.30),600),(0,.15,.56),wr=.02,seed=3);stand((-1.25,1.05,0));lamp((-1.25,1.05,.6),.5);h=make('guy');h.rig.location=(.02,.55,-.24);h.rig.rotation_euler=(0,0,rad(180));area((.2,2.6,2.6),(0,.4,1.0),1.4,42,RINGL);c=farcam((0,-1.8,1.5),(0,1.6,1.6),50);D=1.75
    grid(-60,60,3,300,60,60,lambda X,Y:-3+fbm(X*.03,Y*.03,4,2)*12*np.clip((Y-40)/60,0,1),ground((.03,.045,.02),(.03,.03,.02),1,.05))
    def up(t): h.reset();sit(h,.14,-.42,.36,2);rest(h,.24,-.30,.62);h.spine(2,0,0);h.head(-9,0,4*math.sin(t*1.3));h.expr({'smile':1});h.apply();shotcam(c,(.35-.2*t,-1.75+.18*t,1.42),(.10,1.6,1.62),t,49,(0,.5,1.1),.5,0,6);c.data.dof.use_dof=False
    return up,D
def I():  # the sun comes and goes, the arch stays
    l,b=daysky(20,0,s=.10,power=4,cloud=.6,seed=5);w=bpy.context.scene.world.node_tree;sk=next(n for n in w.nodes if n.type=='TEX_SKY');nn=[n for n in w.nodes if n.type=='COMBXYZ'][0];fn=lambda X,Y:np.maximum(0,(fbm(X*.030,Y*.030,3,7)-.05))*20*np.clip((Y-24)/24,0,1)+.16*fbm(X*.3,Y*.3,5,3);grid(-140,140,-8,300,300,300,fn,ground((.07,.10,.035),(.09,.075,.04),.4,.06));[pine((x,y,0),q,i) for i,(x,y,q) in enumerate(((-3.6,9,6),(3.9,12,7.5),(-6.5,18,8),(7.5,22,8),(-10,26,9)))];pw,ss_=skyring(27,.9);c=farcam((0,-4,1.6),(0,14,6),64);c.data.dof.use_dof=False;D=3.4
    def up(t):
        u=(t*.40+.12)%1;a=u*2*math.pi;el=60*math.sin(a);az=lr(-95,95,cl(u*2)) if u<.5 else lr(95,265,(u-.5)*2);dy=sm((el+5)/16);sk.sun_elevation=rad(max(.5,el));sk.sun_rotation=rad(az);d=V((math.sin(rad(az))*math.cos(rad(el)),math.cos(rad(az))*math.cos(rad(el)),math.sin(rad(el))));ss_(d);e=max(el,1);dl=V((math.sin(rad(az))*math.cos(rad(e)),.15*math.cos(rad(az))-.3,math.sin(rad(e))+.06)) if el>-4 else V((.2,.9,.5));l.rotation_euler=dl.to_track_quat('Z','Y').to_euler();wm=cl(1-el/28);l.data.color=(1,.95-.33*wm,.86-.55*wm) if el>-4 else RINGL;l.data.energy=4.2*dy+.30*(1-dy);b.inputs[1].default_value=.012+.095*dy;nn.inputs[2].default_value=18.5+t*.35;pw(lr(2.8,.95,dy));shotcam(c,(.3-.1*t,-4,1.6),(0,16,8.2),t,66,(0,8,2),.2,0,7);c.data.dof.use_dof=False
    return up,D
def J():  # always there: a man and a night sky
    stars(.8,galaxy(150,40,50),.10);skyring(27,3.0,(.3,-.35,-.62));sunlight((.1,.9,.6),.75,RINGL,18);grid(-300,300,-10,600,40,40,lambda X,Y:0*X,ground((.05,.08,.03),(.05,.05,.025),1,.05));r=np.random.default_rng(3);P=np.stack([r.uniform(-6,6,45000),-3+15*r.random(45000)**1.6,np.zeros(45000)],1);blades(P,.085,grassmat(),.0035,.5,1);[tree((x,y,0),6.5,i,leaves=5000) for i,(x,y) in enumerate(((-6,14),(6,15),(-10,24),(11,26)))];bn=SU.bench((0,2.0,0),180);h=make('guy');k=make('woman');h.rig.location=(-.32,2.0,-.405);k.rig.location=(.34,2.0,-.42);c=farcam((0,-2.4,1.3),(0,8,4),62);D=1.75
    for q in(h,k): q.rig.rotation_euler=(0,0,rad(180))
    area((-2.4,-1.6,2.4),(0,2,1),1.2,34,(1,.75,.50))
    def up(t):
        for q,s in((h,1),(k,-1)): q.reset();sit(q,.13,-.44,.41,-5);rest(q,.22,-.32,.62);q.head(-13,s*3,s*lr(-3,9,sm((t-.6)/.5)));q.expr({'smile':1});q.apply()
        shotcam(c,(.2-.15*t,-1.5+.12*t,1.15),(0,10,5.9),t,62,(0,2,1),.5,0,8);c.data.dof.use_dof=False
    return up,D
def K():  # flying down to the equator: the ring closes to a line
    S=(-.8,-1,.55);stars(1.1);t_,e,r=ringed(S,(0,0,0),20);c=farcam((0,-8,1),(0,0,0),40);D=1.5
    def up(t): k=sm(t/1.35);a=rad(lr(34,0.0,k));R=lr(9.6,7.6,k);t_(20-9*t);spacecam(c,(0,-R*math.cos(a),R*math.sin(a)),(0,0,0),40)
    return up,D
def L():  # standing on the equator: one thin line straight up
    l,b=daysky(52,-70,cloud=.55,seed=11);far((.07,.11,.035));fn=lambda X,Y:.15*fbm(X*.25,Y*.25,4,3);grid(-80,80,-8,160,120,120,fn,ground((.08,.12,.035),(.10,.08,.04),.8,.05));r=np.random.default_rng(3);P=np.stack([r.uniform(-7,7,60000),-3+17*r.random(60000)**1.6],1);blades(np.c_[P,fn(P[:,0],P[:,1])],.13,grassmat((.05,.13,.02),(.20,.26,.06)),.004,.5,1);[palm((x,y,0),q,s,i,a) for i,(x,y,q,s,a) in enumerate(((-3.6,8,6.5,1.0,170),(3.7,10,7.2,1.1,10),(-6.5,15,7,.8,200),(6.6,17,7.5,.9,-20)))];m=glow(RINGL,1.5);o=tube([(0,RL*1.75*math.sin(a),RL*1.75*math.cos(a)-RL) for a in np.linspace(-.2,1.2,60)],RL*.0045,m);o.visible_shadow=False;o2=tube([(RL*.012,RL*1.75*math.sin(a),RL*1.75*math.cos(a)-RL) for a in np.linspace(-.2,1.2,60)],RL*.0012,m);o2.visible_shadow=False;h=make('friend');h.rig.location=(0,1.3,0);h.rig.rotation_euler=(0,0,rad(180));c=farcam((0,-2.4,.7),(0,8,5),64);D=2.9
    def up(t):
        h.reset();h.stand(.10);h.spine(-3,0,0);h.head(-24-3*sm(t),0,4*math.sin(t*1.2));g=h.fk('wrist.R')[1];h.expr({'calm':1});h.apply();shotcam(c,(.35-.18*t,-2.5+.12*t,.75),(0,9,lr(5.0,8.2,sm(t/2.6))),t,66,(0,1.3,1.5),.5,0,9);c.data.dof.use_dof=False
    return up,D
def N():  # night lake, the arch doubled in the water
    S,sp=lake(27,3.6,1);sunlight((.1,.9,.6),.9,RINGL,18);c=farcam((0,-6,2),(0,30,9),62);D=2.25
    def up(t): S.set(t*.6,.03);shotcam(c,(-.4+.3*t,-6+.4*t,2.0),(0,40,11.5),t,66,(0,20,3),.4,0,10);c.data.dof.use_dof=False
    return up,D
def O():  # night side: city lights under a shining ring
    S=(.55,1,.42);stars(1.2);t_,e,r=ringed(S,(16,10,0),-80,6,lights=3.4);sunlight((-.6,-.8,.5),.12,COLD,14);g=0;c=farcam((0,-8,1),(0,0,0),40);bpy.data.materials[r.data.materials[0].name].node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=.55;D=1.85
    def up(t): t_(-84-7*t);spacecam(c,(-.4+.25*t,-9.0+.3*t,2.6),(0,0,.0),lr(38,35,t/D))
    return up,D
def P():  # selfie
    meadow(38,-60,cloud=.3,lat=27,power=1.15,seed=6,fill=60);h=make('woman');k=make('friend');h.rig.location=(-.06,.0,0);k.rig.location=(.36,.28,-.06);h.rig.rotation_euler=(0,0,rad(8));k.rig.rotation_euler=(0,0,rad(-14));c=farcam((0,-.8,1.6),(0,0,1.6),54,.8,9);D=1.55
    def up(t):
        n=sm((t-.2)/.3)
        for q,s in((h,1),(k,-1)): q.reset();q.stand();q.spine(-2,s*2,0);q.head(-7,s*lr(2,9,n),s*5);q.look(-3,0);q.expr({'grin':.6+.4*n},mouth_open=.10*n,eye_closure=blink(t,.6 if s>0 else .35));q.apply()
        sd=face_at(h);hold(h,'L',(-.10+.44,-.62,1.20),pole=(1,.3,-.7),fingers=(-.3,-1,.4),palm=(0,0,-1));fl=max(0,1-abs(t-1.05)/.06);shotcam(c,(.30+.01*math.sin(t*3),-.98,1.23),(.07,.2,1.60),t,58,sd,1.6,-5+2*math.sin(t*2),11);c.data.dof.aperture_fstop=11
    return up,D
def telescope(loc=(0,0,0),el=48,az=0):
    w=plain((.60,.60,.58),.3,0,.7);k=plain((.03,.032,.036),.4,.4);T_=empty((0,0,1.18),(90-el,0,az));par([cyl(.075,.075,.95,w,(0,0,.10)),cyl(.085,.085,.10,k,(0,0,.60)),cyl(.079,.079,.05,k,(0,0,-.38)),cyl(.028,.028,.13,k,(0,0,-.46)),cyl(.017,.017,.26,k,(0,-.105,-.10)),box(.05,.09,.14,k,(0,.09,-.02))],T_)
    return par([T_,cyl(.045,.045,.16,k,(0,.04,1.05))]+[tube([(0,.04,1.02),(.50*math.cos(a),.04+.50*math.sin(a),0)],.018,k) for a in(.5,.5+2.094,.5+4.189)],empty(loc))
def Q():  # terrible for stargazing
    stars(.35,galaxy(150,40,50),.14);skyring(27,4.2,(.3,-.35,-.62));sunlight((.1,.9,.6),1.0,RINGL,18);grid(-300,300,-10,600,40,40,lambda X,Y:0*X,ground((.05,.08,.03),(.05,.05,.025),1,.05));r=np.random.default_rng(3);P=np.stack([r.uniform(-5,5,30000),-1+13*r.random(30000)**1.5,np.zeros(30000)],1);blades(P,.085,grassmat(),.0035,.5,1);[tree((x,y,0),6.5,i,leaves=5000) for i,(x,y) in enumerate(((-7,15),(7,17)))];telescope((.42,.55,0),40,175);h=make('doc');h.rig.location=(-.22,.25,0);h.rig.rotation_euler=(0,0,rad(12));area((-1.3,-1.8,2.2),(0,.2,1.3),.9,26,(1,.86,.68));area((1.6,-.6,1.7),(0,.2,1.4),.6,9,COLD);c=farcam((0,-2.2,1.2),(0,1,1.7),52,2.2,6);D=1.85
    def up(t):
        n=sm((t-.35)/.35);h.reset();h.stand();h.spine(-1,0,0);h.head(lr(-16,4,n),3*n,lr(14,-4,n));h.look(lr(-8,1,n),0);h.expr({'angry':.55*n,'sad':.6*n,'worry':.3*(1-n)},eye_closure=blink(t,.45,1.3));q=h.fk('upperarm01.L')[1]
        for sd,x in(('L',1),('R',-1)): h.arm(sd,V((x*.20,-.10,1.02)),pole=(x*1,.55,-.1),fingers=(-x*.75,-.45,-.45),palm=(-x*.5,.75,-.3));h.curl(sd,30,20)
        h.apply();shotcam(c,(.12-.06*t,-2.0+.10*t,1.18),(.06,1,1.78),t,56,face_at(h),.7,0,12)
    return up,D
def R():  # the ring's shadow lies across the winter half
    S=V((-.62,-1,1.05));stars(1.1);t_,e,r=ringed(S,(0,0,0),10,6);c=farcam((0,-8,1),(0,0,0),40);D=2.7
    def up(t): t_(10-6*t);spacecam(c,(-1.4+.6*t,-7.0,-1.15-.25*t),(0,0,-.10),lr(37,33,t/D))
    return up,D
def Ss():  # the shadow slides over the land
    l,b,sp=meadow(40,-40,cloud=.35,trees=((-7,17),(7,19),(1,26)),n=60000);house((-4.6,14,0),10,8,7,lit=(0,));pl=box(400,60,.01,plain((0,0,0),1),(0,0,60),bev=0);pl.visible_camera=pl.visible_diffuse=pl.visible_glossy=False;h=make('woman');h.rig.location=(.25,.6,0);h.rig.rotation_euler=(0,0,rad(10));c=farcam((0,-3,1.4),(0,6,1.8),50);d=V((math.sin(rad(-40))*math.cos(rad(40)),math.cos(rad(-40))*math.cos(rad(40)),math.sin(rad(40))));D=1.35
    def up(t):
        k=lr(48,-2,sm(t/1.15));g=V((0,k+30,0));pl.location=g+d*(60/d.z);n=sm((t-.75)/.3);b.inputs[1].default_value=lr(.115,.062,sm((t-.2)/.9));h.reset();h.stand();h.head(lr(2,-10,n),0,lr(-4,8,n));h.look(-5*n,0);h.expr({'calm':1-n,'worry':.9*n},eye_closure=blink(t,.55));h.apply();shotcam(c,(.1-.1*t,-2.3+.1*t,1.42),(.05,5,1.62),t,48,(0,.6,1.5),.6,0,13);c.data.dof.use_dof=False
    return up,D
def T_():  # colder winters
    l,b=daysky(14,-50,cloud=.7,power=1.8,s=.075,seed=3,col=(.80,.88,1));far((.6,.65,.72));sn=ground((.12,.12,.12),(.08,.08,.09),1.0,.05,snow=1);grid(-60,60,-8,120,160,160,lambda X,Y:.2*fbm(X*.25,Y*.25,4,2),sn);[pine((x,y,0),q,i) for i,(x,y,q) in enumerate(((-4,9,6),(4.4,11,7),(-8,16,8),(9,19,8),(1,24,8)))];skyring(27,.95,(-.5,.5,.4));h=make('guy',**SU.GJ);puffer(h,(.05,.10,.20));bn=beanie(h,(.34,.05,.04));sc=scarf(h,(.40,.28,.06));h.rig.location=(0,.2,0);area((-1.2,-1.7,2.3),(0,.2,1.5),.9,42,(1,.90,.80));c=farcam((0,-1.7,1.4),(0,.2,1.5),44,1.9,5);br=SU.Breath();s=SU.snowfall(260,3,((-1.8,1.8),(-1.2,4),(0,4)),.008,.5);D=1.8
    def up(t):
        s(t);sh=math.sin(t*2*math.pi*8);h.reset();h.stand();h.spine(6,.8*sh,0);h.head(3+sh,1.2*sh,8*math.sin(t*1.6));L=(h.fk('upperarm01.L')[1].z+h.fk('upperarm01.R')[1].z)/2;h.arm('R',(.10,-.255+.003*sh,L-.15),pole=(-1,.1,-.8),fingers=(.80,.52,.16),palm=(-.45,.88,.05));h.arm('L',(-.09,-.225+.003*sh,L-.25),pole=(1,.1,-.8),fingers=(-.80,.55,.10),palm=(.45,.88,.05));h.curl('R',20,8);h.curl('L',20,8);h.expr({'worry':.9},mouth_parling=.5,eye_closure=blink(t,.7)*.8);h.apply();onhead(h,bn,.044);onneck(h,sc);br.set(face_at(h),t);shotcam(c,(.12-.06*t,-1.75+.08*t,1.20),(0,.6,1.62),t,52,face_at(h),.7,0,14)
    return up,D
def satellite():
    m,t,b=newmat('foil');T=NT(t);b.inputs['Base Color'].default_value=(.80,.50,.14,1);b.inputs['Metallic'].default_value=1;b.inputs['Roughness'].default_value=.28;tc=T.n('TexCoord');n=T.n('TexNoise');T.L.new(tc.outputs['Object'],n.inputs[0]);n.inputs['Scale'].default_value=9;n.inputs['Detail'].default_value=3;n.inputs['Distortion'].default_value=1.5;bp=T.n('Bump');bp.inputs['Strength'].default_value=.55;bp.inputs['Distance'].default_value=.06;T.L.new(n.outputs[0],bp.inputs['Height']);T.L.new(bp.outputs[0],b.inputs['Normal']);w=plain((.62,.62,.62),.4);g=plain((.35,.36,.38),.3,1);pn=plain((.012,.03,.12),.12,.3,1);e=empty();P=[box(.62,.62,.90,m,(0,0,0),bev=.02),box(.50,.50,.06,w,(0,0,.48),bev=.01),lathe([(0,0),(.10,.012),(.20,.05),(.28,.11),(.285,.112),(.20,.045),(0,-.012)],w,(0,0,.60)),cyl(.012,.012,.22,g,(0,0,.70)),ball(.03,g,(0,0,.82)),cyl(.09,.11,.16,g,(.0,-.10,-.52)),cyl(.012,.012,.5,g,(.2,-.2,-.65))]
    for s in(-1,1):
        P.append(cyl(.022,.022,.5,g,(s*.52,0,0),(0,90,0)))
        for i in range(3):
            x=s*(1.02+i*.68);P.append(box(.64,.03,.86,g,(x,.004,0),bev=.004))
            for a in range(3):
                for q in range(4): P.append(box(.195,.012,.195,pn,(x-.205+a*.205,-.016,-.31+q*.207),bev=0))
    return par(P,e)
ROCKM=lambda:ground((.34,.30,.26),(.18,.16,.145),2.2,.05,fine=22)
def swarm(n,seed,box_,size=(.03,.22)):  # drifting ring rocks: list of (object, home, spin, size)
    r=np.random.default_rng(seed);m=ROCKM();B=[rock(1,(0,0,0),i,m,(1,.8,.72)) for i in range(5)];L=[]
    for i in range(n):
        o=B[i] if i<5 else link(bpy.data.objects.new('rk',B[i%5].data));q=size[0]*(size[1]/size[0])**(r.random()**2.2);o.scale=(q,q*.82,q*.75);L.append((o,V([r.uniform(*a) for a in box_]),V(r.normal(0,1.2,3)),q))
    return L
def Us():  # a satellite, happily in orbit
    S=(-.7,-.8,.6);stars(1.1);sunlight(S,5);e=earth(6,(1.5,13,-5.6),sun=S);s=satellite();c=farcam((0,-5,0),(0,0,0),44);D=1.35
    def up(t): e.rotation_euler=face(-40-5*t,20);s.rotation_euler=(rad(12+5*t),rad(-14),rad(24+8*t));s.location=(-.25+.2*t,.2,.25);spacecam(c,(.0,-6.2+.3*t,.3),(0,0,.05),46)
    return up,D
def Vs():  # billions of rocks come at it
    S=(-.7,-.8,.6);stars(1.1);sunlight(S,5);e=earth(6,(1.5,14,-6.4),sun=S);s=satellite();L=swarm(170,3,((-3.4,3.4),(-2.2,6),(-4,4.4)));c=farcam((0,-5,0),(0,0,0),46);D=1.7
    def up(t):
        e.rotation_euler=face(-60-5*t,20);k=kf(t,(0,0),(.45,-.75),(.95,.65),(1.45,-.35),(1.8,0));P=V((k*.55,.2,.1+.35*math.sin(t*4)));s.location=P;s.rotation_euler=(rad(10),rad(-40*k),rad(20-30*k))
        for o,h,w,q in L:
            x=((h.x+3.4-5.2*t*(1+.4*(q<.1)))%6.8)-3.4;p=V((x,h.y,h.z));d=V((p.x-P.x,0,p.z-P.z));near=math.exp(-(p.y-.2)**2/1.2);l=d.length+1e-6;wd=1.75 if abs(d.x)>abs(d.z) else 1.05
            if l<wd and near>.25: p+=d/l*(wd-l)*near
            o.location=p;o.rotation_euler=w*t*1.6+h
        spacecam(c,(.1*math.sin(t*23)*.12,-6.3,.25+.012*math.sin(t*31)),(0,0,.05),48)
    return up,D
def Ws():  # inside the ring
    S=(-.8,-.5,.55);stars(1.1);sunlight(S,5.5);L=swarm(330,8,((-4.5,4.5),(-1.5,26),(-2.6,2.2)),(.04,.75));e=earth(9,(7,34,-3),sun=S);c=farcam((0,-5,0),(0,0,0),50);D=1.4
    def up(t):
        e.rotation_euler=face(-90-4*t,15)
        for o,h,w,q in L: y=((h.y+1.5-6*t)%27.5)-1.5;o.location=(h.x*(1+.02*h.y),y,h.z);o.rotation_euler=w*t*.8+h
        spacecam(c,(.2-.2*t,-3.4,.15),(.3,10,.0),54)
    return up,D
def study():
    world((.25,.27,.32),.14);wl=paint((.16,.20,.20));wall(5,2.7,wl,(0,1.5,0),0);floor(6,5,wood((.18,.09,.045),(.09,.04,.02),1,.38,'X',.12));wd=wood((.24,.13,.06),(.13,.065,.03),1,.35);r=np.random.default_rng(4)
    for z in(.35,.85,1.35,1.85,2.35): box(2.3,.28,.035,wd,(1.35,1.36,z))
    for x in(.2,2.5): box(.035,.28,2.4,wd,(x,1.36,1.2))
    for z in(.37,.87,1.37,1.87):
        x=.26
        while x<2.42: w=r.uniform(.022,.05);h=r.uniform(.24,.36);C_=[(.30,.06,.04),(.05,.12,.22),(.10,.18,.10),(.36,.26,.10),(.22,.18,.16),(.40,.36,.30)][int(r.integers(6))];box(w*.94,.19,h,plain(C_,.6),(x+w/2,1.36,z+h/2),bev=.003);x+=w+(.12 if r.random()<.05 else 0)
def X_():  # a scientist with a wild idea
    study();h=make('doc');h.rig.location=(-.05,.25,0);area((-1.4,-1.4,2.1),(0,.2,1.5),.8,34,(1,.88,.70));area((1.5,-.4,1.8),(0,.2,1.5),.5,14,COLD);c=cam((0,-1.4,1.6),(0,.2,1.5),36,1.5,2.4);D=1.75
    def up(t):
        n=sm((t-.35)/.3);h.reset();h.stand();h.spine(2+2*n,0,0);h.head(-1-3*n,3*n,lr(-10,2,n));h.look(-1,lr(-4,0,n));q=h.fk('upperarm01.R')[1];w=math.sin(t*6)*n;g=h.fk('wrist.R')[1];h.arm('R',V(g).lerp(V((-.23,-.34,q.z-.02+.015*w)),n),pole=(-1,.2,-.8),fingers=V((0,-.1,-1)).lerp(V((.12,-.10,1)),n),palm=V((1,0,0)).lerp(V((.75,-.55,0)),n));h.curl('R',20,12,each=[lr(20,2,n),lr(20,66,n),lr(20,70,n),lr(20,72,n)]);tk=max(0,math.sin(t*13))*.6;h.expr({'smile':.5,'calm':.4},eyebrows_up=.75*n,mouth_open=.10+.16*tk,eye_closure=blink(t,.25,1.3));h.apply();shotcam(c,(.12-.06*t,-1.38+.12*t,1.58),(-.04,.2,1.50),t,37,face_at(h),.7,0,15)
    return up,D
def mapboard():
    q=MY+'ordmap.png'
    if not os.path.exists(q): oldmap(0)
    return q
def oldmap(big=1):  # a made-up ancient Earth: bare brown land, mostly in the south, shallow seas; also a paper map with 21 marked craters
    f=SP+'old.jpg'
    if os.path.exists(f) and os.path.exists(MY+'ordmap.png'): return f
    W,Hh=4096,2048;la=np.linspace(np.pi/2,-np.pi/2,Hh)[:,None];lo=np.linspace(0,2*np.pi,W)[None];X=np.cos(la)*np.cos(lo);Y=np.cos(la)*np.sin(lo);Zz=np.sin(la)+0*lo;n=0;a=1
    for i in range(8): k=1.5*2**i;n=n+a*pnoise(X*k+Zz*k*1.3+i*7,Y*k-Zz*k*.9+i*3,i+31);a*=.55
    h=n-.10-.55*np.sin(la)+.25*np.exp(-(la/.28)**2)*pnoise(X*3+9,Y*3+4,77);d=np.clip((h-.18)/.5,-1,1);e=n*.5+.5;c=np.zeros((Hh,W,3));sea=np.array([6,26,62]);shal=np.array([24,104,122]);lo_=np.array([128,92,60]);hi=np.array([186,150,108]);ice=np.array([232,238,244]);w=np.clip((d+.22)/.22,0,1)[...,None];c=sea*(1-w**2)+shal*w**2;L=(d>0)[...,None];q=np.clip(d*2.2+(e-.5)*.7,0,1)[...,None];c=np.where(L,lo_*(1-q)+hi*q,c);p=np.clip((-la-1.05+.12*n)/.06,0,1)[...,None]*L;c=c*(1-p)+ice*p;Image.fromarray(c.clip(0,255).astype('uint8')).save(f,quality=94);Image.fromarray(np.where(d>0,0,255).astype('uint8')).save(SP+'old_w.png')
    im=Image.fromarray((c*.72+np.array([236,220,186])*.42).clip(0,255).astype('uint8')).resize((1600,800));g=Image.new('RGB',(1720,1000),(238,226,198));g.paste(im,(60,130));dr=ImageDraw.Draw(g);dr.text((860,68),'EARTH, 466 MILLION YEARS AGO',font=ImageFont.truetype(FB,56),fill=(60,44,30),anchor='mm');dr.line((60,530,1660,530),fill=(200,40,30),width=5)
    for a,b in craterspots(): x,y=60+(a+180)/360*1600,530-b/180*800;dr.ellipse((x-13,y-13,x+13,y+13),outline=(200,30,24),width=6)
    g.save(MY+'ordmap.png');return f
def craterspots(): r=np.random.default_rng(12);return [(-170+i*16.4+r.uniform(-5,5),float(np.clip(r.normal(0,11),-26,26))) for i in range(21)]
def Ys():  # two scientists over the map
    study();h=make('doc');k=make('woman',outfit='toigo_female_suit',tex={});bd=par([box(1.42,.03,.86,wood((.22,.11,.05),(.12,.055,.02),1,.4),(0,.018,0)),pic(1.36,.79,mapboard(),(0,0,0))],empty((.0,.72,1.40),(-4,0,0)));box(1.6,.5,.05,wood((.24,.13,.06),(.13,.065,.03),1,.35),(0,.70,.92));h.rig.location=(-.52,.10,0);h.rig.rotation_euler=(0,0,rad(142));k.rig.location=(.55,.02,.0);k.rig.rotation_euler=(0,0,rad(-128));area((-1.4,-1.5,2.2),(0,.4,1.4),.9,46,(1,.88,.70));area((1.5,-.6,2.0),(0,.4,1.4),.6,20,COLD);c=cam((0,-1.9,1.5),(0,.6,1.35),46,2.4,4);D=3.0
    def up(t):
        for q,s in((h,1),(k,-1)): q.reset();q.stand();q.spine(3,0,0);q.head(4,0,s*lr(4,26,sm((t-1.5)/.4))*(1 if s>0 else .7));q.look(2,0);q.expr({'smile':.55} if s<0 else {'calm':1},eyebrows_up=.5*sm((t-1.5)/.4),mouth_open=(.08+.10*max(0,math.sin(t*12)))*(s>0),eye_closure=blink(t,.9 if s>0 else 1.8))
        x=lr(-.12,.22,sm((t-.6)/1.6));q=h.fk('wrist.R')[1];hold(h,'R',(x-.10,.50,1.36+.01*math.sin(t*3)),pole=(-.6,.4,-1),fingers=(.45,.80,.22),palm=(.2,.1,-1));h.curl('R',30,20,each=[0,58,62,64]);h.apply();k.apply();shotcam(c,(.12-.08*t,-1.95+.08*t,1.52),(0,.6,1.37),t,46,(0,.6,1.4),.6,0,16)
    return up,D
def trilobite(s=1,seed=0):
    m=ground((.20,.13,.07),(.10,.065,.04),40,.003,fine=240);m.node_tree.nodes['Principled BSDF'].inputs['Roughness'].default_value=.38;e=empty();P=[meta([(0,-.050,.010,.034,1.25,.78,.42),(0,-.052,.018,.016,1,1.2,.8),(.030,-.036,.008,.014,1,1.6,.5),(-.030,-.036,.008,.014,1,1.6,.5)],m,.003)]
    for x in(-1,1): P.append(ball(.0052,plain((.015,.012,.01),.12,0,1),(x*.018,-.052,.026)))
    J=[]
    for i in range(12):
        w=.034*(1-.045*i);y=-.022+i*.0082;g=empty((0,y,0));o=[ball(1,m,(0,0,.009),(w*.34,.0052,.0095))]
        for x in(-1,1): a=ball(1,m,(x*w*.66,.001,.0065),(w*.42,.0046,.0055));a.rotation_euler=(0,rad(x*16),rad(-x*10));o.append(a)
        par(o,g);J.append((g,i));P.append(g)
    P.append(meta([(0,.082,.007,.016,1,.9,.45),(0,.080,.012,.007,1,1.5,.8)],m,.0025))
    for x in(-1,1): P.append(tube([(x*.012,-.076,.008),(x*.030,-.105,.012),(x*.050,-.125,.004)],.0009,m))
    par(P,e);e.scale=[s]*3
    def pose(t):
        for g,i in J: g.rotation_euler=(0,0,rad(3.5*math.sin(t*5-i*.5+seed)));g.location.z=.0012*math.sin(t*9-i*.7+seed)
    return e,pose
def nautiloid(s=1):  # straight-shelled hunter, 1.3 m, swims to -x
    m,t,p=newmat('naut');T=NT(t);tc=T.n('TexCoord');x=T.n('SeparateXYZ');T.L.new(tc.outputs['Object'],x.inputs[0]);n=T.n('TexNoise');T.L.new(tc.outputs['Object'],n.inputs[0]);n.inputs['Scale'].default_value=7;w=T.m('SINE',T.m('ADD',T.m('MULTIPLY',x.outputs[2],46.),T.m('MULTIPLY',n.outputs[0],5.)));T.L.new(T.mix(T.ss(w,-.2,.4),(.46,.34,.20,1),(.20,.075,.035,1)),p.inputs['Base Color']);p.inputs['Roughness'].default_value=.35;e=empty();o=lathe([(.115,0),(.120,.03),(.100,.25),(.070,.60),(.035,.95),(.004,1.18),(0,1.185)],m);o.rotation_euler=(0,rad(90),0);o.parent=e;fl=plain((.48,.26,.18),.4);h=meta([(-.03,0,0,.098,1.2,.95,.95),(-.11,0,-.01,.070,1.2,.9,.85)],fl,.010);h.parent=e
    for y in(-1,1): ball(.026,plain((.70,.60,.30),.15,0,1),(-.075,y*.072,.025)).parent=e;ball(.013,plain((.004,.004,.004),.05,0,1),(-.082,y*.091,.026)).parent=e
    A_=[]
    for i in range(10): a=i*.628;g=empty((-.155,.040*math.cos(a),-.01+.040*math.sin(a)));g.parent=e;tube([(0,0,0),(-.12,.030*math.cos(a),.030*math.sin(a)),(-.24,.020*math.cos(a+1),.050*math.sin(a+.6)),(-.33,.055*math.cos(a+1.6),.055*math.sin(a+1.2))],.0085,fl).parent=g;A_.append((g,a))
    e.scale=[s]*3
    def pose(t):
        for g,a in A_: g.rotation_euler=(0,rad(9*math.sin(t*4+a)),rad(9*math.cos(t*3.4+a)))
    return e,pose
def Oa():  # life 466 million years ago
    world((.010,.075,.105),1.0);bs=ground((.36,.30,.20),(.24,.20,.13),2,.02);fn=lambda X,Y:.05*fbm(X*1.2,Y*1.2,5,3)+.02*np.sin(X*9+2*pnoise(X*2,Y*2,3));grid(-9,9,-2,14,260,260,fn,bs);r=np.random.default_rng(5);sunlight((.2,.3,1),2.6,(.55,.88,1),6);area((-.8,-.9,1.4),(0,.4,.1),.6,22,(.75,.95,1));T_=[]
    for i,(x,y,a,s) in enumerate(((.02,.16,14,1.5),(-.24,.62,-30,1.15),(.30,.80,48,1.25),(-.05,1.35,-70,1.0))): e,p=trilobite(s,i*2);T_.append((e,p,x,y,a,i))
    W=[plain((.50,.20,.14),.5),plain((.52,.40,.16),.5),plain((.26,.34,.20),.5)]
    for i in range(18):   # sea lilies and corals
        x,y=r.uniform(-1.3,1.3),r.uniform(1.0,4.2);z=float(fn(np.array([x]),np.array([y]))[0]);h=r.uniform(.18,.5);w=W[i%3];tube([(x,y,z),(x+.02,y,z+h*.6),(x+r.uniform(-.05,.05),y,z+h)],.007,w);P=np.array([[x,y,z+h]]*46)+r.normal(0,.006,(46,3));a=r.uniform(0,6.28,46);leafmesh(P,np.stack([np.cos(a)*.6,np.sin(a)*.6,.8+0*a],1),.11,w,i,.10)
    [rock(q,(x,y,0),i+3,bs) for i,(x,y,q) in enumerate(((-.7,1.0,.14),(.75,1.5,.2),(-.4,2.3,.24),(.55,.45,.06)))];nt,np_=nautiloid(.85);pk=[(ball(r.uniform(.0015,.004),glow((.6,.9,1),1.0)),r.uniform(-.8,.8),r.uniform(-.3,2.5),r.uniform(0,1.2),r.uniform(0,6)) for _ in range(60)];c=cam((0,-.6,.35),(0,.5,.1),44,.8,4);D=2.95
    def up(t):
        for e,p,x,y,a,i in T_: q=rad(a);k=.045*t;px=x+math.sin(q)*k;py=y-math.cos(q)*k;p(t+i);e.location=(px,py,float(fn(np.array([px]),np.array([py]))[0])+.002);e.rotation_euler=(0,0,q)
        np_(t);nt.location=(1.25-.62*t,2.0,.62+.04*math.sin(t*1.8));nt.rotation_euler=(0,rad(5*math.sin(t*1.8)),rad(8))
        for o,x,y,z,w in pk: o.location=(x+.03*math.sin(t+w),y,z)
        shotcam(c,(.14-.08*t,-.62+.06*t,.36),(.0,.55,.20),t,46,(0,.22,.05),.3,0,17)
    return up,D
def oldearth(S,**k):
    f=oldmap();e=earth(sun=S,lights=0,**k);nt=bpy.data.objects[e['ground']].data.materials[0].node_tree
    for n in nt.nodes:
        if n.type=='TEX_IMAGE':
            q=n.image.name
            if q.startswith('earth'): n.image=bpy.data.images.load(f,check_existing=True)
            elif q.startswith('water'): n.image=bpy.data.images.load(SP+'old_w.png',check_existing=True);n.image.colorspace_settings.name='Non-Color'
    for n in nt.nodes:
        if n.type=='BUMP': n.inputs['Strength'].default_value=0
    return e
def Aa():  # an asteroid comes too close
    S=(-.8,-.8,.5);stars(1.1);sunlight(S,5);e=oldearth(S);e.location=(.45,2.2,-.95);a=rock(.46,(0,0,0),6,ground((.24,.21,.185),(.11,.10,.095),1.6,.09,fine=14),(1,.78,.74));b=[rock(q,(0,0,0),i+9,ROCKM()) for i,q in enumerate((.035,.05,.028,.04))];c=farcam((0,-5,0),(0,0,0),44);D=1.9
    def up(t):
        k=t/D;p=V((-1.7,-3.4,1.55)).lerp(V((.25,.4,.62)),k**.8);a.location=p;a.scale=[.46*x for x in(1,.78,.74)];a.rotation_euler=(t*.7,t*.5,t*.3);e.rotation_euler=face(20-5*t,5)
        for i,o in enumerate(b): o.location=p+V((math.cos(i*1.7+t)*.75,math.sin(i*2.1)*.4,math.sin(i*1.7+t)*.6))
        spacecam(c,(0,-6.3,.2),(0,0,.05),46)
    return up,D
def Ab():  # torn apart
    S=(-.8,-.8,.5);stars(1.1);sunlight(S,5.5);e=oldearth(S);e.location=(.5,7,-2.2);e.scale=[2.4]*3;r=np.random.default_rng(4);m=ground((.24,.21,.185),(.11,.10,.095),1.6,.09,fine=14);BG=[(rock(q,(0,0,0),i+20,m,(1,.8,.8)),V(x),V(r.normal(0,1,3))) for i,(q,x) in enumerate(((.44,(-.26,0,.10)),(.40,(.30,.05,.16)),(.36,(.02,-.05,-.28)),(.30,(-.34,.1,-.30)),(.30,(.36,0,-.24)),(.26,(.03,.1,.42))))];L=swarm(230,6,((-1,1),(-1,1),(-1,1)),(.010,.085));L=[(o,V(r.normal(size=3)).normalized(),w,q,r.uniform(.3,1.5)) for o,h,w,q in L];g=glare(1.6,(0,-.1,0),(1,.45,.14),0,0,3) if bpy.context.scene.camera else None;c=farcam((0,-5,0),(0,0,0),44);g=glare(1.7,(0,.2,0),(1,.45,.14),0,0,3);D=2.0
    def up(t):
        k=max(0,t-.38);u=1-math.exp(-1.15*k)
        for o,x,w in BG: sh=.02*math.sin(t*50+x.x*9)*(t<.38);o.location=x*(1+2.1*u)+V((.35*k*(1 if x.x>0 else -1)+sh,0,0));o.rotation_euler=w*k*1.1+x*3
        for o,d,w,q,v in L: o.location=d*(.32+v*1.7*u)+V((d.x*.7*k,0,0));o.rotation_euler=w*t*2;o.hide_render=t<.36
        glare_power(g,1.9*math.exp(-((t-.44)/.16)**2)+.25*math.exp(-k*2)*(t>.44));e.rotation_euler=face(-4*t,5);spacecam(c,(0,-5.6,.1),(0,0,0),45)
    return up,D
def Ac():  # and the pieces spread into a ring
    S=(-.8,-.85,.62);stars(1.1);sunlight(S,5);h=empty((0,0,0),(22,-14,0));e=oldearth(S);rg=ringsp(S);rg.parent=h;v=rg.data.materials[0].node_tree.nodes['show'];r=np.random.default_rng(5);n=1500;m=ground((.60,.54,.46),(.36,.32,.28),3,.05);b0=bmesh.new();bmesh.ops.create_icosphere(b0,subdivisions=1,radius=1);bv=np.array([q.co[:] for q in b0.verts])*[1,.8,.8];bf=np.array([[q.index for q in f.verts] for f in b0.faces]);b0.free();me=bpy.data.meshes.new('pt');me.from_pydata(np.concatenate([bv]*n).tolist(),[],np.concatenate([bf+i*len(bv) for i in range(n)]).tolist());o=obj(me,m);o.parent=h;rr=1.42+.86*r.random(n);a0=r.normal(0,1,n);sz=.004+.016*r.random(n)**4;zz=r.normal(0,1,n);Q=h.rotation_euler.to_matrix();c=farcam((0,-8,1),(0,0,0),40);D=1.45
    def up(t):
        k=sm(t/1.15);a=-2.2+a0*(.12+2.6*k)+1.6*t*(1.9/rr)**1.5*.8;R=1.85+(rr-1.85)*(.25+.75*k);p=np.stack([R*np.cos(a),R*np.sin(a),zz*.05*(1-k)],1);me.vertices.foreach_set('co',(np.repeat(p,len(bv),0)+np.tile(bv,(n,1))*np.repeat(sz,len(bv))[:,None]).astype(np.float32).ravel());me.update();v.outputs[0].default_value=sm((t-.45)/.8);e.rotation_euler=(Q@face(20-7*t,0).to_matrix()).to_euler();spacecam(c,(.3,-10.0+.4*t,1.4),(0,0,0),40)
    return up,D
def craterland(X,Y,s=1): d=np.hypot(X,Y-26)/9.5*(1+.05*pnoise(X*.2,Y*.2,4));q=np.where(d<1,(d**2.4-1)*3.1+1.25,1.25*np.maximum(d,1)**-3.0);q=q+1.1*np.exp(-(d/.16)**2);return q+.55*fbm(X*.07,Y*.07,6,5)+.10*fbm(X*.6,Y*.6,4,6)
def Ad():  # an old crater
    daysky(24,-70,cloud=.4,seed=6,power=4.4);far((.20,.13,.08),-3);grid(-90,90,-16,170,420,420,craterland,ground((.34,.21,.12),(.22,.14,.085),.35,.10));c=farcam((0,-14,9),(0,26,0),46);c.data.dof.use_dof=False;D=1.1
    def up(t): shotcam(c,(-3+2.4*t,-10+1.5*t,13.5),(0,25,-1.5),t,48,(0,26,0),.6,0,18);c.data.dof.use_dof=False
    return up,D
def Ae():  # someone standing on the rim
    daysky(24,-70,cloud=.5,seed=6,power=4.4);far((.20,.13,.08),-3);grid(-90,90,-16,170,420,420,craterland,ground((.34,.21,.12),(.22,.14,.085),.35,.10));y=15.2;z=float(craterland(np.array([0.]),np.array([y]))[0]);h=make('woman',outfit='toigo_female_suit',tex={});h=h;h.rig.location=(-.05,y,z);h.rig.rotation_euler=(0,0,rad(170));area((-2,y-3,z+3),(0,y,z+1.2),1.2,60,(1,.9,.8));c=farcam((0,12,3),(0,26,1),50);D=2.1
    def up(t): h.reset();h.stand(.10);h.head(6,0,lr(-20,24,sm((t-.3)/1.3)));h.expr({'calm':1});h.apply();shotcam(c,(.55-.25*t,y-3.0+.2*t,z+1.85),(0,26,z+.35),t,50,(0,y,z+1.4),.7,0,19);c.data.dof.use_dof=False
    return up,D
def Af():  # twenty-one dots, all near the equator
    S=(-.5,-1,.45);stars(1);sunlight(S,5);e=oldearth(S,clouds=.35);g=bpy.data.objects[e['ground']];K=[];rd=glow((1,.06,.03),5)
    for i,(lo,la) in enumerate(craterspots()): d=V((math.cos(rad(la))*math.cos(rad(lo)),math.cos(rad(la))*math.sin(rad(lo)),math.sin(rad(la))));a=ball(.026,rd,d*1.012);w=tube([d*1.014+(d.orthogonal().normalized()*math.cos(q)+d.cross(d.orthogonal().normalized())*math.sin(q))*.052 for q in np.linspace(0,2*math.pi,17)],.0055,rd);a.parent=w.parent=e;a.visible_shadow=w.visible_shadow=False;K.append((a,w,(lo+400)%360))
    eq=tube([(1.012*math.cos(a),1.012*math.sin(a),0) for a in np.linspace(0,2*math.pi,97)],.0055,glow((1,.80,.30),2.4));eq.parent=e;c=farcam((0,-5,0),(0,0,0),40);D=2.0
    def up(t):
        e.rotation_euler=face(-60-52*t,8)
        for i,(a,w,l) in enumerate(K): s=sm((t-.05-.045*((i*8)%21))/.16);a.scale=[max(.001,s)]*3;w.hide_render=s<.6
        spacecam(c,(0,-6.4,.35),(0,0,0),lr(44,40,t/D))
    return up,D
def die(): 
    w=plain((.72,.70,.65),.18,0,.8);k=plain((.02,.02,.022),.3);P=[box(.016,.016,.016,w,(0,0,0),bev=.0026,seg=5)];Fc=[((0,0,1),1),((0,0,-1),6),((1,0,0),2),((-1,0,0),5),((0,1,0),3),((0,-1,0),4)];S_={1:[(0,0)],2:[(-1,-1),(1,1)],3:[(-1,-1),(0,0),(1,1)],4:[(-1,-1),(1,1),(-1,1),(1,-1)],5:[(-1,-1),(1,1),(-1,1),(1,-1),(0,0)],6:[(-1,-1),(-1,0),(-1,1),(1,-1),(1,0),(1,1)]}
    for n,q in Fc:
        n=V(n);u=n.orthogonal().normalized();v=n.cross(u)
        for a,b in S_[q]: o=ball(.00155,k,n*.00805+u*a*.0042+v*b*.0042,(1,1,.3));o.rotation_euler=n.to_track_quat('Z','Y').to_euler();P.append(o)
    return par(P,empty())
def Ag():  # rolling the dice
    desk();r=np.random.default_rng(5);DS=[(die(),V((-.075+i%4*.05+r.uniform(-.008,.008),-.05+i//4*.055+r.uniform(-.008,.008),.0083)),r.uniform(0,6.28),V(r.normal(size=3)).normalized(),r.uniform(0,.35),int(r.integers(4))) for i in range(12)];area((-.35,-.3,.5),(0,0,0),.25,3.4,(1,.86,.66));area((.4,.25,.35),(0,0,0),.2,2.2,(.55,.72,1));c=cam((0,-.3,.2),(0,0,.02),34,.36,4.0);D=2.55
    def up(t):
        for o,P,yw,ax,d,k in DS:
            u=cl((t-d)/1.25);s=1-u;h=.16*abs(math.cos(u*math.pi*2.5))*(s**1.7);o.location=P+V((-.20*s**1.6,-.10*s**1.6,h));q=Quaternion(ax,s**1.35*17)@Quaternion((1,0,0),k*math.pi/2);o.rotation_euler=(Quaternion((0,0,1),yw)@q).to_euler();o.hide_render=t<d*.6
        shotcam(c,(.05-.03*t,-.315+.012*t,.225),(0,0,.012),t,38,(0,-.02,.01),.25,0,21)
    return up,D
def Ah():  # one gold ball among millions
    world((.45,.50,.60),.20);S=.045;nx,ny=150,430;I,J=np.meshgrid(np.arange(nx),np.arange(ny));x=(I-nx/2+.5*(J%2))*S*2;y=(J*S*1.732)-.9;P=np.stack([x.ravel(),y.ravel(),np.zeros(x.size)],1);g=int(np.argmin((P[:,0]-.0)**2+(P[:,1]-.05)**2));G=P[g].copy();P=np.delete(P,g,0);r=np.random.default_rng(3);P[:,2]+=r.uniform(0,.012,len(P));me=bpy.data.meshes.new('b');bm=bmesh.new();bmesh.ops.create_icosphere(bm,subdivisions=3,radius=S*.98);bm.to_mesh(me);bm.free();o=obj(me,plain((.42,.46,.52),.35,0,.5),smooth=True);instances(P,None if 0 else np.tile([1.,0,0,0],(len(P),1)),stash(o));gb=ball(S*1.02,plain((1,.62,.12),.16,1),(G[0],G[1],.015));gb.data.materials[0].node_tree.nodes['Principled BSDF'].inputs['Emission Color'].default_value=(1,.5,.08,1);gb.data.materials[0].node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=.35;floor(60,80,plain((.10,.11,.13),.9),(0,20,-.05));area((-2.2,-1.5,3.2),(0,1,0),1.6,170,(1,.90,.76));area((3,5,4),(0,4,0),2.5,260,(.6,.76,1));sunlight((-.4,.5,.7),1.0,(.85,.9,1),8);c=farcam((0,-.4,.3),(0,0,0),40,.6,5.6);D=2.65
    def up(t): k=sm(t/2.3)**1.2;p=V((.02,-.42,.26)).lerp(V((0,-2.5,3.3)),k);l=V((G[0],G[1],0)).lerp(V((0,2.6,0)),k);shotcam(c,p,l,t,lr(34,52,k),(G[0],G[1],.02),.25,0,22);c.data.dof.aperture_fstop=lr(5.6,22,k)
    return up,D
def Ai():  # shrug
    livingroom();h=make('guy');h.rig.location=(0,.40,-.40);area((-1.5,-1.9,2.0),(0,.3,1.0),1.0,46,(1,.90,.78));area((1.7,-.9,1.7),(0,.3,1.0),.6,16,(.65,.78,1));c=cam((0,-1.4,1.3),(0,.5,1.2),30,1.5,2.4);D=1.5
    def up(t):
        n=kf(t,(0,0),(.25,0),(.55,1),(1.05,1),(1.4,.4));h.reset();sit(h,.17,-.46,.40,-3);h.spine(2,0,0);h.head(0,8*n,3);h.look(0,0)
        for sd,x in(('L',1),('R',-1)): a=V((x*.24,.05,.61));b=V((x*.36,-.08,.93));hold(h,sd,a.lerp(b,n),pole=(x*.6,.7,-.9),fingers=V((-x*.25,-1,-.12)).lerp(V((x*.62,-.75,.12)),n),palm=V((0,0,-1)).lerp(V((x*.1,.1,1)),n));h.curl(sd,14,8,3*n);h.rot(f'clavicle.{sd}',0,-x*9*n,0)
        h.expr({'smile':.5,'confused':.3*n},eyebrows_up=.8*n,eye_closure=blink(t,.2,1.25));h.apply();shotcam(c,(.08-.05*t,-1.52+.08*t,1.20),(0,.25,.95),t,43,face_at(h),.7,0,23)
    return up,D
def Aj():  # what a view
    l,b=daysky(5,-28,cloud=.6,seed=12,power=2.8,s=.16,dust=1.6);S=Sea(-160,160,-6,700,230,340,near=2.4,big=7,seed=4);skyring(27,1.6,(-.45,.85,.09),tint=(1,.78,.55));cl_=ground((.12,.10,.075),(.07,.055,.045),1.0,.10);fn=lambda X,Y:np.where((Y<3.2+.5*pnoise(X*.8,X*0,3)),1.2+.12*fbm(X*.8,Y*.8,4,3),-3.);grid(-9,9,-6,7,240,240,fn,cl_);r=np.random.default_rng(1);P=np.stack([r.uniform(-3.4,3.4,26000),r.uniform(-2.5,2.6,26000)],1);blades(np.c_[P,fn(P[:,0],P[:,1])],.12,grassmat((.08,.09,.025),(.22,.17,.06)),.004,.7,2,comb=(.15,0));h=make('guy');k=make('woman');h.rig.location=(-.26,1.6,1.22);k.rig.location=(.24,1.65,1.22);h.rig.rotation_euler=(0,0,rad(176));k.rig.rotation_euler=(0,0,rad(186));area((-2.4,-.6,3.4),(0,1.6,2.2),1.2,26,(1,.72,.46));c=farcam((0,-2,2.6),(0,20,7),62);D=4.3
    def up(t):
        S.set(t,.32)
        for q,s in((h,1),(k,-1)): q.reset();q.stand(.10);q.head(-10,s*-6*sm((t-1.2)/.8),s*4);q.expr({'smile':1});q.apply()
        shotcam(c,(.35-.12*t,-1.9-.30*t,2.55+.06*t),(0,20,lr(9.0,10.5,t/D)),t,64,(0,1.6,2.6),.5,0,24);c.data.dof.use_dof=False
    return up,D
FN=dict(A=A,B=B,C=C,D=D_,E=E,F=F,G=G,H=H,I=I,J=J,K=K,L=L,N=N,O=O,P=P,Q=Q,R=R,S=Ss,T=T_,U=Us,V=Vs,W=Ws,X=X_,Y=Ys,Oa=Oa,Aa=Aa,Ab=Ab,Ac=Ac,Ad=Ad,Ae=Ae,Af=Af,Ag=Ag,Ah=Ah,Ai=Ai,Aj=Aj)
SPEED=1.0
CUTS=[('A',0,0),('B',1.70,0),('C',2.76,0),('D',4.20,0),('E',6.48,0),('F',8.36,0),('G',10.04,0),('H',11.06,0),('I',12.72,0),('J',15.96,0),('K',17.68,0),('L',19.22,0),('N',22.10,0),('O',24.28,0),('P',26.04,0),('Q',27.54,0),('R',29.32,0),('S',31.96,0),('T',32.84,0),('U',34.66,0),('V',35.96,0),('W',37.60,0),('X',38.98,0),('Y',40.68,0),('Oa',43.64,0),('Aa',46.58,0),('Ab',48.44,0),('Ac',50.36,0),('Ad',51.62,0),('Ae',52.60,0),('Af',54.60,0),('Ag',56.66,0),('Ah',59.22,0),('Ai',61.82,0),('Aj',63.22,0)]
