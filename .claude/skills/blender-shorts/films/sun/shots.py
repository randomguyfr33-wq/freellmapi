# "What if the Sun suddenly disappeared?"
from land import *
import importlib.util
from PIL import Image,ImageDraw,ImageFont
def _load(n): q=importlib.util.spec_from_file_location(n+'sets',os.path.join(os.path.dirname(os.path.abspath(__file__)),f'../{n}/shots.py'));m=importlib.util.module_from_spec(q);q.loader.exec_module(m);return m
MO=_load('moon');Z=MO.Z;shotcam,hold,sit,rest,livingroom,spacecam,beanie,onhead,scarf,onneck,lawn,bigmoon,night=MO.shotcam,MO.hold,MO.sit,MO.rest,MO.livingroom,MO.spacecam,MO.beanie,MO.onhead,MO.scarf,MO.onneck,MO.lawn,MO.bigmoon,MO.night
FB='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf';COLD=(.50,.66,1.0)
TREES=((-5,12),(4.6,13),(0.6,19),(-9,18),(9,17),(-2.6,24),(6,26))
def park(el=38,az=-55,cloud=.55,seed=4,n=70000,power=4.4,trees=TREES,s=.115,clear=None,fill=55):
    far();l,b=daysky(el,az,s=s,power=power,cloud=cloud,seed=seed);grid(-70,70,-14,120,70,70,lambda X,Y:0*X,ground((.055,.095,.03),(.05,.06,.02),.8,.05));r=np.random.default_rng(3);P=np.stack([r.uniform(-7,7,n),-3+17*r.random(n)**1.6,np.zeros(n)],1);P=P if not clear else P[~((P[:,0]>clear[0])&(P[:,0]<clear[1])&(P[:,1]>clear[2])&(P[:,1]<clear[3]))];blades(P,.085,grassmat((.05,.13,.02),(.17,.26,.06)),.0035,.5,1);[tree((x,y,0),6.2,i,leaves=5200) for i,(x,y) in enumerate(trees)];k=area((.9,-2.4,2.3),(0,.2,1.3),1.4,fill,(1,.95,.88));k.name='fill';return l,b
def bench(loc=(0,0,0),rz=0):
    wd=wood((.24,.13,.06),(.13,.065,.03),1,.5);k=plain((.03,.035,.04),.45,.6);P=[box(1.6,.095,.035,wd,(0,-.20+i*.108,.445)) for i in range(4)]+[box(1.6,.03,.095,wd,(0,.21+i*.022,.60+i*.125),(-10,0,0)) for i in range(3)]
    for x in(-.62,.62): P+=[box(.045,.46,.04,k,(x,-.02,.41)),box(.045,.04,.42,k,(x,-.20,.21)),box(.045,.04,.92,k,(x,.215,.46),(-8,0,0))]
    return par(P,empty(loc,(0,0,rz)))
def cone(): 
    w=plain((.60,.36,.13),.8);c=plain((.80,.62,.48),.45);return par([lathe([(0,0),(.008,.004),(.026,.105),(.028,.112),(.024,.112),(0,.10)],w),meta([(0,0,.130,.034),(.010,.004,.160,.027),(-.004,-.002,.184,.017),(.016,0,.114,.016),(-.018,.004,.114,.015)],c,.004)],empty())
def A():  # the sun itself
    stars(.8);c=cam((0,-5,0),(0,0,0),46);o=sun_ball();glare(2.5,(0,.3,0),(1,.36,.08),1.25,.37,3.0,rays=.14);r=np.random.default_rng(2);fl=[]
    for i in range(0): a=[.5,1.7,2.9,4.2,5.4][i];k=tube([(1.0*math.cos(a+q*.10),0,1.0*math.sin(a+q*.10)) if abs(q)==1 else ((1+.17*(1-q*q))*math.cos(a+q*.11),0,(1+.17*(1-q*q))*math.sin(a+q*.11)) for q in np.linspace(-1,1,9)],.012,glow((1,.20,.03),6));fl.append(k)
    D=1.35
    def up(t): sun_time(o,t*.16);spacecam(c,(.0,-4.7+.35*t,0),(0,0,0),lr(44,40,t/D))
    return up,D
def B():  # it winks out behind the Earth
    S=(.25,1,.10);stars(1.2);c=cam((0,-3.4,.2),(0,0,0),44);sl=sunlight(S,6);rim=sunlight((-.7,-.8,.5),.45,COLD,10);e=earth(sun=S,atm=1.6);e.rotation_euler=face(-85,25);a=bpy.data.objects[e['air']];p=V((.55,14,3.5));g=glare(6.5,p,(1,.80,.52),2.2,0,4.5,rays=.3);g2=glare(1.6,p-V((0,.2,0)),(1,.96,.88),14,0,3);k=ball(.55,glow((1,.94,.80),30),p);k.visible_shadow=False;D=2.0;em=[n for m in a.data.materials for n in m.node_tree.nodes if n.type=='EMISSION'];L=em[0].inputs[1].links[0].from_socket;T=NT(a.data.materials[0].node_tree);v=T.n('Value');v.name='on';T.L.new(T.m('MULTIPLY',L,v.outputs[0]),em[0].inputs[1])
    def up(t):
        f=1-sm((t-.62)/.14);fl=1+1.6*math.exp(-((t-.60)/.07)**2);glare_power(g,2.2*f*fl);glare_power(g2,14*f*fl);k.scale=[max(.001,f)]*3;k.hide_render=f<.02;sl.data.energy=6*f;v.outputs[0].default_value=max(.0,f);setval(bpy.data.objects[e['ground']].data.materials[0],'ice',0);e.rotation_euler=face(-85-3*t,25);spacecam(c,(-.05*t,-3.9+.12*t,.35),(.05,0,.42),46)
    return up,D
def C():  # blissfully unaware
    park();bench((0,.25,0));h=make('guy');h.rig.location=(0,.22,-.405);cn=cone();c=cam((0,-1.5,1.2),(0,.2,1.1),34,1.5,2.6);D=1.9
    def up(t):
        h.reset();sit(h,.14,-.44,.41,-5);h.spine(3,0,0);n=sm((t-.55)/.35);h.head(3,3*n,lr(-14,3,n));h.look(0,lr(-8,2,n));rest(h,.23,-.33,.62);p=V((-.13,-.10,1.02));cn.location=p;cn.rotation_euler=(rad(10),rad(6),0);hold(h,'R',p+V((-.058,.070,.012)),pole=(-1,.35,-.8),fingers=(.55,-.80,.22),palm=(.80,.55,-.05));h.curl('R',58,30);h.expr({'smile':.75},eyebrows_up=.35*n,eye_closure=blink(t,.5,1.5));h.apply();shotcam(c,(.12-.05*t,-1.42+.10*t,1.22),(-.02,.2,1.09),t,36,face_at(h),.7,0,1)
    return up,D
def timerpic(i,s):
    q=MY+f'suntimer{i}.png'
    if not os.path.exists(q):
        im=Image.new('RGB',(720,320),(8,12,10));d=ImageDraw.Draw(im);f=ImageFont.truetype(FB.replace('Sans-Bold','SansMono-Bold'),230);d.text((360,155),'8:88',font=f,fill=(16,28,20),anchor='mm');d.text((360,155),s,font=f,fill=(255,150,40),anchor='mm');im.save(q)
    return q
def D_():  # eight minutes on the clock
    park(n=40000);box(1.5,.8,.05,wood((.34,.20,.10),(.20,.11,.05),1,.5),(0,.1,.70));bd=par([box(.22,.10,.13,plain((.55,.07,.04),.3,0,.6),(0,.05,.065),bev=.028,seg=5),box(.190,.012,.098,plain((.02,.02,.022),.3),(0,.0015,.066),bev=.008),cyl(.016,.016,.02,plain((.7,.7,.7),.2,1),(-.05,.05,.138)),cyl(.016,.016,.02,plain((.7,.7,.7),.2,1),(.05,.05,.138))],empty((0,-.05,.726),(0,0,0)));S_=['8:00','7:59','7:21','6:48','6:02','5:27','4:41','4:05','3:18','2:33','1:52','1:07','0:31','0:08'];Q=[]
    for i,s in enumerate(S_): o=pic(.172,.0765,timerpic(i,s),(0,-.0052,.066),(90,0,0),em=1.8);o.parent=bd;Q.append(o)
    r=np.random.default_rng(1);gl=lathe([(0,0),(.033,0),(.036,.11),(.034,.11),(.031,.004),(0,.004)],plain((.75,.80,.82),.04,0,1),(.20,.08,.726));cyl(.0325,.0335,.075,plain((.80,.42,.05),.1),(.20,.08,.768));c=cam((0,-.6,.9),(0,0,.8),30,.6,2.8);D=1.9
    def up(t):
        n=0 if t<.28 else min(13,1+int((t-.28)/1.45*13))
        for i,o in enumerate(Q): o.hide_render=i!=n
        shotcam(c,(.06-.05*t,-.62+.05*t,.86),(.012,0,.795),t,46,(0,-.05,.79),.4,0,2)
    return up,D
