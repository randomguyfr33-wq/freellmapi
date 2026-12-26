# "What if every bee disappeared tomorrow?"  Macro shots in millimetres, the rest in metres.
from plants import *
from plants import _nm
from scans import scan
import sets
TXT=MY
CAST['friend']={**CAST['friend'],'brow':'eyebrow009'}
CAST['farmer']=dict(male=1,age=55,muscle=.5,weight=.45,height=.45,race={'asian':1},skin='middleage_asian_male',eyes='darkbrown',brow='eyebrow001',outfit='male_casualsuit04',tex={'male_casualsuit04':'tee_olive.jpg'},shoes='shoes01',st=dict(style='crop',color=(.05,.045,.042),seed=6,scale=.7),d={**EY})
CAST['wo2']={**CAST['woman'],'skin':'young_asian_female','race':{'asian':1},'hair':('toigo_curled_under_bob',(.07,.05,.05)),'eyes':'darkbrown','tex':{'female_casualsuit01':'wtee_rose.jpg'}}
def art():
    if os.path.exists(MY+'be_tag2.png'): return
    A=np.asarray(Image.open(MY+'tee_red.jpg').convert('RGB')).astype(float);r=(A[...,0]>A[...,2]*1.6)&(A[...,0]>40);B=A.copy();B[r]=(A[...,0][r][:,None]/120)*np.array([92,96,58]);Image.fromarray(B.clip(0,255).astype('uint8')).save(MY+'tee_olive.jpg',quality=93)
    A=np.asarray(Image.open(MY+'wtee.jpg').convert('RGB')).astype(float);r=(A[...,0]>A[...,2]*1.5)&(A[...,0]>60);B=A.copy();B[r]=(A[...,0][r][:,None]/188)*np.array([168,78,84]);Image.fromarray(B.clip(0,255).astype('uint8')).save(MY+'wtee_rose.jpg',quality=93)
    for i,(a,b) in enumerate((('APPLES','$1'),('APPLES','$9'),('APPLES','$25'))):
        im=Image.new('RGB',(900,600),(246,240,222));d=ImageDraw.Draw(im);d.rectangle((0,0,900,150),fill=(30,96,58));d.text((450,78),a,font=ImageFont.truetype(DV,96),fill='white',anchor='mm');d.text((450,340),b,font=ImageFont.truetype(DV,250),fill=(196,30,26),anchor='mm');d.text((450,530),'EACH',font=ImageFont.truetype(DV,64),fill=(50,50,54),anchor='mm');im.save(MY+f'be_tag{i}.png')
art()
def mlight(k=1): area((-26,-22,34),(0,0,2),16,17000*k,(1,.88,.72));area((28,20,26),(0,0,2),16,15000*k,(.72,.86,1));area((4,-34,10),(0,0,2),12,2600*k,(1,.95,.9))
def bg(cols=((.04,.10,.02),(.30,.40,.10)),y=130,n=16,seed=1,r=(8,22),x=85,z=75,e=(.35,1.2)):
    rn=np.random.default_rng(seed)
    for i in range(n): c=V(cols[0]).lerp(V(cols[1]),rn.random());p=V((rn.uniform(-x,x),y+i*.1,rn.uniform(-z,z)));halo(rn.uniform(*r)*2.6,p,p+V((0,-1,0)),tuple(c),rn.uniform(*e)*.8,1.3)
def sunny(): world((.20,.32,.17),.75);sun((-.5,-.6,.7),2.4,(1,.93,.8))
def hover(b,D,p,t,rz=0,rx=-6,am=1,s=0): b.location=V(p)+V((.35*math.sin(t*5.1+s),.25*math.sin(t*4.3+s*2),.40*math.sin(t*6.7+s)))*am;b.rotation_euler=(rad(rx+2*math.sin(t*5+s)),rad(4*math.sin(t*4+s)),rad(rz+4*math.sin(t*3+s)));D['wings'].beat(t*151+s)
def A():  # a bee at work on a flower
    sunny();mlight();bg();f=daisy(R=17);f.rotation_euler=(rad(16),rad(-5),0);b,D=bee(1,1.2,pose='sit');b.location=(.6,2.2,7.2);b.rotation_euler=(rad(14),rad(-4),rad(14));D['wings'].still(48,14,0);c=cam((0,-40,14),(0,0,6),36,42,14);T_=1.75
    def up(t): D['head'].rotation_euler=(rad(-14+9*math.sin(t*9)),0,rad(5*math.sin(t*4)));D['wings'].still(48+3*math.sin(t*40),14,0);D['tongue'].hide_render=False;k=sm(t/T_);shotcam(c,(lr(-19,-14.5,k),lr(-25,-20.5,k),lr(17,14.5,k)),(.2,.4,lr(5.6,6.6,k)),t,46,b.location+V((0,-2.4,0)),10,0,1)
    return up,T_
def B():  # gone in a puff of pollen
    sunny();mlight();bg(seed=4);fl=[(daisy(R=16,seed=i,fine=.6 if i else 1,c1=q,c2=w),p) for i,(p,q,w) in enumerate((((-3,0,-10),(.92,.90,.86),(.86,.55,.62)),((15,22,-16),(.62,.22,.50),(.35,.06,.28)),((-22,30,-13),(.93,.60,.10),(.80,.30,.03))))]
    for (e,p),r in zip(fl,(0,14,-12)): e.location=p;e.rotation_euler=(rad(18),rad(r),0)
    S_=[(bee(1,.45),p,s,r) for p,s,r in(((2,-2,5),0,35),((-10,12,12),2,-50),((12,16,17),4,70),((-14,26,-1),1,20),((8,30,-3),3,-30))];pm=plain((.95,.62,.10),.8);me=bpy.data.meshes.new('p');bm=bmesh.new();bmesh.ops.create_icosphere(bm,subdivisions=1,radius=.17);bm.to_mesh(me);bm.free();me.materials.append(pm);rn=np.random.default_rng(2);P=[]
    for i in range(len(S_)):
        for j in range(110): o=link(bpy.data.objects.new('p',me));q=V(rn.normal(0,1,3));P.append((o,i,V((q.x*1.7,q.y*3.6,q.z*1.7)),V(rn.normal(0,1,3))*4+V((0,0,-2.5)),rn.uniform(.5,1.5)))
    c=cam((0,-40,14),(0,0,6),36,42,18);T_=2.05
    def up(t):
        for i,((b,D),p,s,r) in enumerate(S_): g=.50+.13*i;hover(b,D,p,t,r,s=s);b.scale=[max(1e-4,1-cl((t-g)/.14))]*3
        for o,i,a,v,s in P: u=t-.50-.13*i-.03;o.hide_render=u<=0 or u>1.3;o.location=V(S_[i][1])+a*(1+.4*max(0,u))+v*max(0,u)**.7;o.scale=[s*max(0,1-u/1.3)+1e-4]*3
        shotcam(c,(-6+2*t,-46+2*t,9),(0,4,1.5),t,46,(1,-3,4),12,0,2)
    return up,T_
def garden(el=36,az=130):
    land.daysky(el,az,.15,3.6,.55);land.far((.05,.09,.03),-.02);gm=land.grassmat((.05,.13,.02),(.16,.25,.06));rn=np.random.default_rng(1);land.blades(np.stack([rn.uniform(-3.4,3.4,26000),rn.uniform(-1.2,9,26000),np.zeros(26000)],1),.07,gm,.004);[land.tree((x,y,0),h,i,leaves=8000) for i,(x,y,h) in enumerate(((-3.6,8,5.5),(2.6,10,6.5),(6,7,5),(-7,12,7)))];hm=land.leafmat((.03,.09,.02),(.09,.18,.04));r=np.random.default_rng(3);land.leafmesh(np.stack([r.uniform(-9,9,16000),12+r.normal(0,.5,16000),r.uniform(0,1.7,16000)],1),r.normal(size=(16000,3)),.10,hm);wd=wood((.40,.36,.30),(.26,.23,.19),1,.7,'Z')
