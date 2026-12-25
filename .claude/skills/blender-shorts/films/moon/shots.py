# "What if the Moon vanished tonight?"
from land import *
import importlib.util,sys as _s
from PIL import Image,ImageDraw,ImageFont
_q=importlib.util.spec_from_file_location('sleepsets',os.path.join(os.path.dirname(os.path.abspath(__file__)),'../sleep/shots.py'));Z=importlib.util.module_from_spec(_q);_q.loader.exec_module(Z);shotcam,hold,sit,rest,livingroom,kitchen,desk=Z.shotcam,Z.hold,Z.sit,Z.rest,Z.livingroom,Z.kitchen,Z.desk
def sign(f,s,sz=(900,260),bg=(196,160,112),fg=(60,34,18),px=130):
    q=MY+f
    if not os.path.exists(q):
        r=np.random.default_rng(3);a=np.ones((sz[1],sz[0],3))*bg;a+=r.normal(0,5,(sz[1],1,1))+r.normal(0,3,(sz[1],sz[0],1));im=Image.fromarray(a.clip(0,255).astype('uint8'));d=ImageDraw.Draw(im);d.text((sz[0]/2,sz[1]/2),s,font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',px),fill=fg,anchor='mm');im.save(q)
    return q
MOONL=(.60,.75,1.0);GUY=dict()
def night(gain=1.0,fl=.10,rot=None): stars(gain,rot or galaxy(150,40,50),fl);sunlight((.4,-1,.8),.10,(.55,.70,1),20)
def lawn(seed=1,n=60000,x=(-6,6),y=(-3,14),h=.085):
    grid(-40,40,-12,60,60,60,lambda X,Y:0*X,ground((.030,.055,.018),(.045,.045,.02),2,.03));r=np.random.default_rng(seed);yy=y[0]+(y[1]-y[0])*r.random(n)**1.6;P=np.stack([r.uniform(*x,n),yy,0*yy],1);return blades(P,h,grassmat(),.0035,.5,seed)
def garden():
    lawn();house((-5.2,13,0),8,8,7,lit=(0,1),power=2.6);house((8.5,20,0),-10,9,7,lit=(1,0),power=2.0,wall_=(.26,.28,.30));fence(-14,14,9.2);tree((5.0,11,0),6.5,3,leaves=6000);tree((-9.6,9.5,0),7,5,leaves=5000);tree((1.6,17,0),6,8,leaves=5000)
def bigmoon(az=4,el=17,D=90,r=9.5,p=1.5):
    d=V((math.sin(rad(az))*math.cos(rad(el)),math.cos(rad(az))*math.cos(rad(el)),math.sin(rad(el))));m=moon(r,d*D,glow_=p,relief=0);m.visible_shadow=False;g=glare(r*3.2,d*(D-r-1),(.55,.70,1),.16,.30,2.2);return m,d,g
def fly(m,g,v): setval(m.data.materials[0],'lit',1.5*v);glare_power(g,.16*v);m.hide_render=g.hide_render=v<.01
def A():  # he looks at the moon; it goes out
    night(.8,.06);garden();c=cam((.6,-2.6,1.3),(0,5,2.4),46,2.4,4.0);m,d,g=bigmoon();s=sunlight(d,1.3,MOONL,1.5);h=make('guy');h.rig.location=(-.12,0,0);h.rig.rotation_euler=(0,0,rad(176));k=area((-3.0,.4,1.9),(0,0,1.3),.8,30,(1,.60,.28));area((1.8,-2.6,2.6),(0,0,1.2),1.2,7,MOONL);D=2.0
    def up(t):
        h.reset();h.stand(.085);h.spine(-2,0,0);h.head(-10-4*sm((t-1.4)/.4),0,-4);h.expr({'calm':1});h.apply();v=1-sm((t-1.36)/.16)*(1-.55*(1.44<t<1.50));fly(m,g,v);s.data.energy=1.3*v+.03;shotcam(c,(.30-.08*t,-3.05+.13*t,1.42),(-.12,5,2.30),t,45,(0,0,1.5),.7,0,1)
    return up,D
def B():  # his face, the light gone
    night(.9,.05);garden();h=make('guy');c=cam((0,-1,1.6),(0,0,1.6),30,1,2.0);area((1.1,-1.0,2.2),(0,0,1.6),.8,9,MOONL);area((-1.6,.5,1.8),(0,0,1.55),.5,20,(1,.58,.27));D=1.0
    def up(t):
        h.reset();h.stand();n=sm(t/.30);h.head(-15+3*n,0,lr(5,-3,n));h.look(-9,lr(-5,4,n));h.expr({'shock':.85*n+.15},eye_closure=blink(t,.05));h.apply();f=face_at(h);shotcam(c,(f.x+.20,f.y-.98+.10*t,f.z-.10),(f.x+.01,f.y,f.z-.06),t,33,f,.8,0,2)
    return up,D
def C():  # the street goes black
    night(.8,.05);grid(-90,90,-20,160,60,60,lambda X,Y:0*X,ground((.030,.050,.018),(.040,.040,.02),.6,.05));rd=ground((.055,.056,.06),(.04,.04,.043),2,.01);box(7,190,.06,rd,(0,60,.0),bev=0);[box(.16,2.4,.004,plain((.55,.52,.40),.7),(0,-6+i*5,.034),bev=0) for i in range(24)];[box(1.6,190,.10,plain((.22,.22,.22),.9),(x*4.6,60,.0),bev=0) for x in(-1,1)];r=np.random.default_rng(4);T_=[]
    for i in range(6):
        for s in(-1,1): house((s*(12.5+.6*(i%2)),6+i*15,0),-90*s*-1 if s<0 else -90,9,8,floors=1+(i+(s>0))%2,wall_=[(.34,.32,.28),(.24,.28,.32),(.36,.27,.22)][(i+(s>0))%3],lit=[(1,0,0,1,0),(0,1,0,0,0),(0,0,1,1,0)][(i*2+(s>0))%3],power=2.4)
        for s in(-1,1): tree((s*(6.6+r.uniform(0,.8)),13.5+i*15,0),5.5+r.uniform(0,1.5),10+i,leaves=2500)
    s=sunlight((-.55,.35,.75),2.2,MOONL,1.5);c=cam((0,-12,8),(0,30,0),48);D=2.4
    def up(t): v=1-sm((t-.55)/1.25);s.data.energy=3.4*v+.10;shotcam(c,(.6-.3*t,-9+1.6*t,7.6-.35*t),(0,30,.5),t,50,(0,30,0),1,0,3);c.data.dof.use_dof=False
    return up,D
def D_():  # really dark: only his flashlight
    night(.6,.012);lawn(2,30000,(-3,3),(-1,8));fence(-8,8,5.2);tree((2.2,4.2,0),5,3,leaves=3000);h=make('guy');c=cam((0,-2,1.4),(0,0,1.4),30,1.5,2.2);bk=plain((.03,.032,.036),.35,.6);fl=par([cyl(.017,.017,.13,bk,(0,0,0)),cyl(.017,.027,.035,bk,(0,0,.082)),cyl(.027,.027,.018,bk,(0,0,.108)),cyl(.023,.023,.002,glow((1,.93,.80),30),(0,0,.1175))]+[cyl(.0182,.0182,.004,plain((.2,.2,.21),.3,1),(0,0,z)) for z in(-.055,-.045,.055)],empty());sp=bpy.data.lights.new('sp','SPOT');sp.energy=24;sp.spot_size=rad(75);sp.spot_blend=.7;sp.color=(1,.90,.74);sp.shadow_soft_size=.02;so=link(bpy.data.objects.new('sp',sp));area((1.6,1.2,2.2),(0,0,1.4),.6,7,(.4,.55,1));D=1.25
    def up(t):
        h.reset();h.stand();n=math.sin(t*3.4+.4);h.spine(4,0,0);h.head(2,0,18*n);h.look(-1,15*n);p=V((-.05,-.34,1.18));fl.location=p;fl.rotation_euler=(rad(-9),rad(-3),0);hold(h,'R',p+V((-.045,.075,-.035)),pole=(-1,.35,-.6),fingers=(.45,-.88,.12),palm=(.80,.45,-.05));h.curl('R',64,30);h.expr({'worry':.9},eye_opened_up=.55,eye_closure=blink(t,.7));h.apply();so.location=p+V((0,.02,.13));f=face_at(h);so.rotation_euler=(f+V((0,-.02,-.04))-so.location).to_track_quat('-Z','Y').to_euler();shotcam(c,(.10,-1.55+.12*t,1.40),(-.02,0,1.40),t,37,f,1.4,0,4)
    return up,D
def E():  # look up
    night(1.8,.10,galaxy(0,40,60));h=make('guy');c=cam((0,-1,1.2),(0,0,1.6),30,1,2.4);area((.9,-1.0,2.6),(0,0,1.6),.9,12,(.62,.76,1));area((-1.3,.5,1.9),(0,0,1.55),.4,13,(.45,.60,1));D=1.15
    def up(t): n=sm((t-.12)/.5);h.reset();h.stand();h.spine(-3*n,0,0);h.head(lr(6,-24,n),0,lr(0,8,n));h.look(lr(4,-8,n),0);h.expr({'worry':.7*(1-n),'smile':.75*n},eye_opened_up=.35*n,mouth_open=.10*n,eye_closure=blink(t,.1));h.apply();f=face_at(h);shotcam(c,(f.x+.30-.1*t,f.y-.98,f.z-.36),(f.x+.02,f.y,f.z-.075),t,37,f,.8,0,5)
    return up,D
def F():  # the whole Milky Way over two friends
    stars(5.0,galaxy(2,30,58),.05);next(n for n in bpy.context.scene.world.node_tree.nodes if n.type=='TEX_ENVIRONMENT').image=bpy.data.images.load(os.path.expanduser('~/shorts/tex/space/stars2.jpg'));fn=lambda X,Y:-.045*(X*X)*.25+.10*fbm(X*.3,Y*.3,3,2)-.05*np.maximum(Y,0);grid(-30,30,-8,30,150,150,fn,ground((.02,.035,.015),(.03,.03,.015),2,.03));r=np.random.default_rng(2);P=np.stack([r.uniform(-5,5,50000),r.uniform(-2,5,50000)],1);blades(np.c_[P,fn(P[:,0],P[:,1])],.13,grassmat(),.004,.6);h=make('guy');k=make('woman');h.rig.location=(-.34,.4,.0);k.rig.location=(.36,.5,.0);h.rig.rotation_euler=(0,0,rad(182));k.rig.rotation_euler=(0,0,rad(176));area((1.2,2.4,4.5),(0,.4,1),2,30,(.55,.70,1));area((-3,-1.5,2.5),(0,.4,1),1.5,6,(.6,.7,1));c=cam((0,-3.2,.7),(0,4,2.7),55,3.2,8);D=1.85
    def up(t):
        for q,s in((h,1),(k,-1)): q.reset();q.stand(.08);q.spine(-3,0,0);q.head(-20,s*2,s*5*math.sin(t*.9));q.expr({'calm':1});q.apply()
        q=face_at(k);p=sm((t-.4)/.5);w=V((.46,.62,.85)).lerp(V((.62,1.0,1.92)),p);hold(k,'R',w,pole=(-.8,.2,-.6),fingers=V((0,0,-1)).lerp(V((-.25,-.55,.8)),p),palm=(.3,-.2,-.6));k.curl('R',30,20,each=[lr(20,0,p),lr(20,55,p),lr(20,60,p),lr(20,62,p)]);k.apply();shotcam(c,(.05,-3.3+.12*t,.72),(0,4,2.95+.18*t),t,56,(0,.4,1.2),.5,0,6)
    return up,D
def G():  # faces full of wonder
    stars(3.0,galaxy(5,45,60),.05);h=make('guy');k=make('woman');h.rig.location=(-.20,.0,-.02);k.rig.location=(.215,-.05,.09);h.rig.rotation_euler=(0,0,rad(12));k.rig.rotation_euler=(0,0,rad(-10));area((.4,-1.3,2.7),(0,0,1.6),1.0,15,(.68,.80,1));area((-1.4,.6,2.0),(0,0,1.5),.5,15,(.42,.58,1));area((1.5,.5,1.7),(0,0,1.5),.4,7,(1,.66,.4));c=cam((0,-1.5,1.35),(0,0,1.55),30,1.4,2.6);D=1.5
    def up(t):
        for q,s,e in((h,1,.8),(k,-1,1)): q.reset();q.stand();q.head(-17-2*math.sin(t*1.5+s),s*2,s*(4+5*math.sin(t*1.3)));q.look(-9,s*4);q.expr({'smile':e},eye_opened_up=.4,mouth_open=.07,eye_closure=blink(t,.55 if s>0 else .9));q.apply()
        shotcam(c,(.05-.05*t,-1.62+.07*t,1.36),(-.0,0,1.58),t,38,face_at(h),.7,0,7)
    return up,D
def H():  # eyes in the grass
    night(.9,.02);grid(-30,30,-6,40,60,60,lambda X,Y:0*X,ground((.12,.09,.045),(.08,.06,.03),2,.03));r=np.random.default_rng(6);n=34000;P=np.stack([r.uniform(-4,4,n),-1.0+8*r.random(n)**1.2,np.zeros(n)],1);P=P[(np.abs(P[:,0])>.30+.12*(P[:,1]+1))|(P[:,1]>3.4)];blades(P,.72,grassmat((.17,.12,.05),(.34,.25,.11)),.0045,.35,3);e,E_,p=lion();e.location=(0,2.1,-.18);e2,E2,p2=lion(.92);e2.location=(-.95,3.7,-.10);e2.rotation_euler=(0,0,rad(12));area((1.6,3.4,2.2),(0,1.9,.7),.7,40,(.42,.58,1));area((-1.5,-.4,1.7),(0,1.5,.75),.7,26,(.55,.68,1));tree((3.0,14,0),6,3,leaves=0);c=cam((0,-1.5,.8),(0,2,.75),34,3.4,2.6);D=1.55
    def up(t):
        y=2.15-.36*t;e.location.y=y;e.location.z=-.18+.012*math.sin(t*6);p(t,4*math.sin(t*2),4);p2(t,-6,2);k=blink(t,.62)
        for g in E_: g.inputs['Emission Strength'].default_value=5*(1-k)
        for g in E2: g.inputs['Emission Strength'].default_value=4*(1-blink(t,1.05))
        shotcam(c,(.10,-.62+.10*t,.92),(-.03,2,.80),t,36,(0,y-.4,.8),1,0,8)
    return up,D
def I():  # camper in a tent hears something
    night(.9,.03);grid(-20,20,-6,30,60,60,lambda X,Y:0*X,ground((.10,.075,.04),(.07,.05,.03),2,.03));cl_=fabric((.42,.30,.12),500);W=1.25;Ht=1.75
    for s in(-1,1): me=bpy.data.meshes.new('t');me.from_pydata([(0,-.2,Ht),(s*W,-.35,0),(s*W,2.6,0),(0,2.6,Ht)],[],[(0,1,2,3)]);o=obj(me,cl_);q=o.modifiers.new('s','SOLIDIFY');q.thickness=.008
    me=bpy.data.meshes.new('t');me.from_pydata([(0,2.55,Ht),(-W,2.55,0),(W,2.55,0)],[],[(0,1,2)]);obj(me,cl_)
    for s in(-1,1): curtainflap=box(.34,.02,1.02,cl_,(s*.93,-.30,.42),(0,s*-32,0),bev=.004)
    cyl(.022,.022,1.75,wood(),(0,2.4,.87));h=make('friend');h.rig.location=(0,.42,-.42);r=np.random.default_rng(3);P=np.stack([r.uniform(-3,3,9000),r.uniform(-1.4,3,9000),np.zeros(9000)],1);P=P[(np.abs(P[:,0])>1.35)|(P[:,1]<-.75)];blades(P,.26,grassmat((.17,.12,.05),(.34,.25,.11)),.004,.4,4)
    ln=par([cyl(.055,.06,.03,plain((.05,.10,.05),.3,1),(0,0,.015)),cyl(.045,.045,.10,glow((1,.62,.26),9),(0,0,.08)),cyl(.06,.035,.04,plain((.05,.10,.05),.3,1),(0,0,.15)),tube([(-.05,0,.15),(-.045,0,.25),(.045,0,.25),(.05,0,.15)],.004,plain((.4,.4,.4),.3,1))],empty());l=bpy.data.lights.new('l','POINT');l.energy=22;l.color=(1,.62,.30);l.shadow_soft_size=.05;lo=link(bpy.data.objects.new('l',l));area((1.8,-1.6,2.0),(0,.4,.9),.6,7,(.45,.60,1));c=cam((0,-1.9,1.0),(0,.4,.9),34,2,2.4);D=2.15
    box(1.7,2.4,.05,fabric((.10,.14,.20)),(0,1.2,.02))
    def up(t):
        h.reset();h.loc=V((0,0,0));sit(h,.15,-.44,.42,8);n=kf(t,(0,0),(.35,1),(1.0,1),(1.35,-1),(2.2,-1));h.spine(12,0,6*n);h.head(-3,0,26*n);h.look(0,14*n);p=V((.30,-.16,1.10+.006*math.sin(t*25)));ln.location=p-V((0,0,.25));ln.rotation_euler=(0,rad(5*math.sin(t*5)),0);lo.location=p+V((-.10,-.12,-.10));hold(h,'L',p+V((.045,.085,.028)),pole=(1,.3,-.8),fingers=(-.42,-.85,-.05),palm=(-.10,.05,-.99));h.curl('L',62,34);hold(h,'R',(-.22,.02,.56),pole=(-1,.4,-.5),fingers=(.25,-1,-.1),palm=(0,0,-1));h.curl('R',22,10);h.expr({'worry':.8,'shock':.35},eye_closure=blink(t,1.12));h.apply();shotcam(c,(-.10+.06*t,-2.05+.10*t,1.02),(.02,.4,.83),t,40,face_at(h),1.2,0,9)
    return up,D
def J():  # heavy moonlit sea calms down
    night(1.2,.30);S=Sea(-70,70,0,260,420,520,near=2.1,big=15,seed=3);S.w=[w for w in S.w if w[5]<3.4];c=cam((0,-3,2.6),(0,20,2.2),46);d=V((.03,1,.17)).normalized();m=moon(11,d*250,glow_=2.2,relief=0);m.visible_shadow=False;glare(40,d*236,(.55,.70,1),.20,.25,2.2);sunlight(d,2.4,MOONL,4);sunlight((-.6,-.4,.7),.9,MOONL,20);D=2.5
    def up(t): a=lr(.70,.04,sm((t-.55)/1.5));S.set(t*1.15+2,a);shotcam(c,(.3*math.sin(t),-2+.2*t,2.7+.35*a*math.sin(t*2.2)),(0,40,8.0),t,44,(0,20,0),1,2.5*a*math.sin(t*1.9),10);c.data.dof.use_dof=False
    return up,D
def spacecam(c,p,l,fov): c.location=p;c.rotation_euler=(V(l)-V(p)).to_track_quat('-Z','Y').to_euler();c.data.angle=rad(fov)
def K():  # the moon pulls the sea into a bulge
    S=(-.35,-1,.45);stars(1);sunlight(S,4.5);e=earth(sun=S,clouds=.55);m=moon(.27);m2,t2,b2=newmat('bulge');b2.inputs['Base Color'].default_value=(.02,.16,.42,1);b2.inputs['Roughness'].default_value=.12;T=NT(t2);g=T.n('LayerWeight');g.inputs[0].default_value=.45;T.L.new(T.m('ADD',.16,T.m('MULTIPLY',g.outputs['Facing'],.62)),b2.inputs['Alpha']);b=globe(1.012,m2,160);b.visible_shadow=False;c=cam((0,-7,0),(0,0,0),40);D=2.5
    def up(t):
        a=rad(158-34*t);p=V((math.cos(a)*1.45,-.35,math.sin(a)*2.05));m.location=p;e.rotation_euler=face(-30-22*t,8);k=sm((t-.05)/.6);b.rotation_euler=V((p.x,0,p.z)).to_track_quat('Z','Y').to_euler();b.scale=(1-.01*k,1-.01*k,1+.20*k);spacecam(c,(0,-7.6,.25),(0,0,.50),lr(46,43,t/D))
    return up,D
def shore(el=30,az=-55,snow=0,cloud=.5,power=4.2,s=.12,fnz=None,seed=2):
    l,b=daysky(el,az,s=s,power=power,cloud=cloud,seed=seed);sand=ground((.50,.38,.24),(.38,.28,.17),2,.012,snow=snow);fn=lambda X,Y:np.where(Y<30,.55-.085*(Y+2)+.05*fbm(X*.35,Y*.35,4,2),-2.5);g=grid(-40,40,-6,60,260,260,fn,sand);return l,b,sand,lambda x,y:float(fn(np.array([float(x)]),np.array([float(y)]))[0])
def tide(D,fn,fov,cy,seed):
    daysky(24,-48,s=.11,cloud=.7,seed=3);S=Sea(-60,60,-4,240,220,320,near=2.0,big=3.5,z=0);wd=wood((.20,.13,.08),(.10,.065,.04),1.5,.8,'Z');mo=ground((.045,.06,.03),(.03,.04,.025),9,.02)
    for x in(-1.55,1.55,-1.55,1.55): pass
    for y in(2.2,5.0,8,11):
        for x in(-1.5,1.5): cyl(.13,.14,6,wd,(x+2.0,y,.2));cyl(.146,.15,2.3,mo,(x+2.0,y,-.55))
        box(3.5,.22,.22,wd,(2.0,y,2.95))
    for i in range(48): box(3.6,.21,.06,wd,(2.0,1.5+i*.23,3.1+.01*math.sin(i*7)),(0,0,.6*math.sin(i*3)),bev=.01)
    po=cyl(.17,.18,6.4,wd,(-.35,1.2,.2));cyl(.186,.19,2.6,mo,(-.35,1.2,-.45));w1=plain((.62,.61,.57),.6);bk=plain((.03,.03,.035),.6)
    par([box(.24,.03,.16,w1 if i%2 else bk,(0,0,i*.16),bev=0) for i in range(17)],empty((-.35,1.0,-.35)))
    rd=plain((.62,.05,.03),.5);bl=plain((.03,.18,.55),.5);box(.46,.035,.055,rd,(-.35,.985,1.92));box(.46,.035,.055,bl,(-.35,.985,.62))
    for z,f,s,cc in((2.12,'tide_a.png','WITH MOON',(150,30,22)),(.82,'tide_b.png','NO MOON',(24,60,140))): par([box(.86,.03,.26,wd,(0,.017,0)),pic(.84,.24,sign(f,s,fg=cc),(0,0,0))],empty((-.30,.975,z),(0,rad(2)*20,0)))
    c=cam((0,-3.4,1.6),(-.1,1.2,1.1),fov);c.data.dof.use_dof=False
    def up(t): z=fn(t);S.set(t*1.3,.16,z);shotcam(c,(.45-.05*t,-3.7+.1*t,2.75),(-.05,1.2,cy),t,fov,(-.3,1,1),.8,0,seed);c.data.dof.use_dof=False
    return up,D
L1=lambda:tide(1.9,lambda t:lr(-.25,1.86,.5-.5*math.cos(math.pi*cl(t/1.25))),46,1.20,11)
L2=lambda:tide(1.5,lambda t:.20+.36*math.sin(math.pi*(t/1.5)*1.5-.8),42,.85,12)
def M():  # crab on the beach
    shore();S=Sea(-60,60,4,240,200,300,near=2.2,big=4);e,p=crab(1.1);r=np.random.default_rng(3);z=shore.__globals__  # height from ray
    gh=lambda x,y:.55-.085*(y+2)+.05*float(fbm(np.array([x*.35]),np.array([y*.35]),4,2)[0]);[rock(r.uniform(.02,.05),(x,y,gh(x,y)),i,sc=(1,.8,.5)) for i,(x,y) in enumerate(zip(r.uniform(-.9,.9,16),r.uniform(-.7,1.2,16))) if abs(y+1)>.16];c=cam((0,-1.7,.7),(0,-1,.5),32,.6,3.2);D=1.5
    def up(t): x=.20-.24*t;e.location=(x,-1,gh(x,-1)+.002);e.rotation_euler=(0,0,rad(8));p(t,1,.7);S.set(t,.12);shotcam(c,(x*.6+.10,-1.62,gh(0,-1)+.24),(x*.8,-1,gh(0,-1)+.045),t,36,(x,-1.03,gh(0,-1)+.05),.35,0,13)
    return up,D
gz=lambda x,y:.55-.085*(y+2)+.05*float(fbm(np.array([x*.35]),np.array([y*.35]),4,2)[0])
def N():  # little waders feeding
    shore();S=Sea(-60,60,4,240,200,300,near=2.2,big=4);B_=[(shorebird(s),x,y,a,w) for s,x,y,a,w in((1,.10,-.6,0,.0),(1,-.42,.55,30,1.3),(.95,.50,1.1,170,2.1),(1.02,-.05,2.2,10,.6))];c=cam((0,-1.7,.7),(0,-.6,.5),32,1,3.2);D=2.1
    def up(t):
        for (e,p),x,y,a,w in B_: k=kf((t+w)%2.2,(0,0),(.25,1),(.38,.75),(.5,1),(.75,.1),(1.1,0),(1.35,1),(1.5,.8),(1.62,1),(1.9,0));u=x-.10*t*math.cos(rad(a));e.location=(u,y-.10*t*math.sin(rad(a)),gz(u,y)+.002);e.rotation_euler=(0,0,rad(a));p(t+w,k,.4)
        S.set(t,.12);shotcam(c,(.05-.09*t,-1.75,gz(0,-1.4)+.20),(.02-.10*t,-.5,gz(0,-.5)+.12),t,30,(.02,-.6,gz(0,-.6)+.1),.4,0,14)
    return up,D
def P():  # trouble
    shore(20,-60,cloud=.9,power=2.6);S=Sea(-60,60,4,240,200,300,near=2.2,big=4);e,p=crab(1.1);c=cam((0,-1.4,.6),(0,-1,.5),30,.45,4.0);D=1.15;g=gz(0,-1)
    def up(t): e.location=(0,-1,g+.002-.004*sm(t/.5));e.rotation_euler=(rad(4*sm(t/.5)),0,rad(4*math.sin(t*3)));p(t*.4,0,.15);S.set(t,.12);shotcam(c,(.03,-1.42+.03*t,g+.17),(0,-1,g+.045),t,40,(0,-1.045,g+.06),.3,0,15)
    return up,D
def Q():  # an ordinary morning
    up0,D=Z.B_();return (lambda t:up0(min(2.94,t+2.42))),1.6
R=lambda:Z.N2()
def glasses(h):  # paper eclipse glasses
    e=empty();cd=plain((.55,.10,.07),.7);fl=plain((.012,.012,.014),.15,0,.8);par([box(.150,.003,.052,cd,(0,0,0),bev=.001)]+[box(.046,.0042,.030,fl,(s*.034,0,.002),bev=.001) for s in(-1,1)]+[box(.002,.11,.018,cd,(s*.074,.054,.004),bev=0) for s in(-1,1)],e);return e
def wear(h,g,dy=0,dz=0):
    q,p=h.fk('head');M=h.rig.rotation_euler.to_matrix();o=V(h.rig.location)+M@(p+q@(h.eyeh-h.H['head']+V((0,-.036+dy,-.002+dz))));g.location=o;g.rotation_euler=(M@q.to_matrix()).to_euler()
def dusk(e=5,s=.03): w=daysky(e,170,s=s,power=.0,cloud=.3);return w
def Ss():  # watching an eclipse
    far();daysky(30,170,s=.05,power=2.2,cloud=.4);grid(-90,90,-6,140,60,60,lambda X,Y:0*X,ground((.05,.09,.03),(.06,.07,.03),2,.03));[tree((x,y,0),6,i,leaves=4000) for i,(x,y) in enumerate(((-5,12),(4.5,14),(0,20),(-9,18),(9,17)))];H_=[(make('woman'),-.37,.12,8),(make('guy'),.02,-.12,0),(make('friend'),.40,.14,-9)];g=[glasses(h) for h,*_ in H_];k=area((.4,-2.4,3.4),(0,0,1.5),1.2,140,(1,.92,.78));area((-1.8,.9,2.2),(0,0,1.5),.8,28,(.6,.75,1));c=cam((0,-2.4,1.3),(0,0,1.5),36,2,3);D=1.15
    for h,x,y,a in H_: h.rig.location=(x,y,0);h.rig.rotation_euler=(0,0,rad(a))
    def up(t):
        k.data.energy=lr(140,46,sm(t/1.1))
        for i,((h,x,y,a),q) in enumerate(zip(H_,g)): h.reset();h.stand();h.spine(-2,0,0);h.head(-20-2*math.sin(t*2+i),0,3*math.sin(t*1.7+i));h.expr({'grin':.75} if i!=1 else {'smile':.8},mouth_open=.18+.10*math.sin(t*5+i*2));h.apply();wear(h,q)
        shotcam(c,(.08-.1*t,-2.5+.1*t,1.27),(.02,0,1.46),t,40,face_at(H_[1][0]),.9,0,16)
    return up,D
def T_():  # total eclipse
    stars(.9,(0,0,90),.10);c=cam((0,-10,0),(0,0,0),40);glare(4.2,(0,.5,0),(.72,.84,1),.62,.23,4.6,rays=.42);glare(1.7,(0,.45,0),(1,.95,.9),1.5,.575,3.2,rays=.15);d=ball(1.0,plain((.002,.002,.003),.9,0),(0,0,0));d.visible_shadow=False;pk=[ball(.030,glow((1,.12,.10),9),(1.004*math.cos(a),.0,1.004*math.sin(a)),(1,.4,1)) for a in(.5,2.2,3.9)];dr=glare(2.2,(0,.35,0),(1,.97,.9),0,0,4,rays=.3);dc=glare(.5,(0,-1.25,0),(1,.98,.95),0,0,6);D=1.65
    def up(t):
        v=sm((t-1.05)/.5);x=.03*t-.02;d.location=(-x-.03*v,0,-.03*v)
        for o in(dr,dc): o.location.x=.72;o.location.z=.70
        glare_power(dr,6*v);glare_power(dc,14*v);spacecam(c,(0,-10,0),(.0,0,-.25),lr(37,33,t/D))
    return up,D
def U():  # goodbye
    far();daysky(35,170,s=.10,power=2.5,cloud=.5);grid(-90,90,-6,140,60,60,lambda X,Y:0*X,ground((.05,.09,.03),(.06,.07,.03),2,.03));[tree((x,y,0),6,i,leaves=4000) for i,(x,y) in enumerate(((-5,12),(4.5,14),(0,20)))];h=make('friend');h.rig.location=(0,0,0);g=glasses(h);area((.8,-1.8,2.8),(0,0,1.6),1,75,(1,.93,.82));area((-1.6,.9,2.0),(0,0,1.6),.8,26,(.6,.75,1));c=cam((0,-1.3,1.6),(0,0,1.6),32,1.2,2.6);D=.9
    def up(t): h.reset();h.stand();n=sm(t/.45);h.head(-6+16*n,0,3);h.look(6*n,0);h.expr({'sad':.4+.6*n},eye_closure=.12*n);h.apply();wear(h,g,.004,.066);f=face_at(h);shotcam(c,(.10,-1.28+.05*t,f.z+.02),(0,0,f.z-.05),t,34,f,.8,0,17)
    return up,D
def Vv():  # the weird part
    livingroom();h=make('guy');h.rig.location=(0,.40,-.40);area((-1.1,-1.3,1.7),(0,.25,1.15),.6,19,(1,.90,.80));area((1.2,-.3,1.5),(0,.3,1.15),.5,12,(.55,.74,1));c=cam((0,-1.4,1.3),(0,.5,1.2),30,1.5,2.0);D=1.85
    def up(t):
        h.reset();sit(h,.15,-.46,.40,0);rest(h,.22,-.33,.60);n=sm((t-.45)/.35);h.spine(5+4*n,0,0);h.head(-1,6*n,-4);h.look(-3,3);h.expr({'confused':1.0*n,'calm':1-n},eyebrows_up=.2,eye_closure=blink(t,.40,1.5));h.apply();f=face_at(h);shotcam(c,(f.x+.08,f.y-1.0+.10*t,f.z+.01),(f.x,f.y,f.z-.07),t,33,f,.6,0,18)
    return up,D
def W():  # the moon slips away
    S=(-1,-.35,.25);stars(1.2);sunlight(S,5);e=earth(sun=S);e.location=(-.55,0,-1.02);m=moon(.27);c=cam((0,-3.2,.1),(0,0,.1),44);D=2.05
    def up(t): k=t/D;e.rotation_euler=face(-60-6*t,30);u=k*k*(1.6-.6*k);m.location=V((-.05,-.6,.42)).lerp(V((1.9,10,2.9)),u);m.rotation_euler=face(-4*t,0);spacecam(c,(.0,-3.3,.14),(0,0,.12),44)
    return up,D
def X():  # an inch and a half a year
    q=MY+'ruler.png'
    if not os.path.exists(q):
        im=Image.new('RGB',(2400,300),(214,176,98));d=ImageDraw.Draw(im);f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',92);r=np.random.default_rng(1);a=np.asarray(im).astype(float)+r.normal(0,6,(300,1,1));im=Image.fromarray(a.clip(0,255).astype('uint8'));d=ImageDraw.Draw(im)
        for i in range(0,49):
            x=100+i*50;L=150 if i%8==0 else 100 if i%4==0 else 70 if i%2==0 else 45;d.line((x,0,x,L),fill=(30,24,18),width=7 if i%8==0 else 4)
            if i%8==0: d.text((x,215),str(i//8),font=f,fill=(30,24,18),anchor='mm')
        im.save(q)
    world((.35,.40,.5),.10);box(2,1.4,.05,wood((.20,.10,.045),(.10,.045,.02),1,.3),(0,0,-.025));U_=.0254;w=6*U_*2400/2400;box(.1535,.0195,.0024,wood((.55,.38,.17),(.45,.30,.13),2,.5),(.0,-.011,.0012),bev=.0004);pic(.1524,.0190,q,(0,-.011,.00245),(0,0,0),r=.5);m=moon(.0125,(0,0,.0127),relief=.8,bright=1.35);x0=-.0762+.1524*(100/2400);D=2.2
    gl=ball(.030,plain((.05,.16,.38),.25,0,.7),(x0-.035,.022,.030));bpy.data.objects.remove(gl);e=earth(.030,(x0-.040,.022,.0302),sun=(-.6,-.6,.8),atm=0,lights=0,clouds=.8,seg=128);e.rotation_euler=face(-95,25)
    area((-.35,-.25,.45),(0,0,0),.22,2.6,(1,.86,.66));area((.4,.25,.3),(0,0,0),.2,1.3,(.55,.72,1));fr=ball(.0011,plain((.75,.06,.04),.4),(0,0,0));bpy.data.objects.remove(fr);c=cam((0,-.2,.12),(0,0,0),30,.2,5.6)
    def up(t): k=sm((t-.35)/1.35);x=lr(x0,x0+1.5*.0254,k);m.location=(x,.0135,.0127);m.rotation_euler=(rad(0),rad(k*60),rad(-90));shotcam(c,(x0+.027,-.176,.108),(x0+.023,.004,.010),t,36,(x0+.02,.0,.008),.08,0,19)
    return up,D
def Y():  # telescopes time a laser bounced off the moon
    night(1.6,.05,(60,0,60));fn=lambda X,Y:.9*fbm(X*.08,Y*.08,4,3)-.02*(X**2)*.06-.05*np.maximum(Y-6,0);grid(-40,40,-8,50,160,160,fn,ground((.09,.08,.06),(.05,.05,.04),1.2,.06));w=paint((.50,.51,.53),.6,.3,30);mt=plain((.55,.57,.60),.35,.6);cyl(3.0,3.0,2.6,w,(0,9,1.2),n=72);[cyl(3.06,3.06,.10,mt,(0,9,z),n=72) for z in(2.5,1.2)];me=bpy.data.meshes.new('dome');bm=bmesh.new();bmesh.ops.create_uvsphere(bm,u_segments=72,v_segments=48,radius=3.0);d=V((.10,-.22,1)).normalized()
    bmesh.ops.delete(bm,geom=[f for f in bm.faces if f.calc_center_median().z<-.05 or (abs(f.calc_center_median().x-.10)<.42 and f.calc_center_median().y<.7)],context='FACES');bm.to_mesh(me);bm.free();dm=obj(me,mt,(0,9,2.5),smooth=True);q=dm.modifiers.new('s','SOLIDIFY');q.thickness=.08;L=V((.10,-.22,1)).normalized();tl=cyl(.55,.55,2.4,plain((.10,.12,.16),.4,.3),(0,9,2.9));tl.rotation_euler=L.to_track_quat('Z','Y').to_euler();c=cam((0,-6,1.8),(0,9,5),52);m,dd,g=bigmoon(6,38,120,8.5,1.5);a=V((0,9,3.6));b=dd*111;bm_=cyl(.05,.05,1,glow((.10,1,.28),7),(0,0,0),n=12);bm_.visible_shadow=False;bm2=cyl(.13,.13,1,None,(0,0,0),n=16);mm=bpy.data.materials.new('hz');mm.use_nodes=True;T=NT(mm.node_tree);T.N.remove(T.N['Principled BSDF']);em=T.n('Emission');em.inputs[0].default_value=(.1,1,.3,1);em.inputs[1].default_value=.30;ad=T.n('AddShader');T.L.new(T.n('BsdfTransparent').outputs[0],ad.inputs[0]);T.L.new(em.outputs[0],ad.inputs[1]);T.L.new(ad.outputs[0],T.N['Material Output'].inputs[0]);bm2.data.materials.append(mm);area((0,8.6,3.4),(0,9.6,2.8),.6,40,(.2,1,.4));sunlight(dd,.9,MOONL,1);sunlight((-.8,-.6,.5),.9,(.6,.75,1),10);tl.rotation_euler=(b-a).to_track_quat('Z','Y').to_euler();c.data.dof.use_dof=False;gr=glare(1.4,(0,8.2,3.9),(.2,1,.4),1.0,0,3);D=1.6
    def up(t):
        on=(t%.5)<.30
        for o in(bm_,bm2): p=(a+b)/2;o.location=p;o.scale=(1,1,(b-a).length);o.rotation_euler=(b-a).to_track_quat('Z','Y').to_euler()
        bm_.hide_render=not on;glare_power(gr,1.3 if on else .3);shotcam(c,(-1.2+.3*t,-7+.4*t,1.9),(.8,9,6.6),t,58,(0,9,5),.6,0,20);c.data.dof.use_dof=False
    return up,D
def Z1():  # fingernails
    livingroom();h=make('guy',st=None);h.rig.location=(0,.40,-.40);area((-.7,-1.1,1.6),(0,.0,1.1),.5,13,(1,.90,.78));area((.8,-.2,1.5),(0,0,1.1),.4,7,(.6,.76,1));c=cam((0,-1,1.2),(0,0,1.1),30,.5,4.0);D=1.5;nl=nails(h,'R')
    def up(t):
        h.reset();sit(h,.15,-.46,.40,0);h.spine(3,0,0);w=V((-.03,-.10,.98));hold(h,'R',w,pole=(-1,.4,-.8),fingers=(.12+.04*math.sin(t*2),-.18,1),palm=(.05,1,.20));h.curl('R',3+4*math.sin(t*2.3),6,4);h.apply();nl();shotcam(c,(.05-.03*t,-.60,1.22),(-.01,-.12,1.125),t,23,(-.01,-.14,1.15),.35,0,21)
    return up,D
def Z2():
    livingroom();h=make('guy');h.rig.location=(0,.40,-.40);area((-1.1,-1.3,1.7),(0,.25,1.15),.6,19,(1,.90,.80));area((1.2,-.3,1.5),(0,.3,1.15),.5,12,(.55,.74,1));c=cam((0,-1.4,1.3),(0,.5,1.2),30,1.5,2.4);D=1.3
    def up(t):
        h.reset();sit(h,.15,-.46,.40,0);h.spine(6,0,0);n=sm((t-.65)/.3);h.head(lr(12,0,n),0,lr(-8,0,n));h.look(lr(10,0,n),lr(-6,0,n));w=V((-.10,.0,.93));hold(h,'R',w,pole=(-1,.4,-.8),fingers=(.15,-.10,1),palm=(.10,1,.1));h.curl('R',14,14,4);hold(h,'L',(.24,.05,.61),pole=(1,.6,-.5),fingers=(-.25,-1,-.12),palm=(0,0,-1));h.curl('L',16,8);h.expr({'confused':.8,'smile':.35*n},eyebrows_up=.45*n,eye_closure=blink(t,.62));h.apply();f=face_at(h);shotcam(c,(f.x+.10,f.y-1.28,f.z-.02),(f.x-.02,f.y,f.z-.14),t,36,f,.6,0,22)
    return up,D
def Aa():  # hourglass
    desk();gls,tg,bg_=newmat('glass');bg_.inputs['Base Color'].default_value=(1,1,1,1);bg_.inputs['Roughness'].default_value=.02;T=NT(tg);lw=T.n('LayerWeight');lw.inputs[0].default_value=.25;T.L.new(T.m('ADD',.05,T.m('MULTIPLY',lw.outputs['Facing'],.55)),bg_.inputs['Alpha']);sd=ground((.62,.42,.20),(.52,.33,.15),30,.002,fine=900);wd=wood((.24,.12,.05),(.12,.055,.02),2,.3,'Z');prof=[(.004,.092)]+[(.004+.036*math.sin(min(1,u)*math.pi/2)**.8,.092+.072*u) for u in np.linspace(.05,1,14)]+[(.040,.176)];pr=[(r,.184-z) for r,z in prof[::-1]]+prof[1:];lathe(pr,gls,(0,0,0));[cyl(.054,.054,.012,wd,(0,0,z),n=48) for z in(.002,.184)];[cyl(.0045,.0045,.176,wd,(.047*math.cos(a),.047*math.sin(a),.093)) for a in(.6,.6+2.094,.6+4.189)]
    st=cyl(.0011,.0011,.075,sd,(0,0,.055),n=8);tp=lathe([(0,0)]+[(.036*math.sin(u*math.pi/2)**.8,.050*u) for u in np.linspace(.06,1,12)]+[(0,.050)],sd,(0,0,.0945));bt=lathe([(.038,0),(.036,.004),(.024,.014),(.010,.024),(0,.028)],sd,(0,0,.009));wall(4,3,paint((.16,.20,.19)),(0,1.5,-.8),0);area((-.5,-.4,.6),(0,0,.1),.3,3.5,(1,.86,.66));area((.5,.1,.5),(0,0,.1),.3,3,(.55,.72,1));area((.9,-.2,1.3),(.1,.8,.6),.7,20,(1,.85,.68));c=cam((0,-.5,.2),(0,0,.1),30,.5,2.0);D=1.5
    def up(t): k=t/D;tp.scale=(1-.12*k,1-.12*k,1-.12*k);bt.scale=(1,1,.8+.25*k);shotcam(c,(-.05+.03*t,-.50+.03*t,.17),(.015,0,.105),t,33,(0,-.03,.10),.25,0,23)
    return up,D
def Ab():  # days race past
    l,b=daysky(20,0,s=.10,power=4,cloud=.7,seed=5);w=bpy.context.scene.world.node_tree;sk=next(n for n in w.nodes if n.type=='TEX_SKY');nn=[n for n in w.nodes if n.type=='COMBXYZ'][0];fn=lambda X,Y:np.maximum(0,(fbm(X*.045,Y*.045,3,7)-.12))*22*np.clip((Y-14)/14,0,1)+.16*fbm(X*.35,Y*.35,5,3);sn=ground((.42,.20,.09),(.28,.12,.055),.5,.06);grid(-70,70,-6,130,330,330,fn,sn);[rock(r,(x,y,.05),i,ground((.36,.17,.08),(.22,.10,.05),3,.03),(1,.8,.9)) for i,(x,y,r) in enumerate(((-1.9,3.2,.75),(2.3,5.0,1.1),(1.4,2.2,.25),(-.9,6.4,.4)))];c=cam((0,-3,1.4),(0,12,2.4),50);c.data.dof.use_dof=False;D=2.45
    def up(t):
        u=(t*.86+.10)%1;a=u*2*math.pi;el=62*math.sin(a);az=lr(-95,95,cl(u*2)) ;day=sm((el+4)/14);sk.sun_elevation=rad(max(.5,el));sk.sun_rotation=rad(az);e=max(el,0);d=V((math.sin(rad(az))*math.cos(rad(e)),-.35+math.cos(rad(az))*math.cos(rad(e))*.6,math.sin(rad(e))+.05));l.rotation_euler=d.to_track_quat('Z','Y').to_euler();wm=cl(1-el/28);l.data.color=(1,.95-.33*wm,.86-.55*wm);l.data.energy=4.2*day+.45*(1-day);l.data.color=l.data.color if day>.2 else (.5,.66,1);b.inputs[1].default_value=.035+.07*day;nn.inputs[2].default_value=5*3.7+t*.5;shotcam(c,(-.5+.35*t,-3,1.45),(0,12,2.6),t,52,(0,5,1),.2,0,24);c.data.dof.use_dof=False
    return up,D
def axis(e): r=plain((.75,.10,.06),.35);o=par([cyl(.014,.014,3.0,r,(0,0,0),n=16),cyl(.045,0,.13,r,(0,0,1.55),n=24)],empty());return o
def Ac():  # the moon steadies the tilt
    S=(-.8,-1,.25);stars(1);sunlight(S,4.8);e=earth(sun=S);ax=axis(e);m=moon(.24);m.visible_shadow=False;bpy.data.objects[e['ground']].visible_shadow=False;bpy.data.objects[e['cloud']].visible_shadow=False;c=cam((0,-8,0),(0,0,0),40);D=2.6;Q=Matrix.Rotation(rad(23.4),3,'Y')
    def up(t): e.rotation_euler=(Q@face(-40+42*t,0).to_matrix()).to_euler();ax.rotation_euler=Q.to_euler();a=rad(-150+72*t);m.location=(1.50*math.cos(a),1.50*math.sin(a)*1.5,.28*math.cos(a));m.rotation_euler=face(math.degrees(a),0);spacecam(c,(0,-8.6,1.3),(0,0,.05),lr(43,41,t/D))
    return up,D
def Ad():  # without it: wobble
    S=(-.8,-1,.25);stars(1);sunlight(S,4.8);e=earth(sun=S);ax=axis(e);m=moon(.24);c=cam((0,-8,0),(0,0,0),40);D=1.85
    def up(t): k=sm((t-.35)/.6);p=t*4.2;A=rad(23.4+k*(20*math.sin(p*.9)));Q=Matrix.Rotation(k*p*.9,3,'Z')@Matrix.Rotation(A,3,'Y');e.rotation_euler=(Q@face(69+42*t,0).to_matrix()).to_euler();ax.rotation_euler=Q.to_euler();f=1-sm(t/.28);m.location=(1.30+1.2*t,-1.0-t*2,.45+t);m.scale=[max(.001,f)]*3;m.hide_render=f<.02;spacecam(c,(0,-8.6,1.3),(0,0,.05),lr(41,38,t/D))
    return up,D
def Ae():  # like a spinning top
    world((.35,.40,.5),.12);box(2,1.6,.05,wood((.20,.10,.045),(.10,.045,.02),1,.28),(0,.2,-.025));e=empty();r1=plain((.55,.06,.03),.18,0,1);r2=plain((.75,.60,.18),.2,0,1);c=cam((0,-.3,.12),(0,0,.04),30,.3,2.8);par([lathe([(0,0),(.003,.004),(.010,.016),(.030,.034)],r1),lathe([(.030,.034),(.034,.041),(.032,.047)],r2),lathe([(.032,.047),(.018,.054),(.006,.058),(.0052,.084),(.0065,.088),(0,.090)],r1)]+[box(.010,.0035,.0012,plain((.9,.9,.85),.3),(.022*math.cos(a),.022*math.sin(a),.0525),(0,18,math.degrees(a)),bev=0) for a in(0,2.094,4.189)],e);area((-.35,-.25,.45),(0,0,0),.2,2.8,(1,.84,.62));area((.4,.3,.35),(0,0,0),.25,2.2,(.5,.70,1));bokeh(14,4,(-.25,1.2),(1.6,2.4),(.0,.9),(.03,.06));c=cam((0,-.3,.12),(0,0,.04),30,.3,2.8);D=1.0
    def up(t): a=rad(10+16*t);p=t*7.5;Q=Matrix.Rotation(p,3,'Z')@Matrix.Rotation(a,3,'Y')@Matrix.Rotation(t*46,3,'Z');e.rotation_euler=Q.to_euler();e.location=(.006*math.cos(p*.7),.006*math.sin(p*.7),0);shotcam(c,(.03,-.33,.135),(0,0,.040),t,33,(0,-.02,.045),.2,0,26)
    return up,D
def Af():  # tipped right over
    S=(-1,-.45,.1);stars(1);sunlight(S,5);e=earth(sun=S);ax=axis(e);c=cam((0,-8,0),(0,0,0),40);D=1.85
    def up(t): A=rad(lr(24,78,sm(t/1.6)));Q=Matrix.Rotation(-A,3,'Y')@Matrix.Rotation(rad(12),3,'X');e.rotation_euler=(Q@face(20+50*t,0).to_matrix()).to_euler();ax.rotation_euler=Q.to_euler();setval(bpy.data.objects[e['ground']].data.materials[0],'ice',0);spacecam(c,(0,-8.2,.6),(0,0,0),lr(43,40,t/D))
    return up,D
def Ag(D=2.05,go=1):  # tropical beach turns to snow
    l,b,sand,g=shore(26,-50,cloud=.75);S=Sea(-60,60,4,240,200,300,near=2.2,big=4);sm_=ground((.05,.13,.02),(.13,.24,.05),6,.01);palm((-1.5,3.4,.1),5.2,1.1,1,15);palm((2.3,5.6,-.1),6.2,-1.1,2,8);palm((-4.6,8,-.2),6.0,.8,3,40);LM=[m for m in bpy.data.materials if m.name.startswith('leaf')]
    f=[]
    for m in LM: T=NT(m.node_tree);p=T.N['Principled BSDF'];o=p.inputs['Base Color'].links[0].from_socket;v=T.n('Value');v.name='snow';T.L.new(T.mix(v.outputs[0],o,(.78,.83,.90,1)),p.inputs['Base Color']);f.append(m)
    r=np.random.default_rng(5);n=420;F_=[(r.uniform(-3.4,3.4),r.uniform(-1.8,7),r.uniform(0,5),r.uniform(.8,1.5),r.uniform(0,6)) for _ in range(n)];wm=plain((.85,.87,.9),.9);fl=[ball(.008,wm) for _ in F_] if 0 else [];me=bpy.data.meshes.new('ff');me.from_pydata([],[],[]);fo=obj(me,wm);bm0=bmesh.new();bmesh.ops.create_icosphere(bm0,subdivisions=1,radius=.015);bv=np.array([v.co[:] for v in bm0.verts]);bf=np.array([[v.index for v in q.verts] for q in bm0.faces]);bm0.free();me2=bpy.data.meshes.new('ff');me2.from_pydata(np.concatenate([bv]*n).tolist(),[],np.concatenate([bf+i*len(bv) for i in range(n)]).tolist());fo.data=me2;me2.materials.append(wm);FA=np.array(F_);c=cam((0,-3.4,1.6),(0,8,2.3),52);c.data.dof.use_dof=False
    def flakes(t): p=np.stack([FA[:,0]+.12*np.sin(t*2+FA[:,4])-.35*t,FA[:,1],(FA[:,2]-FA[:,3]*t)%5],1);me2.vertices.foreach_set('co',(np.repeat(p,len(bv),0)+np.tile(bv,(n,1))).astype(np.float32).ravel());me2.update()
    def up(t):
        k=sm((t-.35)/1.15) if go else 1;setval(sand,'snow',k);[setval(m,'snow',.85*k) for m in f];l.data.energy=lr(4.4,1.5,k);l.data.color=(1,lr(.86,.92,k),lr(.72,1,k));fo.hide_render=k<.03;flakes(t);S.set(t,.10);shotcam(c,(.1-.1*t,-3.4+.15*t,1.6),(0,8,2.45),t,53,(0,6,2),.5,0,27);c.data.dof.use_dof=False
    up.flakes=flakes;return up,D
def Ah():  # a penguin in a green field
    daysky(42,-50,cloud=.55,seed=8,power=4.6);fn=lambda X,Y:.6*fbm(X*.12,Y*.12,4,3)+np.maximum(0,fbm(X*.03,Y*.03,3,5))*9*np.clip((Y-20)/20,0,1);far();grid(-60,60,-4,100,200,200,fn,ground((.06,.10,.03),(.05,.06,.02)));r=np.random.default_rng(1);P=np.stack([r.uniform(-6,6,90000),-2+14*r.random(90000)**1.4],1);z=fn(P[:,0],P[:,1]);blades(np.c_[P,z],.10,grassmat((.06,.14,.025),(.18,.27,.06)),.004,.5);F0=[plain(q,.6) for q in((.75,.60,.08),(.70,.68,.66),(.60,.12,.20))]
    for i in range(130): x,y=r.uniform(-3,3),-1.2+7*r.random();zz=float(fn(np.array([x]),np.array([y]))[0]);b=ball(.017,F0[i%3],(x,y,zz+.10),(1,1,.5))
    A=[(penguin(1.0),0,0,0),(penguin(.92),-.75,1.5,.8),(penguin(.62),.55,.7,1.7)];[tree((x,y,float(fn(np.array([float(x)]),np.array([float(y)]))[0])),6,i,leaves=5000) for i,(x,y) in enumerate(((-4,11),(5,14),(1.5,22)))];c=cam((0,-2.6,.8),(0,0,.6),36,2.5,3.2);D=2.35
    for (e,p),x,y,w in A: e.location=(x,y,float(fn(np.array([float(x)]),np.array([float(y)]))[0])-.01)
    def up(t):
        for (e,p),x,y,w in A: p(t+w,kf(t,(0,-.6),(.5,-.5),(.85,.6),(1.4,.55),(1.8,0),(3,0)) if w==0 else .5*math.sin(t*1.9+w*3),.8*max(0,math.sin((t+w)*2.4)));e.rotation_euler=(0,rad(2.5*math.sin(t*5+w)),rad(8*math.sin(w*3)))
        shotcam(c,(.35-.10*t,-2.7+.12*t,.95),(-.02,.1,.66),t,38,(0,-.05,.85),.7,0,28)
    return up,D
def Ai():  # you'd be fine
    livingroom();h=make('guy');h.rig.location=(0,.40,-.40);area((-1.5,-1.9,2.0),(0,.3,1.0),1.0,46,(1,.90,.78));area((1.7,-.9,1.7),(0,.3,1.0),.6,16,(.65,.78,1));c=cam((0,-1.4,1.3),(0,.5,1.2),30,1.5,2.2);D=2.4
    def up(t):
        h.reset();sit(h,.17,-.46,.40,-5);n=sm((t-.75)/.4);h.spine(2,0,0);h.head(2-4*n+3*math.sin(t*6)*(t<.8),2*n,3);h.look(0,0);a=V((-.24,.05,.61));b=V((-.27,-.06,.98));hold(h,'R',a.lerp(b,n),pole=(-1,.5,-.7),fingers=V((.25,-1,-.12)).lerp(V((.90,-.42,.06)),n),palm=V((0,0,-1)).lerp(V((.42,.90,.0)),n));h.curl('R',lr(16,88,n),lr(8,-14,n));hold(h,'L',(.24,.05,.61),pole=(1,.6,-.5),fingers=(-.25,-1,-.12),palm=(0,0,-1));h.curl('L',16,8);h.expr({'grin':.25+.55*n,'smile':.4},eye_closure=blink(t,.5,1.9));h.apply();shotcam(c,(.10-.05*t,-1.42+.08*t,1.20),(-.03,.25,.92),t,42,face_at(h),.7,0,29)
    return up,D
def beanie(h,c): 
    e=empty();m=fabric(c,350);o=lathe([(.098,-.004),(.103,.0),(.104,.034),(.099,.038),(.098,.055),(.085,.090),(.055,.116),(.020,.126),(0,.127)],m);o.scale=(.86,1.02,1);o.parent=e;b=ball(.024,m,(0,0,.138));b.parent=e;return e
def onhead(h,e,dz=.045): q,p=h.fk('head');M=h.rig.rotation_euler.to_matrix();o=V(h.rig.location)+M@(p+q@(h.eyeh-h.H['head']+V((0,.088,dz))));e.location=o;e.rotation_euler=(M@q.to_matrix()@Matrix.Rotation(rad(-9),3,'X')).to_euler()
def scarf(h,c):
    m=fabric(c,300);return par([tube([(R_*math.cos(a),.95*R_*math.sin(a),z+.007*math.sin(a*2+z*90)) for a in [i*2*math.pi/24 for i in range(25)]],.022,m) for R_,z in((.080,.012),(.092,-.018))],empty())
def onneck(h,e): q,p=h.fk('neck01');M=h.rig.rotation_euler.to_matrix();e.location=V(h.rig.location)+M@(p+V((0,-.012,.030)));e.rotation_euler=h.rig.rotation_euler
def Aj():  # distant relatives, freezing on the same beach
    up0,_=Ag(3.0,0);h=make('randy',st=dict(style='crop',color=(.026,.013,.007),seed=4,n=7000,scale=.45,lift=.25),outfit='male_casualsuit02',tex={'male_casualsuit02':'tee_green.jpg'},shoes='shoes03');k=make('woman',outfit='toigo_female_double-breasted_suit',tex={});puffer(h,(.05,.10,.20),z0=.85);puffer(k,(.34,.06,.045),z0=.82);hz=gz(-.33,.2);h.rig.location=(-.32,.2,gz(-.32,.2));k.rig.location=(.30,.25,gz(.3,.25));h.rig.rotation_euler=(0,0,rad(12));k.rig.rotation_euler=(0,0,rad(-12));B1=beanie(h,(.34,.05,.04));B2=beanie(k,(.30,.28,.24));S1=scarf(h,(.40,.28,.06));S2=scarf(k,(.42,.07,.05));area((-1.4,-1.8,2.8),(0,.2,1.8),1.0,42,(.85,.92,1));area((1.6,-.2,2.4),(0,.2,1.8),.7,22,(1,.85,.7));c=bpy.context.scene.camera;D=3.0;pf=[glare(.11,(0,0,0),(.8,.86,.95),0,0,1.6) for _ in range(6)]
    def up(t):
        up0(t+3);sh=math.sin(t*2*math.pi*8)
        for q,s,g in((h,1,B1),(k,-1,B2)):
            q.reset();q.stand();q.spine(9,1.0*sh,0);q.head(4+1.0*sh,1.6*sh,s*(4+9*math.sin(t*1.1)));q.look(0,s*5*math.sin(t*1.1));z=q.rig.location.z;x=q.rig.location.x
            H_=V((0,0,0));L=q.fk('upperarm01.L')[1];R_=q.fk('upperarm01.R')[1];cz=(L.z+R_.z)/2;q.arm('R',(.10,-.255+.003*sh,cz-.15),pole=(-1,.1,-.8),fingers=(.80,.52,.16),palm=(-.45,.88,.05));q.arm('L',(-.09,-.225+.003*sh,cz-.25),pole=(1,.1,-.8),fingers=(-.80,.55,.10),palm=(.45,.88,.05));q.curl('R',20,8);q.curl('L',20,8);q.expr({'worry':.9,'tired':.2},mouth_open=.05+.05*(sh>0),mouth_parling=.5,eye_closure=blink(t,.8 if s>0 else 1.5)*.8);q.apply();onhead(q,g,.044 if s>0 else .050);onneck(q,S1 if s>0 else S2)
        for i,o in enumerate(pf):
            q=(h,k)[i%2];u=((t*.75+i*.17+(i//2)*.33)%1);f=face_at(q);o.location=f+V((.02*(i-2)*u,-.10-.22*u,-.085+.06*u));o.scale=[.4+1.1*u]*3;glare_power(o,.16*math.sin(math.pi*u)**1.5)
        shotcam(c,(.12-.05*t,-1.75+.08*t,1.86),(-.01,.25,1.72),t,45,face_at(h),.9,0,30);c.data.dof.use_dof=True;c.data.dof.aperture_fstop=3.2
    return up,D
def Ak():  # so glad it's here
    night(.8,.06);garden();area((1.8,-2.6,2.6),(0,0,1.2),1.2,7,MOONL);c=cam((.6,-2.6,1.3),(0,5,2.4),46,2.4,4.0);m,d,g=bigmoon(3,17.5,90,11);s=sunlight(d,1.5,MOONL,1.5);h=make('guy');h.rig.location=(-.12,0,0);h.rig.rotation_euler=(0,0,rad(176));area((-3.0,.4,1.9),(0,0,1.3),.8,30,(1,.60,.28));D=2.9
    def up(t):
        h.reset();h.stand(.085);h.spine(-2,0,0);n=sm((t-.45)/.45);w=math.sin(t*9)*n;h.head(-10,2*n,3);q=h.fk('wrist.R')[1];h.arm('R',V(q).lerp(V((-.40+.05*w,-.12,h.hgt*1.02)),n),pole=(-1,.1,-.6),fingers=V((0,-.1,-1)).lerp(V((.10+.28*w,-.02,1)),n),palm=V((1,.15,0)).lerp(V((0,-1,0)),n));h.curl('R',lr(17,5,n),lr(10,4,n),5*n);h.expr({'smile':1});h.apply();shotcam(c,(.30-.06*t,-3.2+.10*t,1.42),(-.10,5,2.34),t,45,(0,0,1.5),.6,0,1)
    return up,D
FN=dict(A=A,B=B,C=C,D=D_,E=E,F=F,G=G,H=H,I=I,J=J,K=K,L1=L1,L2=L2,M=M,N=N,P=P,Q=Q,R=R,S=Ss,T=T_,U=U,V=Vv,W=W,X=X,Y=Y,Z1=Z1,Z2=Z2,Aa=Aa,Ab=Ab,Ac=Ac,Ad=Ad,Ae=Ae,Af=Af,Ag=Ag,Ah=Ah,Ai=Ai,Aj=Aj,Ak=Ak)
SPEED=1.0
CUTS=[('A',0,0),('B',1.95,0),('C',2.84,0),('D',5.2,0),('E',6.40,0),('F',7.50,0),('G',9.30,0),('H',10.70,0),('I',12.20,0),('J',14.35,0),('K',16.80,0),('L1',19.25,0),('L2',21.12,0),('M',22.60,0),('N',24.02,0),('P',26.08,0),('Q',27.15,0),('R',28.68,0),('S',30.10,0),('T',31.18,0),('U',32.76,0),('V',33.62,0),('W',35.40,0),('X',37.42,0),('Y',39.62,0),('Z1',41.16,0),('Z2',42.62,0),('Aa',43.80,0),('Ab',45.24,0),('Ac',47.65,0),('Ad',50.20,0),('Ae',52.02,0),('Af',52.98,0),('Ag',54.75,0),('Ah',56.76,0),('Ai',59.06,0),('Aj',61.40,0),('Ak',64.34,0)]