def E():  # friends laughing at a picnic
    park(seed=6,clear=(-1.0,1.0,-.5,1.1),fill=90);bl=box(1.9,1.5,.012,fabric((.42,.06,.05),300),(0,.3,.012));[box(.10,1.5,.013,fabric((.62,.58,.52),300),(-.75+.3*i,.3,.0135),bev=0) for i in range(6)];h=make('woman');k=make('friend');D=1.15;c=cam((0,-1.8,1),(0,.3,.8),36,2,2.8)
    for q,x,a in((h,-.33,14),(k,.36,-16)): q.rig.location=(x,.35,-.80);q.rig.rotation_euler=(0,0,rad(a))
    ap=meta([(0,0,0,.036,1,1,.92)],plain((.45,.03,.02),.25,0,.4),.005)
    def up(t):
        for q,s in((h,1),(k,-1)):
            q.reset();q.rot('root',-4,0,0)
            for sd,x in(('L',1),('R',-1)): a=q.H['foot.'+sd];q.leg(sd,(x*.13,-.62,a.z+.80),pole=(x*.35,-.35,1),foot=(0,0,x*10))
            L=.5+.5*math.sin(t*13+s);q.spine(5+2*L,0,0);q.head(-7+3*L,0,s*20);q.look(0,s*8);q.expr({'grin':.85},mouth_open=.18+.16*L,eye_slit=.3)
        M=h.rig.location
        for q,s in((h,1),(k,-1)):
            for sd,x in(('L',1),('R',-1)): q.arm(sd,V((x*.17,-.40,.93+.80-.42)),pole=(x,.5,-.5),fingers=(-x*.4,-1,-.2),palm=(0,0,-1));q.curl(sd,24,12)
            q.apply()
        ap.location=(.02,-.1,.05);shotcam(c,(.05-.06*t,-2.5+.08*t,1.08),(.02,.3,.58),t,42,(0,.3,.8),.9,0,3)
    return up,D
def F():  # a perfect blue sky
    park(44,-22,cloud=.75,seed=9);h=make('woman');h.rig.location=(-.34,1.4,0);h.rig.rotation_euler=(0,0,rad(168));k=make('friend');k.rig.location=(.42,1.6,0);k.rig.rotation_euler=(0,0,rad(194));c=cam((0,-2,1.1),(0,8,3),54,4,8);d=V((math.sin(rad(-14))*math.cos(rad(34)),math.cos(rad(-14))*math.cos(rad(34)),math.sin(rad(34))));g=glare(16,d*80,(1,.95,.85),1.6,0,4,rays=.12);g2=glare(4.0,d*79,(1,1,.96),12,0,3);D=1.75
    def up(t):
        for q,s in((h,1),(k,-1)): q.reset();q.stand(.09);q.head(-9,0,s*lr(-8,10,sm(t)));q.expr({'smile':1});q.apply()
        shotcam(c,(.1-.1*t,-2.1+.15*t,1.15),(0,8,3.5),t,56,(0,1.5,1.3),.6,0,4)
    return up,D
def G():  # robin on a branch
    park(cloud=.4,n=8000);bk=ground((.10,.065,.04),(.055,.036,.024),30,.004,fine=220);tube([(-.6,.03,1.95),(-.2,.0,1.985),(.05,.0,2.0),(.35,-.02,1.99),(.7,.05,2.06)],.011,bk);tube([(.18,0,1.995),(.26,.04,2.07),(.30,.10,2.17)],.005,bk);r=np.random.default_rng(2);n=60;x=r.uniform(-.55,.6,n);x=x[(x<-.10)|(x>.13)];n=len(x);leafmesh(np.stack([x,r.normal(.02,.03,n),1.985+r.normal(0,.03,n)],1),r.normal(size=(n,3)),.045,leafmat((.06,.15,.02),(.16,.28,.05)),2,.6);e,p=songbird();e.location=(0,0,1.990);c=cam((0,-.6,2.05),(0,0,2.06),26,.6,2.8);D=1.4
    def up(t): p(t,1 if (t%.7)<.52 else .15);shotcam(c,(-.10+.04*t,-.58,2.06),(-.006,0,2.062),t,25,(0,-.02,2.065),.4,0,5)
    return up,D
def H():  # nobody has a clue
    park(seed=3);h=make('guy');cn=cone();c=cam((0,-2,1.5),(0,0,1.4),36,1.6,2.8);D=1.65
    def up(t):
        y=.35-t*.75;h.rig.location=(0,y,0);walk(h,t*.8+.1,step=.27,arms=.16,lean=0);h.head(-3,2*math.sin(t*5),6*math.sin(t*2.6));h.look(0,8*math.sin(t*2.6));p=V((-.15,y-.30,1.32+.01*math.sin(t*10)));cn.location=p;cn.rotation_euler=(rad(8),rad(5),0);hold(h,'R',p+V((-.058,.070,.012)),pole=(-1,.35,-.8),fingers=(.55,-.80,.22),palm=(.80,.55,-.05));h.curl('R',58,30);h.expr({'smile':.55},mouth_pursing=.8,eyebrows_up=.5,eye_closure=blink(t,.7));h.apply();f=face_at(h);shotcam(c,(.12,y-1.62,1.50),(-.02,y,1.42),t,37,f,1.0,0,6)
    return up,D
def I1():  # light sets off across space
    stars(1);c=cam((0,-9,0),(0,0,0),50);S=(-1,-.5,-.35);o=sun_ball(1.5,(-2.3,1.0,-3.6));glare(4.4,(-2.3,1.4,-3.6),(1,.36,.08),1.1,.32,3,rays=.12);sunlight(S,5);e=earth(.34,(1.35,0,2.55),sun=S,seg=160);e.rotation_euler=face(10,20);n=80;W_=[]
    for i in range(n): g=glow((1,.80,.42),4+8*(i%3));k=ball(.007+.012*(i%4)/3,g);k.visible_shadow=False;W_.append(k)
    hd=glare(.55,(0,0,0),(1,.82,.45),3.0,0,3);a=V((-1.35,.3,-2.3));b=V((1.12,-.1,2.12));d=(b-a);s=d.normalized().cross(V((0,1,0)));D=1.75
    def up(t):
        sun_time(o,t*.12);u=lr(.02,.86,t/D);p=a.lerp(b,u);hd.location=p;r=np.random.default_rng(4)
        for k in W_: q=r.random()**1.4;w=r.normal(0,.075)*(1-.3*q);k.location=p-d*(.55*q)+s*w;k.scale=(1,1,1);k.hide_render=u-.55*q<0
        e.rotation_euler=face(10-4*t,20);spacecam(c,(0,-9,0),(0,0,-.35),50)
    return up,D
def I2():  # the last light arrives, then the dark edge sweeps over
    S=V((-.75,-1,.25)).normalized();stars(1.1);c=cam((0,-3.4,0),(0,0,0),42);l=sunlight(S,5);fi=sunlight((.5,-1,.3),.06,COLD,10);e=earth(sun=S,lights=3.2);e.rotation_euler=face(-70,25);P=[bpy.data.objects[e['ground']],bpy.data.objects[e['air']]];D=1.6
    def up(t): k=sm((t-.45)/.85);d=Matrix.Rotation(rad(-158*k),3,'Z')@S;l.rotation_euler=d.to_track_quat('Z','Y').to_euler();setsun(P,d);e.rotation_euler=face(-70-4*t,25);spacecam(c,(0,-3.7,0),(0,0,-.1),42)
    return up,D
