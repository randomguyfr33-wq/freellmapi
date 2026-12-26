# "What if you could drive your car straight up into space?"  One road curls up from the desert and runs past the Moon.
from nature import *
from nature import _nm
CAST['wo2']={**CAST['woman'],'skin':'young_asian_female','race':{'asian':1},'hair':('toigo_curled_under_bob',(.07,.05,.05)),'eyes':'darkbrown'}
CAST['friend']={**CAST['friend'],'brow':'eyebrow009'}
CAST['old']=dict(male=1,age=84,muscle=.42,weight=.44,height=.52,skin='old_caucasian_male',eyes='brown',brow='eyebrow009',browc=(1.9,1.9,1.9),outfit='male_casualsuit06',tex={'male_casualsuit06':'tee_white.jpg'},shoes='shoes04',st=dict(style='back',color=(.62,.62,.61),seed=4,n=9000,scale=1.1),d={'eyes/*-eye-scale-incr':.35,'head/head-oval':.35,'nose/nose-scale-horiz-decr':.2,'ears/*-ear-scale-incr':.35})
CAST['kid']=dict(male=1,age=11,muscle=.45,weight=.48,height=.5,skin='young_caucasian_male2',eyes='brown',brow='eyebrow009',browc=(.75,.5,.36),outfit='male_casualsuit04',tex={'male_casualsuit04':'tee_blue.jpg'},shoes='shoes01',st=dict(style='side',color=(.10,.04,.015),seed=9,scale=.95),d={**EY})
CAST['girl']=dict(male=0,age=11,muscle=.42,weight=.46,height=.5,bust=.0,skin='young_asian_female',race={'asian':1},eyes='darkbrown',brow='eyebrow010',outfit='female_casualsuit01',tex={'female_casualsuit01':'wtee.jpg'},shoes='shoes04',hair=('toigo_blunt_bob_with_bangs',(.09,.06,.05)),d={**EY})
def art():
    if os.path.exists(MY+'dr_sign2.png'): return
    F=lambda s:ImageFont.truetype(DV,s);A=np.asarray(Image.open(MY+'tee_red.jpg').convert('RGB')).astype(float);r=(A[...,0]>A[...,2]*1.6)&(A[...,0]>40);B=A.copy();B[r]=(A[...,0][r][:,None]/120)*np.array([44,84,140]);Image.fromarray(B.clip(0,255).astype('uint8')).save(MY+'tee_blue.jpg',quality=93)
    def dial(f,big,labels,unit,red=None):
        S=1200;im=Image.new('RGB',(S,S),(7,8,10));d=ImageDraw.Draw(im);d.ellipse((30,30,S-30,S-30),outline=(120,124,130),width=14);n=len(labels)
        for i in range((n-1)*5+1):
            a=math.radians(225-270*i/((n-1)*5));k=i%5==0;r0=505 if k else 530;c=(240,60,40) if red is not None and i/((n-1)*5)<=red else (235,238,240);d.line([(600+r*math.cos(a),600-r*math.sin(a)) for r in(r0,565)],fill=c,width=12 if k else 6)
        for i,l in enumerate(labels): a=math.radians(225-270*i/(n-1));d.text((600+420*math.cos(a),600-420*math.sin(a)),l,font=F(big),fill=(240,242,245),anchor='mm')
        d.text((600,840),unit,font=F(58),fill=(150,155,162),anchor='mm');im.save(MY+f)
    dial('dr_speed.png',84,[str(i) for i in range(0,141,20)],'MPH');dial('dr_fuel.png',150,['E','','½','','F'],'FUEL',.12)
    im=Image.new('RGB',(512,512),(3,3,4));d=ImageDraw.Draw(im);c=(255,150,20);w=26  # engine warning light, own drawing
    d.line([(120,210),(120,350)],fill=c,width=w);d.line([(120,280),(165,280)],fill=c,width=w);d.line([(165,215),(165,345),(215,345),(250,385),(365,385),(365,215),(320,170),(200,170),(200,215),(165,215)],fill=c,width=w,joint='curve');d.line([(215,120),(305,120)],fill=c,width=w);d.line([(260,120),(260,170)],fill=c,width=w);d.line([(365,265),(410,265),(410,225),(425,225),(425,350),(410,350),(410,320),(365,320)],fill=c,width=20,joint='curve');im.save(MY+'dr_engine.png')
    def sign(f,W,H,rows,c=(8,92,58)):
        im=Image.new('RGB',(W,H),c);d=ImageDraw.Draw(im);d.rounded_rectangle((18,18,W-18,H-18),46,outline=(238,240,238),width=12)
        for t,x,y,s,an in rows: 
            if t=='up': d.polygon([(x,y-s),(x+s*.62,y-s*.2),(x+s*.2,y-s*.2),(x+s*.2,y+s),(x-s*.2,y+s),(x-s*.2,y-s*.2),(x-s*.62,y-s*.2)],fill=(240,242,240))
            elif t=='rt': d.polygon([(x+s,y),(x+s*.2,y-s*.62),(x+s*.2,y-s*.2),(x-s,y-s*.2),(x-s,y+s*.2),(x+s*.2,y+s*.2),(x+s*.2,y+s*.62)],fill=(240,242,240))
            else: d.text((x,y),t,font=F(s),fill=(240,242,240),anchor=an)
        im.save(MY+f)
    sign('dr_sign1.png',1200,760,[('SPACE',90,240,200,'lm'),('62 MILES',90,520,150,'lm'),('up',1050,380,230,0)]);sign('dr_sign2.png',1400,900,[('SPACE',80,250,150,'lm'),('62',1090,250,150,'rm'),('up',1240,250,115,0),('BEACH',80,640,150,'lm'),('300',1090,640,150,'rm'),('rt',1240,640,115,0)])
art()
SKYG=[(-1,(.30,.20,.14)),(-.02,(.85,.52,.33)),(.05,(.95,.62,.40)),(.22,(.50,.55,.66)),(.5,(.13,.24,.46)),(.8,(.03,.07,.20)),(1,(.006,.014,.06))]
def desert(sund=(.75,.5,.32),hz=(.80,.55,.40)):
    hdri('sunset',.55,120,cam=SKYG);s=sun(sund,3.4,(1,.72,.48),1.2);m,t,b=newmat('sand');N=t.nodes;L=t.links;tc=N.new('ShaderNodeTexCoord');n=N.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=.07;n.inputs['Detail'].default_value=10;L.new(tc.outputs['Object'],n.inputs[0]);r=N.new('ShaderNodeValToRGB');r.color_ramp.elements[0].position=.35;r.color_ramp.elements[1].position=.7;r.color_ramp.elements[0].color=(.15,.075,.04,1);r.color_ramp.elements[1].color=(.40,.24,.13,1);L.new(n.outputs[0],r.inputs[0]);L.new(r.outputs[0],b.inputs['Base Color']);b.inputs['Roughness'].default_value=.95;v=N.new('ShaderNodeTexNoise');v.inputs['Scale'].default_value=2.5;v.inputs['Detail'].default_value=8;L.new(tc.outputs['Object'],v.inputs[0]);_nm(b,L,v.outputs[0],.7,.12);haze(m,hz,60,900,.92)
    A=fbm(1024,1024,31,beta=2.0)
    def f(U,W_):
        r=U*2-1;q=W_*2-1;X=np.sign(r)*np.abs(r)**2*1100;Y=np.sign(q)*np.abs(q)**2*1100;d=np.hypot(X,Y);k=sm01(d,130,700);h=samp(A,X/1500+.3,Y/1500+.1);rg=1-np.abs(h-.5)*4;return X,Y,-.16+k*(np.clip(rg,0,1)**1.6*150+samp(A,X/160,Y/160)*16-14)+sm01(np.abs(X-2),6,30)*(samp(A,X/60,Y/60)-.4)*1.0
    sheet(f,360,360,m);rn=np.random.default_rng(5);bu=[]
    g=plain((.10,.105,.045),.9);me=bpy.data.meshes.new('bush');v=[];F=[]
    for i in range(240):
        a=rn.uniform(0,6.28);e=rn.uniform(.15,1.45);l=rn.uniform(.5,1);d=V((math.cos(a)*math.cos(e),math.sin(a)*math.cos(e),math.sin(e)));b0=d*l*.35;s=d.cross(V((0,0,1))).normalized()*.028;k=len(v);v+=[tuple(b0-s),tuple(b0+s),tuple(d*l+V((0,0,-.12*l)))];F.append((k,k+1,k+2))
    me.from_pydata(v,[],F);me.materials.append(g)
    for i in range(230):
        
        x=rn.uniform(7,70)*rn.choice([-1,1])+2;y=rn.uniform(-120,60)
        if 3<x<13 and -28<y<-14: continue;o=link(bpy.data.objects.new('bush',me));o.location=(x,y,-.15);o.scale=[rn.uniform(.5,1.3)]*3;o.rotation_euler=(0,0,rn.uniform(0,6))
    return s