def flowersin(n=60,seed=5,x=3.2,y0=.8,y1=7):
    rn=np.random.default_rng(seed);S_=[];cs=[((.92,.90,.86),(.86,.70,.62)),((.62,.22,.50),(.35,.06,.28)),((.93,.60,.10),(.80,.30,.03)),((.75,.10,.07),(.4,.02,.02))]
    for i in range(n): e=daisy(R=22,seed=i%4,fine=0,c1=cs[i%4][0],c2=cs[i%4][1],stem=.9);e.scale=[.001*rn.uniform(.8,1.4)]*3;a=rn.uniform(y0,y1);e.location=(rn.uniform(-x,x),a,rn.uniform(.16,.30));e.rotation_euler=(rad(rn.uniform(10,50)),rad(rn.uniform(-20,20)),0);S_.append(e)
    return S_
def C():  # at first nobody notices: coffee in the garden
    garden();flowersin();h=make('guy');k=make('wo2');h.rig.location=(-.37,.10,-.42);k.rig.location=(.37,.12,-.42);[chair((x,.18,0),0,wood((.55,.52,.46),(.42,.39,.34),1,.6)) for x in(-.37,.37)];cyl(.30,.30,.02,plain((.5,.51,.5),.4),(0,-.30,.62));cyl(.02,.02,.6,plain((.3,.3,.3),.4),(0,-.30,.31));m=mug(plain((.10,.30,.38),.25,0,.8));area((-1.6,-2.0,2.2),(0,.1,1.0),1,60,(1,.92,.8));c=cam((0,-2,1.2),(0,.1,1),36,2,3);D=2.05
    def up(t):
        n=sm((t-.2)/.5);h.reset();sit(h);h.spine(3,0,-6);h.head(-2,0,-22);h.look(0,-6);rest(h,.2,-.30,.62);ml=V((-.10,-.24,.63)).lerp(V((-.24,-.20,.93)),n);m.location=ml;m.rotation_euler=(0,0,rad(200));hold(h,'L',ml+V((.05,.075,.05)),pole=(1,.4,-.6),fingers=(-.45,-.85,.0),palm=(-.85,0,-.1));h.curl('L',40,18);h.expr({'smile':.8},eye_closure=blink(t,.9));e=(math.sin(t*14)+1)/2;k.reset();sit(k);k.spine(3,0,6);k.head(-1+2*math.sin(t*4),0,20);k.look(0,6);rest(k,.2,-.30,.62);k.expr({'smile':.9},mouth_open=.16*e,eye_closure=blink(t,.5));h.apply();k.apply();shotcam(c,(.08-.06*t,-2.5+.08*t,1.22),(0,.1,.92),t,54,face_at(h),.7,0,3)
    return up,D
def D_():  # a quieter summer: she listens
    garden();flowersin(seed=8);h=make('woman');h.rig.location=(0,0,0);area((-1.4,-1.8,2.2),(0,0,1.4),1,60,(1,.92,.8));c=cam((0,-2,1.5),(0,0,1.4),36,1.5,2.0);D=1.9
    def up(t):
        n=sm((t-.15)/.4);h.reset();h.stand();h.head(-2,-9*n,lr(-6,24,n));h.look(0,lr(6,-14,sm((t-.8)/.3))*n);q=h.fk('wrist.R')[1];f=V(face_at(h));h.arm('R',V(q).lerp(f+V((-.135,.03,-.07)),n),pole=(-1,.1,-.7),fingers=V((0,-.1,-1)).lerp(V((-.05,-.25,1)),n),palm=V((1,0,0)).lerp(V((.35,-.9,.1)),n));h.curl('R',lr(16,14,n),10);h.expr({'confused':.55*n,'calm':1},eyebrows_up=.4*n,eye_closure=blink(t,1.2));h.apply();f=face_at(h);shotcam(c,(.16-.05*t,-1.40+.05*t,1.55),(0,0,1.42),t,42,f,.7,0,4)
    return up,D
def E():  # the secret job: dusted in pollen, face to face
    sunny();mlight();bg(seed=6);f=daisy(R=17,c1=(.95,.78,.12),c2=(.90,.45,.04));f.location=(0,3,-3.6);f.rotation_euler=(rad(22),0,0);b,D=bee(1,1.4,pose='sit');b.location=(0,1.0,3.6);b.rotation_euler=(rad(6),0,rad(-18));D['wings'].still(50,18,0);c=cam((0,-40,14),(0,0,6),36,42,16);T_=2.4
    def up(t): D['head'].rotation_euler=(rad(-4+5*math.sin(t*7)),rad(12*sm((t-.8)/.2)*(1-sm((t-1.5)/.2))),rad(12*math.sin(t*2.4)));D['wings'].still(50+4*math.sin(t*37),18,0);k=sm(t/T_);shotcam(c,(lr(7,3,k),lr(-24,-14.5,k),lr(7,5.4,k)),(.4,-1.0,lr(3.2,3.6,k)),t,42,b.location+V((0,-3.2,0)),8,0,5)
    return up,T_
def F():  # from flower to flower
    sunny();mlight();bg(seed=7,x=140);q=[((-34,6,-9),(.62,.22,.50),(.35,.06,.28)),((30,4,-7),(.92,.90,.86),(.86,.55,.62)),((-4,34,-14),(.93,.60,.10),(.80,.30,.03)),((62,26,-10),(.75,.10,.07),(.4,.02,.02))]
    for i,(p,a,b_) in enumerate(q): e=daisy(R=17,seed=i,c1=a,c2=b_,fine=1 if i<2 else .4);e.location=p;e.rotation_euler=(rad(18),rad(-10+7*i),0)
    b,D=bee(1,1.1);c=cam((0,-40,14),(0,0,6),36,42,16);T_=2.6;pm=plain((.95,.62,.10),.8);rn=np.random.default_rng(4);G=[(ball(.16,pm),rn.uniform(0,1),V(rn.normal(0,1,3))) for i in range(50)]
    def pos(t): k=sm(t/2.3);return V((lr(-31,27,k),lr(3,-1,k),lr(1.5,2.5,k)+13*math.sin(math.pi*k)))
    def up(t):
        p=pos(t);b.location=p+V((.4*math.sin(t*9),0,.4*math.sin(t*11)));v=pos(t+.05)-pos(t-.05);b.rotation_euler=(rad(-10),rad(lr(10,-6,sm(t/2.3))),rad(78));D['wings'].beat(t*151)
        for o,s,d in G: u=(t-s*2.2);o.hide_render=not 0<u<.9;o.location=pos(max(0,s*2.2))+d*1.4+V((0,0,-7*max(0,u)**1.4))
        shotcam(c,(p.x*.80,-46,p.z*.5+7),(p.x*.86+2,0,p.z*.62+.5),t,46,p,8,0,6)
    return up,T_