def J():  # day becomes night in a blink
    l,b=park(38,-55,cloud=.5);W1=bpy.context.scene.world;W2=stars(2.4,galaxy(0,35,55),.05);bpy.context.scene.world=W1;h=make('guy');h.rig.location=(0,0,0);cn=cone();k1=area((-1.6,-1.2,2.4),(0,0,1.5),.8,5,(.6,.75,1));c=cam((0,-1.4,1.5),(0,0,1.5),36,1.4,3.2);D=2.05
    def up(t):
        dk=t>.94;fl=sm((t-.94)/.12);bpy.context.scene.world=W2 if dk else W1;l.data.energy=0 if dk else 4.4;l.hide_render=dk;bpy.data.objects['fill'].hide_render=dk;k1.data.energy=34 if dk else .1;n=sm((t-1.02)/.28);h.reset();h.stand();h.head(lr(4,-17,n),0,lr(-8,4,n));h.look(lr(3,-9,n),lr(-4,0,n));p=V((-.17,-.32,1.22-.05*n));cn.location=p;cn.rotation_euler=(rad(8+6*n),rad(5),0);hold(h,'R',p+V((-.058,.070,.012)),pole=(-1,.35,-.8),fingers=(.55,-.80,.22),palm=(.80,.55,-.05));h.curl('R',58,30);h.expr({'smile':.6*(1-n),'shock':1.0*n},eye_closure=blink(t,.3));h.apply();f=face_at(h);shotcam(c,(.14-.05*t,-1.52+.06*t,1.45),(-.02,0,1.44),t,40,f,.7+1.2*n,0,7)
    return up,D
def K():  # the moon goes dark too
    night(1.4,.05,galaxy(20,60,60));[tree((x,y,0),6.5,i,leaves=5000) for i,(x,y) in enumerate(((-4.2,10),(3.6,11.5),(-.5,20),(8,18),(-9,19)))];grid(-300,300,-10,600,40,40,lambda X,Y:0*X,ground((.03,.05,.02),(.03,.03,.015),1,.05));c=cam((0,-3,1.4),(0,8,4),46);m,d,g=bigmoon(1,27,90,12);l=sunlight(d,1.4,MO.MOONL,2);D=2.1
    def up(t): v=1-sm((t-.45)/.75);MO.fly(m,g,v);l.data.energy=1.4*v+.02;shotcam(c,(.1*t,-3,1.45),(0,10,6.0),t,lr(48,45,t/D),(0,10,5),.5,0,8);c.data.dof.use_dof=False
    return up,D
def windowsill(dark=1):
    stars(1.6,galaxy(0,20,60),.06);wl=paint((.20,.22,.20));wall(3.2,2.7,wl,(0,.35,0),0,(0,1.55,1.5,1.4),plain((.6,.59,.55),.5));box(1.75,.34,.05,plain((.62,.61,.57),.45),(0,.24,.825));[tree((x,y,-1.5),5.0,i+4,leaves=0) for i,(x,y) in enumerate(((-2.4,9),(2.6,10.5)))]
    lathe([(0,0),(.075,0),(.098,.15),(.106,.15),(.106,.175),(.094,.175),(.088,.14),(0,.135)],plain((.42,.17,.08),.8),(0,.20,.85));cyl(.090,.090,.01,ground((.05,.032,.02),(.03,.02,.012),40,.01),(0,.20,.99))
def L():  # a flower gives up
    windowsill();e,w=sunflower(.60);e.location=(0,.20,.985);area((-1.0,-1.1,1.9),(0,.2,1.3),.6,16,(1,.86,.70));area((1.1,-.2,1.9),(0,.2,1.3),.5,10,COLD);c=cam((0,-1,1.4),(0,.2,1.35),36,1.2,3.0);D=2.45
    def up(t): w(sm((t-.30)/1.7),t);shotcam(c,(.20-.12*t,-1.12+.08*t,1.40),(0,.16,1.32),t,42,(0,.12,1.45),.4,0,9)
    return up,D
def M():  # fields die within weeks
    stars(1.5,galaxy(0,30,65),.06);r=np.random.default_rng(3);gm=ground((.075,.055,.03),(.05,.038,.025),1.5,.05,snow=0);grid(-60,60,-8,100,60,60,lambda X,Y:0*X,gm);n=90000;P=np.stack([r.uniform(-7,7,n),-1.5+15*r.random(n)**1.5,np.zeros(n)],1);m=grassmat((.10,.075,.03),(.22,.17,.08));blades(P,.16,m,.0036,1.25,2);F_=[]
    for i in range(16):
        x,y=r.uniform(-1.7,1.7),r.uniform(-.2,3.6)
        if abs(x)<.12 and y<.5: continue
        e,w=sunflower(r.uniform(.42,.62),i);e.location=(x,y,0);e.rotation_euler=(0,0,r.uniform(-1.2,1.2));w(r.uniform(.8,1.12),i)
    sunlight((-.5,.6,.6),3.6,COLD,6);area((1.2,-1.6,1.8),(0,1,.3),1.2,170,(.75,.85,1));c=cam((0,-1.8,.8),(0,1.5,.35),44,2.6,4.0);D=2.1
    def up(t): shotcam(c,(-.25+.24*t,-1.0,.62),(-.10+.10*t,1.5,.36),t,46,(0,.8,.3),.4,0,10)
    return up,D
def snowfall(n,seed,box_=((-3,3),(-1,6),(0,5)),r_=.009,fall=.45,wind=-.25):
    r=np.random.default_rng(seed);wm=plain((.85,.87,.9),.9);b0=bmesh.new();bmesh.ops.create_icosphere(b0,subdivisions=1,radius=r_);bv=np.array([v.co[:] for v in b0.verts]);bf=np.array([[v.index for v in q.verts] for q in b0.faces]);b0.free();me=bpy.data.meshes.new('sn');me.from_pydata(np.concatenate([bv]*n).tolist(),[],np.concatenate([bf+i*len(bv) for i in range(n)]).tolist());o=obj(me,wm);P0=np.stack([r.uniform(*q,n) for q in box_],1);sp=r.uniform(.7,1.3,n);ph=r.uniform(0,6.28,n);z0,z1=box_[2];x0,x1=box_[0]
    def set_(t): p=P0.copy();p[:,2]=z0+(p[:,2]-z0-fall*sp*t)%(z1-z0);p[:,0]=x0+(p[:,0]-x0+wind*t+.10*np.sin(t*1.7+ph))%(x1-x0);me.vertices.foreach_set('co',(np.repeat(p,len(bv),0)+np.tile(bv,(n,1))).astype(np.float32).ravel());me.update()
    return set_
def N():  # an old tree stands on in the dark
    stars(2.6,galaxy(3,32,70),.05);far((.5,.55,.62));sn=ground((.10,.08,.05),(.07,.055,.04),1.2,.05,snow=1);grid(-60,60,-10,120,120,120,lambda X,Y:.25*fbm(X*.16,Y*.16,4,2),sn);fr=ground((.10,.075,.055),(.06,.045,.035),7,.03,snow=.42);tree((0,7,-.15),8.2,2,leaves=0,bark=fr);gh=float(.25*fbm(np.array([[0.]]),np.array([[7*.16]]),4,2).ravel()[0]);md=ball(1,sn,(.03,6.95,gh-.02));md.scale=(.85,.75,.34);[tree((x,y,-.3),6,i+11,leaves=0,bark=fr) for i,(x,y) in enumerate(((-6,17),(6.5,19),(2,27)))];sunlight((-.6,.55,.55),.75,COLD,8);area((3.5,1.5,4),(0,7,3),3,160,(.65,.80,1));s=snowfall(420,2,((-4,4),(-2,8),(0,7)));c=cam((0,-3,1.2),(0,7,3.6),50);D=2.75
    def up(t): s(t);shotcam(c,(.25-.12*t,-3.2+.22*t,1.15),(0,7,3.7),t,52,(0,7,3),.4,0,11);c.data.dof.use_dof=False
    return up,D