def seat(h,x,e,y=.02,z=-.46):
    h.rig.location=(x,y,z);h.rig.parent=e
def drivepose(h,wc,t=0,turn=0,look=(4,0),hd=(3,0,0),lean=0,one=0):  # hands at ten to two on the wheel centred at wc (car space)
    h.reset();h.rot('root',-4,0,0);h.spine(4+lean,0,0);h.head(*hd);h.look(*look)
    for sd,s in(('L',1),('R',-1)):
        a=h.H['foot.'+sd];h.leg(sd,(s*.12,-.50,a.z+.44),foot=(-15,0,s*5))
        if one and sd=='R': continue
        q=wc+V((s*.155,.02,.10+s*turn*.05));h.arm(sd,q+V((s*.02,.09,-.02))-V(h.rig.location),pole=(s,.5,-.9),fingers=(-s*.35,-1,.35),palm=(-s*.4,-.3,-1));h.curl(sd,42,22)
def sidepose(k,hd=(2,0,0),look=(3,0),sp=(4,0,0)):  # passenger with hands on the lap
    k.reset();k.rot('root',-4,0,0);k.spine(*sp);k.head(*hd);k.look(*look)
    for sd,s in(('L',1),('R',-1)): a=k.H['foot.'+sd];k.leg(sd,(s*.13,-.50,a.z+.44),foot=(-10,0,s*6));k.arm(sd,V((s*.17,-.30,1.03)),pole=(s,.6,-.5),fingers=(-s*.25,-1,-.12),palm=(0,0,-1));k.curl(sd,16,8)
def cabin(glass=1):  # inside: driver at x=0, passenger at x=-.78
    e,wh=car();e.scale=(-1,1,1)
    for o in list(e.children):
        if o.name.startswith('o') and o.data and len(o.data.polygons)==1: bpy.data.objects.remove(o)
    box(.24,.02,.10,plain((.004,.004,.005),.1,0,1),(-.39,-.566,.70));pic(.10,.041,MY+'clock.png',(-.39,-.554,.70),(90,0,180),em=1.2)
    return e,wh
WC=V((0,-.40,.86));XC=V((.37,-.36,1.03))
def crew(e,h1='guy',h2='friend',**k):
    h=make(h1,**k);seat(h,.37,e);f=make(h2);seat(f,-.37,e,z=-.52);drivepose(h,V((.37,-.34,.93)));sidepose(f);h.expr({'smile':.7});f.expr({'grin':.6});h.apply();f.apply();return h,f
def spacelight(sd=(.7,-.5,.45),e=4.5,fill=1): space_world(1.2,20);sun(sd,e,(1,.97,.92),.5)
# ---- outside views ----
def A():  # the car sets off, the road ahead curls straight up
    desert();P=climb(70,-95);road(P,-40,1500);e,D=autocar();h,f=crew(e);c=cam((0,8,2),(0,0,1),50,6,5.6);D_=2.3
    def up(t):
        s=2+5.5*t+3.0*t*t;on(e,P,s);roll(D,s/WR);p=V((2.6-.25*t,11.5-3.6*t,.95+.25*t));shotcam(c,p,(-1.3,-34,lr(9,16,t/D_)),t,58,(0,-s,.8),.8,0,1)
    return up,D_
def B():  # straight up into the sky
    desert();P=climb(70,-30);road(P,-20,2500);e,D=autocar();h,f=crew(e);area((4,-80,60),(0,-99,75),8,2500,(1,.75,.55));c=cam((0,8,2),(0,0,1),50,6,5.6);D_=1.95
    def up(t): s=120+t*24;on(e,P,s);roll(D,s/WR);p=V((7.5,-85+0*t,40+t*3));q=e.location;shotcam(c,(5.4,-90.5,q.z-9.5+t*1.0),(.6,-98.5,q.z+3.0),t,66,q,1.2,0,2)
    return up,D_
def G(jetty=1):  # as high as a passenger jet
    w=hdri('sky',.9,0,cam=[(-1,(.55,.68,.90)),(-.03,(.80,.88,1.0)),(.03,(.72,.84,1.0)),(.25,(.24,.44,.82)),(.7,(.05,.14,.42)),(1,(.02,.06,.24))]);sun((.6,.5,.55),4.2,(1,.93,.82));cloudsea(-75,1500,34,4,(.80,.88,1),(200,1300));u=empty((0,0,0),(-90,0,0));r=road(None,-60,120,w=3.3,cx=0);r.parent=u;e,D=autocar();e.parent=u;h,f=crew(e);j=jet((0,0,0),.8);c=cam((0,8,2),(0,0,1),50,6,8);D_=2.5
    def up(t): r.location=(0,(t*26.8)%12,0);roll(D,t*80);j.location=(-44+7.5*t,62-0*t,15+1.5*t);j.rotation_euler=(rad(-2),rad(3),rad(97));C0=(-7.8,3.4,-1.2);A0=(0,.9,1.3);j.location=aim(C0,A0,-14+11*t,5+2*t,92);j.rotation_euler=(rad(-3),rad(8),rad(8));shotcam(c,V(C0)+V((.3*t,0,.2*t)),A0,t,50,(0,.8,0),.7,0,3)
    return up,D_
def G2():  # car on the climbing road, clouds below, seen from its side
    hdri('sky',.9,0,cam=[(-1,(.55,.68,.90)),(-.03,(.80,.88,1.0)),(.03,(.72,.84,1.0)),(.25,(.24,.44,.82)),(.7,(.05,.14,.42)),(1,(.02,.06,.24))]);sun((.6,.5,.55),4.2,(1,.93,.82));cs=cloudsea(-45,1500,34,9,(.80,.88,1),(200,1300));u=empty((0,0,0),(-90,0,0));r=road(None,-60,120,w=3.3,cx=0);r.parent=u;e,D=autocar();e.parent=u;h,f=crew(e);c=cam((0,8,2),(0,0,1),50,6,8);D_=1.8
    def up(t): r.location=(0,(t*26.8)%12,0);roll(D,t*80);z=lr(-1.1,.7,t/D_);cs.location=(0,0,-6*t);u.location=(0,0,z);shotcam(c,(7.6-.5*t,3.0,-1.6+.5*t),(0,.7,.2),t,50,(0,.8,z),.8,0,4)
    return up,D_