def branch(pts,r0,r1,mat): return limb(pts,[lr(r0,r1,i/(len(pts)-1)) for i in range(len(pts))],mat)
@once
def bark(): return land.ground((.10,.075,.055),(.045,.032,.025),30,.012,.9)
def bough(seed=1,n=33,pink=.6,L_=.42):  # flowering twig, metres
    rn=np.random.default_rng(seed);bk=bark();P=[V((-L_*.6,.02,-.05)),V((-L_*.2,0,.0)),V((L_*.2,.01,.015)),V((L_*.6,-.01,.06))];o=[branch(P,.007,.0035,bk)];S_=[blossom(13,i,pink) for i in range(3)];sh=[share(s) for s in S_];[setattr(q,'hide_render',True) for s in S_ for q in s.children];F=[];lm=land.leafmat((.05,.14,.02),(.14,.26,.06))
    for i in range(n):
        u=(i//3)/(n/3)*2.8+rn.uniform(0,.12);j=min(2,int(u));p=P[j].lerp(P[j+1],u-j);a=rn.uniform(-.7,2.6);d=V((rn.normal(0,.35),-math.sin(a)*.8-.25,math.cos(a)*.5+.45)).normalized();l=rn.uniform(.02,.045);e=copy(sh[i%3],p+d*(l+.013),sc=.00145*rn.uniform(.85,1.12));e.rotation_euler=d.to_track_quat('Z','Y').to_euler();o.append(limb([p,p+d*l*.6+V((0,0,.002)),p+d*l],[.0018,.0012,.0010],bk));F.append((e,p,d))
    pp=[];dd=[]
    for i in range(34): u=rn.uniform(0,2.9);j=min(2,int(u));p=P[j].lerp(P[j+1],u-j);d=rn.normal(0,1,3)+[0,-.2,.5];pp.append(np.array(p)+d*.006);dd.append(d)
    o.append(land.leafmesh(np.array(pp),np.array(dd),.026,lm,1,.55));return o,F
def orchard_bg():
    land.daysky(30,140,.16,3.2,.5);rn=np.random.default_rng(3);w=land.leafmat((.75,.68,.70),(.92,.88,.88));land.leafmesh(np.stack([rn.uniform(-3,3,9000),rn.uniform(2.2,5,9000),rn.normal(.25,.55,9000)],1),rn.normal(size=(9000,3)),.05,w,2,.8);g=land.leafmat();land.leafmesh(np.stack([rn.uniform(-3,3,5000),rn.uniform(2.2,5,5000),rn.normal(.1,.6,5000)],1),rn.normal(size=(5000,3)),.05,g,3);land.far((.07,.12,.04),-1.5)
def G():  # blossom with nobody visiting
    orchard_bg();o,F=bough();area((-.4,-.5,.5),(0,0,.03),.3,7,(1,.92,.82));c=cam((0,-.5,.1),(0,0,.03),36,.5,3.2);D=1.85
    def up(t): shotcam(c,(.10-.07*t,-.50+.03*t,.12),(.01,0,.035),t,36,(0,-.03,.04),.2,0,7)
    return up,D
def H():  # no visit, no fruit: the petals fall
    orchard_bg();o,F=bough(3,30);area((-.4,-.5,.5),(0,0,.03),.3,7,(1,.92,.82));c=cam((0,-.5,.1),(0,0,.03),36,.5,3.2);D=1.95;pm=petalmat((.93,.90,.90),(.90,.70,.74),13);w=[m.node_tree.nodes['wilt'] for m in bpy.data.materials if m.name.startswith('pet')]
    pt=petals(1,13,pm,.5,1,2,1.2,.1,.86);pt.hide_render=True;rn=np.random.default_rng(6);P=[(link(bpy.data.objects.new('p',pt.data)),F[int(rn.integers(len(F)))],rn.uniform(.05,1.2),V(rn.normal(0,1,3)),rn.uniform(0,6.28,3)) for i in range(70)]
    def up(t):
        for x in w: x.outputs[0].default_value=.85*sm((t-.15)/1.3)
        for i,(e,p,d) in enumerate(F): k=sm((t-.1-.05*(i%5))/1.0);e.scale=[.00145*(1-.42*k)]*3
        for o_,(e,p,d),g,v,r in P: u=t-g;o_.hide_render=u<0;u=max(0,u);o_.location=p+d*.035+V((v.x*.03*u+.02*math.sin(u*5+r[0]),v.y*.03*u,-.10*u-.10*u*u));o_.rotation_euler=(r[0]+u*3,r[1]+u*2.2,r[2]);o_.scale=[.0012]*3
        shotcam(c,(-.08+.05*t,-.50+.02*t,.11),(.0,0,.02),t,38,(0,-.03,.03),.2,0,8)
    return up,D
def crate(loc,w=.36,d=.28,h=.13,rz=0,wd=None,tilt=0):
    wd=wd or wood((.42,.27,.14),(.28,.16,.08),2,.6);P=[box(w,d,.008,wd,(0,0,.004)),box(.014,d,h,wd,(-w/2,0,h/2)),box(.014,d,h,wd,(w/2,0,h/2))]+[box(w,.010,h*.42,wd,(0,s*d/2,z)) for s in(-1,1) for z in(h*.24,h*.76)];return par(P,empty(loc,(tilt,0,rz)))
def pile(src,n,w,d,R,z0,seed,sc=1,up_=.35):  # fruit dropped into a crate until it lies still
    rn=np.random.default_rng(seed);S_=share(src);[setattr(q,'hide_render',True) for q in src.children]
    if n>100:
        L_=[];tries=0
        while len(L_)<n and tries<9000:
            tries+=1;x,y=rn.uniform(-w/2+R,w/2-R),rn.uniform(-d/2+R,d/2-R);z=0
            for a,b,c_ in L_: q=(2*R*.97)**2-(x-a)**2-(y-b)**2;z=max(z,c_+math.sqrt(q)) if q>0 else z
            if z<up_*(1+len(L_)/n): L_.append((x,y,z))
        return [copy(S_,(x,y,z0+z),(rn.uniform(-35,35),rn.uniform(-35,35),rn.uniform(0,360)),sc) for x,y,z in L_]
    S=bpy.context.scene;bpy.ops.rigidbody.world_add();rw=S.rigidbody_world;rw.point_cache.frame_end=110;rw.substeps_per_frame=12;k=10.;tmp=[]   # ten times real size: steadier
    def rb(o,ty,sh,m=1): bpy.context.view_layer.objects.active=o;bpy.ops.object.select_all(action='DESELECT');o.select_set(True);bpy.ops.rigidbody.object_add(type=ty);o.rigid_body.collision_shape=sh;o.rigid_body.friction=.6;o.rigid_body.restitution=.05;o.rigid_body.mass=m;o.rigid_body.linear_damping=.25;o.rigid_body.angular_damping=.5;o.hide_render=True;tmp.append(o)
    for a,b,c_,p in((w,d,.1,(0,0,-.05)),(.1,d*3,3,(-w/2-.05,0,1.5)),(.1,d*3,3,(w/2+.05,0,1.5)),(w*3,.1,3,(0,-d/2-.05,1.5)),(w*3,.1,3,(0,d/2+.05,1.5))): rb(box(a*k if a!=.1 else .1*k,b*k if b!=.1 else .1*k,c_*(k if c_==.1 else 1),None,tuple(q*k if i<2 or c_==.1 else q for i,q in enumerate(p)),bev=0),'PASSIVE','BOX')
    B_=[]
    for i in range(n): me=bpy.data.meshes.new('s');bm=bmesh.new();bmesh.ops.create_icosphere(bm,subdivisions=2,radius=R*.985*k);bm.to_mesh(me);bm.free();o=link(bpy.data.objects.new('s',me));o.location=(rn.uniform(-w/2+R,w/2-R)*k,rn.uniform(-d/2+R,d/2-R)*k,(R+.02+.9*R*i)*k);o.rotation_euler=rn.uniform(0,6.28,3);rb(o,'ACTIVE','SPHERE');B_.append(o)
    for f in range(1,111): S.frame_set(f)
    dg=bpy.context.evaluated_depsgraph_get();M=[o.evaluated_get(dg).matrix_world.copy() for o in B_];bpy.ops.rigidbody.world_remove();[bpy.data.objects.remove(o) for o in tmp];S.frame_set(1);R_=[]
    for m in M:
        t=m.to_translation()/k
        if abs(t.x)>w/2 or abs(t.y)>d/2 or t.z>.6: continue
        q=m.to_quaternion();up=q@V((0,0,1));q=q if up.z>-.2 else q@Quaternion((1,0,0),math.pi);e=copy(S_,(0,0,0),(0,0,0),sc);e.rotation_euler=q.to_euler();e.location=t+V((0,0,z0))-(q@V((0,0,R*.93)));R_.append(e)
    return R_
def I1():  # three of four crates light up
    world((.35,.42,.5),.12);box(4,3,.05,wood((.16,.085,.04),(.08,.04,.02),1,.4),(0,0,-.025));Q=[(-.215,.18),(.215,.18),(-.215,-.18),(.215,-.18)];X=[]
    for i,(x,y) in enumerate(Q):
        crate((x,y,0),.38,.31,.11)
        F=pile(apple(),15,.36,.29,.041,.01,1,1,.10) if i==0 else pile(melon(.062),6,.36,.29,.062,.01,2,1,.05) if i==1 else pile(almond(.030),420,.36,.29,.0095,.012,3,1,.05) if i==2 else []
        if i==3: me=[wheat(.42,j) for j in range(4)];rn=np.random.default_rng(1);[setattr(link(bpy.data.objects.new('w',me[j%4])),'matrix_world',Matrix.Translation((x-.17+.002*(j%9)+rn.uniform(0,.05),y+rn.uniform(-.12,.12),.02+rn.uniform(0,.08)))@Euler((rn.normal(0,.12),math.pi/2+rn.normal(0,.10),rn.normal(0,.12))).to_matrix().to_4x4()) for j in range(110)]
        l=area((x,y-.12,.95),(x,y,.05),.16,0,(1,.88,.66),70);X.append(l);
        for o in F: o.location=V(o.location)+V((x,y,0))
    area((-1.4,-1.2,1.8),(0,0,0),.8,14,(.7,.82,1));B_=[bee(.0032,.5) for _ in range(3)];c=cam((0,-1,1.3),(0,0,0),40,1.5,5);D=3.05
    def up(t):
        for i,l in enumerate(X): l.data.energy=(2.6*sm((t-.15-.28*i)/.14)) if i<3 else .35*(1-sm((t-1.2)/.3))
        for i,(b,D_) in enumerate(B_): k=sm((t-.1-.28*i)/.4);x,y=Q[i];b.location=V((x+.35,y+.2,.75)).lerp(V((x+.03,y-.03,.215+.03*(i==1))),k)+V((.02*math.sin(t*3+i*2),.02*math.cos(t*2.6+i),.012*math.sin(t*6+i)));b.rotation_euler=(rad(-6),0,rad(40*math.sin(t*1.5+i*2)));D_['wings'].beat(t*151+i)
        shotcam(c,(.10-.06*t,-.95+.03*t,1.42),(0,-.045,.0),t,45,(0,-.05,.1),.5,0,9)
    return up,D
def I2():  # help from pollinators
    sunny();mlight();bg(((.10,.14,.02),(.55,.42,.06)),seed=9);f=daisy(R=19,seed=2,c1=(.94,.55,.05),c2=(.88,.30,.02),eye=((.20,.10,.03),(.75,.45,.05)));f.rotation_euler=(rad(24),rad(4),0);b,D=bee(1,1.2,big=1,c=(.70,.42,.05),band=(.55,.30,.03));bf=[];c=cam((0,-40,14),(0,0,6),36,42,16);T_=1.75
    def up(t): k=sm(t/.8);hover(b,D,V((9,-6,17)).lerp(V((1.5,2.0,8.2)),k),t,lr(60,18,k),6,1-.6*k);shotcam(c,(-14+2*t,-28,14-1*t),(1.0,0,5.5),t,46,b.location+V((0,-2,0)),9,0,10)
    return up,T_
def shop(empty_=0,seed=1):  # fruit stand
    world((.42,.46,.5),.20);wall(6,3,paint((.16,.22,.18)),(0,1.1,0),0);floor(6,6,plain((.30,.30,.29),.3,0,.2));wd=wood((.34,.21,.11),(.20,.115,.055),1,.5);FR=[]
    for r,(z,y) in enumerate(((.42,-.05),(.86,.28),(1.30,.61))):
        box(2.5,.40,.03,wd,(0,y,z),(14,0,0));box(2.5,.03,.09,wd,(0,y-.20,z-.02),(14,0,0))
        for i in range(5):
            x=(i-2)*.46;k=(i+r*2)%4;e=empty((x,y,z+.02),(14,0,0));cr=crate((0,0,0),.42,.34,.10,wd=wood((.42,.27,.14),(.28,.16,.08),2,.6));cr.parent=e;S_=pile([apple,lambda:pear(.030),lambda:melon(.060),lambda:apple((.30,.42,.06),(.46,.52,.12))][k](),(15,16,6,15)[k],.40,.32,(.041,.037,.062,.041)[k],.012,seed+r*7+i,1,(.10,.10,.05,.10)[k])
            for f in S_: f.parent=e
            FR.append(S_)
    for x in(-1.27,1.27): box(.05,1.0,1.75,wd,(x,.3,.87))
    [cyl(.13,.04,.12,plain((.04,.05,.045),.4),(x,-.35,2.15)) for x in(-.7,.7)];[area((x,-.45,2.08),(x,.25,.8),.18,30,(1,.86,.66),120) for x in(-.7,.7)];area((0,-2.2,2.4),(0,.2,.9),1.2,46,(1,.94,.86));return FR
def hide(e,h): [setattr(q,'hide_render',h) for q in e.children]
def J():  # the fruit shelf starts to empty
    FR=shop();al=[f for S_ in FR for f in S_];rn=np.random.default_rng(4);od=rn.permutation(len(al));h=make('friend');h.rig.location=(.0,-.95,0);h.rig.rotation_euler=(0,0,rad(180));c=cam((0,-3,1.4),(0,0,.9),40,2.6,4);D=2.45
    def up(t):
        n=int(len(al)*.86*cl((t-.35)/1.6)**1.1)
        for i,j in enumerate(od): hide(al[j],i<n)
        s=sm((t-1.0)/.3);h.reset();h.stand();h.head(4,0,lr(-14,16,sm((t-.2)/1.6)));q=h.fk('wrist.R')[1];h.arm('R',V(q).lerp(V((-.115,.115,h.hgt-.135+.010*math.sin(t*20))),s),pole=(-1,.1,.1),fingers=V((0,-.1,-1)).lerp(V((.62,.05,.78)),s),palm=V((1,0,0)).lerp(V((.35,-.9,-.1)),s));h.curl('R',16,10);h.apply();shotcam(c,(.55-.10*t,-3.1+.12*t,1.62),(.05,.1,1.0),t,48,(0,.1,1.0),.7,0,11)
    return up,D
def K_(k):  # apples, melons, almonds: each disappears
    world((.30,.34,.4),.16);box(3,2,.05,wood((.22,.12,.06),(.12,.06,.03),1,.35),(0,.2,-.025));wall(5,2.7,paint((.10,.15,.13)),(0,1.5,-.5),0);area((-.6,-.7,.9),(0,0,.08),.4,15,(1,.88,.70));area((.8,.5,.7),(0,0,.08),.35,13,(.55,.76,1));crate((0,0,0),.40,.30,.10);S_=pile(apple(),17,.38,.28,.041,.01,3,1,.10) if k==0 else pile(melon(.068),6,.38,.28,.068,.01,2,1,.07) if k==1 else pile(almond(.030),520,.38,.28,.0095,.012,3,1,.06);S_.sort(key=lambda e:-e.location.z);c=cam((0,-.6,.4),(0,0,.08),36,.7,3.2);D=(.75,.90,.85)[k]
    def up(t):
        n=int(len(S_)*cl((t-.18)/(D-.30)))
        for i,e in enumerate(S_): hide(e,i<n)
        shotcam(c,(lr(.16,.08,t/D)*(-1)**k,-.66+.05*t,.42),(0,0,.065),t,40,(0,-.05,.10),.25,2*(-1)**k,12+k)
    return up,D
def K1(): return K_(0)
def K2(): return K_(1)
def K3(): return K_(2)
def petal_(e,k):  # smaller petals: every leaf shrinks towards its root
    o=[q for q in e.children if q.type=='MESH'][-1];v=np.empty(len(o.data.vertices)*3,np.float32);o.data.vertices.foreach_get('co',v);v=v.reshape(-1,4,3);v=v[:,:1]+(v-v[:,:1])*k;o.data.vertices.foreach_set('co',v.ravel());o.data.update()
def L1():  # farmers up in the pear trees
    land.daysky(28,130,.15,3.4,.5);land.grid(-30,30,-4,60,80,120,lambda X,Y:.25*land.pnoise(X*.12,Y*.12)-.03*Y,land.ground((.10,.12,.05),(.20,.15,.08),2,.05));w=land.leafmat((.78,.72,.73),(.93,.90,.90));g=land.leafmat((.06,.14,.03),(.14,.24,.06))
    for i,(x,y,h) in enumerate(((1.28,.80,3.0),(-2.4,4.5,3.3),(1.8,6.5,3.4),(-1.0,9.5,3.3),(4.4,10,3.5),(-5,9,3.4),(1.6,14,3.6),(-3,15,3.6))): petal_(land.tree((x,y,-.03*y),h,i+2,mat=w,leaves=26000 if i<1 else 9000,crown=.4),.40 if i<1 else .6);petal_(land.tree((x,y,-.03*y),h,i+2,mat=g,leaves=4000),.6)
    h=make('farmer');lz=.78;wd=wood((.45,.33,.20),(.30,.21,.12),2,.7,'Z');L_=empty((0,.16,0),(-8,0,0));par([box(.05,.06,2.4,wd,(s*.23,0,1.2)) for s in(-1,1)]+[box(.44,.05,.035,wd,(0,0,.27+.28*i)) for i in range(8)],L_);h.rig.location=(0,-.02,lz);st=cyl(.007,.007,.62,wood((.5,.38,.2),(.4,.28,.14),3,.5,'Z'),(0,0,0));tip=ball(.016,plain((.85,.75,.5),.9),(0,0,0),(1,1,1.7));area((-1.8,-2.2,2.8),(0,0,2.0),1.2,90,(1,.92,.8));c=cam((0,-3,1.8),(0,0,1.8),40,2.6,3.6);D=2.65
    def up(t):
        w=math.sin(t*7);h.reset();h.stand();h.spine(-2,0,-10);h.head(-10,0,-16);h.look(-4,-4);hp=V((-.34,-.22,1.48+.02*w));hold(h,'R',V((-.32,-.20,1.45+lz-.0+.02*w)),pole=(-1,.3,-.5),fingers=(-.35,-.35,.85),palm=(.3,-.8,-.2));h.curl('R',62,36);a=V((-.32,-.26,1.52+lz+.02*w));d=V((-.50+.05*w,.30,.80)).normalized()
        d=V((.55+.05*w,.30,.78)).normalized();st.location=a+d*.18;st.rotation_euler=d.to_track_quat('Z','Y').to_euler();tip.location=a+d*.50;tip.rotation_euler=st.rotation_euler;hold(h,'L',V((.29,-.03,.93+lz)),pole=(.6,1,-.3),fingers=(-.05,-.2,-1),palm=(-1,.1,0));h.curl('L',22,14);h.expr({'calm':1},eyebrows_up=.2,eye_closure=blink(t,1.2));h.apply();shotcam(c,(-.75+.12*t,-2.15+.08*t,1.95),(.10,.1,2.12),t,52,face_at(h),.8,0,15)
    return up,D
def L2():  # by hand, with a little brush
    orchard_bg();o,F=bough(5,27,.15);h=make('farmer');h.rig.location=(-.42,.30,-1.36);h.rig.rotation_euler=(0,0,rad(38));br=par([cyl(.0032,.0045,.17,wood((.55,.34,.14),(.4,.22,.08),3,.4,'Z'),(0,0,.115)),cyl(.0048,.0040,.026,plain((.75,.62,.3),.25,1),(0,0,.022)),lathe([(0,-.024),(.0022,-.018),(.0050,-.004),(.0046,.010),(0,.012)],plain((.75,.62,.42),.9))],empty());area((-.4,-.5,.5),(0,0,.03),.3,8,(1,.92,.82));c=cam((0,-.5,.1),(0,0,.03),36,.5,3.4);D=3.05;pm=plain((.95,.65,.12),.8);rn=np.random.default_rng(3);G=[(ball(.0007,pm),rn.uniform(0,2.6),V(rn.normal(0,1,3))) for _ in range(60)]
    T=max(F,key=lambda f:-f[0].location.y-abs(f[0].location.x)*1.0)[0].location.copy()
    def up(t):
        w=math.sin(t*13);u=math.sin(t*2.1);tp=T+V((.004*w,-.010,.006+.003*math.cos(t*13)));d=V((-.42+.05*w,-.62,.52)).normalized();br.location=tp+d*.024;br.rotation_euler=d.to_track_quat('Z','Y').to_euler();gp=tp+d*.125;h.reset();h.stand();h.spine(6,0,0);h.head(10,0,0);h.look(6,0);hold(h,'R',gp+V((-.085,.045,-.015)),pole=(-1,.4,-.6),fingers=(.86,-.42,.12),palm=(.15,.35,-.9));h.curl('R',46,34);h.expr({'calm':1});h.apply()
        for o_,s,v in G: q=t-s;o_.hide_render=not 0<q<.8;o_.location=tp+v*.004+V((0,0,-.05*max(0,q)**1.5))
        shotcam(c,(.09-.04*t,-.47+.02*t,.11),(-.045,0,.050),t,38,T,.2,0,16)
    return up,D
def M1():  # the price tag
    world((.35,.38,.42),.18);box(3,2,.05,wood((.22,.12,.06),(.12,.06,.03),1,.35),(0,.2,-.025));wall(5,2.7,paint((.10,.15,.13)),(0,1.5,-.5),0);a=apple(R=.052);a.location=(-.055,.02,0);T_=[pic(.15,.10,MY+f'be_tag{i}.png',(.075,-.055,.062),(82,0,-6)) for i in range(3)];box(.156,.004,.106,plain((.7,.68,.62),.6),(.0755,-.051,.062),(-8,0,-6));area((-.4,-.5,.6),(0,0,.05),.3,8,(1,.88,.72));area((.5,.3,.5),(0,0,.05),.25,7,(.6,.8,1));c=cam((0,-.5,.2),(0,0,.06),36,.5,4);D=1.65
    def up(t):
        i=0 if t<.45 else 1 if t<.85 else 2
        for j,o in enumerate(T_): o.hide_render=j!=i
        k=t/D;j_=.004*math.sin(t*60)*max(0,1-min(abs(t-.45),abs(t-.85))/.12);shotcam(c,(.06-.03*k,lr(-.66,-.57,k),.17),(.035+j_,0,.060),t,37,(.05,-.05,.06),.2,0,17)
    return up,D
def M2():  # she cannot believe it
    shop();h=make('wo2');h.rig.location=(0,-1.35,0);a=apple();area((-1.1,-2.9,2.1),(0,-1.4,1.4),.7,34,(1,.92,.82));c=cam((0,-3,1.4),(0,-1.3,1.4),40,1.5,2.0);D=1.1
    def up(t):
        n=sm((t-.05)/.2);h.reset();h.stand();h.head(6,0,8);h.look(8,0);p=V((-.12,-1.70,1.24));hold(h,'R',p+V((-.02,.085,-.045)),pole=(-1,.4,-.7),fingers=(.25,-.9,.15),palm=(.1,.1,1));h.curl('R',26,16);a.location=p+V((-.005,-.005,-.025));h.expr({'shock':1.0*n});h.apply();f=face_at(h);shotcam(c,(.12-.04*t,-2.75+.1*t,1.50),(-.01,-1.4,1.40),t,42,f,.8,0,18)
    return up,D
def N():  # starve? probably not
    sets.kitchen();table((0,-.05,0),1.25,.75,.76,wood((.30,.17,.09),(.17,.085,.04),1,.32));h=make('guy');h.rig.location=(0,.62,-.42);[box(.035,.035,.48,wood(),(x,.86,.72)) for x in(-.17,.17)];pl=lathe([(0,0),(.07,0),(.125,.014),(.122,.018),(.07,.006),(0,.006)],plain((.62,.62,.6),.2,0,.8),(0,-.02,.76),64);ld=par([box(.30,.12,.09,land.ground((.42,.20,.07),(.56,.32,.13),25,.004,.7),(0,0,.052),bev=.042,seg=6)]+[box(.012,.085,.004,plain((.62,.42,.20),.9),((i-1.5)*.06,0,.0965),(0,0,24),bev=.0015) for i in range(4)],empty((0,-.02,.766)));bs=land.bake;area((.5,1.45,1.9),(0,.3,1.1),1.1,55,(.85,.93,1));area((-1.6,-1.0,1.9),(0,.5,1.1),1.0,40,(1,.90,.78));c=cam((0,-1.4,1.3),(0,.5,1.2),30,1.5,2.4);D=2.65
    def up(t):
        n=sm((t-1.5)/.22);hide(ld,t<1.5);ld.scale=[max(.02,.82*n+.10*math.sin(math.pi*n))]*3;h.reset();sit(h);h.spine(lr(12,3,n),0,0);h.head(lr(14,-2,n),0,2*math.sin(t*3));h.look(lr(10,3,n),0)
        for sd,s in(('L',1),('R',-1)): hold(h,sd,(s*.25,.06,.80),pole=(s,.5,-.5),fingers=(-s*.35,-.95,0),palm=(0,0,-1));h.curl(sd,14,8)
        h.expr({'sad':.9*(1-n),'grin':.85*n},eyebrows_up=.4*n,eye_closure=blink(t,.7,2.2));h.apply();shotcam(c,(.16-.05*t,-1.30+.05*t,1.36),(0,.35,1.02),t,42,face_at(h),.7,0,19)
    return up,D
def O1():  # wheat
    land.daysky(14,150,.14,3.6,.5,col=(1,.78,.5));land.far((.30,.20,.07),0);S_=[wheat(.85,i) for i in range(6)];rn=np.random.default_rng(1);W=[]
    for i in range(5200): y=.35+18*rn.random()**1.8;x=rn.uniform(-1,1)*(.5+y*.42);o=link(bpy.data.objects.new('w',S_[i%6]));o.location=(x,y,0);r=rn.uniform(-.8,.8);o.rotation_euler=(0,0,r);o.scale=(1,1,rn.uniform(.88,1.12));W.append((o,x,y,r))
    area((-1,-1,1.6),(0,1,.8),.8,14,(1,.85,.62));c=cam((0,-.5,1),(0,2,.8),40,1,3.5);D=.85;W=W[:2600]
    def up(t):
        for o,x,y,r in W: a=.10*math.sin(t*3.2+x*1.3+y*.9);o.rotation_euler=(a*.6,a,r)
        shotcam(c,(.05-.10*t,-.32+.12*t,.98),(0,2.2,.72),t,46,(0,.75,.8),.6,0,20)
    return up,D
def O2():  # rice
    world((.32,.38,.44),.16);box(3,2,.05,wood((.22,.12,.06),(.12,.06,.03),1,.35),(0,.2,-.025));wall(5,2.7,paint((.10,.15,.16)),(0,1.5,-.5),0);lathe([(0,0),(.045,0),(.048,.008),(.085,.05),(.098,.082),(.095,.084),(.082,.052),(0,.012)],plain((.08,.20,.26),.2,0,1),n=64);g=ricegrain();g.hide_render=True;rn=np.random.default_rng(2);G=[]
    for i in range(2600): a=rn.uniform(0,6.28);r=.090*math.sqrt(rn.random());z=.074+.040*(1-(r/.092)**2)+rn.uniform(-.002,.002);o=link(bpy.data.objects.new('g',g.data));o.location=(r*math.cos(a),r*math.sin(a),z);o.rotation_euler=(math.pi/2+rn.normal(0,.4),rn.normal(0,.4),rn.uniform(0,6.28))
    lathe([(0,.055),(.086,.066),(.070,.092),(.040,.106),(0,.111)],plain((.72,.70,.64),.7));F_=[]
    for i in range(110): o=link(bpy.data.objects.new('g',g.data));F_.append((o,rn.uniform(0,.8),rn.normal(0,.010,2),rn.uniform(0,6.28,3)))
    area((-.4,-.5,.6),(0,0,.08),.3,9,(1,.88,.72));area((.5,.4,.5),(0,0,.08),.25,9,(.6,.8,1));c=cam((0,-.5,.2),(0,0,.06),36,.5,4);D=.75
    def up(t):
        for o,s,q,r in F_: u=((t+s)%.8);z=.42-2.4*u*u;o.location=(q[0],q[1],max(.110,z));o.rotation_euler=(r[0]+u*9,r[1]+u*7,r[2])
        shotcam(c,(-.10+.05*t,-.42,.26),(0,0,.085),t,42,(0,-.04,.10),.2,0,21)
    return up,D
def O3():  # corn
    world((.32,.38,.44),.16);box(3,2,.05,wood((.22,.12,.06),(.12,.06,.03),1,.35),(0,.2,-.025));wall(5,2.7,paint((.15,.13,.08)),(0,1.5,-.5),0);[setattr(e:=cob(.19),'location',p) or setattr(e,'rotation_euler',r) for p,r in(((-.10,-.03,.034),(0,rad(90),rad(18))),((-.09,.05,.034),(0,rad(90),rad(-10))),((-.105,.01,.082),(0,rad(88),rad(4))))];area((-.4,-.5,.6),(0,0,.05),.3,9,(1,.88,.72));area((.5,.4,.5),(0,0,.05),.25,9,(.6,.8,1));c=cam((0,-.5,.2),(0,0,.06),36,.5,4);D=1.75
    def up(t): shotcam(c,(.17-.05*t,-.40+.02*t,.22),(.005,0,.045),t,37,(.02,-.03,.05),.2,-3+2*t,22)
    return up,D
def P1():  # wild plants suffer
    land.daysky(22,150,.13,2.8,.75);land.far((.17,.16,.07),0);[land.tree((x,y,0),h_,i,leaves=2600) for i,(x,y,h_) in enumerate(((-9,24,5),(-5.5,20,4),(-2,27,5.5),(1.5,22,4),(4.5,26,5.5),(8,21,4.5),(-13,28,6),(12,28,6)))];gm=land.grassmat((.07,.10,.025),(.22,.19,.07));rn=np.random.default_rng(1);land.blades(np.stack([rn.uniform(-2.4,2.4,15000),rn.uniform(.1,7,15000),np.zeros(15000)],1),.16,gm,.004);F=flowersin(150,3,1.6,.25,5.0);[setattr(e,'scale',e.scale*1.6) for e in F];w=[m.node_tree.nodes['wilt'] for m in bpy.data.materials if m.name.startswith('pet')];R0=[(e.rotation_euler.copy(),e.scale.copy(),e.location.copy()) for e in F];area((-1,-1,1.4),(0,.8,.2),.8,14,(1,.9,.75));c=cam((0,-.5,.5),(0,1,.2),40,1,3.2);D=2.25
    def up(t):
        k=sm((t-.3)/1.4)
        for x in w: x.outputs[0].default_value=.95*k
        for i,(e,(r,s,l)) in enumerate(zip(F,R0)): q=sm((t-.3-.01*(i%30))/1.2);e.rotation_euler=(r.x+q*1.1,r.y+q*.4*(-1)**i,r.z);e.scale=V(s)*(1-.35*q);e.location=V(l)+V((0,-.02*q,-.07*q))
        shotcam(c,(.12-.06*t,-.42+.10*t,.50),(0,1.0,.20),t,46,(0,.6,.24),.5,0,23)
    return up,D
def P2():  # and the birds
    land.daysky(16,150,.12,2.4,.8);land.far((.20,.19,.10),-.7);e,ms=scan('bunting',.18);rn=np.random.default_rng(3);bk=bark();bt=plain((.30,.02,.015),.4,0,.4)
    for i in range(9):
        a=rn.uniform(-.5,.5);x=rn.uniform(-.35,.35);p=V((x,.10+rn.uniform(0,.25),-.12));P=[p,p+V((a*.10,0,.13)),p+V((a*.22+.02,0,.27)),p+V((a*.30,0,.42))];branch(P,.0045,.0012,bk);[branch([P[j],P[j]+V((s*.05,0,.04)),P[j]+V((s*.08,0,.10))],.002,.0007,bk) for j,s in((1,1),(2,-1),(2,1))]
        if i%4==0: q=P[2]+V((.08,0,.10));ball(.0055,bt,q-V((0,0,.012)),(1,1,.9))
    area((-.5,-.6,.6),(0,0,.1),.3,6,(1,.92,.82));area((.5,.3,.4),(0,0,.1),.3,5,(.6,.78,1));bg_=[halo(1.6,(x,6,z),(x,0,z),c_,.5,1.2) for x,z,c_ in((-1.4,.6,(.30,.26,.12)),(1.2,-.6,(.24,.22,.10)),(.4,1.6,(.5,.48,.42)))];c=cam((0,-.6,.12),(0,0,.1),34,.6,3.4);D=1.25
    def up(t): e.rotation_euler=(0,0,rad(8*math.sin(t*2.2)));shotcam(c,(-.08+.05*t,-.58+.03*t,.15),(.0,0,.105),t,33,(0,-.03,.14),.25,0,24)
    return up,D
def P3():  # and the animals that eat them: a hungry fox-like face is hard to fake, so a field mouse
    land.daysky(20,150,.13,2.6,.7);gm=land.grassmat((.10,.11,.03),(.30,.25,.10));rn=np.random.default_rng(2);land.grid(-3,3,-.4,6,60,60,lambda X,Y:.01*land.pnoise(X*3,Y*3),land.ground((.12,.08,.045),(.20,.14,.08),12,.02));land.blades(np.stack([rn.uniform(-.8,.8,5000),rn.uniform(.05,3,5000),np.zeros(5000)],1),.10,gm,.0022,.3,1,6);m,pose=mouse(.09);area((-.4,-.5,.5),(0,0,.03),.25,4.5,(1,.92,.8));area((.4,.3,.3),(0,0,.03),.25,4,(.65,.8,1));c=cam((0,-.4,.06),(0,0,.03),34,.4,3);D=1.35
    def up(t): pose(t);shotcam(c,(.10-.03*t,-.30+.02*t,.065),(0,-.01,.034),t,30,(0,-.045,.04),.15,0,25)
    return up,D
def mouse(L_=.09):  # field mouse, nose to -y, L_ = body length
    sk=plain((.30,.17,.12),.6);fm=furmat((.20,.115,.055),.6,.45);fb=furmat((.62,.55,.46),.6,.2);b=land.meta([(0,.12,.27,.25,1,1.3,1),(0,-.18,.27,.20,1,1.15,1),(0,-.42,.34,.145,1,1.1,1),(0,-.56,.31,.085,1,1.35,.9),(0,-.68,.30,.040,1,1.2,.9)],sk,.022);e=empty();b.parent=e;fur(b,15000,.080,.0030,fm,(0,1,-.15),.74,1,lambda P:(P[:,2]>.20)*1.0*(P[:,1]>-.72),.08,e);fur(b,7000,.075,.0030,fb,(0,1,-.2),.7,2,lambda P:(P[:,2]<=.24)*1.0*(P[:,1]>-.70),.08,e)
    H=[]
    for s in(-1,1):
        me=bpy.data.meshes.new('ear');k=8;v=[];F=[]
        for i in range(k+1):
            for j in range(k+1): u=i/k;a=lr(-1.2,1.2,j/k);w=.10*math.sin(math.pi*min(1,.15+u*.85))**.6;v.append((w*math.sin(a),-w*.45*math.cos(a)+.04,u*.19))
        for i in range(k):
            for j in range(k): q=i*(k+1)+j;F.append((q,q+1,q+k+2,q+k+1))
        me.from_pydata(v,[],F);m,t,p=newmat('ear');p.inputs['Base Color'].default_value=(.26,.125,.09,1);p.inputs['Subsurface Weight'].default_value=.2;p.inputs['Subsurface Scale'].default_value=.004;o=obj(me,m,(s*.105,-.36,.44),(-14,s*20,s*-28),True);o.modifiers.new('s','SOLIDIFY').thickness=.007;o.parent=e;H.append(o);ball(.030,plain((.004,.003,.003),.03,0,1),(s*.083,-.535,.355)).parent=e
        for i in range(9): z=.29+.012*(i%3);limb([(s*.03,-.66,z),(s*(.12+.01*i),-.70,z+.02*(i-4)*.6),(s*(.24+.012*i),-.66,z+.05*(i-4)*.6)],[.0016,.0012,.0004],plain((.05,.04,.035),.4),e,3)
        limb([(s*.10,-.30,.14),(s*.09,-.40,.07),(s*.08,-.46,.02)],[.035,.025,.022],plain((.55,.34,.28),.6),e);limb([(s*.17,.18,.12),(s*.19,.08,.05),(s*.17,-.06,.02)],[.06,.035,.028],plain((.55,.34,.28),.6),e)
    for x,y in((-.08,-.47),(.08,-.47),(-.17,-.08),(.17,-.08)): [setattr(limb([(x,y,.03),(x+q*.022,y-.045,.022),(x+q*.036,y-.085,.008)],[.012,.010,.005],plain((.55,.34,.28),.6),e,3),'parent',e) for q in(-1,0,1)]
    ball(.022,plain((.40,.16,.15),.3,0,.5),(0,-.735,.305)).parent=e;limb([(0,.42,.18),(.15,.70,.06),(.02,1.05,.03),(-.25,1.25,.03)],[.040,.028,.018,.008],plain((.40,.27,.22),.7),e);e.scale=[L_]*3
    def pose(t): b.scale=(1+.012*math.sin(t*30),1,1+.012*math.sin(t*30));e.rotation_euler=(rad(2*math.sin(t*7)),0,rad(-26+10*math.sin(t*2.4)));[setattr(o,'rotation_euler',(rad(-14+6*max(0,math.sin(t*9+i))),rad((1 if i else -1)*20),rad((1 if i else -1)*-28))) for i,o in enumerate(H)]
    return e,pose
KINDS=[dict(c=(.05,.30,.16),band=(.02,.34,.20),dark=(.01,.22,.12),metal=1,pollen=0),dict(c=(.75,.48,.05),band=(.65,.38,.03),big=1),dict(c=(.10,.16,.34),band=(.05,.12,.40),dark=(.01,.03,.12),metal=1,pollen=0),dict(c=(.55,.10,.02),band=(.30,.05,.01),big=1,pollen=0),dict(),dict(c=(.62,.60,.56),band=(.55,.52,.46),pollen=0),dict(c=(.02,.018,.03),band=(.03,.025,.06),dark=(.008,.006,.02),big=1,pollen=0),dict(c=(.60,.42,.10),band=(.70,.50,.03),pollen=0)]
def Q1():  # the strange part: a green one
    sunny();mlight();bg(((.10,.05,.10),(.40,.18,.34)),seed=11);b,D=bee(1,1.2,**KINDS[0]);f=daisy(R=17,c1=(.62,.22,.50),c2=(.35,.06,.28));f.location=(-2,5,-14);f.rotation_euler=(rad(14),0,0);c=cam((0,-40,14),(0,0,6),36,42,16);T_=2.15
    def up(t): hover(b,D,(0,0,1),t,lr(-65,-12,sm((t-.2)/.7)),-8);k=sm(t/2);shotcam(c,(lr(4,2,k),lr(-34,-22,k),lr(3,1.5,k)),(0,-1,lr(-.4,.2,k)),t,42,b.location+V((0,-2.5,0)),8,0,26)
    return up,T_
def Q2():  # twenty thousand kinds
    sunny();mlight(1.6);bg(((.10,.16,.20),(.40,.52,.55)),200,18,12,(14,30),120,110);rn=np.random.default_rng(6);P=[(-13,0,15),(10,-6,17),(-3,10,1),(15,8,0),(-17,6,-5),(3,-10,-14),(-12,14,-22),(17,14,-20)];S_=[]
    for i,p in enumerate(P): b,D=bee([.9,1.15,.8,1.2,1,.75,1.25,.9][i],.55,**KINDS[i]);S_.append((b,D,p,rn.uniform(-55,55),i*1.3))
    c=cam((0,-60,0),(0,0,0),40,60,16);T_=2.35
    def up(t):
        for b,D,p,r,s in S_: hover(b,D,V(p)+V((3*math.sin(t*.9+s),0,2*math.sin(t*1.1+s*2))),t,r,-6,1.2,s)
        shotcam(c,(3-3*t,-78+7*t,2),(0,0,-1.5),t,44,(0,-2,0),14,0,27)
    return up,T_
def R_():  # most never make honey: a bee living alone in a hole in the wood
    world((.30,.36,.30),.5);sun((-.6,-.6,.6),2.6,(1,.9,.75));mlight(.8);wd=wood((.34,.22,.13),(.20,.12,.07),.045,.8,'Z');bl=box(80,30,90,wd,(0,18,0),bev=1);bpy.context.view_layer.update();dk=plain((.03,.018,.01),.95)
    for i,(x,z) in enumerate(((0,0),(-15,9),(14,13),(-12,-14),(16,-9),(2,-22),(-3,24))): k=cyl(3.4 if i==0 else 3.0,3.4 if i==0 else 3.0,24,dk,(x,3,z),(90,0,0),48);m=bl.modifiers.new('b','BOOLEAN');m.object=k;m.solver='EXACT';m.material_mode='TRANSFER';k.hide_render=True
    for x,z in((-15,9),(16,-9)): cyl(3.0,3.0,1.2,plain((.30,.22,.14),.95),(x,3.6,z),(90,0,0),48)
    b,D=bee(.92,1.1,thin=.86,pollen=0,c=(.50,.24,.06),band=(.30,.14,.03),pose='sit');D['wings'].still(86,4,0);c=cam((0,-40,6),(0,0,0),36,42,14);T_=1.9
    def up(t): k=sm((t-.15)/.8);b.location=(0,lr(9,4.6,k),-.2);b.rotation_euler=(rad(2),0,rad(4*math.sin(t*4)));D['head'].rotation_euler=(rad(4*math.sin(t*7)),0,rad(16*math.sin(t*3.2)));shotcam(c,(9-1.5*t,-31+2*t,6),(0,0,.4),t,40,(0,-.5,0),6,0,28)
    return up,T_
def spoonset(k):
    world((.32,.36,.42),.20);box(500,400,8,wood((.24,.13,.065),(.13,.065,.03),.009,.35),(0,60,-4));area((-70,-80,110),(0,0,6),50,150000,(1,.88,.70));area((90,70,80),(0,0,6),45,150000,(.6,.8,1))
    m=plain((.78,.79,.81),.14,1);n=40;v=[];F=[]   # teaspoon: bowl 40 x 27 mm, handle to +x
    pr=lambda u:13.5*math.sqrt(max(0,1-(2*u-1)**2))*(1-.10*(2*u-1))
    for i in range(n+1):
        u=i/n;w=max(.25,pr(u))
        for j in range(17): s=j/8-1;v.append((-20+40*u,s*w,6.2-6.0*(1-s*s)*(w/13.5)**1.0))
    for i in range(n):
        for j in range(16): q=i*17+j;F.append((q,q+17,q+18,q+1))
    me=bpy.data.meshes.new('sp');me.from_pydata(v,[],F);o=obj(me,m,smooth=True);q=o.modifiers.new('s','SOLIDIFY');q.thickness=1.0;h=box(100,7,1.4,m,(68,0,7.2),(0,1.5,0),bev=.6);h2=box(16,4.6,1.4,m,(22,0,6.4),(0,-6,0),bev=.6)
    ho=honeymat();dr=ball(1,ho,(0,0,.9),(4.1,3.9,1.5));return dr,ho
def S1():  # one bee, one life
    dr,ho=spoonset(0);b,D=bee(1,1.2,pose='sit',pollen=0);D['wings'].still(52,14,0);b.location=(-7,-24,3.1);b.rotation_euler=(0,0,rad(-150+62));c=cam((0,-90,40),(0,0,5),36,100,12);T_=2.2
    def up(t): D['head'].rotation_euler=(rad(-6+5*math.sin(t*8)),0,rad(10*math.sin(t*3)));k=sm(t/T_);dr.scale=[1e-3]*3;p=V((lr(-22,-9,k),-24,3.1+.12*math.sin(t*30)));b.location=p;b.rotation_euler=(0,0,rad(90));shotcam(c,(p.x+15,-68,24),(p.x+5,-12,5),t,48,p+V((3,0,2)),10,0,29)
    return up,T_
def S2():  # a twelfth of a teaspoon
    dr,ho=spoonset(1);b,D=bee(1,1.1,pose='sit',pollen=0);D['wings'].still(52,14,0);b.location=(-27,-13,3.1);b.rotation_euler=(0,0,rad(118));f=ball(1,ho,(0,0,40),(1.5,1.5,1.9));c=cam((0,-90,40),(0,0,5),36,100,14);T_=3.1
    def up(t):
        z=26-240*max(0,t-.15)**2;f.location=(0,0,max(1.5,z));f.hide_render=z<2.0;n=sm((t-.47)/.35);w=1+.25*math.sin((t-.47)*22)*math.exp(-max(0,t-.47)*6)*(t>.47);dr.scale=(4.1*n*w+1e-3,3.9*n*w+1e-3,1.5*n/w+1e-3);D['head'].rotation_euler=(rad(-6+5*math.sin(t*8)),0,rad(12*math.sin(t*3)));k=sm(t/3);shotcam(c,(lr(-14,-8,k),lr(-66,-48,k),lr(44,34,k)),(lr(-3,-6,k),-2,3),t,44,(-8,-6,3),10,0,30)
    return up,T_
def T1():  # one flies past you
    garden();flowersin(seed=8);h=make('guy');b,D=bee(.0024,.9);area((-1.4,-1.8,2.2),(0,0,1.4),1,60,(1,.92,.8));c=cam((0,-2,1.5),(0,0,1.4),36,1.5,2.4);D_=2.35
    def up(t):
        k=t/2.35;p=V((lr(-.34,.24,sm(k)),-.42+.06*math.sin(t*3),1.60+.05*math.sin(t*5)));b.location=p;b.rotation_euler=(rad(-8),0,rad(80+20*math.sin(t*3)));D['wings'].beat(t*151);h.reset();h.stand();h.head(-1,0,lr(-24,16,sm((t-.1)/2.0)));h.look(0,lr(-12,8,sm(t/2)));h.expr({'smile':.55,'calm':1},eyebrows_up=.3,eye_closure=blink(t,1.0));h.apply();f=face_at(h);shotcam(c,(.05,-1.22+.03*t,1.56),(0,0,1.50),t,42,f.lerp(p,.25),.7,0,31)
    return up,D_
def T2():  # thank you, quietly
    garden();flowersin(seed=8);h=make('guy',hi=1);b,D=bee(.0024,.9);area((-1.4,-1.8,2.2),(0,0,1.4),1,60,(1,.92,.8));c=cam((0,-2,1.5),(0,0,1.4),36,1.5,2.6);D_=3.9
    def up(t):
        q=sm((t-1.0)/.25)*(1-sm((t-2.55)/.35));e=max(0,math.sin((t-.05)*2*math.pi/.38))*(.05<t<.82);h.reset();h.stand();h.head(3,0,9);h.look(2,8);a=h.fk('wrist.R')[1];h.apply();f=V(face_at(h));p=f+V((.128+.010*math.sin(t*4),-.22,.045+.012*math.sin(t*7)));b.location=p;b.rotation_euler=(rad(-6),0,rad(-62+8*math.sin(t*2)));D['wings'].beat(t*151);m=f+V((.006,-.118,-.128));h.arm('R',V(a).lerp(m+V((-.055,-.012,-.128)),q),pole=(-1,.15,-.7),fingers=V((0,-.1,-1)).lerp(V((.30,.02,.95)),q),palm=V((1,0,0)).lerp(V((.95,.2,-.3)),q));h.curl('R',0,0,each=[lr(16,2,q),lr(16,84,q),lr(16,88,q),lr(16,90,q)]);h.expr({'smile':.5+.35*sm((t-2.6)/.3)},mouth_open=.14*e,mouth_pursing=.6*q,eyebrows_up=.35*q,eye_closure=blink(t,.9,3.1));h.apply();shotcam(c,(.10-.02*t,-1.12+.03*t,1.55),(.05,0,1.50),t,40,f+V((0,-.08,0)),.6,0,32)
    return up,D_
FN=dict(A=A,B=B,C=C,D=D_,E=E,F=F,G=G,H=H,I1=I1,I2=I2,J=J,K1=K1,K2=K2,K3=K3,L1=L1,L2=L2,M1=M1,M2=M2,N=N,O1=O1,O2=O2,O3=O3,P1=P1,P2=P2,P3=P3,Q1=Q1,Q2=Q2,R=R_,S1=S1,S2=S2,T1=T1,T2=T2)
SPEED=1.0
CUTS=[('A',0,0),('B',1.7,0),('C',3.67,0),('D',5.72,0),('E',7.6,0),('F',9.95,0),('G',12.56,0),('H',14.36,0),('I1',16.3,0),('I2',19.32,0),('J',21.07,0),('K1',23.4,0),('K2',24.12,0),('K3',25.0,0),('L1',25.84,0),('L2',28.44,0),('M1',31.48,0),('M2',33.08,0),('N',34.13,0),('O1',36.74,0),('O2',37.52,0),('O3',38.16,0),('P1',39.83,0),('P2',42.04,0),('P3',43.2,0),('Q1',44.54,0),('Q2',46.6,0),('R',48.84,0),('S1',50.7,0),('S2',52.9,0),('T1',55.92,0),('T2',58.2,0)]