def ringline(R,n=128,r=.012,col=(.55,.72,1),s=2.2,gap=None): return tube([(R*math.cos(a),R*math.sin(a),0) for a in [i*2*math.pi/n for i in range(n+1)]],r,glow(col,s))
def O():  # held in orbit ... and then not
    stars(1);c=cam((0,-9,6),(0,0,0),40);R=2.6;ln=ringline(R,r=.010);sb=sun_ball(.55);g=glare(1.9,(0,0,0),(1,.40,.10),1.3,.27,3,rays=.12);pl=bpy.data.lights.new('p','POINT');pl.energy=900;pl.color=(1,.95,.86);pl.shadow_soft_size=.4;po=link(bpy.data.objects.new('p',pl));sunlight((.3,-1,.8),.55,COLD,10);sv=V((0,-1,.5));e=earth(.36,sun=sv,atm=.35,seg=160);D=2.3;w=1.15;t0=1.02;tr=cyl(.010,.010,1,glow((1,.45,.12),4),(0,0,0),n=10)
    def up(t):
        a0=rad(200);f=1-sm((t-t0)/.12);sun_time(sb,t*.1);sb.scale=[max(.001,f)]*3;sb.hide_render=f<.02;glare_power(g,1.3*f);pl.energy=900*f
        a=a0+w*min(t,t0);p=V((R*math.cos(a),R*math.sin(a),0));q=V((-math.sin(a),math.cos(a),0))
        if t>t0: b=p;p=p+q*(R*w*(t-t0));tr.location=(b+p)/2;tr.scale=(1,1,max(.001,(p-b).length));tr.rotation_euler=q.to_track_quat('Z','Y').to_euler();tr.hide_render=False
        else: tr.hide_render=True
        ln.hide_render=t>t0+.25 and (int(t*24)%2==0 or t>t0+.6);e.location=p;e.rotation_euler=(rad(18),0,t*2.5);u=max(0,t-t0);k=sm(u/1.0);spacecam(c,(0,-9.4,7.2),(.25+(p.x-.6)*.80*k,-.55,-.2),52)
    return up,D
def P1():  # flung out into the dark
    stars(1.6,galaxy(0,5,20));sunlight((-.55,-.7,.6),1.15,COLD,12);sv=(-.55,-.7,.6);e=earth(sun=sv,atm=.45,lights=5);c=cam((0,-6,0),(0,0,0),44);r=np.random.default_rng(1);d=V((.35,-1,-.12)).normalized();Q=d.to_track_quat('Z','Y').to_euler();L=[]
    for i in range(70): k=cyl(.006,.006,1,glow((.65,.78,1),r.uniform(1.5,6)),(0,0,0),n=6);k.rotation_euler=Q;k.visible_shadow=False;L.append((k,V((r.uniform(-4.5,4.5),0,r.uniform(-7,7))),r.uniform(0,30),r.uniform(1,2.6)))
    D=2.4
    def up(t):
        u=t/D;p=V((-1.6,9,2.6)).lerp(V((.95,-1.5,-.35)),u**1.35);e.location=p;e.rotation_euler=face(-60-30*t,20)
        for k,o,ph,l in L: y=((ph-t*26)%30)-4;k.location=o-d*y+V((0,0,0));k.scale=(1,1,l);k.hide_render=abs(k.location.x-p.x)<1.2 and abs(k.location.z-p.z)<1.2
        spacecam(c,(0,-6.5,0),(0,0,.25),46)
    return up,D
def P2():  # eighteen miles a second
    stars(1.5,galaxy(0,0,15));sv=(-.8,-.5,.5);sunlight(sv,1.1,COLD,12);e=earth(sun=sv,atm=.45,lights=5);c=cam((0,-3,0),(0,0,0),44);r=np.random.default_rng(5);L=[]
    for i in range(90): k=cyl(.004,.004,1,glow((.65,.78,1),r.uniform(1.5,6)),(0,0,0),(0,90,0),n=6);k.visible_shadow=False;L.append((k,r.uniform(-4,4),r.uniform(-1.6,5),r.uniform(0,16),r.uniform(.5,1.8)))
    D=2.2
    def up(t):
        e.location=(-.10+.10*math.sin(t*31)*.06,0,.05+.008*math.sin(t*37));e.rotation_euler=face(100-14*t,18)
        for k,z,y,ph,l in L: x=8-((ph+t*17)%16);k.location=(x,y,z);k.scale=(1,1,l);k.hide_render=y<1.2 and math.hypot(x+.1,z)<1.35
        spacecam(c,(.35-.1*t,-3.7,.1),(.05,0,.05),44)
    return up,D
def jackets(who,col,z0=.90,**k): h=make(who,**k);puffer(h,col,z0=z0);return h
GJ=dict(outfit='male_casualsuit02',tex={'male_casualsuit02':'tee_green.jpg'},st=dict(style='crop',color=(.030,.011,.005),scale=.50,lift=.10))
class Breath:
    def __init__(s,n=5): s.g=[glare(.12,(0,0,0),(.75,.83,.95),0,0,1.6) for _ in range(n)]
    def set(s,f,t,d=(.05,-1,0),k=.055):
        for i,o in enumerate(s.g): u=(t*.8+i/len(s.g))%1;o.location=V(f)+V((0,-.10,-.10))+V(d)*(.05+.22*u)+V((.02*math.sin(i*2),0,.01*u));o.scale=[.35+1.1*u]*3;glare_power(o,k*math.sin(math.pi*u)**1.5)
def Q():  # freezing indoors
    livingroom(1);h=make('guy',**GJ);puffer(h,(.05,.10,.20));h.rig.location=(0,.40,-.40);bn=beanie(h,(.34,.05,.04));sc=scarf(h,(.40,.28,.06));area((-1.3,-1.2,1.6),(0,.25,1.1),.6,24,(1,.66,.36));area((1.4,-.6,1.8),(0,.25,1.1),.6,20,COLD);c=cam((0,-1.4,1.3),(0,.4,1.05),36,1.5,2.4);br=Breath();D=2.3
    def up(t):
        sh=math.sin(t*2*math.pi*8);h.reset();sit(h,.12,-.44,.40,2);h.spine(10,1.0*sh,0);h.head(3+sh,1.3*sh,lr(-12,8,sm((t-.7)/.5)));h.look(0,lr(-6,3,sm((t-.7)/.5)));R_=h.fk('upperarm01.R')[1];L_=h.fk('upperarm01.L')[1];z=(R_.z+L_.z)/2
        w=.02*math.sin(t*14);h.arm('R',(-.056,-.36,z-.10+w),pole=(-1,.2,-.8),fingers=(.10,-.20,1),palm=(1,.05,.0));h.arm('L',(.056,-.36,z-.10-w),pole=(1,.2,-.8),fingers=(-.10,-.20,1),palm=(-1,.05,.0));h.curl('R',6,4);h.curl('L',6,4)
        h.expr({'worry':.9},mouth_parling=.5,mouth_open=.05,eye_closure=blink(t,.6,1.7)*.8);h.apply();onhead(h,bn,.044);onneck(h,sc);br.set(face_at(h),t);shotcam(c,(.10-.05*t,-1.32+.08*t,1.16),(0,.25,1.02),t,40,face_at(h),.8,0,12)
    return up,D
def R():  # below freezing
    world((.2,.28,.45),.14);wall(3,2.7,ground((.26,.10,.07),(.20,.075,.055),6,.02),(0,0,0),0);e,s=thermo('thermo.png');e.location=(0,-.02,1.5);area((-.8,-1.1,2.1),(0,0,1.5),.4,13,(1,.86,.70));area((.9,-.8,1.6),(0,0,1.5),.4,9,COLD);sf=snowfall(160,3,((-.6,.6),(-.7,-.05),(1.0,2.1)),.0028,.22,-.1);c=cam((0,-1,1.5),(0,0,1.5),30,1,3.2);D=1.4
    def up(t): s(lr(59,14,sm(t/1.15)));sf(t);shotcam(c,(.10-.05*t,-.62+.04*t,1.56),(0,-.02,1.545),t,33,(0,-.03,1.55),.4,1,13)
    return up,D