def H():  # a passenger on the plane cannot believe it
    hdri('sky',.55,40);w=plain((.70,.71,.73),.32,0,.8);k=[];W_=sheet(lambda U,W_:(.10-.055*((W_-.5)*2.6)**2,(U-.5)*4,(W_-.5)*2.6+1.2),3,40,w);so=W_.modifiers.new('s','SOLIDIFY');so.thickness=.05
    for y in(-.86,0,.86):
        cut=box(.5,.31,.43,w,(.05,y,1.22),bev=.13,seg=8);m=W_.modifiers.new('b','BOOLEAN');m.object=cut;m.solver='EXACT';cut.hide_render=True
        tube([(.103,y+max(-1,min(1,1.25*math.cos(a)))*.155,1.22+max(-1,min(1,1.18*math.sin(a)))*.215) for a in [i*2*math.pi/48 for i in range(49)]],.013,plain((.45,.46,.48),.3,.6));box(.004,.34,.46,thinglass(),(.075,y,1.22),bev=0)
    dk=plain((.05,.055,.065),.8);box(.1,5,3,dk,(-1.5,0,1.2),bev=0);box(.5,.14,.9,fabric((.05,.08,.16),400),(-.62,.30,.75),(-10,0,58),bev=.06,seg=5)
    for z in(.72,1.72):
        for i in range(60): ball(.006,plain((.5,.51,.53),.3,.8),(.10-.055*(z-1.2)**2/.0+0 if 0 else .101-.055*((z-1.2))**2,-1.8+i*.06,z))
    h=make('wo2');h.rig.location=(-.34,.06,-.045);h.rig.rotation_euler=(0,0,rad(90));area((1.7,-.9,1.7),(0,0,1.22),.8,36,(1,.95,.88));area((-.5,-.8,1.6),(-.3,0,1.25),.3,5,(1,.85,.65));c=cam((1,-.4,1.2),(0,0,1.2),40,1,3.5);D=1.6
    def up(t):
        n=sm((t-.15)/.4);h.reset();sit(h,.13,-.30,.42,0);h.spine(lr(0,8,n),0,0);h.head(lr(6,-2,n),0,lr(-22,-6,n));h.look(0,lr(-8,-4,n))
        for sd,s in(('L',1),('R',-1)): h.arm(sd,V((s*.16,-.20,1.0)),pole=(s,.6,-.5),fingers=(-s*.25,-1,-.12),palm=(0,0,-1));h.curl(sd,16,8)
        h.expr({'shock':1.0*n,'calm':1-n},eyebrows_inner_up=.75*n,eyebrows_up=.35*n,eye_closure=blink(t,1.25));h.apply();shotcam(c,(1.12-.10*t,-.30,1.24),(-.05,.01,1.225),t,38,(-.10,0,1.25),.6,0,5)
    return up,D
# ---- inside views ----
def inside(env):
    if env=='desert': hdri('sunset',1.0,120);key=((1.4,-1.5,1.5),20,(1,.72,.45));rim=((-1.4,.4,1.5),13,(.55,.7,1));
    elif env=='sky': hdri('sky',1.0,0);key=((1.4,-1.5,1.6),24,(1,.93,.82));rim=((-1.4,.4,1.5),14,(.5,.7,1))
    else: space_world(1.0,60);key=((1.3,-1.4,1.6),34,(1,.95,.88));rim=((-1.2,1.3,1.2),24,(.35,.6,1));area((.0,-.62,.62),(0,.2,1.15),.25,1.8,(.4,.75,1))
    e,wh=cabin();area(key[0],(-.1,.15,1.15),.5,key[1],key[2]);area(rim[0],(-.2,.2,1.15),.5,rim[1],rim[2]);area((-.4,-.8,1.32),(-.4,.2,1.1),.4,2.5,(1,.9,.8));area((-.95,-1.35,1.55),(-.78,.15,1.12),.4,key[1]*.9,key[2]);return e,wh
def backearth(d=40,r=60,sd=(.6,-.5,.5),lon=-95,x=6,z=-58): e,a,k=earth(r,(x,d+r,z),sd,25,lon,200);sun(sd,3,(1,.97,.92));return a
def C():  # let's go
    e,wh=inside('desert');h=make('guy');seat(h,0,None,.24);k=make('friend');seat(k,-.78,None,.24,-.53);c=cam((0,-1,1.2),(0,0,1.1),40,1,2.2);D=1.2
    def up(t):
        n=sm((t-.1)/.3);drivepose(h,WC,t,.4*math.sin(t*5),(4,0),(2-6*n,3*n,lr(0,-5,n)),5-9*n);h.expr({'grin':.95*n,'calm':1-n},eye_closure=blink(t,.12));sidepose(k,(0-4*n,0,10),(2,8),(4,0,0));k.expr({'grin':.9});h.apply();k.apply();wh.rotation_euler=(rad(-68),0,rad(6*math.sin(t*5)));f=face_at(h);shotcam(c,(-.36+.06*t,-1.42,1.27),(-.37,.2,1.07),t,66,f,1.2,0,6)
    return up,D
def dash(f,w=.24):
    world((.05,.06,.09),.4);bk=plain((.014,.015,.017),.5);box(.9,.10,.6,bk,(0,.06,0),bev=.03);o=pic(w,w,MY+f,(0,-.012,0),em=.9);ri=tube([(w*.505*math.cos(a),-.018,w*.505*math.sin(a)) for a in [i*2*math.pi/60 for i in range(61)]],.006,plain((.6,.61,.63),.2,1));nd=empty((0,-.020,0));q=box(w*.42,.003,.0055,glow((1,.10,.03),5),(w*.15,0,0),bev=.001);q.parent=nd;cyl(.018,.018,.014,plain((.02,.02,.022),.3,0,.5),(0,-.022,0),(90,0,0));area((-.5,-.5,.5),(0,0,0),.3,2.2,(1,.85,.7));area((.5,-.4,.1),(0,0,0),.3,1.2,(.5,.7,1));return nd
def C2():  # sixty miles an hour
    nd=dash('dr_speed.png');c=cam((0,-.5,0),(0,0,0),30,.5,3.5);D=1.7
    def up(t): v=60*sm(t/.95)+.5*math.sin(t*25)*(t>.9);nd.rotation_euler=(0,-rad(225-270*v/140),0);shotcam(c,(.08-.05*t,-.42+.03*t,.05),(.0,0,-.005),t,46,(0,0,0),.35,-5+3*t,7)
    return up,D
def F1():  # engine warning light
    world((.03,.04,.06),.3);box(.9,.10,.6,plain((.014,.015,.017),.5),(0,.06,0),bev=.03);on_=pic(.13,.13,MY+'dr_engine.png',(0,.004,0),em=3);nd=on_.data.materials[0].node_tree.nodes['Principled BSDF'];box(.17,.012,.17,plain((.004,.004,.005),.12,0,1),(0,.012,0),bev=.01);area((-.4,-.5,.5),(0,0,0),.3,1.6,(1,.85,.7));c=cam((0,-.5,0),(0,0,0),30,.5,3);D=1.0
    def up(t): nd.inputs['Emission Strength'].default_value=1.7 if (t*3.2)%1<.6 else .05;shotcam(c,(.05,-.34+.03*t,.03),(0,0,0),t,34,(0,0,0),.4,4,8)
    return up,D
def F2():  # and let's pretend the engine works
    e,wh=inside('desert');h=make('guy');seat(h,0,None,.24);k=make('friend');seat(k,-.78,None,.24,-.53);c=cam((0,-1,1.2),(0,0,1.1),40,1,2.2);D=1.5
    def up(t):
        n=sm((t-.35)/.35);drivepose(h,WC,t,0,(lr(14,0,n),lr(-6,-10,n)),(lr(16,2,n),6*n,lr(-6,-16,n)),4);h.expr({'worry':.7*(1-n),'smile':.75*n},eyebrows_up=.8*n,eye_closure=blink(t,.32));sidepose(k,(3,0,lr(16,14,n)),(4,8));k.expr({'confused':.9});h.apply();k.apply();f=face_at(h);shotcam(c,(-.14-.05*t,-1.0,1.25),(-.06,.2,1.10),t,44,f,.9,0,9)
    return up,D