def spring(cx=0):
    stars(2.2,galaxy(5,30,60),.05);sn=ground((.13,.115,.105),(.075,.07,.068),1.3,.05,snow=.9);pool=lambda X,Y:np.sqrt(((X-cx)/1.9)**2+((Y-2.2)/1.5)**2)*(1+.10*pnoise(X*1.3,Y*1.3,5));grid(-40,40,-8,80,300,300,lambda X,Y:.16*fbm(X*.4,Y*.4,4,2)+np.maximum(0,fbm(X*.05,Y*.05,3,6))*10*np.clip((Y-16)/20,0,1)-np.clip(1.15-pool(X,Y),0,.6)*1.6,sn);w=cyl(2.4,2.4,.02,None,(cx,2.2,-.18),n=64);m,t,b=newmat('hot');b.inputs['Base Color'].default_value=(.02,.20,.24,1);b.inputs['Roughness'].default_value=.08;b.inputs['Emission Color'].default_value=(.05,.55,.60,1);b.inputs['Emission Strength'].default_value=.22;w.data.materials.append(m);l=bpy.data.lights.new('w','POINT');l.energy=26;l.color=(.25,.85,.90);l.shadow_soft_size=.8;link(bpy.data.objects.new('w',l)).location=(cx,2.2,.05);[rock(q,(x,y,0),i,sn) for i,(x,y,q) in enumerate(((-2.0,1.4,.32),(2.0,1.8,.38),(1.5,.75,.2),(-1.4,3.4,.4),(-.9,.6,.13),(1.9,3.2,.5)))]
def S():  # warm by the hot spring
    spring();h=jackets('friend',(.30,.16,.03),outfit='male_casualsuit02',tex={'male_casualsuit02':'tee_green.jpg'});k=jackets('woman',(.34,.06,.045),.82,outfit='toigo_female_double-breasted_suit',tex={});B1=beanie(h,(.05,.12,.16));B2=beanie(k,(.30,.28,.24));S1=scarf(h,(.35,.06,.04));S2=scarf(k,(.10,.16,.30));h.rig.location=(-.42,.30,-.42);k.rig.location=(.40,.35,-.42);h.rig.rotation_euler=(0,0,rad(20));k.rig.rotation_euler=(0,0,rad(-20));wd=wood((.2,.11,.05),(.12,.06,.03),1,.7);[(cyl(.17,.18,.42,wd,(x,y+.10,.19))) for x,y in((-.42,.30),(.40,.35))]
    lg=[cyl(.035,.035,.42,ground((.05,.03,.02),(.02,.014,.01),12,.01),(0,-.42,.05),(80,0,a)) for a in(10,75,140)];fl=bpy.data.lights.new('f','POINT');fl.color=(1,.50,.18);fl.shadow_soft_size=.10;fo=link(bpy.data.objects.new('f',fl));fo.location=(0,-.44,.30);area((-1.8,-1.8,2.4),(0,.3,.9),1,34,COLD);c=cam((0,-1.9,1.1),(0,1.1,.75),40,3,3.2);FL=[Plume((x,-.42,.05),12,h_,(.085,.012),c_,.9,1.9,(0,0),i,.05,e_) for i,(x,h_,c_,e_) in enumerate(((0,.42,(1,.20,.02),5),(.03,.30,(1,.42,.07),9),(-.04,.33,(1,.28,.03),6)))];area((-.9,-1.6,1.5),(-.4,.2,1.3),.5,12,(1,.72,.45));pm=Plume((.2,3.0,-.1),13,3.2,(.35,1.5),(.30,.40,.46),.42,.22,(.25,0),2);D=2.45
    def up(t):
        [q.set(t+3) for q in FL]
        fl.energy=22+5*math.sin(t*23)+4*math.sin(t*37);pm.set(t)
        for q,s in((h,1),(k,-1)):
            q.reset();sit(q,.13,-.40,.42,6);q.spine(12,0,0);q.head(6+2*math.sin(t*2+s),0,s*lr(4,14,sm((t-.8)/.5)));q.look(3,s*4);L=(q.fk('upperarm01.L')[1].z+q.fk('upperarm01.R')[1].z)/2
            for sd,x in(('L',1),('R',-1)): q.arm(sd,V((x*.17,-.50,L-.22+.01*math.sin(t*7+x))),pole=(x*.6,.3,-.8),fingers=(-x*.12,-.95,.25),palm=(0,-.30,-.95));q.curl(sd,14,6)
            q.expr({'calm':.7,'worry':.35},eye_closure=blink(t,.9 if s>0 else 1.5));q.apply();onhead(q,B1 if s>0 else B2,.044 if s>0 else .050);onneck(q,S1 if s>0 else S2)
        shotcam(c,(.12-.08*t,-2.55+.10*t,1.22),(0,.3,.66),t,45,face_at(h),.7,0,14)
    return up,D
def T_():  # Iceland: steam from the ground keeps the lights on
    stars(2.0,galaxy(10,34,60),.05);far((.3,.34,.4));sn=ground((.10,.095,.09),(.06,.058,.056),.5,.06,snow=1);fn=lambda X,Y:.12*fbm(X*.3,Y*.3,4,2)+np.maximum(0,fbm(X*.022,Y*.022,4,9)+.1)*22*np.clip((Y-34)/25,0,1);grid(-90,90,-8,150,260,260,fn,sn);mt=plain((.42,.44,.46),.35,.7);wl=paint((.20,.24,.27),.7);box(9,6,3.6,wl,(3.4,20,1.8),bev=.05);box(9.4,6.4,.3,plain((.55,.58,.62),.8),(3.4,20,3.7),bev=.1);[box(1.0,.05,.8,glow((1,.62,.28),5),(x,16.97,1.9),bev=0) for x in(.2,2,3.8,5.6)];[box(.5,.06,.06,mt,(x,16.95,1.4)) for x in(.2,2)]
    for i,(x,y) in enumerate(((-3.4,17),(-5.4,21),(-1.6,23))): cyl(.9,.8,2.2,mt,(x,y,1.1));cyl(.35,.35,1.6,mt,(x,y,2.9));l=bpy.data.lights.new('q','POINT');l.energy=180;l.color=(1,.66,.34);l.shadow_soft_size=.2;link(bpy.data.objects.new('q',l)).location=(x+1.2,y-1.4,2.6)
    for y0 in(9.5,11.0): tube([(-12,y0,.9),(-4,y0,.9),(1,y0+.2,.9),(3,y0+3,.9),(3.2,17,.9)],.26,mt);[box(.10,.4,.9,mt,(x,y0,.4)) for x in range(-10,2,3)]
    sunlight((-.5,.5,.6),.45,COLD,8);c=cam((0,-3,2.6),(0,18,4),46);PL=[Plume((x,y,3.7),11,9,(.5,3.0),(.55,.50,.46),.55,.20,(.32,0),i) for i,(x,y) in enumerate(((-3.4,17),(-5.4,21),(-1.6,23)))];h=jackets('friend',(.30,.16,.03),outfit='male_casualsuit02',tex={'male_casualsuit02':'tee_green.jpg'});B1=beanie(h,(.05,.12,.16));h.rig.location=(.50,3.2,.02);h.rig.rotation_euler=(0,0,rad(160));area((2.2,1.6,2.6),(.7,3.2,1.2),.8,22,(1,.70,.42));D=2.1
    def up(t):
        [p.set(t+3) for p in PL];h.reset();h.stand(.12);h.head(-8,0,10);h.apply();onhead(h,B1,.044);shotcam(c,(.1-.05*t,-1.3+.18*t,1.9),(-.1,18,4.4),t,48,(0,14,3),.4,0,15);c.data.dof.use_dof=False
    return up,D
def U():  # a town under ice
    stars(2.0,galaxy(0,30,58),.05);far((.5,.55,.62));sn=ground((.12,.12,.13),(.08,.08,.09),1.0,.05,snow=1);r=np.random.default_rng(4);grid(-60,60,-20,140,240,240,lambda X,Y:.22*fbm(X*.25,Y*.25,4,2)+.40*np.clip((np.abs(X)-3.5)/3,0,1),sn);SM=[]
    for i in range(5):
        for s in(-1,1): house((s*12.0,7+i*14,0),-90 if s>0 else 90,9,8,lit=(0,),roof=(.62,.66,.72),wall_=[(.34,.32,.28),(.24,.28,.32),(.36,.27,.22)][(i+(s>0))%3]);box(9.6,8.8,.5,sn,(s*12.0,7+i*14,.35),(0,0,90),bev=.2)
        for s in(-1,1): tree((s*6.2,12+i*14,.2),5.6,20+i+(s>0)*5,leaves=0,bark=ground((.10,.075,.055),(.06,.045,.035),7,.03,snow=.42))
    for i,(x,y,a) in enumerate(((-3.1,4.5,3),(3.0,10,-4),(-3.0,19,2))):
        k=[(.30,.04,.03),(.04,.12,.26),(.32,.31,.28)][i];e=empty((x,y,.12),(0,0,a));P=[box(1.75,4.2,.62,plain(k,.3,0,.8),(0,0,.52),bev=.16,seg=5),box(1.5,2.2,.55,plain((.02,.025,.03),.1,0,1),(0,.25,1.02),bev=.2,seg=5),box(1.62,2.1,.22,sn,(0,.25,1.36),bev=.10,seg=4),box(1.7,1.1,.18,sn,(0,-1.5,.90),bev=.08,seg=4)]+[cyl(.32,.32,.22,plain((.02,.02,.02),.8),(sx*.80,sy*1.35,.32),(0,90,0)) for sx in(-1,1) for sy in(-1,1)];par(P,e)
    sunlight((-.6,.4,.7),1.1,COLD,8);s=snowfall(380,5,((-4,4),(-6,6),(0,6)));c=cam((0,-7,2.6),(0,20,2.2),50);D=1.65
    def up(t): s(t);shotcam(c,(.2-.12*t,-6.6+.5*t,2.7),(0,22,2.2),t,52,(0,10,2),.4,0,16);c.data.dof.use_dof=False
    return up,D
def V_():  # minus one hundred
    world((.16,.26,.48),.14);wall(3,2.7,ground((.26,.10,.07),(.20,.075,.055),6,.02,snow=.36),(0,0,0),0);e,s=thermo('thermo.png');e.location=(0,-.02,1.5);ic=plain((.70,.80,.92),.12,0,1);r=np.random.default_rng(3);wh=ground((.75,.80,.88),(.6,.68,.8),30,.004);meta([(x,-.018,1.735+r.uniform(0,.012),r.uniform(.014,.026),1,.9,.7) for x in np.linspace(-.075,.075,11)],wh,.005);[cyl(.0065*q,.0004,.085*q,ic,(x,-.030,1.722-.042*q),n=10) for x,q in zip(np.linspace(-.066,.066,9),r.uniform(.5,1.25,9)) if abs(x)>.012];area((-.8,-1.1,2.1),(0,0,1.5),.4,10,COLD);area((.9,-.8,1.6),(0,0,1.5),.4,9,(1,.80,.60));sf=snowfall(260,3,((-.6,.6),(-.7,-.05),(1.0,2.1)),.0028,.30,-.45);c=cam((0,-1,1.5),(0,0,1.5),30,1,3.2);D=2.2
    def up(t): s(lr(-22,-100,sm((t-.1)/1.3)));sf(t);shotcam(c,(-.08+.05*t,-.60+.03*t,1.40),(0,-.02,1.425),t,lr(36,31,t/D),(0,-.03,1.43),.4,-1,17)
    return up,D
def icesheet(k0=0):  # dark sea whose skin turns to ice
    m,t,p=newmat('iced');T=NT(t);tc=T.n('TexCoord');n=T.n('TexNoise');T.L.new(tc.outputs['Object'],n.inputs[0]);n.inputs['Scale'].default_value=.22;n.inputs['Detail'].default_value=9;n.inputs['Roughness'].default_value=.62;v=T.n('Value');v.name='snow';f=T.ss(T.m('ADD',n.outputs[0],v.outputs[0]),.98,1.02);vo=T.n('TexVoronoi',feature='DISTANCE_TO_EDGE');T.L.new(tc.outputs['Object'],vo.inputs['Vector']);vo.inputs['Scale'].default_value=.35;cr=T.ss(vo.outputs['Distance'],.0,.035);n2=T.n('TexNoise');T.L.new(tc.outputs['Object'],n2.inputs[0]);n2.inputs['Scale'].default_value=2.5;n2.inputs['Detail'].default_value=8;ic=T.mix(cr,(.10,.26,.38,1),T.mix(n2.outputs[0],(.42,.55,.68,1),(.86,.90,.95,1)));T.L.new(T.mix(f,(.004,.018,.034,1),ic),p.inputs['Base Color']);T.L.new(T.m('ADD',.07,T.m('MULTIPLY',f,.5)),p.inputs['Roughness']);bp=T.n('Bump');bp.inputs['Strength'].default_value=1;bp.inputs['Distance'].default_value=.12;T.L.new(T.m('ADD',T.m('MULTIPLY',f,T.m('ADD',.6,T.m('MULTIPLY',cr,.35))),T.m('MULTIPLY',n2.outputs[0],.18)),bp.inputs['Height']);T.L.new(bp.outputs[0],p.inputs['Normal']);setval(m,'snow',k0);return m
def W():  # the sea skins over
    stars(2.2,galaxy(3,26,62),.08);m=icesheet();grid(-160,160,-6,300,40,40,lambda X,Y:0*X,m);sunlight((.35,1,.42),1.5,COLD,5);sunlight((-.6,-.5,.7),.35,COLD,12);c=cam((0,-3,3),(0,20,1),48);D=2.7
    def up(t): setval(m,'snow',lr(.18,.78,sm((t-.15)/2.1)));shotcam(c,(.3-.2*t,-3+.3*t,3.4),(0,20,1.4),t,50,(0,12,0),.5,0,18);c.data.dof.use_dof=False
    return up,D
def fish(s=1,col=(.22,.28,.33)): 
    m=plain(col,.3,.3);e=empty();a=meta([(0,0,0,.05,2.0,.55,1),(-.07,0,.002,.035,1.8,.6,.95),(.08,0,0,.026,2.2,.5,.9)],m,.006);a.parent=e;t=empty((.12,0,0));t.parent=e;me=bpy.data.meshes.new('tl');me.from_pydata([(0,0,0),(.07,0,.055),(.045,0,0),(.07,0,-.055)],[],[(0,1,2,3)]);o=obj(me,m);o.parent=t;me=bpy.data.meshes.new('fn');me.from_pydata([(-.03,0,.045),(.05,0,.035),(.06,0,.075),(.0,0,.085)],[],[(0,1,2,3)]);o=obj(me,m);o.parent=e
    for y in(-1,1): ball(.007,plain((.01,.01,.01),.05,0,1),(-.105,y*.017,.010)).parent=e
    e.scale=[s]*3;return e,t
def X():  # the ice keeps the water underneath warm enough
    stars(1.6,galaxy(0,40,60),.04);m,t,p=newmat('icecut');T=NT(t);tc=T.n('TexCoord');n=T.n('TexNoise');T.L.new(tc.outputs['Object'],n.inputs[0]);n.inputs['Scale'].default_value=1.6;n.inputs['Detail'].default_value=8;z=T.n('SeparateXYZ');T.L.new(tc.outputs['Object'],z.inputs[0]);T.L.new(T.mix(T.ss(T.m('ADD',z.outputs[2],T.m('MULTIPLY',n.outputs[0],.5)),-.35,.75),(.10,.30,.44,1),(.72,.82,.92,1)),p.inputs['Base Color']);p.inputs['Roughness'].default_value=.25;p.inputs['Emission Color'].default_value=(.12,.36,.55,1);p.inputs['Emission Strength'].default_value=.07;bp=T.n('Bump');bp.inputs['Strength'].default_value=.8;bp.inputs['Distance'].default_value=.08;T.L.new(n.outputs[0],bp.inputs['Height']);T.L.new(bp.outputs[0],p.inputs['Normal']);box(14,6,1.25,m,(0,4,.62),bev=0);grid(-7,7,1.0,40,120,120,lambda X,Y:1.27+.07*fbm(X*.7,Y*.7,4,2),ground((.6,.65,.7),(.5,.55,.6),2,.03,snow=1))
    r=np.random.default_rng(2);wt,t2,b2=newmat('deep');T=NT(t2);tc=T.n('TexCoord');z=T.n('SeparateXYZ');T.L.new(tc.outputs['Object'],z.inputs[0]);b2.inputs['Base Color'].default_value=(0,0,0,1);b2.inputs['Specular IOR Level'].default_value=0;T.L.new(T.mix(T.ss(z.outputs[2],-1.7,2.4),(.0015,.006,.016,1),(.010,.085,.14,1)),b2.inputs['Emission Color']);b2.inputs['Emission Strength'].default_value=1.0;box(20,.1,6,wt,(0,5.5,-3.0),bev=0);F_=[(fish(.95+.25*r.random()),r.uniform(-1.6,1.9),r.uniform(1.4,2.8),r.uniform(-2.3,-.55),r.uniform(0,6)) for _ in range(15)];pk=[ball(r.uniform(.004,.010),glow((.45,.75,.9),.8),(r.uniform(-2,2),r.uniform(.6,3),r.uniform(-3,-.2))) for _ in range(90)];area((0,.4,-3.4),(0,2,-1),2.5,50,(.30,.70,.90));area((-1.8,-1.0,.4),(0,2,-1.1),1.0,40,(.55,.85,1));sunlight((-.4,-.6,.8),1.0,COLD,8);sf=snowfall(200,4,((-2.4,2.4),(.6,2),(1.35,4.2)),.010,.5);c=cam((0,-4,.2),(0,2,.2),44);D=2.3
    def up(t):
        sf(t)
        for (e,tl),x,y,z,w in F_: u=((x+2.4-.42*t)%4.8)-2.4;e.location=(u,y,z+.04*math.sin(t*2+w));e.rotation_euler=(0,0,rad(6*math.sin(t*9+w)));tl.rotation_euler=(0,0,rad(26*math.sin(t*9+w-1.2)))
        shotcam(c,(.1-.08*t,-4.2+.12*t,.25),(0,2,-.05),t,47,(0,1.8,0),.4,0,19);c.data.dof.use_dof=False
    return up,D