def D_(env='desert',rev=0,scared=0):  # the window slides up
    if env=='desert': hdri('sunset',.9,30);sun((1,-.6,.45),3,(1,.78,.55));g=floor(60,60,paint((.30,.18,.10),.9,.6,20))
    else: hdri('sky',.8,0,cam=[(-1,(.60,.72,.94)),(0,(.74,.86,1.0)),(.3,(.16,.32,.70)),(1,(.03,.08,.28))]);sun((1,-.6,.45),3.6,(1,.93,.84))
    e,D=autocar(open_=1);h,f=crew(e);p=D['pane'];c=cam((0,-1,1.2),(0,0,1.1),40,1,2.8);T_=1.25
    def up(t):
        k=sm((t-.10)/(.45 if scared else .85));p.location=(.10*(1-k)*.35,0,-.36*(1-k));drivepose(h,V((.37,-.34,.93)),t,0,(0,lr(16,5,k)),(2,0,lr(26,6,k)),4);h.expr({'shock':.7,'worry':.4} if scared else {'smile':.9},eye_closure=blink(t,.5));f.expr({'shock':.8} if scared else {'grin':.8});h.apply();f.apply();q=V(e.location)+face_at(h);shotcam(c,(1.95-.12*t,-1.05+.05*t,1.36),(.50,-.12,1.16),t,36,q,.7,0,10)
    return up,T_
def D1(): return D_()
def D2(): return D_('sky',0,1)
def E():  # snacks ready
    e,wh=inside('desert');k=make('friend');seat(k,-.78,None,.24,-.53);h=make('guy');seat(h,0,None,.24);bw=lathe([(0,0),(.055,0),(.10,.13),(.103,.13),(.095,.115),(0,.115)],plain((.62,.05,.04),.5));st=[]
    for i in range(10): a=i*2*math.pi/10;st.append(tube([(.056*math.cos(a),.056*math.sin(a),.002),(.102*math.cos(a),.102*math.sin(a),.128)],.008,plain((.78,.76,.70),.6)))
    rn=np.random.default_rng(3);pm=plain((.80,.70,.44),.8);pops=[]
    for i in range(70):
        r=.092*math.sqrt(rn.random());a=rn.uniform(0,6.28);x,y,z=r*math.cos(a),r*math.sin(a),.118+rn.uniform(0,.035)*(1.1-r/.1)+.012
        for q in range(3): pops.append(ball(rn.uniform(.007,.011),pm,(x+rn.normal(0,.006),y+rn.normal(0,.006),z+rn.normal(0,.004))))
    par(st+pops,bw);one=par([ball(.009,pm,(0,0,0)),ball(.008,pm,(.007,.004,.003)),ball(.008,pm,(-.005,.005,.005))],empty());c=cam((0,-1,1.2),(0,0,1.1),40,1,2.2);D=1.35
    def up(t):
        sidepose(k,(4,0,2),(6,-4));drivepose(h,WC,t,0,(3,0),(2,0,-4));h.expr({'smile':.6});b=V((-.76,-.12,.62));bw.location=b;g=kf(t,(0,.0),(.18,0),(.62,1),(.80,1),(1.25,.1));mo=face_at(k)+V((0,-.055,-.085));hp=(b+V((-.02,.02,.20))).lerp(mo+V((-.105,-.085,-.095)),g);hold(k,'L',b+V((.125,.05,.05)),pole=(1,.4,-.6),fingers=(-.45,-.85,.0),palm=(-.8,0,.35));k.curl('L',30,16);hold(k,'R',hp,pole=(-1,.3,-.7),fingers=V((.45,-.55,-.65)).lerp(V((.70,.42,.55)),g),palm=V((.3,.9,-.2)).lerp(V((.3,.8,-.6)),g));k.curl('R',44,24)
        one.location=mo+V((-.004,-.012,-.004));[setattr(q,'hide_render',not(.40<t<.70)) for q in one.children];k.expr({'grin':.75*(1-g)},mouth_open=.42*g+.12*(t>.8)*(1+math.sin(t*20))/2,eyebrows_up=.4);h.apply();k.apply();f=face_at(k);shotcam(c,(-.66+.03*t,-.98,1.24),(-.76,.15,.99),t,48,f,.7,0,11)
    return up,D
def J1():  # spit starts to boil: his face
    e,wh=inside('sky');k=make('friend',hi=1);seat(k,-.78,None,.24,-.53);c=cam((0,-1,1.2),(0,0,1.1),40,1,2.0);D=1.4
    def up(t):
        n=sm((t-.05)/.3);sidepose(k,(2-4*n,0,8),(2,3));hd=face_at(k);sw=math.sin(t*32)*.004;k.head(2-4*n,0,8);hold(k,'R',face_at(k)+V((-.09,-.115+sw,-.245)),pole=(-1,.2,-.8),fingers=(.45,.25,.85),palm=(.5,.8,-.2));k.curl('R',16,14);k.expr({'shock':.95*n},mouth_open=.10*n,mouth_parling=.7*n,mouth_retraction=.35*n,eyebrows_inner_up=.45*n,eye_closure=blink(t,1.1));k.apply();f=face_at(k);shotcam(c,(f.x+.24,f.y-.84+.10*t,f.z-.02),(f.x+.01,f.y,f.z-.05),t,34,f,.9,0,12)
    return up,D
def J2():  # water boiling cold in the cup holder
    hdri('sky',.8,0);bk=plain((.02,.021,.024),.5);box(1.2,.8,.2,bk,(0,0,-.10),bev=.03,seg=4);tube([(.048*math.cos(a),.048*math.sin(a),.004) for a in [i*2*math.pi/40 for i in range(41)]],.006,plain((.5,.51,.53),.25,1));g=thinglass((.93,.97,.97));G=lathe([(.030,.0),(.032,.004),(.040,.13),(.0385,.13),(.031,.008),(0,.008)],g);W_=lathe([(0,.010),(.0305,.010),(.0375,.098),(0,.099)],thinglass((.80,.90,.95),1.33));rn=np.random.default_rng(1);bm_=thinglass((.99,1,1),1.6);Bb=[(ball(1,bm_),rn.uniform(0,6.28),rn.random()**.5*.028,rn.random(),rn.uniform(.0015,.0052),rn.uniform(.9,1.7)) for i in range(150)];wt=plain((.85,.9,.93),.3);Fz=[(ball(1,bm_),rn.uniform(0,6.28),rn.random()**.5*.035,rn.random(),rn.uniform(.003,.0075)) for i in range(46)];Dr=[(ball(1,bm_),rn.uniform(0,6.28),rn.uniform(.05,.35),rn.random(),rn.uniform(.0012,.0026)) for i in range(26)]
    area((-.35,-.25,.35),(0,0,.06),.25,3.5,(1,.92,.8));area((.3,.35,.3),(0,0,.06),.25,7,(.55,.75,1));c=cam((0,-.4,.1),(0,0,.06),30,.4,4);D=1.6
    def up(t):
        for o,a,r,p,s,v in Bb: q=(p+t*v)%1;z=.012+q*.086;o.location=(r*(.8+.2*q)*math.cos(a+q),r*(.8+.2*q)*math.sin(a+q),z);o.scale=[s*(.4+.8*q)]*3
        for o,a,r,p,s in Fz: q=(p+t*3.2)%1;o.location=(r*math.cos(a+p*9),r*math.sin(a+p*9),.099);o.scale=[s*math.sin(q*math.pi)+1e-5]*3
        for o,a,v,p,s in Dr: q=((p+t*2.4)%1)*.24;o.location=(.02*math.cos(a)+v*.25*q*math.cos(a),.02*math.sin(a)+v*.25*q*math.sin(a),.10+(.25+v)*q-2.6*q*q);o.scale=[s if o.location.z>.099 else 1e-5]*3
        shotcam(c,(.07-.05*t,-.335+.03*t,.125),(0,0,.068),t,30,(0,-.03,.08),.25,0,13)
    return up,D