def seafloor(cx=0):
    world((.010,.050,.085),1.0);bs=ground((.055,.050,.048),(.028,.026,.026),1.2,.08);grid(-14,14,-4,16,220,220,lambda X,Y:.35*fbm(X*.5,Y*.5,5,3)+.16*np.maximum(0,Y-3),bs);r=np.random.default_rng(6);ch=ground((.10,.075,.055),(.045,.036,.032),6,.05);CH=[]
    for x,y,h in((0,2.6,1.75),(-.75,3.1,1.15),(.62,3.3,1.35),(.25,3.8,2.2)):
        L_=[];z=0
        while z<h: f=z/h;L_.append((r.normal(0,.05),r.normal(0,.05),z,lr(.34,.13,f)*r.uniform(.8,1.2),1,1,1.0));z+=.13
        for i in range(7): a=r.uniform(0,6.28);f=r.uniform(0,.8);L_.append((.26*(1-f*.6)*math.cos(a),.26*(1-f*.6)*math.sin(a),f*h,.10,1,1,1.7))
        o=meta(L_,ch,.035);o.location=(x+cx,y,-.05);d=o.modifiers.new('d','DISPLACE');tx=bpy.data.textures.new('c','CLOUDS');tx.noise_scale=.10;d.texture=tx;d.strength=.07;CH.append(V((x+cx,y,h-.05)));g=ball(.085,glow((1,.26,.04),6),(x+cx,y,h-.03),(1,1,.45));l=bpy.data.lights.new('v','POINT');l.energy=11;l.color=(1,.34,.10);l.shadow_soft_size=.08;link(bpy.data.objects.new('v',l)).location=(x+cx,y-.05,h+.16)
    return CH,r,bs
def plume_(r,m,i):  # feathery red gills
    n=90;a=r.uniform(0,6.28,n);u=r.random(n);P=np.stack([.006*np.cos(a),.006*np.sin(a),.050*u],1);D=np.stack([np.cos(a)*(.55-.25*u),np.sin(a)*(.55-.25*u),.75+.5*u],1);return leafmesh(P,D,.052,m,i,.16)
def worms(r,n=46,area_=((-1.3,1.4),(1.0,2.0))):
    w=ground((.62,.58,.50),(.40,.36,.30),30,.004,fine=160);rd=plain((.62,.03,.025),.35,0,.4);W_=[]
    for i in range(n):
        x,y=r.uniform(*area_[0]),r.uniform(*area_[1]);h=r.uniform(.22,.55);z=.35*float(fbm(np.array([x*.5]),np.array([y*.5]),5,3)[0]);e=empty((x,y,z-.05),(r.normal(0,12),r.normal(0,12),0));tube([(0,0,0),(.02*math.sin(i),0,h*.5),(0,.02*math.cos(i),h)],.0145,w).parent=e;p=empty((0,.02*math.cos(i),h));p.parent=e;k=plume_(r,rd,i) if i<4 else link(bpy.data.objects.new('wm',W_[i%4][2].data));k.parent=p;W_.append((e,p,k,r.uniform(0,6.28),e.rotation_euler.copy()))
    def sway(t):
        for e,p,k,w_,b in W_: e.rotation_euler=(b.x+rad(3*math.sin(t*1.5+w_)),b.y+rad(3*math.sin(t*1.2+w_*2)),0);p.rotation_euler=(rad(12*math.sin(t*2.1+w_)),rad(10*math.sin(t*1.7+w_)),0)
    return sway
def Y():  # black smokers on the sea floor
    CH,r,_=seafloor();sw=worms(r);area((-1.8,-.4,2.6),(0,2.6,.8),1.0,55,(.35,.75,1));area((2.2,1.4,2.4),(0,2.8,.9),.7,40,(.25,.60,.95));c=cam((0,-2,1),(0,2.6,1.2),46);PL=[Plume(p,13,2.6,(.09,.70),(.11,.105,.10),.80,.42,(.12,0),i) for i,p in enumerate(CH)];pk=[(ball(r.uniform(.003,.007),glow((.5,.8,1),1.2)),r.uniform(-2,2),r.uniform(-.6,3),r.uniform(.1,3.2),r.uniform(0,6)) for _ in range(80)];D=2.85
    def up(t):
        [p.set(t+2) for p in PL];sw(t)
        for o,x,y,z,w in pk: o.location=(x+.08*math.sin(t+w),y,(z+.10*t)%3.2)
        shotcam(c,(.45-.25*t,-1.35+.22*t,1.05),(0,2.7,1.45),t,50,(0,2.5,1.2),.4,0,20);c.data.dof.use_dof=False
    return up,D
def Z1():  # hot water at the rim
    CH,r,_=seafloor(0);sw=worms(r,30,((-.75,.75),(1.55,2.15)));area((-1.2,.6,2.2),(0,2.5,1.2),.7,32,(.35,.75,1));area((1.3,1.6,2.0),(0,2.6,1.2),.5,22,(.25,.60,.95));c=cam((0,.6,1),(0,2.6,1.2),40,2,3.2);PL=[Plume(p,14,2.2,(.08,.60),(.11,.105,.10),.80,.45,(.10,0),i) for i,p in enumerate(CH[:3])];bb=[(ball(r.uniform(.004,.009),plain((.5,.7,.8),.05,0,1)),r.uniform(-.45,.45),r.uniform(1.8,2.6),r.uniform(0,1.8),r.uniform(0,6)) for _ in range(40)];D=1.95
    def up(t):
        [p.set(t+1) for p in PL];sw(t)
        for o,x,y,z,w in bb: o.location=(x+.02*math.sin(t*6+w),y,(z+.55*t)%1.9)
        shotcam(c,(-.22+.12*t,.45+.10*t,1.35),(0,2.6,1.42),t,44,(0,2.45,1.5),.3,0,21)
    return up,D
def Z2():  # water stays liquid: camera down among the worms
    CH,r,_=seafloor(0);sw=worms(r,60,((-1.0,1.0),(.5,1.9)));area((-1.0,-.4,1.6),(0,1.2,.5),.6,16,(.45,.80,1));area((.9,1.9,1.2),(0,1.2,.4),.4,14,(1,.45,.2));c=cam((0,-.4,.5),(0,1.2,.45),36,1.5,2.0);PL=[Plume(p,12,2.2,(.08,.60),(.11,.105,.10),.80,.45,(.10,0),i) for i,p in enumerate(CH[:3])];pk=[(ball(r.uniform(.002,.004),glow((.5,.8,1),1.2)),r.uniform(-.6,.6),r.uniform(-.1,1.6),r.uniform(0,1.2),r.uniform(0,6)) for _ in range(60)];D=2.0
    def up(t):
        [p.set(t+1) for p in PL];sw(t)
        for o,x,y,z,w in pk: o.location=(x+.04*math.sin(t+w),y,(z+.06*t)%1.2)
        shotcam(c,(.16-.12*t,-.50+.10*t,.52),(0,1.2,.46),t,36,(0,.85,.4),.3,0,22)
    return up,D