# ---- space ----
def rigup(side=1,k=1.0,kc=(1,.96,.9),rc=(.45,.65,1)):  # car on the thin glowing road through space; side = where the camera is
    area((side*6.5,5.5,4),(0,.8,0),3,420*k,kc);area((side*5,3,-6),(0,.8,-1),3,150*k,kc);area((-side*5,4,3),(0,.8,0),2.5,260*k,rc)
    u=empty((0,0,0),(-90,0,0));R=road(None,-70,150,w=3.3,cx=0,glowy=1);R.parent=u;[setattr(q,'visible_shadow',False) for q in R.children];e,D=autocar(lights=1.6);e.parent=u;return u,R,e,D
def K_():  # after one hour the ground is a planet
    sd=(-.5,.55,.6);spacelight(sd,4.6);E_,a,k=earth(420,(60,-120,-452),sd,30,-100);u,R,e,D=rigup(-1);h,f=crew(e);area((4,5,-3),(0,.8,0),4,120,(.4,.6,1));c=cam((0,8,2),(0,0,1),50,6,8);T_=1.9
    def up(t): R.location=(0,(t*26.8)%12,0);roll(D,t*80);k.rotation_euler=(0,0,.002*t);shotcam(c,(-6.8+.5*t,3.9,3.3-.2*t),(0,.45,-.1),t,54,(0,.8,0),.7,0,14)
    return up,T_
def M():  # you're in space: faces
    e,wh=inside('space');A_=backearth();h=make('guy');seat(h,0,None,.24);k=make('friend');seat(k,-.78,None,.24,-.53);c=cam((0,-1,1.2),(0,0,1.1),40,1,2.2);D=1.7
    def up(t):
        n=sm((t-.1)/.5);drivepose(h,WC,t,0,(0,lr(0,8,n)),(-2-6*n,0,8*n),2);h.expr({'shock':.45,'smile':.55},eye_closure=blink(t,.9));sidepose(k,(-4*n,0,-14*n),(-2,-8*n));k.expr({'shock':.55,'smile':.5});h.apply();k.apply();A_.rotation_euler.z+=0;f=face_at(h);shotcam(c,(-.36+.05*t,-1.42,1.27),(-.38,.2,1.08),t,66,f,.6,0,15)
    return up,D
def N():  # road sign: 62 miles
    desert();P=climb(70,-60);road(P,-40,400);S_=empty((1.0,-14,0));w=3.6;par([pic(w,w*760/1200,MY+'dr_sign1.png',(0,-.0,3.2)),box(w+.02,.05,w*760/1200+.02,plain((.4,.41,.42),.4,1),(0,.035,3.2),bev=.01),cyl(.06,.06,3.4,plain((.4,.41,.42),.4,1),(-1.2,.10,1.3)),cyl(.06,.06,3.4,plain((.4,.41,.42),.4,1),(1.2,.10,1.3))],S_);S_.location=(-4.6,-15,0);S_.rotation_euler=(0,0,rad(180-6));e,D=autocar();h,f=crew(e);area((-3.0,-7,4),(-4.6,-15,3),2.5,190,(1,.85,.68));c=cam((0,8,2),(0,0,1),50,6,6);T_=2.5
    def up(t): s=-2+t*15;on(e,P,s);roll(D,s/WR);shotcam(c,(-2.9-.1*t,-4.6-.7*t,1.75),(-3.75,-15,3.3),t,56,(-4.6,-15,3.2),.8,0,16)
    return up,T_
def beachguy():
    CAST['bg']={**CAST['friend'],'skin':'young_asian_male','race':{'asian':1},'brow':'eyebrow001','tex':{'male_casualsuit04':'tee_blue.jpg'},'st':dict(style='fringe',color=(.012,.010,.009),seed=6,scale=.9),'muscle':.5};h=make('bg');return h
def O1():  # space 62, beach 300
    desert((.5,.8,.35));S_=empty((0,0,0));w=2.5;q=w*900/1400;par([pic(w,q,MY+'dr_sign2.png',(0,0,2.55)),box(w+.02,.05,q+.02,plain((.4,.41,.42),.4,1),(0,.035,2.55),bev=.01),cyl(.05,.05,3,plain((.4,.41,.42),.4,1),(-.8,.10,1.0)),cyl(.05,.05,3,plain((.4,.41,.42),.4,1),(.8,.10,1.0))],S_);S_.location=(10.4,-20,0)
    h=beachguy();h.rig.location=(9.95,-22.2,0);h.rig.rotation_euler=(0,0,rad(186));m=[plain((.80,.12,.08),.35,0,.8),plain((.80,.78,.72),.35,0,.8)];RG=empty();R_,r_=.33,.095
    for i in range(8):
        a=[i*math.pi/4+j*math.pi/4/8 for j in range(9)];par([tube([(R_*math.cos(x),R_*math.sin(x),0) for x in a],r_,m[i%2])],RG)
    area((7.5,-25,3.0),(10,-21.5,1.6),1.6,150,(1,.85,.68));c=cam((0,8,2),(0,0,1),50,6,3.5);D=2.35
    def up(t):
        n=kf(t,(0,0),(.35,0),(.7,1),(1.35,1),(1.7,.25));h.reset();h.stand();h.head(-16,lr(0,6,n),lr(-6,-14,n));h.spine(-2,0,0);h.look(-4,0);RG.location=V(h.rig.location)+V((0,0,.98));RG.rotation_euler=(rad(6),rad(-5),.3)
        for sd,s in(('L',1),('R',-1)): h.arm(sd,V((s*.43,-.05,1.10)),pole=(s,.6,.0),fingers=(-s*.1,-.8,-.55),palm=(-s*.3,0,-1));h.curl(sd,22,12)
        if t>.75:
            q=sm((t-.75)/.35);g,sh=h.fk('upperarm01.R');h.arm('R',V((-.43,-.05,1.10)).lerp(V((-.16,-.05,h.hgt-.06)),q),pole=(-1,-.1,.2),fingers=V((.1,-.8,-.55)).lerp(V((.75,.35,.55)),q),palm=V((.3,0,-1)).lerp(V((.35,.3,-.9)),q));h.curl('R',18,10)
        h.expr({'confused':1});h.apply();shotcam(c,(9.3+.12*t,-25.5+.1*t,1.55),(10.2,-20.5,2.0),t,57,(10.2,-21,2.3),.7,0,17)
    # the sign must face the camera (towards -y)
    return up,D
def O2():  # his face
    desert((.5,.8,.35));h=beachguy();h.rig.location=(9.95,-22.2,0);m=[plain((.80,.12,.08),.35,0,.8),plain((.80,.78,.72),.35,0,.8)];RG=empty();sg=plain((.01,.01,.012),.1,0,1)
    for i in range(8):
        a=[i*math.pi/4+j*math.pi/4/8 for j in range(9)];par([tube([(.33*math.cos(x),.33*math.sin(x),0) for x in a],.095,m[i%2])],RG)
    area((8.4,-24.4,2.4),(10,-22.2,1.5),.9,70,(1,.88,.72));area((11.4,-21.4,2.2),(10,-22.2,1.5),.6,45,(1,.6,.35));c=cam((0,8,2),(0,0,1),50,6,2.2);D=1.15
    def up(t):
        n=sm((t-.3)/.35);h.reset();h.stand();h.head(lr(-14,3,n),0,lr(12,-4,n));h.look(lr(-6,2,n),0);RG.location=V(h.rig.location)+V((0,0,1.02))
        for sd,s in(('L',1),('R',-1)): h.arm(sd,V((s*.43,-.05,1.14)),pole=(s,.6,.0),fingers=(-s*.1,-.8,-.55),palm=(-s*.3,0,-1));h.curl(sd,22,12)
        h.expr({'confused':.9*(1-n),'smile':.6*n},eyebrows_up=.8*n,eye_closure=blink(t,.32));h.apply();f=face_at(h);shotcam(c,(f.x-.25,f.y-1.35+.1*t,f.z-.05),(f.x,f.y,f.z-.16),t,38,f,.7,0,18)
    return up,D
def P1():  # the Space Station
    sd=(-.75,.3,.55);spacelight(sd,4.6);E_,a,k=earth(300,(70,-150,-395),sd,20,-60);u,R,e,D=rigup(-1);h,f=crew(e);S_=station((0,0,0),.17);area((4,5,-3),(0,.8,0),4,100,(.4,.6,1));c=cam((0,8,2),(0,0,1),50,6,9);T_=2.0
    def up(t): R.location=(0,(t*26.8)%12,0);roll(D,t*80);S_.location=aim((-7.6,3.3,-2.2),(0,.6,1.4),-9.5+1.5*t,8,66);S_.rotation_euler=(rad(24),rad(-14),rad(28+2*t));shotcam(c,(-7.6+.3*t,3.3,-2.2+.3*t),(0,.6,1.4),t,54,(0,.8,0),.7,0,19)
    return up,T_
def P2():  # both wave at the station
    e,wh=inside('space');backearth(lon=-60);h=make('guy');seat(h,0,None,.24);k=make('friend');seat(k,-.78,None,.24,-.53);c=cam((0,-1,1.2),(0,0,1.1),40,1,2.4);D=1.4
    def up(t):
        w=math.sin(t*13);v=math.sin(t*12+1.5);drivepose(h,WC,t,0,(-3,6),(-5,0,6),2,one=1);h.arm('R',V((-.30,-.12,1.18))-V(h.rig.location),pole=(-.6,.4,-1),fingers=(-.05+.30*w,-.10,1),palm=(0,-1,-.05));h.curl('R',7,6,3);h.expr({'grin':.95},eye_closure=blink(t,.8));sidepose(k,(-5,0,-4),(-3,-4));hold(k,'L',(-.50,-.12,1.16),pole=(.6,.4,-1),fingers=(.05+.30*v,-.10,1),palm=(0,-1,-.05));k.curl('L',7,6,3);k.expr({'grin':.9});h.apply();k.apply();f=face_at(h);shotcam(c,(-.36+.05*t,-1.42,1.27),(-.38,.2,1.08),t,66,f,.7,0,20)
    return up,D
def Q_():  # keep driving
    sd=(.55,.4,.6);spacelight(sd,4.2);E_,a,k=earth(26,(-26,-60,-78),sd,10,-20,200);u,R,e,D=rigup(1);h,f=crew(e);area((-3,6,-5),(0,.8,0),3,90,(1,.5,.3));c=cam((0,8,2),(0,0,1),50,6,6);T_=1.5
    def up(t): R.location=(0,(t*26.8)%12,0);roll(D,t*80);shotcam(c,(4.6-.3*t,5.2,6.6),(.2,.3,-1.1),t,54,(0,.8,1),.8,0,21)
    return up,T_
def R1():  # day and night
    space_world(1,60);e,wh=cabin();h=make('guy',hi=1);seat(h,0,None,.24);k1=area((1.5,-1.3,1.6),(0,.15,1.15),.5,22,(1,.9,.75));k2=area((-1.2,-.6,1.5),(0,.15,1.15),.5,9,(.35,.5,1));area((0,1.3,1.6),(0,.2,1.2),.5,8,(.5,.7,1));c=cam((0,-1,1.2),(0,0,1.1),40,1,2.0);D=1.4
    def up(t):
        q=(t*2.35)%1;d=max(0,math.sin(q*math.pi*2));k1.location=(2*math.cos(q*math.pi*2),-1.3,1.0+1.3*d);k1.data.energy=34*d**.6;k2.data.energy=38+26*(1-d);y=kf(t,(0,0),(.35,0),(.75,1),(1.1,1),(1.35,.2));drivepose(h,WC,t,0,(4,0),(3-12*y,3*y,4),3);h.expr({'tired':.75*(1-y),'yawn':y*.70},eye_closure=.22*y);h.apply();f=face_at(h);shotcam(c,(f.x-.22,f.y-.92+.05*t,f.z-.02),(f.x-.01,f.y,f.z-.10),t,37,f,.7,0,22)
    return up,D
def R2():  # no breaks: the friend is out cold
    e,wh=inside('space');k=make('friend');seat(k,-.78,None,.24,-.53);h=make('guy');seat(h,0,None,.24);c=cam((0,-1,1.2),(0,0,1.1),40,1,2.0);D=1.05
    def up(t):
        b=math.sin(t*3.2);sidepose(k,(8+1.5*b,17,12),(0,0),(8,6,0));k.expr({'sleep':1},mouth_open=.38+.08*b);drivepose(h,WC,t,0,(3,0),(3,0,-2));h.expr({'tired':.8});h.apply();k.apply();f=face_at(k);shotcam(c,(f.x+.16,f.y-.98,f.z+.02),(f.x+.05,f.y,f.z-.10),t,42,f,.7,3,23)
    return up,D
def S1():  # the Moon through the windscreen
    spacelight((.8,.35,.4),0);sd=(.75,.45,.35);sun(sd,3.6,(1,.98,.95));mo=moon(24,(-1,-128,13));e,wh=cabin();h=make('guy');seat(h,0,None,.24);k=make('friend');seat(k,-.78,None,.24,-.53);R=road(None,-10,150,glowy=1);R.location=(0,0,-.45);area((-.4,-.55,.95),(-.4,.3,1.1),.3,1.2,(.4,.75,1));area((.9,1.0,1.5),(-.2,.2,1.1),.4,3,(1,.8,.6));drivepose(h,WC);h.apply();sidepose(k);k.apply();c=cam((0,1,1.2),(0,0,1.1),40,1,5.6);D=1.2
    def up(t): R.location=(0,(t*26.8)%12,-.45);drivepose(h,WC,t,0,(0,0),(-3,0,-3));h.apply();sidepose(k,(-4,0,6));k.apply();mo.location=(1.5,-128+16*t,9+1*t);shotcam(c,(-.39,.40-.08*t,1.13),(-.36,-1.4,1.145),t,66,(-.3,-6,1.2),.5,0,24)
    return up,D
def S2():  # arriving at the Moon
    sd=(-.65,.55,.4);spacelight(sd,5);mo=moon(78,(0,0,0),6,10,384);u,R,e,D=rigup(-1);h,f=crew(e);area((5,5,-3),(0,.8,0),3,70,(.8,.85,1));c=cam((0,8,2),(0,0,1),50,6,9);T_=1.7
    def up(t): R.location=(0,(t*26.8)%12,0);roll(D,t*80);mo.location=aim((-6.6,4.0,-5.4),(0,.5,2.4),2,13-2*t,300);shotcam(c,(-6.6+.4*t,4.0,-5.4+.4*t),(0,.5,2.4),t,56,(0,.8,0),.7,0,25)
    return up,T_