def shrimp(s=1,seed=0):  # pale eyeless vent shrimp, about 5 cm, faces -x; pose(t)
    m,t,p=newmat('shr');T=NT(t);tc=T.n('TexCoord');n=T.n('TexNoise');T.L.new(tc.outputs['Object'],n.inputs[0]);n.inputs['Scale'].default_value=120;T.L.new(T.mix(n.outputs[0],(.50,.42,.38,1),(.82,.74,.68,1)),p.inputs['Base Color']);p.inputs['Roughness'].default_value=.22;p.inputs['Subsurface Weight'].default_value=.35;p.inputs['Subsurface Scale'].default_value=.004;p.inputs['Subsurface Radius'].default_value=(1,.4,.25);p.inputs['Coat Weight'].default_value=.4;e=empty();a=meta([(-.006,0,.001,.0072,1.6,.85,1),(-.014,0,-.0005,.0050,1.6,.8,.9)],m,.0011);a.parent=e;pr=e;J=[]
    for i in range(6): q=empty((.002 if i==0 else .0044,0,0));q.parent=pr;r_=.0064-.00065*i;k=meta([(.0010,0,0,r_,.98,.80,1),(.0035,0,-.0003,r_*.86,.8,.80,1)],m,.0010);k.parent=q;J.append(q);pr=q
    f=empty((.0035,0,0));f.parent=pr
    for y in(-1,0,1): k=ball(1,m,(.0055,y*.0026,0),(.0062,.0020,.0008));k.rotation_euler=(0,0,rad(y*24));k.parent=f
    gl=ball(.0032,plain((.75,.50,.42),.2,0,.8),(-.002,0,.0066),(1.6,.8,.35));gl.parent=e;LG=[]
    for i in range(5):
        for y in(-1,1): g=empty((-.012+.0036*i,y*.003,-.005));g.parent=e;tube([(0,0,0),(-.002,y*.0035,-.005),(.0005,y*.0045,-.0105)],.00045,m).parent=g;LG.append((g,i,y))
    AN=[]
    for y in(-1,1): g=empty((-.0215,y*.0015,.001));g.parent=e;tube([(0,0,0),(-.012,y*.004,.004),(-.024,y*.010,.0025),(-.034,y*.017,-.004)],.00028,m).parent=g;AN.append((g,y))
    e.scale=[s]*3
    def pose(t):
        for i,q in enumerate(J): q.rotation_euler=(0,rad(11+4*math.sin(t*5+seed)),0)
        for g,i,y in LG: g.rotation_euler=(rad(y*6*math.sin(t*9+i)),rad(24*math.sin(t*10+i*1.1+(y>0)*1.5+seed)),0)
        for g,y in AN: g.rotation_euler=(0,rad(8*math.sin(t*3+y+seed)),rad(y*9*math.sin(t*2.4+seed)))
    return e,pose
def Aa():  # the last life on Earth
    CH,r,bs=seafloor(0);S_=[];area((-.30,-.5,1.95),(0,.1,1.6),.25,1.5,(.55,.85,1));area((.4,.5,1.8),(0,.1,1.6),.2,2.4,(1,.42,.16));area((0,-.3,1.2),(0,.1,1.6),.3,.35,(.4,.7,1));rk=rock(.16,(.02,.16,1.44),4,ground((.09,.07,.055),(.04,.034,.03),14,.01),(1.5,1,.65))
    r=np.random.default_rng(3)
    for i in range(13): e,p=shrimp(r.uniform(1.1,1.7),i);S_.append((e,p,V((r.uniform(-.13,.15),r.uniform(-.06,.16),r.uniform(1.52,1.74))),r.uniform(-28,28),r.uniform(0,6),r.uniform(.6,1.3)*(1 if i%4 else -1)))
    c=cam((0,-.5,1.62),(0,.05,1.6),30,.5,4.0);pk=[(ball(r.uniform(.0006,.0014),glow((.5,.8,1),1.2)),r.uniform(-.2,.2),r.uniform(-.2,.3),r.uniform(1.4,1.85),r.uniform(0,6)) for _ in range(60)];D=3.3
    def up(t):
        for e,p,L_,a,w,v in S_: p(t+w);e.location=L_+V((-.022*v*t+.004*math.sin(t*3+w),0,.006*math.sin(t*2.3+w)));e.rotation_euler=(rad(8*math.sin(t*2+w)),rad(10*math.sin(t*1.8+w)),rad(a+(180 if v<0 else 0)))
        for o,x,y,z,w in pk: o.location=(x+.01*math.sin(t+w),y,z+.012*t)
        shotcam(c,(.05-.03*t,-.52+.03*t,1.64),(.0,.05,1.612),t,30,(0,-.01,1.62),.2,0,23)
    return up,D
def Ab():  # it never saw the sun
    seafloor(0);area((-.10,-.14,1.72),(0,0,1.6),.08,.13,(.60,.88,1));area((.12,.08,1.66),(0,0,1.6),.06,.22,(1,.45,.18));e,p=shrimp(1.6,1);rk=rock(.085,(.01,.012,1.548),7,ground((.09,.07,.055),(.04,.034,.03),30,.004,fine=300),(1.5,1,.5));c=cam((0,-.2,1.62),(0,0,1.6),30,.2,5.6);r=np.random.default_rng(8);pk=[(ball(r.uniform(.0003,.0007),glow((.5,.8,1),1.2)),r.uniform(-.06,.06),r.uniform(-.05,.1),r.uniform(1.55,1.67),r.uniform(0,6)) for _ in range(50)];D=2.2
    def up(t):
        p(t);e.location=(.012-.004*t,0,1.612+.0012*math.sin(t*3));e.rotation_euler=(0,rad(-4),rad(24+4*math.sin(t)))
        for o,x,y,z,w in pk: o.location=(x+.003*math.sin(t+w),y,z+.004*t)
        shotcam(c,(-.035+.012*t,-.165,1.632),(.006,0,1.608),t,40,(-.006,-.005,1.612),.05,0,24)
    return up,D
def Ac():  # Earth, dark and frozen, drifting between the stars
    stars(2.2,galaxy(8,8,38));sv=(-.75,-.35,.55);sunlight(sv,.85,COLD,14);e=earth(sun=sv,atm=.30,lights=0,ice=.55,clouds=.55);c=cam((0,-6,0),(0,0,0),40);D=3.2
    def up(t): e.rotation_euler=face(-30-5*t,20);e.location=(.05*t,0,.02*t);spacecam(c,(0,-4.6-.85*t,.15),(0,0,-.05),lr(40,42,t/D))
    return up,D
FN=dict(A=A,B=B,C=C,D=D_,E=E,F=F,G=G,H=H,I1=I1,I2=I2,J=J,K=K,L=L,M=M,N=N,O=O,P1=P1,P2=P2,Q=Q,R=R,S=S,T=T_,U=U,V=V_,W=W,X=X,Y=Y,Z1=Z1,Z2=Z2,Aa=Aa,Ab=Ab,Ac=Ac)
SPEED=1.0
CUTS=[('A',0,0),('B',1.32,0),('C',3.27,0),('D',5.12,0),('E',7.00,0),('F',8.08,0),('G',9.72,0),('H',11.00,0),('I1',12.52,0),('I2',14.28,0),('J',15.82,0),('K',17.86,0),('L',19.84,0),('M',22.20,0),('N',24.28,0),('O',26.96,0),('P1',29.24,0),('P2',31.56,0),('Q',33.68,0),('R',35.92,0),('S',37.26,0),('T',39.64,0),('U',41.72,0),('V',43.30,0),('W',45.38,0),('X',48.04,0),('Y',50.22,0),('Z1',53.00,0),('Z2',54.96,0),('Aa',56.96,0),('Ab',60.28,0),('Ac',62.10,0)]