def T1():  # fuel gauge dives
    nd=dash('dr_fuel.png');c=cam((0,-.5,0),(0,0,0),30,.5,3.5);D=1.8
    def up(t): v=lr(1,.03,sm(t/1.45));nd.rotation_euler=(0,-rad(225-270*v),0);shotcam(c,(-.10+.04*t,-.42+.03*t,.05),(.0,0,-.005),t,46,(0,0,0),.35,5-3*t,26)
    return up,D
def T2():  # eight thousand gallons = 146 drums
    hdri('park',.8,200);floor(80,80,paint((.20,.20,.19),.85,.6,30));sun((.6,-.8,.7),2.6,(1,.88,.72));rn=np.random.default_rng(2);rd=plain((.42,.035,.02),.34,.2,.5);bk=plain((.05,.05,.055),.5,.5);d0=lathe([(0,0),(.285,0),(.292,.012),(.288,.03),(.285,.29),(.294,.30),(.285,.31),(.285,.58),(.294,.59),(.285,.60),(.288,.86),(.292,.88),(.284,.888),(.278,.872),(0,.872)],rd,n=40);cap_=cyl(.03,.03,.02,bk,(.18,0,.88));n=0
    lay=[(z,r,x) for z in range(5) for r in range(4) for x in range(8)][:146]
    for z,r,x in lay:
        o=link(bpy.data.objects.new('dr',d0.data));o.location=((x-3.5)*.605+rn.normal(0,.008),1.2+r*.605+rn.normal(0,.008),z*.888);o.rotation_euler=(0,0,rn.uniform(0,6));q=link(bpy.data.objects.new('cp',cap_.data));q.location=V(o.location)+V((.18*math.cos(o.rotation_euler.z),.18*math.sin(o.rotation_euler.z),.88))
    d0.hide_render=cap_.hide_render=True;h=make('guy');h.rig.location=(.35,-1.1,0);h.rig.rotation_euler=(0,0,rad(180));e,D=autocar(lights=0,loc=(-2.4,-1.3,0));area((-2.5,-4.5,3.2),(0,1,2),2,130,(1,.88,.74));c=cam((0,8,2),(0,0,1),50,6,5.6);D_=2.1
    def up(t):
        n=sm((t-.05)/.4);h.reset();h.stand();h.spine(-5*n,0,0);h.head(-18*n,0,6*math.sin(t*1.5));
        for sd,s in(('L',1),('R',-1)): a=h.fk('wrist.'+sd)[1];b=V((s*.13,.03,h.hgt+.005));h.arm(sd,V(a).lerp(b,n),pole=(s,-.1,.2),fingers=V((0,-.1,-1)).lerp(V((-s*.8,.3,.25)),n),palm=V((-s,0,0)).lerp(V((-s*.15,.1,-1)),n));h.curl(sd,14,8)
        h.apply();shotcam(c,(.9-.2*t,-5.6-.25*t,1.25),(.02,.4,lr(1.9,2.15,t/D_)),t,56,(0,1,2),.7,0,27)
    return up,D_
def U1():  # the Sun
    space_world(.5,20);q=((7,3.8,-5.2),(0,.4,2.6));S_,nz_=suncore(52,aim(*q,-2,11,200),(1,.10,.004),(1,.42,.05),2.6,8);halo(115,aim(*q,-2,11,240),q[0],(1,.42,.10),2.2,2.6);u,R,e,D=rigup(1,.55,(1,.6,.3));h,f=crew(e);area((-6,-10,8),(0,.8,0),6,900,(1,.62,.28));area((5,6,-3),(0,.8,0),4,60,(.5,.6,1));c=cam((0,8,2),(0,0,1),50,6,9);T_=1.4
    def up(t): R.location=(0,(t*26.8)%12,0);roll(D,t*80);nz_.inputs['W'].default_value=t*.12;shotcam(c,(7-.4*t,3.8,-5.2+.3*t),(0,.4,2.6),t,56,(0,.8,0),.8,0,28)
    return up,T_
def U2():  # 177 years later
    e,wh=inside('space');h=make('old',hi=1);seat(h,0,None,.24);o=bpy.data.objects['old_male_casualsuit06'];m=o.modifiers.new('p','DISPLACE');m.strength=.009;m.mid_level=0;b=bpy.data.objects['old_body'];g=b.vertex_groups.new(name='tuck');g.add([v.index for v in b.data.vertices if abs(v.co.x)<.25 and .95<v.co.z<1.43 and v.co.y>-.13],1,'REPLACE');m=b.modifiers.new('t','DISPLACE');m.strength=-.025;m.mid_level=0;m.vertex_group='tuck';c=cam((0,-1,1.2),(0,0,1.1),40,1,2.0);area((1.2,-1.6,1.1),(0,.2,1.1),.5,10,(1,.55,.2));D=2.4
    def up(t):
        q=sm((t-1.0)/.5);sh=.6*math.sin(t*17);drivepose(h,WC,t,.1*math.sin(t*11),(4,lr(0,-5,q)),(8-5*q+sh*.4,2,lr(3,-9,q)),12);h.expr({'tired':.35,'smile':.6*q},eye_closure=blink(t,.6)*.7,eyebrows_up=.5*q);h.apply();f=face_at(h);shotcam(c,(f.x-.24+.03*t,f.y-.98+.06*t,f.z-.03),(f.x-.01,f.y,f.z-.10),t,38,f,.7,0,29)
    return up,D
def kids():
    e,wh=inside('space');k=make('kid');k.rig.location=(0,.13,-.10);g=make('girl');g.rig.location=(-.76,.20,-.10);return e,wh,k,g
def kidpose(k,wc=None,hd=(0,0,0),look=(0,0)):
    k.reset();k.rot('root',-2,0,0);k.spine(4,0,0);k.head(*hd);k.look(*look);z=.50-k.rig.location.z
    for sd,s in(('L',1),('R',-1)):
        a=k.H['foot.'+sd];k.leg(sd,(s*.10,-.36,.24),foot=(-10,0,s*5))
        if wc is not None: q=wc+V((s*.155,.02,.10));k.arm(sd,q+V((s*.02,.09,-.02))-V(k.rig.location),pole=(s,.5,-.9),fingers=(-s*.35,-1,.35),palm=(-s*.4,-.3,-1));k.curl(sd,42,22)
        else: k.arm(sd,V((s*.13,-.20,.76)),pole=(s,.6,-.5),fingers=(-s*.25,-1,-.12),palm=(0,0,-1));k.curl(sd,16,8)
def V1():  # great-great-grandkids at the wheel
    e,wh,k,g=kids();c=cam((0,-1,1.2),(0,0,1.1),40,1,2.4);D=2.35
    def up(t):
        tr=math.sin(t*4.5);kidpose(k,WC,(-3,3*tr,-3),(-2,0));k.expr({'grin':.9},eye_closure=blink(t,.7));kidpose(g,None,(-2,0,12),(0,10));g.expr({'smile':.8},mouth_open=.12*max(0,math.sin(t*10)),eye_closure=blink(t,1.4));wh.rotation_euler=(rad(-68),0,rad(-9*tr));k.apply();g.apply();f=face_at(k);shotcam(c,(-.36+.05*t,-1.42+.05*t,1.24),(-.36,.2,.97),t,66,f,.8,2*tr,30)
    return up,D
def V2():
    e,wh,k,g=kids();c=cam((0,-1,1.2),(0,0,1.1),40,1,2.0);D=1.6
    def up(t):
        n=sm((t-.3)/.4);kidpose(g,None,(-6,0,lr(16,2,n)),(-3,0));g.expr({'shock':.45*n,'grin':.75},eye_closure=blink(t,.35));kidpose(k,WC,(-2,0,-8),(0,-6));k.expr({'grin':.8});g.apply();k.apply();f=face_at(g);shotcam(c,(f.x+.22,f.y-1.0+.06*t,f.z+.0),(f.x+.03,f.y,f.z-.12),t,42,f,.7,0,31)
    return up,D
def W1():  # the nearest star, far away
    space_world(1.6,140);u,R,e,D=rigup(-1,.6);h,f=crew(e);q=((-7.2,4.0,-4.6),(0,.4,2.4));suncore(1.5,aim(*q,-9,15,160),(1,.06,.01),(1,.25,.08),6,6);halo(15,aim(*q,-9,15,163),q[0],(1,.22,.08),1.7,3);area((3,6,-5),(0,.8,0),3,110,(.6,.7,1));area((-4,-4,6),(0,.8,0),3,90,(1,.35,.2));c=cam((0,8,2),(0,0,1),50,6,7);T_=2.3
    def up(t): R.location=(0,(t*26.8)%12,0);roll(D,t*80);shotcam(c,(-7.2+.3*t,4.0,-4.6+.3*t),(0,.4,2.4),t,56,(0,.8,0),.7,0,32)
    return up,T_
def W2():  # a red dwarf fills the sky
    space_world(1.0,140);q=((7.4,4.4,-4.4),(0,.4,2.4));S_,nz_=suncore(44,aim(*q,3,9,200),(.42,.006,.001),(1,.10,.015),2.4,9);halo(105,aim(*q,3,9,240),q[0],(1,.14,.04),1.6,2.6);u,R,e,D=rigup(1,.5,(1,.42,.25));area((-6,-10,8),(0,.8,0),6,520,(1,.30,.14));area((5,6,-3),(0,.8,0),4,50,(.5,.6,1));h,f=crew(e);c=cam((0,8,2),(0,0,1),50,6,9);T_=2.6
    def up(t): R.location=(0,(t*26.8)%12,0);roll(D,t*80);nz_.inputs['W'].default_value=t*.10;shotcam(c,(7.4-.4*t,4.4,-4.4+.3*t),(0,.4,2.4),t,56,(0,.8,0),.8,0,33)
    return up,T_
def X():  # no bathroom stops
    e,wh=inside('space');k=make('friend');seat(k,-.78,None,.24,-.53);h=make('guy');seat(h,0,None,.24);c=cam((0,-1,1.2),(0,0,1.1),40,1,2.4);D=2.1
    def up(t):
        w=math.sin(t*15);sidepose(k,(-2+3*w*.3,4*w*.4,8),(-4,6*(t>.9)),(15,2.5*w,3*w))
        for sd,s in(('L',1),('R',-1)): a=k.H['foot.'+sd];k.leg(sd,(s*.045,-.50,a.z+.46+.02*w*s),pole=(-s*.35,-1,.25),foot=(-10,0,-s*10));hold(k,sd,V((-.78+s*.140,-.125,.665)),pole=(s,.3,-.4),fingers=(-s*.5,-.75,-.45),palm=(-s*.35,.1,-1));k.curl(sd,26,12)
        k.expr({'worry':.6},mouth_retraction=.9,mouth_parling=.95,mouth_open=.10,eye_closure=.25+.3*(math.sin(t*4)>.3),eyebrows_inner_up=1.0,eyebrows_up=.3);drivepose(h,WC,t,0,(3,-9),(2,0,-15),3);h.expr({'worry':.35,'confused':.5});h.apply();k.apply();f=face_at(k);shotcam(c,(-.50,-1.12+.03*t,1.26),(-.70,.12,.97),t,52,f,1.0,0,34)
    return up,D
def Y1():  # home: space isn't far away
    sd=(.55,.45,.65);spacelight(sd,4.4);E_,a,k=earth(420,(-90,-190,-448),sd,38,-20);u,R,e,D=rigup(1);h,f=crew(e);area((4,5,-3),(0,.8,0),4,100,(.4,.6,1));c=cam((0,8,2),(0,0,1),50,6,8);T_=2.2
    def up(t): R.location=(0,(t*26.8)%12,0);roll(D,t*80);k.rotation_euler=(0,0,.002*t);shotcam(c,(6.8-.4*t,3.9,3.4),(0,.45,-.1),t,54,(0,.8,0),.6,0,35)
    return up,T_
def Y2():  # everything in it is
    sd=(-.7,.35,.5);spacelight(sd,4.4);E_,a,k=earth(9,(62,-22,-44),sd,20,-90,160);u,R,e,D=rigup(-1);h,f=crew(e);area((3,6,-4),(0,.8,0),3,80,(.7,.8,1));c=cam((0,8,2),(0,0,1),50,6,7);T_=3.7
    def up(t): R.location=(0,(t*26.8)%12,0);roll(D,t*80);k_=sm(t/3.6)*.75+.25*t/3.6;q=V((-1,.52,.42)).normalized();shotcam(c,V((0,.6,.4))+q*lr(8.5,34,k_),V((0,.6,.4)).lerp(V((0,2.6,-3)),k_),t,52,(0,.8,0),.6,0,36)
    return up,T_
FN=dict(A=A,B=B,C=C,C2=C2,D1=D1,E=E,F1=F1,F2=F2,G2=G2,G=G,H=H,K_=K_,J1=J1,J2=J2,D2=D2,M=M,N=N,O1=O1,O2=O2,P1=P1,P2=P2,Q=Q_,R1=R1,R2=R2,S1=S1,S2=S2,T1=T1,T2=T2,U1=U1,U2=U2,V1=V1,V2=V2,W1=W1,W2=W2,X=X,Y1=Y1,Y2=Y2,L=None)
SPEED=1.0
def L_():  # five minutes later: dark blue sky, the horizon starts to bend
    hdri('sky',.8,0,cam=[(-1,(.40,.56,.86)),(-.16,(.62,.78,1.0)),(-.10,(.45,.66,1.0)),(.02,(.08,.20,.58)),(.25,(.012,.035,.17)),(1,(.002,.006,.04))]);sun((.6,.5,.55),4.6,(1,.95,.88));cs=cloudsea(-250,2600,40,6,(.62,.78,1.0),(300,1700));u=empty((0,0,0),(-90,0,0));r=road(None,-60,120,w=3.3,cx=0);r.parent=u;e,D=autocar();e.parent=u;h,f=crew(e);c=cam((0,8,2),(0,0,1),50,6,8);D_=3.0
    def up(t): r.location=(0,(t*26.8)%12,0);roll(D,t*80);shotcam(c,(7.4-.5*t,3.6,.8+.3*t),(0,.7,.1),t,50,(0,.8,0),.8,0,37)
    return up,D_
FN['L']=L_
CUTS=[('A',0,0),('B',2.0,0),('C',3.88,0),('C2',4.84,0),('D1',6.42,0),('E',7.34,0),('F1',8.46,0),('F2',9.26,0),('G2',10.8,0),('G',12.46,0),('H',13.3,0),('L',14.82,0),('J1',17.72,0),('J2',18.62,0),('D2',20.06,0),('K_',21.94,0),('M',23.82,0),('N',25.42,0),('O1',28.38,0),('O2',30.6,0),('P1',31.6,0),('P2',33.5,0),('Q',34.8,0),('R1',36.22,0),('R2',37.5,0),('S1',38.46,0),('S2',39.5,0),('T1',41.02,0),('T2',42.7,0),('U1',45.72,0),('U2',47.0,0),('V1',49.27,0),('V2',51.5,0),('W1',53.04,0),('W2',55.26,0),('X',57.8,0),('Y1',59.88,0),('Y2',61.96,0)]
