# "What if every mosquito vanished overnight?"  Macro shots are in millimetres, rooms in metres.
from bugs import *
from bugs import _nm
from scans import scan
import land,sets
TXT=MY
CAST['friend']={**CAST['friend'],'brow':'eyebrow009'}
CAST['kid']=dict(male=1,age=9,muscle=.45,weight=.46,height=.5,race={'african':1},skin='young_african_male',eyes='darkbrown',brow='eyebrow009',outfit='male_casualsuit04',tex={'male_casualsuit04':'tee_blue.jpg'},shoes='shoes06',st=dict(style='crop',color=(.008,.006,.005),seed=9,scale=.55),d={**EY})
CAST['mum']=dict(male=0,age=34,muscle=.45,weight=.5,height=.5,race={'african':1},skin='young_african_female',eyes='darkbrown',brow='eyebrow010',lash='eyelashes03',outfit='female_casualsuit01',tex={'female_casualsuit01':'wtee_teal.jpg'},shoes='shoes04',hair=('braid01',(.05,.035,.03)),d={**EY})
CAST['wo2']={**CAST['woman'],'skin':'young_asian_female','race':{'asian':1},'hair':('toigo_curled_under_bob',(.07,.05,.05)),'eyes':'darkbrown','tex':{'female_casualsuit01':'wtee_rose.jpg'}}
CAST['sci']={**CAST['doc'],'outfit':'male_elegantsuit01'}
def art():
    if os.path.exists(MY+'ms_clock.png'): return
    F=ImageFont.truetype(DV,1) if 0 else None;f=ImageFont.truetype(DV.replace('DejaVuSans-Bold','DejaVuSansMono-Bold'),170);im=Image.new('RGB',(512,208),(6,1,1));ImageDraw.Draw(im).text((256,100),'3:00',font=f,fill=(255,40,24),anchor='mm');g=im.filter(ImageFilter.GaussianBlur(14));Image.fromarray(np.clip(np.asarray(im).astype(int)+np.asarray(g),0,255).astype('uint8')).save(MY+'ms_clock.png')
    if not os.path.exists(MY+'tee_blue.jpg'): A=np.asarray(Image.open(MY+'tee_red.jpg').convert('RGB')).astype(float);r=(A[...,0]>A[...,2]*1.6)&(A[...,0]>40);B=A.copy();B[r]=(A[...,0][r][:,None]/120)*np.array([44,84,140]);Image.fromarray(B.clip(0,255).astype('uint8')).save(MY+'tee_blue.jpg',quality=93)
    A=np.asarray(Image.open(MY+'wtee.jpg').convert('RGB')).astype(float);r=(A[...,0]>A[...,2]*1.5)&(A[...,0]>60)
    for n,k in(('teal',(40,118,112)),('rose',(168,78,84))): B=A.copy();B[r]=(A[...,0][r][:,None]/188)*np.array(k);Image.fromarray(B.clip(0,255).astype('uint8')).save(MY+f'wtee_{n}.jpg',quality=93)
    c=[(74,128,62),(62,112,160),(196,120,40),(150,60,50),(110,84,150),(60,130,130)]   # little nature pictures for the block tower
    for i in range(6):
        im=Image.new('RGB',(600,300),(214,176,120));d=ImageDraw.Draw(im);k=c[i]
        if i==0: d.pieslice((190,40,410,400),200,340,fill=k);d.ellipse((230,60,370,240),fill=k);d.line((300,70,300,270),fill=(214,176,120),width=8)   # leaf
        if i==1: d.ellipse((190,95,370,205),fill=k);d.polygon([(350,150),(430,90),(430,210)],fill=k);d.ellipse((222,130,240,148),fill='white')  # fish
        if i==2: d.ellipse((220,110,370,215),fill=k);d.ellipse((345,75,410,140),fill=k);d.polygon([(405,100),(440,110),(405,120)],fill=(90,60,30));d.polygon([(230,150),(150,110),(180,190)],fill=k)  # bird
        if i==3:
            for a in range(6): x=300+58*math.cos(a*math.pi/3);y=150+58*math.sin(a*math.pi/3);d.ellipse((x-38,y-38,x+38,y+38),fill=k)
            d.ellipse((272,122,328,178),fill=(230,190,60))
        if i==4: d.polygon([(300,60),(190,200),(410,200)],fill=k);d.rectangle((284,200,316,262),fill=(100,66,40))
        if i==5: [d.line([(170+x,130+j*40+16*math.sin(x/22+j)) for x in range(0,260,6)],fill=k,width=14) for j in range(3)]
        im.save(MY+f'ms_block{i}.png')
art()
MM=lambda *a:area(*a)
def mlight(warm=1,k=1):  # macro light, millimetres
    area((-14,-10,16),(0,0,2),8,5200*k,(1,.86,.70) if warm else (.85,.92,1));area((14,10,13),(0,0,2),8,5600*k,(.55,.75,1));area((2,-16,6),(0,0,2),6,900*k,(1,.95,.9))
def bg(cols=((.05,.09,.05),(.16,.24,.10)),y=60,n=14,seed=1,r=(3,9),x=40,z=34,e=(.3,1.3)):  # soft glows far behind a macro subject, no hard edges
    rn=np.random.default_rng(seed)
    for i in range(n): c=V(cols[0]).lerp(V(cols[1]),rn.random());p=V((rn.uniform(-x,x),y+i*.05*y/60+rn.uniform(0,.02)*y,rn.uniform(-z,z)));halo(rn.uniform(*r)*2.6,p,p+V((0,-1,0)),tuple(c),rn.uniform(*e)*.8,1.3)
def A():  # drinking on an arm
    world((.05,.07,.09),1);skin(46,2,hairs=60);m,D=mosquito(1,'bite',0);D['wings'].still(64,10,0);mlight();bg(((.02,.05,.07),(.10,.16,.15)));c=cam((9,-10,5),(0,0,2),42,13,16);T_=2.1
    def up(t):
        D['fill'](sm((t+.35)/2.3)*.95);D['head'].rotation_euler=(rad(1.5*math.sin(t*7)),0,0);k=t/T_;shotcam(c,(lr(9.5,6.8,k),lr(-11,-10.4,k),lr(5.2,3.9,k)),(lr(-.2,.1,k),-.2,lr(1.7,1.9,k)),t,lr(46,40,k),(.2,-1.1,1.9),6,1,1)
    return up,T_
def swarm(n,seed,box_,fine=.10,sc=(1,1)):
    rn=np.random.default_rng(seed);S_=[]
    for i in range(n): m,D=mosquito(1,'fly',0,fine=fine if i>2 else .35);p=V([rn.uniform(a,b) for a,b in box_]);m.rotation_euler=(rad(rn.uniform(-15,12)),rad(rn.uniform(-14,14)),rad(rn.uniform(-70,70)));S_.append((m,D,p,rn.uniform(0,6.28,4),rn.uniform(.3,1)))
    return S_
def fly(S_,t):
    for m,D,p,f,s in S_: m.location=p+V((1.5*math.sin(t*3.1*s+f[0]),1.2*math.sin(t*2.3*s+f[1]),1.6*math.sin(t*3.7*s+f[2])));D['wings'].beat(t*151+f[3])
def B():  # a cloud of them turns to dust
    world((.10,.07,.10),1);S_=swarm(11,4,((-11,11),(-5,34),(-14,15)));mlight(1,.9);bg(((.25,.09,.03),(.8,.38,.12)),90,23,3,(4,12),60,50,(.4,1.6));rn=np.random.default_rng(1);du=plain((.42,.36,.30),.8);me=bpy.data.meshes.new('d');bm=bmesh.new();bmesh.ops.create_icosphere(bm,subdivisions=1,radius=.075);bm.to_mesh(me);bm.free();me.materials.append(du);P=[]
    for i,(m,D,p,f,s) in enumerate(S_):
        for j in range(70): o=link(bpy.data.objects.new('du',me));q=V(rn.normal(0,1,3));P.append((o,i,V((q.x*1.1,q.y*1.9,q.z*1.0)),V(rn.normal(0,1,3))*2.2+V((0,0,1.5)),rn.uniform(.5,1.6)))
    c=cam((0,-22,0),(0,0,0),50,22,14);T_=1.45
    def up(t):
        fly(S_,t);g=[.28+.055*i for i in range(len(S_))]
        for i,(m,D,p,f,s) in enumerate(S_): k=cl((t-g[i])/.16);m.scale=[max(1e-4,1-k)]*3
        for o,i,a,v,s in P: u=t-g[i]-.03;o.hide_render=u<=0 or u>1.0;o.location=S_[i][0].location+a*(1+.5*max(0,u))+v*max(0,u)**.7;o.scale=[s*max(0,1-u/1.0)+1e-4]*3
        shotcam(c,(1.5-t,-23+1.5*t,.5),(0,0,0),t,46,(0,-1,0),14,0,2)
    return up,T_
def bedroom(txt='ms_clock.png'):
    world((.10,.16,.32),.10);wd=wood();wl=paint((.10,.16,.20));wall(4.6,2.7,wl,(2.0,-.3,0),-90,(0.55,1.45,1.0,1.25),plain((.6,.59,.55),.5));wall(4.6,2.7,wl,(0,1.32,0),0);floor(5,5,wood((.16,.08,.04),(.08,.035,.017),1,.38,'Y',.13));pic(3.4,3.4,TXT+'night.png',(3.6,-1.0,2.0),(90,0,-90),em=1.1);bed(wd=wd);stand((1.02,.92,0),wd);lamp((1.16,1.04,.6));par([box(.23,.09,.10,plain((.02,.02,.022),.3,0,.4),(0,0,.05),bev=.018,seg=4),pic(.195,.079,TXT+txt,(0,-.0457,.05),em=2.6)],empty((.93,.80,.6),(0,0,-58)));frame(.42,.42,TXT+'pic1.png',(0,1.30,1.62))
def cover(h,c=(.055,.095,.17),y=-.27,l=1.62):
    bpy.context.view_layer.update()
    for o in [h.body]+h.parts: o.modifiers['sub'].show_viewport=False
    if hasattr(h,'strands'): h.strands.hide_viewport=True
    if hasattr(h,'hair'): h.hair.hide_viewport=True
    cs=solidcopy([h.body]+h.parts);m=box(1.40,2.0,.24,None,(0,0,.40));m.hide_render=True;cloth(1.95,l,fabric(c,700),(0,y,1.00),cs+[m],34)
    for o in cs+[m]: bpy.data.objects.remove(o)
    for q in('strands','hair'):
        if hasattr(h,q): getattr(h,q).hide_viewport=False
def lie(h):
    for sd,x in(('L',1),('R',-1)): g,s=h.fk('upperarm01.'+sd);h.arm(sd,(x*.10,-.215,h.hgt*.62),pole=(x,.35,-.25),fingers=(-x*1,.0,.12),palm=(0,.9,-.2));h.curl(sd,14,8);a=h.H['foot.'+sd];h.leg(sd,(x*.10,a.y,a.z),foot=(28,0,x*14))
def C():  # finally!
    sets.livingroom();h=make('guy');h.rig.location=(0,.42,-.40);k=make('friend');k.rig.location=(.62,.44,-.44);area((-1.5,-1.9,2.0),(0,.3,1.0),1.0,46,(1,.90,.78));area((1.7,-.9,1.7),(0,.3,1.0),.6,18,(.65,.78,1));c=cam((0,-1.4,1.3),(0,.5,1.2),30,1.5,2.0);D=2.1
    def up(t):
        n=sm((t-.98)/.16);b=n*.035*abs(math.sin(t*11));h.reset();sit(h,.15,-.46,.40,lr(0,-4,n));h.loc=V((0,0,b));h.spine(lr(8,-7,n),0,0);h.head(lr(4,-12,n),lr(9,0,n),lr(-8,0,n));h.look(lr(-9,0,n),lr(8,0,n));rest(h,.22,-.33,.60)
        if n>0 or 1:
            q=h.fk('wrist.R')[1];ch=V(face_at(h)-V(h.rig.location))+V((-.045,-.115,-.235));p0=ch;hu=V((-.34,-.08,1.93+.05*math.sin(t*14)));h.arm('R',V(p0).lerp(hu,n),pole=V((-1,.1,-.9)),fingers=V((.55,.1,.8)).lerp(V((.05,0,1)),n),palm=V((.1,.95,.1)).lerp(V((.2,-1,0)),n));h.curl('R',lr(58,74,n),lr(20,40,n))
            q=h.fk('wrist.L')[1];hu=V((.34,-.08,1.93+.05*math.sin(t*14+1)));h.arm('L',V(q).lerp(hu,n),pole=(1,.2,-.6),fingers=V((-.25,-1,-.12)).lerp(V((-.05,0,1)),n),palm=V((0,0,-1)).lerp(V((-.2,-1,0)),n));h.curl('L',lr(16,74,n),lr(8,40,n))
        h.expr({'confused':.6*(1-n),'grin':1.0*n},mouth_open=.35*n,eye_closure=blink(t,.4));h.apply();k.reset();sit(k,.15,-.46,.44,-3);rest(k,.22,-.33,.64);k.spine(4,0,0);k.head(-2,0,lr(14,-16,sm((t-1.05)/.25)));k.look(0,-8);k.expr({'calm':1-n,'grin':.9*n});k.apply();shotcam(c,(lr(-.02,.02,n),lr(-1.55,-1.85,n),1.26),(lr(.0,.12,n),.35,lr(1.24,1.33,n)),t,lr(33,45,n),face_at(h),.8,0,3)
    return up,D
def E():  # no more itching
    land.daysky(30,120,.14,3.4,.5);land.far((.05,.085,.03),0);gm=land.grassmat();rn=np.random.default_rng(1);land.blades(np.stack([rn.uniform(-3,3,16000),rn.uniform(.2,7,16000),np.zeros(16000)],1),.09,gm,.004);[land.tree((x,y,0),h_,i) for i,(x,y,h_) in enumerate(((-2.6,6,5),(1.9,7.5,6),(4,6,5)))];h=make('friend');h.rig.location=(0,0,0);bm=plain((.38,.05,.03),.5);area((-1.6,-1.8,2.2),(0,0,1.4),1,60,(1,.92,.8));c=cam((0,-2,1.5),(0,0,1.4),36,1.5,2.2);D=1.5
    def up(t):
        w=math.sin(t*34);h.reset();h.stand();h.spine(7,0,4);h.head(12,-3,10);h.look(8,6);h.arm('L',(.02,-.30,1.20),pole=(1,.3,-.5),fingers=(-1,-.25,.05),palm=(0,.2,-1));h.curl('L',22,12);h.arm('R',V((-.02+.05*w,-.33,1.315)),pole=(-1,.1,-.3),fingers=(.80,-.10,-.45),palm=(.1,-.1,-1));h.curl('R',46,20);h.expr({'worry':.5,'angry':.35},mouth_parling=.6,mouth_retraction=.5,eye_closure=blink(t,.8));h.apply();f=face_at(h);shotcam(c,(.40-.05*t,-1.55+.05*t,1.55),(.03,-.10,1.47),t,42,f,.9,0,4)
    return up,D
def F1():  # buzzing at the ear
    bedroom();h=make('guy',hi=1);h.rig.rotation_euler=(rad(-90),0,0);h.rig.location=(0,.74-h.eyeh.z-.05,.645);soft(.68,.44,.19,fabric((.60,.62,.66)),(0,.76,.60),dent=(0,-.02,.055),seed=2);h.reset();lie(h);h.apply();cover(h);m,D=mosquito(.0060,'fly',0,fine=.5);area((1.75,-.9,1.75),(0,.6,.6),1.0,64,(.50,.68,1.0));area((-1.5,-.5,1.7),(0,.75,.65),.9,14,(.62,.74,1));area((1.2,1.1,1.5),(.1,.75,.65),.35,6,(1,.62,.32));c=cam((-.98,.12,1.05),(0,.7,.7),30,1.1,6.0);T_=1.6
    def up(t):
        h.reset();h.head(6,8*sm((t-.7)/.3),6-14*sm((t-.75)/.25));h.look(0,0);
        lie(h)
        w=sm((t-.65)/.2);h.expr({'sleep':1-w,'angry':1.0*w},eyebrows_up=.0);h.apply();u=t*2.1;C0=V((-.80+.05*t,.27,1.00));p=C0.lerp(V((-.10,.62,.775)),.52)+V((.02*math.sin(u*2.2),.05*math.sin(u*1.3+.5),.055+.022*math.sin(u*3.1)));m.location=p;m.rotation_euler=(rad(-8),0,rad(205+30*math.sin(u*1.3)));D['wings'].beat(t*151);shotcam(c,C0,(-.10,.63,.765),t,34,p.lerp(V((-.10,.65,.76)),.35),.5,0,5)
    return up,T_
def F2():  # three in the morning
    bedroom();h=make('guy');h.rig.rotation_euler=(rad(-90),0,0);h.rig.location=(0,.74-h.eyeh.z-.05,.645);soft(.68,.44,.19,fabric((.60,.62,.66)),(0,.76,.60),dent=(0,-.02,.055),seed=2);h.reset();lie(h);h.apply();cover(h);area((1.75,-.9,1.75),(0,.6,.6),1.0,58,(.50,.68,1.0));area((-1.5,-.5,1.7),(0,.75,.65),.9,12,(.62,.74,1));area((1.2,1.1,1.5),(.1,.75,.65),.35,6,(1,.62,.32));m,D=mosquito(.0045,'fly',0,fine=.3);c=cam((-.98,.12,1.05),(0,.7,.7),30,1.1,4.0);T_=1.45
    def up(t):
        h.reset();r=math.sin(t*2.2+.4);h.head(4,-2,6+22*r);h.look(-4,10*math.sin(t*3.4+.8))
        lie(h)
        h.expr({'angry':.9,'tired':.35},eye_closure=blink(t,.9));h.apply();m.location=V((lr(-1.12,-1.0,t/T_),lr(-.02,.06,t/T_),1.19)).lerp(V((.10,.66,.76)),.42)+V((.05*math.sin(t*2.6),.05*math.cos(t*2.1),.05+.03*math.sin(t*5)));m.rotation_euler=(rad(-8),0,rad(120+60*math.cos(t*2.6)));D['wings'].beat(t*151);k=t/T_;p=V((lr(-1.12,-1.0,k),lr(-.02,.06,k),lr(1.22,1.16,k)));shotcam(c,p,(.16,.66,.72),t,37,(-.02,.73,.78),.6,0,6)
    return up,T_
def G1():  # much bigger than that: face to face
    world((.02,.03,.04),1);m,D=mosquito(1,'fly',0);mlight();area((0,8,9),(0,-1,0),5,5200,(.5,.75,1));bg(((.02,.05,.08),(.06,.14,.20)),70,20,5,(4,11),46,44,(.3,1.0));c=cam((0,-9,0),(0,0,0),40,8,18);T_=1.65
    def up(t): m.location=(.25*math.sin(t*4),0,.25*math.sin(t*6));m.rotation_euler=(rad(-10),rad(4*math.sin(t*3)),0);D['wings'].beat(t*151,20,50);k=sm(t/T_);shotcam(c,(lr(2.6,.9,k),lr(-13,-7.0,k),lr(-1.2,-.4,k)),(0,-.6,lr(-.5,-.42,k)),t,44,(0,-1.4,-.2),5,2,7)
    return up,T_
def G2():  # deadlier than a lion: a real lion skull (public domain scan)
    world((.03,.04,.06),.6);e,ms=scan('lionskull',.34,faces=260000);M=ms[0];bpy.context.view_layer.update();e.rotation_euler=(0,0,rad(SK));m,D=mosquito(.0060,'bite',.3,fine=.6);D['wings'].still(64,12,0);box(3,3,.04,plain((.03,.028,.028),.4,0,.3),(0,.6,-.022),bev=0);area((-.7,-.9,.8),(0,0,.1),.4,17,(1,.80,.58));area((.8,.4,.7),(0,0,.1),.35,20,(.45,.64,1));area((.3,-1.0,.1),(0,0,.1),.3,3,(1,.9,.8));c=cam((0,-1.5,1),(0,-.4,.95),30,1,4.5);T_=1.65
    bv=BVHTree.FromPolygons([tuple(e.rotation_euler.to_matrix()@v.co) for v in M.data.vertices],[tuple(p.vertices) for p in M.data.polygons]);hit=bv.ray_cast(V((.0,-.045,.6)),V((0,0,-1)))[0] or V((0,-.05,.2));m.location=hit;m.rotation_euler=(0,0,rad(30))
    def up(t): k=sm(t/T_);D['head'].rotation_euler=(rad(4*math.sin(t*6)),0,rad(10*math.sin(t*2)));p=V((lr(.18,.10,k),lr(-.86,-.60,k),lr(.30,.28,k)));shotcam(c,p,V((0,0,lr(.10,.15,k))).lerp(hit,.35+.4*k),t,38,hit+V((0,-.01,.01)),.3,0,8)
    return up,T_
SK=38
def G3():  # on the planet
    land.space_world(1.0,60) if 0 else space_world(1.1,60);sd=V((-.7,-.5,.45));sun(sd,4.0,(1,.96,.9));E_,a,k=earth(26,(6,62,-9),sd,12,20,200);m,D=mosquito(1,'fly',0);area((-14,-10,12),(0,0,0),8,4200,(1,.93,.84));area((12,10,9),(0,0,0),7,5200,(.45,.7,1));c=cam((0,-14,0),(0,0,0),40,13,40);T_=2.4
    def up(t): m.location=(-.4+.3*math.sin(t*3),0,.8+.3*math.sin(t*5));m.rotation_euler=(rad(-10),rad(4*math.sin(t*3)),rad(32+3*t));D['wings'].beat(t*151);a.rotation_euler.rotate_axis('Z',0) if 0 else None;shotcam(c,(1.2-.8*t,-17+.8*t,.8),(0,0,-.6),t,46,(-.2,-1,.6),6,0,9)
    return up,T_
def cells(n,seed,box_,sick=.0):
    rn=np.random.default_rng(seed);pr=[(0,-.34),(.30,-.36),(.55,-.50),(.80,-.52),(.96,-.32),(1.0,0),(.96,.32),(.80,.52),(.55,.50),(.30,.36),(0,.34)];m,t,b=newmat('rbc');b.inputs['Base Color'].default_value=(.50,.018,.014,1);b.inputs['Roughness'].default_value=.33;b.inputs['Subsurface Weight'].default_value=.45;b.inputs['Subsurface Radius'].default_value=(1,.12,.08);b.inputs['Subsurface Scale'].default_value=.7;b.inputs['Coat Weight'].default_value=.4;m0=lathe(pr,m,n=40);m0.hide_render=True;pm=plain((.16,.05,.42),.35,0,.6);R=[]
    for i in range(n): o=link(bpy.data.objects.new('rb',m0.data));p=V([rn.uniform(a,b) for a,b in box_]);o.scale=[rn.uniform(.85,1.1)]*3;R.append((o,p,V(rn.uniform(-1,1,3)),rn.uniform(0,6.28,3),rn.uniform(.4,1)))
    return R,pm
def H1():  # malaria parasites in red blood cells
    world((.10,.012,.012),1);R,pm=cells(120,3,((-9,9),(-6,26),(-14,14)));S_=[]
    for j,(o,p,v,f,s) in enumerate(R[::2]):
        q=[x for z in(-1,1) for x in(tube([(.30*math.cos(a)+.2,.30*math.sin(a),z*.40) for a in np.linspace(0,5.5,20)],.075,pm),ball(.14,plain((.42,.02,.20),.3,0,.6),(.30*math.cos(5.6)+.2,.30*math.sin(5.6),z*.42)))]
        for x in q: x.parent=o
    area((-8,-10,10),(0,0,0),8,2600,(1,.75,.65));area((9,6,8),(0,0,0),7,2600,(1,.45,.40));c=cam((0,-14,0),(0,0,0),46,12,14);T_=1.5
    def up(t):
        for i,(o,p,v,f,s) in enumerate(R): o.location=p+V((0,-1.5*t*s,1.6*t*s-1));o.rotation_euler=Euler((f[0]*.3+1.1+t*.7*v.x,f[1]*.3+t*.6*v.y,f[2]+t*.4))
        shotcam(c,(1-t,-15+1.2*t,0),(0,0,0),t,46,(0,-3,0),6,0,10)
    return up,T_
def virus(r,c1,c2,seed=0):  # knobbly ball, round like dengue and yellow fever virus
    me=bpy.data.meshes.new('v');bm=bmesh.new();bmesh.ops.create_icosphere(bm,subdivisions=5,radius=1);bm.verts.ensure_lookup_table();K=[V((math.cos(a)*math.sqrt(1-z*z),math.sin(a)*math.sqrt(1-z*z),z)) for i in range(180) for z,a in((1-(2*i+1)/180,i*2.39996),)];kd=KDTree(len(K));[kd.insert(k,i) for i,k in enumerate(K)];kd.balance()
    for v in bm.verts: d=kd.find(v.co.normalized())[2];v.co*=r*(1+.075*math.exp(-(d/.055)**2)+.02*noise.noise(v.co*4))
    bm.to_mesh(me);bm.free();m,t,b=newmat('vi');N=t.nodes;L=t.links;g=N.new('ShaderNodeNewGeometry');q=N.new('ShaderNodeValToRGB');q.color_ramp.elements[0].position=.46;q.color_ramp.elements[1].position=.58;q.color_ramp.elements[0].color=(*c1,1);q.color_ramp.elements[1].color=(*c2,1);L.new(g.outputs['Pointiness'],q.inputs[0]);L.new(q.outputs[0],b.inputs['Base Color']);b.inputs['Roughness'].default_value=.4;b.inputs['Subsurface Weight'].default_value=.3;b.inputs['Subsurface Scale'].default_value=.3;b.inputs['Coat Weight'].default_value=.4;return obj(me,m,smooth=True)
def H2():  # dengue
    world((.01,.03,.05),1);v=virus(2.2,(.02,.10,.22),(.20,.55,.62));S_=[(link(bpy.data.objects.new('v',v.data)),p,s) for p,s in(((-6,9,5),.9),((6,13,-6),1.1),((-5,16,-8),1),((5,20,8),1.2),((0,28,-1),1.2))];area((-8,-9,9),(0,0,0),6,2600,(1,.88,.75));area((8,6,6),(0,0,0),6,3600,(.35,.75,1));c=cam((0,-12,0),(0,0,0),46,10,12);T_=.9
    def up(t):
        v.rotation_euler=(t*.5,t*.3,t*.7)
        for i,(o,p,s) in enumerate(S_): o.location=V(p)+V((0,0,math.sin(t+i)));o.scale=[s]*3;o.rotation_euler=(i+t*.4,i,t*.5)
        shotcam(c,(.8-t,-10.5+1.5*t,.4),(0,0,0),t,46,(0,-2,0),5,0,11)
    return up,T_
def wetcloth(h,w=.140,d=.062,y=.722):  # folded cloth that follows the forehead
    nx,ny=46,24;P=[(w*(i/(nx-1)-.5)*(1-.04*math.sin(j*1.1)),y+d*(j/(ny-1)-.5)*(1+.05*math.sin(i*.7)),.80-.055*(2*i/(nx-1)-1)**2-.18*max(0,d*(j/(ny-1)-.5))) for j in range(ny) for i in range(nx)];me=bpy.data.meshes.new('wc');me.from_pydata(P,[],[(j*nx+i,j*nx+i+1,(j+1)*nx+i+1,(j+1)*nx+i) for j in range(ny-1) for i in range(nx-1)]);o=obj(me,fabric((.30,.46,.56),500),smooth=True);q=o.modifiers.new('p','SHRINKWRAP');q.target=h.body;q.wrap_method='NEAREST_SURFACEPOINT';q.wrap_mode='OUTSIDE_SURFACE';q.offset=.0095;q=o.modifiers.new('m','SMOOTH');q.iterations=10;q.factor=.5;q=o.modifiers.new('s','SOLIDIFY');q.thickness=.009;q.offset=0;q=o.modifiers.new('b','SUBSURF');q.levels=q.render_levels=1;return o
def H3():  # fever
    bedroom('clock.png');h=make('woman',tone=(1.0,.94,.76),hi=1);h.rig.rotation_euler=(rad(-90),0,0);h.rig.location=(0,.74-h.eyeh.z-.05,.645);soft(.68,.44,.19,fabric((.60,.62,.66)),(0,.76,.60),dent=(0,-.02,.055),seed=2);h.reset();lie(h);h.apply();cover(h,(.30,.32,.31));wetcloth(h);area((-1.3,-.7,1.8),(0,.7,.7),.8,24,(1,.80,.55));area((1.3,.9,1.6),(0,.7,.7),.5,16,(.5,.68,1));c=cam((-.98,.12,1.05),(0,.7,.7),30,1.1,2.4);T_=1.3;sw=plain((.9,.92,.92),.05,0,1);rn=np.random.default_rng(2)
    def up(t):
        h.reset();h.head(5,3*math.sin(t*2),10*math.sin(t*1.7+.5));h.look(3,0)
        lie(h)
        h.expr({'tired':.9,'worry':.6},mouth_open=.10+.05*math.sin(t*6),eye_closure=.15);h.apply();shotcam(c,(-.62+.05*t,.14,1.16),(.02,.66,.72),t,36,(0,.68,.78),.5,0,12)
    return up,T_
@once
def flame(): return glow((1,.42,.10),16)
def candle(i,mb,mf,mw):
    e=empty();o=link(bpy.data.objects.new('c',mb.data));f=link(bpy.data.objects.new('f',mf.data));w=link(bpy.data.objects.new('w',mw.data));[setattr(x,'parent',e) for x in(o,f,w)];return e,f
def I_(near):  # one candle, then a sea of them
    world((.008,.012,.03),1);wx,t,b=newmat('wax');b.inputs['Base Color'].default_value=(.75,.62,.42,1);b.inputs['Subsurface Weight'].default_value=.6;b.inputs['Subsurface Radius'].default_value=(1,.4,.15);b.inputs['Subsurface Scale'].default_value=.03;b.inputs['Emission Color'].default_value=(1,.38,.08,1);b.inputs['Emission Strength'].default_value=.12;mb=lathe([(0,0),(.030,0),(.030,.070),(.028,.074),(.018,.070),(0,.068)],wx,n=24);mf=lathe([(0,0),(.0035,.003),(.0058,.010),(.0048,.020),(.0022,.031),(0,.038)],flame(),n=16);mw=cyl(.0008,.0008,.014,plain((.01,.01,.01),.9),(0,0,0));[setattr(x,'hide_render',True) for x in(mb,mf,mw)];floor(400,400,plain((.012,.012,.014),.22,0,.4),(0,150,0));rn=np.random.default_rng(3);C_=[];g=.115
    for j in range(46):
        n=int(9+j*1.25);
        for i in range(-n,n+1): x=i*g*(1+j*.018)+rn.normal(0,.012);y=j*g*(1+j*.030)+rn.normal(0,.012);e,f=candle(i,mb,mf,mw);z=rn.uniform(.65,1.2);e.location=(x,y,0);[setattr(q,'scale',(1,1,z)) for q in e.children if q!=f];f.location=(0,0,.076*z);f.children;e.children[2].location=(0,0,.073*z);C_.append((f,rn.uniform(0,6.28)))
    for k in range(7): l=bpy.data.lights.new('l','POINT');l.energy=1.0;l.color=(1,.5,.18);l.shadow_soft_size=.1;o=link(bpy.data.objects.new('l',l));o.location=((k-3)*.5,.3+(k%3)*.5,.35)
    c=cam((0,-1,.3),(0,0,.1),40,1,1.8);T_=1.75 if near else 3.95
    def up(t):
        for f,p in C_: f.scale=(1,1,1+.13*math.sin(t*17+p)+.08*math.sin(t*29+p*2));f.rotation_euler=(rad(4*math.sin(t*9+p)),rad(5*math.sin(t*7+p*1.7)),0)
        if near: shotcam(c,(.05-.02*t,-.42-.03*t,.16),(0,.05,.075),t,34,(0,0,.09),.4,0,13)
        else: k=sm(t/3.9)*.6+.4*t/3.9;shotcam(c,(0,lr(-.8,-1.8,k),lr(.35,2.6,k)),(0,lr(1.0,3.6,k),0),t,46,(0,lr(.6,2.2,k),0),.6,0,14)
    return up,T_
def I1(): return I_(1)
def I2(): return I_(0)
def village(el=16,az=60):
    land.daysky(el,az,.16,4.0,.5);land.grid(-40,40,-8,70,120,160,lambda X,Y:.05*land.pnoise(X*.6,Y*.6,3)-.02,land.ground((.30,.15,.075),(.42,.24,.13),3,.04));wl=paint((.52,.30,.17),.95,.5,30);th=fabric((.30,.22,.11),60);
    for x,y,r in((-3.6,6.5,1.5),(3.2,8,1.7),(-.6,12,1.6)): cyl(r,r,2,wl,(x,y,1));cyl(r*1.45,.05,1.5,th,(x,y,2.65),n=60);box(.7,.1,1.6,plain((.05,.03,.02),.9),(x,y-r+.02,.8))
    [land.tree((x,y,0),h,i+3) for i,(x,y,h) in enumerate(((-6.5,11,5.5),(6.5,13,6.5),(1.8,17,6)))]
def J1():  # a child wakes up well
    village();k=make('kid');m=make('mum');area((-1.6,-2.0,2.2),(.1,0,1.3),1,120,(1,.88,.70));c=cam((0,-2,1.2),(0,0,1.1),36,1.5,2.2);D=1.75;k.rig.location=(-.17,-.10,0);m.rig.location=(.22,.18,0)
    def up(t):
        for q in(k,m): q.reset();q.stand()
        w=math.sin(t*11);m.spine(6,-5,-6);m.head(14,-8,-16);m.look(8,-4);hold(m,'R',(-.32,-.02,k.hgt-.31),pole=(-1,.3,-.4),fingers=(-.6,-.55,-.5),palm=(.3,-.2,-1));m.curl('R',16,8);m.expr({'smile':1.0});k.spine(-2,0,0);k.head(-8,3*w*.4,4);k.look(0,-2);k.expr({'grin':1.0},mouth_open=.10,eye_closure=blink(t,.9));k.apply();m.apply();f=face_at(k);shotcam(c,(-.08+.05*t,-1.75+.12*t,1.30),(.03,0,1.24),t,46,f,.8,0,15)
    return up,D
def J2():  # lives saved
    village(20,50);N=[('guy',-.95,.6),('wo2',-.42,.1),('mum',.42,.15),('friend',.98,.65),('kid',.02,-.25),('woman',-.02,.95)];H=[]
    for i,(n,x,y) in enumerate(N): h=make(n);h.rig.location=(x,y,0);H.append((h,x,y,i))
    area((-2.2,-2.6,2.8),(0,.2,1.2),1.4,150,(1,.88,.70));area((2.4,1.8,2.6),(0,.3,1.3),1,60,(1,.7,.45));c=cam((0,-3,1.4),(0,0,1.2),40,2.5,3.2);D=2.4
    def up(t):
        for h,x,y,i in H:
            h.reset();h.loc=V((0,0,.05*abs(math.sin(t*7+i*1.3))*(1 if i in(0,3,4) else .3)));h.stand();h.spine(-3,2*math.sin(t*3+i),0);h.head(-7,3*math.sin(t*4+i),-10*x);h.expr({'grin':1.0},mouth_open=.22+.1*math.sin(t*9+i))
            for sd,s in(('L',1),('R',-1)):
                if (i in(0,3,4)) or (i==5 and s>0) or (i==1 and s<0 and False): h.arm(sd,V((s*.27,-.05,h.hgt+.16+.04*math.sin(t*12+i+s))),pole=(s,.1,-.8),fingers=(s*.1,0,1),palm=(0,-1,0));h.curl(sd,70 if i!=4 else 8,30)
            h.apply()
        shotcam(c,(.25-.12*t,-3.6+.18*t,1.45),(.02,.2,1.24),t,46,face_at(H[4][0]),.9,0,16)
    return up,D
def pond(el=9,az=25):
    land.daysky(el,az,.15,3.2,.6);w,t,b=newmat('pond');N=t.nodes;L=t.links;tc=N.new('ShaderNodeTexCoord');n=N.new('ShaderNodeTexNoise');n.noise_dimensions='4D';n.inputs['Scale'].default_value=1.4;n.inputs['Detail'].default_value=4;L.new(tc.outputs['Object'],n.inputs['Vector']);_nm(b,L,n.outputs[0],.18,.03);b.inputs['Base Color'].default_value=(.012,.022,.014,1);b.inputs['Roughness'].default_value=.04;floor(120,120,w,(0,50,0))
    gm=land.grassmat((.05,.10,.015),(.20,.24,.06));rn=np.random.default_rng(2);P=[]
    for s in(-1,1): y=rn.uniform(-1,16,2600);P.append(np.stack([s*(1.0+.16*np.abs(y-2)**.9+rn.exponential(.45,2600)),y,-.05+0*y],1))
    land.blades(np.concatenate(P),.95,gm,.011,.22,3,6);[land.tree((x,y,0),h,i,leaves=7000) for i,(x,y,h) in enumerate(((-7,24,8),(-2.5,28,9),(3.5,26,8),(8,23,9),(13,29,10),(-13,28,10)))];land.grid(-60,60,21,60,60,30,lambda X,Y:.4+.05*(Y-20)+.6*land.pnoise(X*.1,Y*.1),land.ground((.04,.07,.02),(.08,.11,.035),1.5));lp=plain((.07,.17,.05),.32,0,.3)
    for i in range(16): x,y=rn.uniform(-1.3,1.3),rn.uniform(1.0,7);r=rn.uniform(.10,.22);o=cyl(r,r,.008,lp,(x*(1+y*.12),y,.006),(0,0,rn.uniform(0,360)),n=28)
    return n
def K1():  # what about nature?
    n=pond();c=cam((0,-3,1),(0,5,.6),50,6,5);D=1.5;d=scan('duck',1.15,rot=(0,0,0));[setattr(o,'hide_render',i in(0,1,3)) for i,o in enumerate(d[1])];e=d[0]
    def up(t): n.inputs['W'].default_value=t*.5;e.location=(-1.0+1.25*t,2.9,.42+.12*t);e.rotation_euler=(rad(4*math.sin(t*9)),0,0);shotcam(c,(-.1+.1*t,-2.6+.4*t,.75),(0,5,1.05),t,56,(0,4,.6),.9,0,17)
    return up,D
def fish(L_=1,c1=(.10,.12,.07),c2=(.55,.50,.34)):  # minnow, nose to -y; bend(t) swims
    n,m=46,24;v=[];F=[];pr=PC([0,.04,.12,.28,.45,.62,.78,.90,1.0],[.01,.045,.085,.125,.125,.095,.058,.040,.048])
    for i in range(n):
        u=i/(n-1);r=float(pr(u))
        for j in range(m): a=2*math.pi*j/m;v.append((r*.50*math.cos(a),u-.5,r*math.sin(a)*(1.0 if math.sin(a)>0 else 1.08)))
    for i in range(n-1):
        for j in range(m): F.append((i*m+j,i*m+(j+1)%m,(i+1)*m+(j+1)%m,(i+1)*m+j))
    F+=[tuple(range(m)),tuple((n-1)*m+j for j in range(m))];me=bpy.data.meshes.new('fi');me.from_pydata(v,[],F);mt,t,b=newmat('fish');N=t.nodes;L=t.links;tc=N.new('ShaderNodeTexCoord');sx=N.new('ShaderNodeSeparateXYZ');L.new(tc.outputs['Object'],sx.inputs[0]);q=N.new('ShaderNodeMapRange');q.inputs[1].default_value=-.06;q.inputs[2].default_value=.06;L.new(sx.outputs[2],q.inputs[0]);x=N.new('ShaderNodeMix');x.data_type='RGBA';x.inputs[6].default_value=(*c2,1);x.inputs[7].default_value=(*c1,1);L.new(q.outputs[0],x.inputs['Factor']);L.new(x.outputs[2],b.inputs['Base Color']);b.inputs['Metallic'].default_value=.45;b.inputs['Roughness'].default_value=.28;b.inputs['Coat Weight'].default_value=.6;vo=N.new('ShaderNodeTexVoronoi');vo.inputs['Scale'].default_value=46;mp=N.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=(1,.75,1);L.new(tc.outputs['Object'],mp.inputs[0]);L.new(mp.outputs[0],vo.inputs['Vector']);_nm(b,L,vo.outputs[0],.55,.006)
    o=obj(me,mt,smooth=True);fm,t,b=newmat('fin');b.inputs['Base Color'].default_value=(.50,.36,.16,1);b.inputs['Alpha'].default_value=.62;b.inputs['Roughness'].default_value=.4;w=t.nodes.new('ShaderNodeTexWave');w.inputs['Scale'].default_value=26;w.bands_direction='Y';tc=t.nodes.new('ShaderNodeTexCoord');t.links.new(tc.outputs['Object'],w.inputs['Vector']);_nm(b,t.links,w.outputs[0],.6,.004)
    def fin(P): 
        me=bpy.data.meshes.new('fn');k=8;v=[];F=[];(a,b_,c_,d)=[V(p) for p in P]
        for i in range(k+1):
            for j in range(k+1): v.append(tuple(a.lerp(b_,i/k).lerp(d.lerp(c_,i/k),j/k)))
        for i in range(k):
            for j in range(k): q=i*(k+1)+j;F.append((q,q+1,q+k+2,q+k+1))
        me.from_pydata(v,[],F);return obj(me,fm,smooth=True)
    P=[o,fin([(0,.46,0),(0,.50,.03),(0,.74,.15),(0,.60,.0)]),fin([(0,.46,0),(0,.50,-.03),(0,.74,-.15),(0,.60,.0)]),fin([(0,-.06,.115),(0,.16,.09),(0,.22,.19),(0,.06,.225)]),fin([(0,.10,-.10),(0,.24,-.06),(0,.30,-.15),(0,.18,-.18)])]+[fin([(s*.055,-.24,-.03),(s*.052,-.20,-.06),(s*.12,-.06,-.12),(s*.15,-.12,-.05)]) for s in(-1,1)]
    ey=[ball(.024,plain((.60,.48,.18),.12,.6,1),(s*.040,-.415,.022),(.5,1,1)) for s in(-1,1)]+[ball(.0135,plain((.004,.004,.005),.04,0,1),(s*.0495,-.416,.022),(.5,1,1)) for s in(-1,1)];mo=ball(.020,plain((.03,.008,.006),.6),(0,-.492,-.004),(1.0,.8,.7));B0=[np.array([tuple(q.co) for q in x.data.vertices]) for x in P];e=par(P+ey+[mo],empty());e.scale=[L_]*3
    def bend(ph,amp=.06,gape=0):
        for x,b0 in zip(P,B0): b=b0.copy();y=b[:,1];b[:,0]+=amp*np.clip(y+.30,0,2)**1.4*np.sin(ph-y*5.0);x.data.vertices.foreach_set('co',b.astype(np.float32).ravel());x.data.update()
        mo.scale=(1+.5*gape,.9,.6+1.5*gape)
    return e,bend
def larva(mat,hm):  # mosquito baby, hangs from the water by its tail
    e=empty();hd=ball(.15,mat,(0,0,0),(1.1,.9,1));th=ball(.20,mat,(0,0,0),(1.05,.9,1.0));hd.parent=th.parent=e;ab=limb([(0,0,-.2*i) for i in range(9)],[.050,.075,.085,.092,.098,.105,.115,.13,.15],mat,e);H=[]
    for i,a in enumerate(np.linspace(0,6.28,22)): d=V((math.cos(a),math.sin(a),0));H.append(limb([(0,0,0),d*.30+V((0,0,-.10)),d*.50+V((0,0,-.24))],[.008,.006,.002],hm,[th,hd][i%2],2))
    G=[limb([(0,0,0),V((s*.18,.02,.04)),V((s*.30,.03,.10))],[.007,.005,.002],hm,e,2) for i in range(6) for s in(-1,1)];tb=limb([(0,0,0),(0,0,.42)],[.045,.028],hm,e)
    for a in range(5): limb([(0,0,.42),(.09*math.cos(a*1.26),.09*math.sin(a*1.26),.45)],[.012,.004],hm,e,2)
    def pose(ph,amp):
        p=V((0,0,-.40));d=0;P=[]
        for i in range(11): P.append(p.copy());d+=amp*math.sin(ph-i*.5);p=p+V((math.sin(d),0,-math.cos(d)))*.19
        for q,c_ in zip(ab.data.splines[0].points,P): q.co=(*c_,1)
        th.location=P[9];hd.location=P[10]
        for i,g in enumerate(G): g.location=P[1+(i//2)]
    return e,pose
def murk(y,top):  # far water: bright under the surface, fading into the deep
    m,t,b=newmat('murk');N=t.nodes;L=t.links;tc=N.new('ShaderNodeTexCoord');x=N.new('ShaderNodeSeparateXYZ');L.new(tc.outputs['Object'],x.inputs[0]);k=N.new('ShaderNodeMapRange');k.interpolation_type='SMOOTHSTEP';k.inputs[1].default_value=-9;k.inputs[2].default_value=0;L.new(x.outputs[2],k.inputs[0]);q=N.new('ShaderNodeValToRGB');q.color_ramp.elements[0].color=(.012,.05,.045,1);q.color_ramp.elements[1].color=(.17,.36,.29,1);L.new(k.outputs[0],q.inputs[0]);e=N.new('ShaderNodeEmission');L.new(q.outputs[0],e.inputs[0]);L.new(e.outputs[0],N['Material Output'].inputs[0])
    me=bpy.data.meshes.new('mk');me.from_pydata([(-60,0,-60),(60,0,-60),(60,0,0),(-60,0,0)],[],[(0,1,2,3)]);o=obj(me,m);o.location=(0,y,top);return o
def K2():  # fish eat their babies: seen under water, centimetres
    world((.02,.07,.06),1);sf,t,b=newmat('sf');N=t.nodes;L=t.links;n=N.new('ShaderNodeTexNoise');n.noise_dimensions='4D';n.inputs['Scale'].default_value=.55;tc=N.new('ShaderNodeTexCoord');L.new(tc.outputs['Object'],n.inputs['Vector']);_nm(b,L,n.outputs[0],.8,.6);murk(18,4.2);b.inputs['Base Color'].default_value=(.10,.25,.20,1);b.inputs['Emission Color'].default_value=(.30,.62,.50,1);b.inputs['Emission Strength'].default_value=.55;b.inputs['Roughness'].default_value=.1;floor(120,120,sf,(0,30,4.05));rn=np.random.default_rng(4);wm=land.grassmat((.03,.10,.03),(.10,.20,.05));land.blades(np.stack([rn.uniform(-9,9,240),rn.uniform(3,14,240),np.full(240,-9.)],1),10,wm,.16,.18,3,8)
    lm=plain((.16,.11,.06),.35,0,.5);hm=plain((.07,.045,.025),.6);La=[]
    for i,(x,y) in enumerate(((-.9,0),(.6,.6),(1.8,-.2),(-2.1,.8),(-.1,1.9),(2.7,1.6),(-3.0,2.4))): e,p=larva(lm,hm);e.location=(x,y,4.0);e.scale=[1.0]*3;La.append((e,p,i))
    fi,bend=fish(7.0);area((-6,-8,9),(0,0,1),6,900,(.85,1,.9));area((6,3,12),(0,0,1),8,1500,(.75,1,.9));area((3,-9,-1),(0,0,1),4,120,(.8,1,.9));mo=[ball(rn.uniform(.012,.035),plain((.5,.6,.45),.7),(rn.uniform(-5,5),rn.uniform(-5,5),rn.uniform(-6,4))) for i in range(70)];c=cam((0,-14,1),(0,0,1),42,13,8);D=1.75;hz_=0
    def up(t):
        n.inputs['W'].default_value=t*.6;g=sm((t-.10)/.75);tgt=V((-.9,0,2.9))
        for e,p,i in La: p(t*(17 if i%3==0 else 4)+i,.42 if i%3==0 else .10);eat=i==0 and t>.74;[setattr(o,'hide_render',eat) for o in e.children_recursive]
        a=rad(-38);pos=V((3.6,-1.5,-3.6)).lerp(V((1.55,-.35,.35)),g)+V((-1.5,.2,1.2))*max(0,t-.85)*1.0;d=(tgt-V((3.6,-1.5,-3.6))).normalized();q=d.to_track_quat('-Y','Z');fi.rotation_euler=q.to_euler();fi.location=pos;bend(t*15,.10*(1-.4*g),max(0,1-abs(t-.70)/.22));shotcam(c,(.3-.2*t,-12.5+.6*t,1.2),(.2,0,1.3),t,42,(-.2,-.3,2),4,0,18)
    return up,D
def batwings(): pass
def bat():  # little brown bat, about 1 unit across the back, nose to -y
    fm=furmat((.13,.070,.035),.6,.45);sk=plain((.05,.030,.024),.55);b=land.meta([(0,.05,0,.17,.95,1.5,.9),(0,-.16,.02,.145,1,1,.95),(0,.32,-.02,.10,.9,1.4,.8),(0,-.33,.045,.105,1.05,1,.95),(0,-.44,.02,.052,1.1,1.2,.85)],sk,.016);e=empty();b.parent=e;fur(b,9000,.075,.0032,fm,(0,1,-.2),.72,1,lambda P:P[:,1]>-.42,.10,e)
    for s in(-1,1):
        me=bpy.data.meshes.new('ear');k=9;v=[];F=[]
        for i in range(k+1):
            u=i/k
            for j in range(k+1): a=lr(-1.25,1.25,j/k);w=.052*math.sin(math.pi*min(1,.18+u*.82))**.7;v.append((w*math.sin(a),-w*.6*math.cos(a)+.03,u*.17))
        for i in range(k):
            for j in range(k): q=i*(k+1)+j;F.append((q,q+1,q+k+2,q+k+1))
        me.from_pydata(v,[],F);o=obj(me,plain((.09,.045,.035),.5),(s*.075,-.33,.115),(8,s*22,s*-20),True);o.modifiers.new('s','SOLIDIFY').thickness=.006;o.parent=e;ball(.013,plain((.004,.004,.004),.04,0,1),(s*.055,-.425,.062)).parent=e
    ball(.018,plain((.03,.012,.012),.35,0,.5),(0,-.502,.030),(1.3,.8,.8)).parent=e;mo=ball(.030,plain((.20,.025,.025),.4),(0,-.47,-.012),(1,.9,.5));mo.parent=e
    mm,t,p=newmat('memb');p.inputs['Base Color'].default_value=(.055,.028,.022,1);p.inputs['Roughness'].default_value=.45;p.inputs['Subsurface Weight'].default_value=.3;p.inputs['Subsurface Scale'].default_value=.02;N=t.nodes;tc=N.new('ShaderNodeTexCoord');n=N.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=14;n.inputs['Detail'].default_value=5;t.links.new(tc.outputs['Object'],n.inputs[0]);_nm(p,t.links,n.outputs[0],.4,.02);tr=N.new('ShaderNodeBsdfTranslucent');tr.inputs[0].default_value=(.22,.07,.04,1);x=N.new('ShaderNodeMixShader');x.inputs[0].default_value=.4;t.links.new(p.outputs[0],x.inputs[1]);t.links.new(tr.outputs[0],x.inputs[2]);t.links.new(x.outputs[0],N['Material Output'].inputs[0]);W_=[]
    J=dict(sh=(.13,-.12,.02),el=(.48,.10,.0),wr=(.88,-.24,.0),f2=(1.90,.02,0),f3=(1.62,.62,0),f4=(1.02,.80,0),f5=(.55,.72,0),ft=(.10,.46,-.02))
    for s in(-1,1):
        fan=[('sh','wr','f2'),('wr','f2','f3'),('wr','f3','f4'),('wr','f4','f5')];me=bpy.data.meshes.new('wing');v=[];F=[];k=14
        def patch(A,B_,C_,D_):
            o0=len(v)
            for i in range(k+1):
                for j in range(k+1): a=i/k;b_=j/k;q=(A.lerp(B_,b_)).lerp(D_.lerp(C_,b_),a);sag=.10*math.sin(math.pi*b_)*a;c0=(A+B_+C_+D_)/4;q=q+(c0-q)*sag;v.append((s*q.x,q.y,q.z+.05*math.sin(math.pi*b_)*math.sin(math.pi*min(1,a*.9+.1))))
            for i in range(k):
                for j in range(k): q=o0+i*(k+1)+j;F.append((q,q+1,q+k+2,q+k+1))
        P={a:V(b_) for a,b_ in J.items()};patch(P['wr'],P['wr'],P['f2'],P['f3']);patch(P['wr'],P['wr'],P['f3'],P['f4']);patch(P['wr'],P['wr'],P['f4'],P['f5']);patch(P['el'],P['wr'],P['f5'],P['ft']);patch(P['sh'],P['el'],P['ft'],P['ft']);patch(P['sh'],P['sh'],P['wr'],P['el']);me.from_pydata(v,[],F);o=obj(me,mm,smooth=True);o.parent=e;bn=[tube([(s*P[a].x,P[a].y,P[a].z+.004) for a in(x_,y_)],r,sk) for x_,y_,r in(('sh','el',.022),('el','wr',.017),('wr','f2',.010),('wr','f3',.009),('wr','f4',.009),('wr','f5',.009))];[setattr(q,'parent',e) for q in bn];W_.append((s,o,np.array(v),bn,[[(tuple(p.co[:3])) for p in q.data.splines[0].points] for q in bn]))
    def flap(ph,gape=0):
        for s,o,b0,bn,bp in W_:
            def f(P):
                P=P.copy();x=np.abs(P[:,0]);a=.75*math.sin(ph);a2=.55*math.sin(ph-1.1);x1=np.minimum(x,.88)-.13;x2=np.maximum(x-.88,0);z=np.where(x>.13,np.sin(a)*x1+np.sin(a+a2)*x2,0);xx=np.where(x>.13,.13+np.cos(a)*x1+np.cos(a+a2)*x2,x);P[:,0]=s*xx;P[:,2]+=z;return P
            o.data.vertices.foreach_set('co',f(b0).astype(np.float32).ravel());o.data.update()
            for q,pp in zip(bn,bp):
                for p,w in zip(q.data.splines[0].points,f(np.array(pp))): p.co=(*w,1)
        mo.scale=(1,.9,.5+1.6*gape)
    return e,flap
def K3():  # a bat takes one in the night
    space_world(.6,30);w=bpy.context.scene.world;e,flap=bat();m,D=mosquito(.036,'fly',0,fine=.4);area((-3,-3,3),(0,0,0),1.6,520,(.62,.76,1));area((3,2.5,2),(0,0,0),1.4,600,(.45,.62,1));area((1,-4,-1.5),(0,0,0),1,120,(1,.75,.5));mo=moon(3.2,(5.5,30,9),0,10,160);mo.data.materials[0].node_tree.nodes['Principled BSDF'].inputs['Emission Color'].default_value=(.8,.85,.95,1);mo.data.materials[0].node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=.07;sun((-.6,-.7,.4),2.2,(1,.97,.9));r_=np.random.default_rng(3);tm=plain((.004,.006,.008),1);[box(.10,.10,7,tm,(x,9+i%3,-5),(0,r_.uniform(-6,6),0)) for i,x in enumerate(np.linspace(-6,6,9))];land.leafmesh(np.stack([r_.uniform(-7,7,5000),r_.uniform(8.5,11,5000),-4.4+r_.normal(0,.8,5000)],1),r_.normal(size=(5000,3)),.30,tm);c=cam((0,-5,0),(0,0,0),40,4,3.5);T_=2.15
    def up(t):
        k=sm(t/1.25);p=V((1.7,3.2,.85)).lerp(V((-.05,-.35,.05)),k)+V((-.9,-1.3,-.3))*max(0,t-1.25);e.location=p;e.rotation_euler=(rad(lr(-6,4,k)),rad(10*math.sin(t*2)),rad(lr(-34,-14,k)));flap(t*20,max(0,1-abs(t-1.05)/.4));q=V((-.32,-1.02+.0*t,.05+.05*math.sin(t*9)));m.location=q;m.rotation_euler=(rad(-8),0,rad(60));D['wings'].beat(t*151);[setattr(o,'hide_render',True) for o in m.children_recursive] if t>1.22 else [setattr(o,'hide_render',False) for o in m.children_recursive if o.name[:3] in('fur','l','l.0','s','s.0','c','c.0') or o.type=='CURVE' or o.type=='MESH' or o.type=='CURVES'];shotcam(c,(-.5+.2*t,-4.3,-.15),(-.05,0,.12),t,44,(-.2,-.7,.05),.9,0,19)
    return up,T_
def lab():
    world((.45,.55,.65),.22);box(6,6,.05,plain((.6,.62,.62),.9),(0,0,2.72),bev=0);wall(6,2.7,paint((.55,.58,.58)),(-2.6,0,0),90);wl=paint((.55,.58,.58));wall(5,2.7,wl,(0,1.5,0),0,(-.9,1.55,1.3,1.1),plain((.6,.6,.58),.5));wall(5,2.7,wl,(2.2,0,0),-90);floor(6,5,plain((.32,.34,.34),.25,0,.3));pic(5,5,TXT+'garden.png',(-1.2,4.2,1.9),(90,0,0),em=2.0);wt=plain((.62,.64,.64),.35);box(4.4,.55,.9,wt,(.0,1.2,.45));box(4.4,.6,.04,plain((.05,.055,.06),.25,0,.4),(0,1.18,.92))
    for z in(1.65,2.05): box(1.5,.28,.03,wt,(1.1,1.35,z))
    for i in range(14): x=.45+(i%7)*.21;z=1.67+.40*(i//7);cl_=[(.10,.30,.45),(.55,.25,.05),(.10,.35,.18),(.5,.08,.08)][i%4];lathe([(0,0),(.04,0),(.042,.02),(.042,.10),(.018,.14),(.018,.18),(0,.18)],plain(cl_,.12,0,1),(x,1.33,z))
    bk=plain((.04,.042,.046),.35,0,.5);wt2=plain((.7,.71,.7),.3,0,.5);M=par([box(.18,.24,.03,bk,(0,0,.015),bev=.012),box(.06,.06,.30,wt2,(0,.08,.17),bev=.02),box(.15,.15,.015,bk,(0,-.02,.13)),cyl(.030,.030,.13,wt2,(0,-.03,.27),(-0,0,0)),cyl(.016,.012,.05,bk,(0,-.03,.19)),cyl(.017,.017,.09,bk,(0,-.075,.36),(35,0,0)),box(.06,.13,.05,wt2,(0,.02,.31),bev=.02)],empty((-.45,1.10,.94)));M.scale=[1.25]*3
def L1():  # when scientists were asked
    lab();h=make('sci');k=make('wo2');h.rig.location=(-.28,.10,0);k.rig.location=(.36,.22,0);area((-1.5,-1.6,2.3),(0,.1,1.5),1.0,60,(1,.95,.88));area((1.7,-.6,2.0),(0,.1,1.5),.7,26,(.65,.80,1));c=cam((0,-1.5,1.6),(0,.1,1.5),40,1.5,2.2);D=1.75
    def up(t):
        for q in(h,k): q.reset();q.stand()
        e=(math.sin(t*15)+1)/2;h.spine(2,0,-4);h.head(-1+3*math.sin(t*3),3,-6);h.look(0,-2);g=sm((t-.2)/.4);a=h.fk('wrist.R')[1];h.arm('R',V(a).lerp(V((-.16,-.34,1.22+.03*math.sin(t*5))),g),pole=(-1,.4,-.7),fingers=V((0,-.1,-1)).lerp(V((.15,-.9,.35)),g),palm=V((1,0,0)).lerp(V((.35,.1,.9)),g));h.curl('R',18,8);h.expr({'talk':1.0*e,'calm':.5},eyebrows_up=.4,eye_closure=blink(t,.9));k.head(3+4*math.sin(t*6),0,18);k.look(0,8);k.expr({'smile':.5});h.apply();k.apply();f=face_at(h);shotcam(c,(.08-.05*t,-2.15+.08*t,1.60),(-.02,.1,1.42),t,53,f,.7,0,20)
    return up,D
def L2():  # many said ...
    lab();N=[('wo2',-.52,.0),('friend',.50,.10),('doc',-.04,.60)];H=[(make(n),x,y) for n,x,y in N];[setattr(h.rig,'location',(x,y,0)) for h,x,y in H];area((-1.5,-1.6,2.3),(0,.1,1.5),1.0,64,(1,.95,.88));area((1.7,-.6,2.0),(0,.1,1.5),.7,28,(.65,.80,1));c=cam((0,-1.5,1.6),(0,.1,1.5),40,1.5,2.6);D=1.6
    def up(t):
        for i,(h,x,y) in enumerate(H):
            g=sm((t-.10-.16*i)/.28);h.reset();h.stand();h.head(-3+4*math.sin(t*6+i)*g,0,-8*x);a=h.fk('wrist.R')[1];h.arm('R',V(a).lerp(V((-.30,-.10,h.hgt-.04)),g),pole=(-.7,.5,-1),fingers=V((0,-.1,-1)).lerp(V((.02,-.05,1)),g),palm=V((1,0,0)).lerp(V((.1,-1,0)),g));h.curl('R',8,8,3);h.expr({'smile':.8*g,'calm':1-g},eye_closure=blink(t,.5+.3*i));h.apply()
        shotcam(c,(.03,-2.85+.1*t,1.55),(-.01,.1,1.42),t,49,face_at(H[0][0]),.7,0,21)
    return up,D
def L3():  # other food: a bird with a fly
    land.daysky(32,130,.16,3.6,.5);bg(((.03,.09,.02),(.22,.34,.08)),7,30,4,(.3,.9),5,4,(.4,1.1));e,ms=scan('beeeater',.26);f,fm=scan('fly',.030);area((-.6,-.7,.7),(0,0,.15),.4,9,(1,.93,.82));c=cam((0,-1,.2),(0,0,.15),30,.8,3.2);D=2.3
    # beak tip found from the mesh: the lowest x end
    M=max(ms,key=lambda o:len(o.data.vertices));v=np.empty(len(M.data.vertices)*3,np.float32);M.data.vertices.foreach_get('co',v);v=v.reshape(-1,3);tip=V(v[np.argmin(v[:,0])]);f.parent=e;f.location=tip+V((.004,0,-.014));f.rotation_euler=(rad(20),rad(35),rad(70))
    def up(t): b=max(0,math.sin(t*6))**6;e.rotation_euler=(0,rad(2.5*b),rad(6*math.sin(t*1.7)));shotcam(c,(-.16+.03*t,-.60+.03*t,.21),(-.035,0,.165),t,32,(-.07,0,.18),.25,0,22)
    return up,D
def M1():  # not everyone agrees
    lab();h=make('woman');h.rig.location=(0,.05,0);area((-1.4,-1.5,2.2),(0,0,1.5),.9,52,(1,.92,.82));area((1.5,-.5,1.9),(0,0,1.5),.6,28,(.6,.78,1));c=cam((0,-1.5,1.6),(0,.1,1.5),40,1.5,2.0);D=2.0
    def up(t):
        h.reset();h.stand();s=math.sin(t*6.5);h.spine(0,2,0);h.head(3,4,11*s);h.look(0,-6*s)
        [(h.arm(sd,V((q*.20,.0,1.015)),pole=(q,.55,-.1),fingers=(-q*.55,-.75,-.35),palm=(-q*.6,.5,-.3)),h.curl(sd,26,14)) for sd,q in(('L',1),('R',-1))];h.expr({'confused':.8,'worry':.3},mouth_pursing=.3,eye_closure=blink(t,1.1));h.apply();f=face_at(h);shotcam(c,(.12-.04*t,-1.30+.07*t,1.56),(0,0,1.43),t,42,f,.7,0,23)
    return up,D
BW,BD,BH=.075,.225,.045
def tower():
    wd=wood((.55,.34,.16),(.38,.21,.09),6,.5,'Y');B_=[]
    for l in range(11):
        for i in range(3):
            o=box(BW-.001,BD,BH-.0006,wd,(0,0,0),bev=.003);a=l%2;o.location=((i-1)*BW,0,BH*(l+.5)) if a==0 else (0,(i-1)*BW,BH*(l+.5));o.rotation_euler=(0,0,0 if a==0 else math.pi/2);B_.append(o);k=(l*7+i*5+l//2+(i*l)%3)%6
            q=pic(BW*.86,BH*.86,TXT+f'ms_block{k}.png',(0,-BD/2-.0006,0),(90,0,0));q.parent=o
            if a: q.location=(0,0,0);q.rotation_euler=(rad(90),0,rad(90));q.location=(BW/2+.0002,0,0) if 0 else (0,-BD/2-.0006,0);q.rotation_euler=(rad(90),0,0)
    return B_
def tset():
    world((.40,.45,.5),.18);box(2.4,1.6,.05,wood((.20,.10,.05),(.10,.045,.02),1,.3),(0,.2,-.0255));wall(5,2.7,paint((.13,.18,.20)),(0,1.8,-.8),0);area((-.9,-1.0,1.3),(0,0,.25),.5,26,(1,.86,.68));area((1.0,.4,1.0),(0,0,.25),.4,20,(.5,.7,1))
def M2():  # one piece is pulled out
    tset();B_=tower();h=make('woman');h.rig.location=(-.10,1.30,-.98);p0=V(B_[13].location);c=cam((0,-1,.4),(0,0,.25),36,1,2.6);D=1.75
    def up(t):
        k=sm((t-.35)/1.1)*.17;B_[13].location=p0+V((0,-k,0));B_[13].location.x=p0.x;g=B_[13].location+V((0,-BD/2,0));w=.12*math.sin(t*22)*(t>1.0)
        for i,o in enumerate(B_): 
            if i>14: o.rotation_euler.y=rad(w*(i//3-4)*.12)
        h.reset();sit(h,.13,-.40,.42,16);h.spine(20,0,0);h.head(6,0,0);h.look(6,0);h.expr({'worry':.6},mouth_compression=.4);hold(h,'R',(-.36,.86,.03),pole=(-1,.4,-.2),fingers=(.2,-1,0),palm=(0,0,-1));hold(h,'L',(.22,.86,.03),pole=(1,.4,-.2),fingers=(-.2,-1,0),palm=(0,0,-1));h.apply();shotcam(c,(.30-.04*t,-.78,.36),(.0,0,.245),t,40,(0,-.10,.24),.5,0,24)
    return up,D
def M3():  # and it all comes down
    tset();B_=tower();S=bpy.context.scene;bpy.ops.rigidbody.world_add();rw=S.rigidbody_world;rw.point_cache.frame_end=90;rw.substeps_per_frame=20;S.gravity=(1.5,-1.1,-9.5);rw.solver_iterations=30
    g=box(2.4,1.6,.05,None,(0,.2,-.0255));g.hide_render=True
    def rb(o,ty):
        bpy.context.view_layer.objects.active=o;o.select_set(True);bpy.ops.rigidbody.object_add(type=ty);o.rigid_body.friction=.55;o.rigid_body.collision_shape='BOX';o.rigid_body.mass=.08;o.rigid_body.use_margin=True;o.rigid_body.collision_margin=.0004;o.select_set(False)
    rb(g,'PASSIVE');dead=B_[13];dead.hide_render=True;[setattr(q,'hide_render',True) for q in dead.children];bpy.data.objects.remove(B_[12],do_unlink=True) if 0 else None
    for i,o in enumerate(B_):
        if i==13: continue
        l=i//3;o.location.x+=.0070*max(0,l-4)**1.2;o.rotation_euler.y=0;rb(o,'ACTIVE')
    R=[];O=[o for i,o in enumerate(B_) if i!=13]
    for f in range(1,72): S.frame_set(f);bpy.context.view_layer.update();dg=bpy.context.evaluated_depsgraph_get();R.append([o.evaluated_get(dg).matrix_world.copy() for o in O])
    bpy.ops.rigidbody.world_remove()
    for o in O: o.rotation_mode='QUATERNION'
    h=make('woman');h.rig.location=(-.10,1.30,-.98);c=cam((0,-1,.4),(0,0,.25),36,1,3.2);D=2.6
    def up(t):
        f=max(0,min(len(R)-1,(t-.30)*24*.62));f,q_=int(f),f-int(f)
        for o,m,m2 in zip(O,R[f],R[min(len(R)-1,f+1)]): o.location=m.to_translation().lerp(m2.to_translation(),q_);o.rotation_quaternion=m.to_quaternion().slerp(m2.to_quaternion(),q_)
        n=sm((t-.55)/.3);h.reset();sit(h,.13,-.40,.42,lr(16,0,n));h.spine(lr(20,2,n),0,0);h.head(4,0,0);h.look(8,0);h.expr({'shock':1.0*n,'worry':1-n})
        for sd,s in(('L',1),('R',-1)): fa=face_at(h);hold(h,sd,V((s*.30,.86,.03)).lerp(fa+V((s*.115,-.02,-.11)),n),pole=(s,.3,-.5),fingers=V((-s*.2,-1,0)).lerp(V((-s*.10,.15,1)),n),palm=V((0,0,-1)).lerp(V((-s,.35,0)),n));h.curl(sd,12,8)
        h.apply();shotcam(c,(.20,-1.12,.42),(.0,.05,.26),t,48,(0,0,.22),.6,0,25)
    return up,D
def drawer(n,m,cols,fine,seed=2):  # pinned collection seen from above, millimetres
    world((.5,.5,.48),.35);box(400,400,2,paint((.62,.60,.54),.95,.5,3),(0,0,-1.6),bev=0);rn=np.random.default_rng(seed);R=[];P=[mosquito(1,'fly',0,fine=fine)[0] for _ in range(1)]
    return P
def N1():  # thousands of kinds: a museum drawer
    world((.5,.5,.48),.30);box(300,300,2,paint((.60,.57,.50),.95,.5,2),(0,0,-6),bev=0);src=[];pm=plain((.7,.71,.73),.2,1);lb=plain((.75,.73,.66),.8);ink=plain((.08,.08,.08),.8);sc=((1,1),(.72,.85),(1.25,1.1),(.9,.7));K_=[]
    for i in range(4): m,D=mosquito(1,'fly',0,fine=.12);D['wings'].still((30,12,40,20)[i],8,0);K_.append(m);m.location=(0,0,400)
    bpy.context.view_layer.update();rn=np.random.default_rng(5);tn=[(.9,.9,.9),(1.0,.8,.55),(.7,.85,1.0),(1.0,.65,.5)]
    T_=[]
    for i,m in enumerate(K_):  # flatten each kind into one collection that can be repeated cheaply
        co=bpy.data.collections.new(f'k{i}');inv=m.matrix_world.inverted()
        for o in list(m.children_recursive)+[m]:
            for q in list(o.users_collection): q.objects.unlink(o)
            co.objects.link(o)
        m.location=(0,0,0);T_.append(co)
    n=0
    for a in range(-7,8):
        for b in range(-9,10):
            i=(a*3+b*5)%4;e=empty((a*12.5,b*13.5,0),(0,0,rn.normal(0,3)));e.instance_type='COLLECTION';e.instance_collection=T_[i];s=sc[i][0]*rn.uniform(.85,1.12);e.scale=[s]*3;cyl(.09,.09,9,pm,(a*12.5,b*13.5+.2,-1.5),n=10);ball(.32,pm,(a*12.5,b*13.5+.2,3.2));box(7,2.6,.06,lb,(a*12.5,b*13.5+6.6,-4.9),bev=0);[box(rn.uniform(3,5.6),.22,.02,ink,(a*12.5,b*13.5+6.6+q,-4.85),bev=0) for q in(-.6,0,.6)]
    area((-60,-40,90),(0,0,0),40,190000,(1,.93,.84));area((60,60,60),(0,0,0),40,60000,(.7,.82,1));c=cam((0,-40,60),(0,0,0),36,60,11);D=5.1
    def up(t): k=sm(t/4.9)*.55+.45*t/4.9;shotcam(c,(lr(7,-6,k),lr(-20,-30,k),lr(17,74,k)),(lr(5,-3,k),lr(-3,2,k),-1),t,44,(lr(5,-3,k),lr(-3,2,k),0),14,0,26)
    return up,D
def N2():  # only the females bite
    world((.05,.07,.09),1);skin(40,7,hairs=36,red=((0,-3.0,0),3.2,.35));m,D=mosquito(1,'bite',.75);D['wings'].still(64,10,0);mlight();area((0,9,10),(0,-1,2),5,4200,(.55,.75,1));bg(((.02,.05,.07),(.10,.16,.15)));c=cam((9,-10,5),(0,0,2),42,13,18);D_=1.85
    def up(t): D['fill'](.6+.3*t/1.8);D['head'].rotation_euler=(rad(2*math.sin(t*7)),0,0);k=sm(t/1.8);shotcam(c,(lr(-5.2,-4.2,k),lr(-10.0,-8.0,k),lr(2.6,2.0,k)),(0,-1.9,lr(1.2,1.0,k)),t,40,(0,-1.9,1.2),4,0,27)
    return up,D_
def bloom(n=13,c1=(.92,.90,.86),c2=(.86,.55,.62),R=9,seed=0):  # daisy-like flower, millimetres, faces up
    rn=np.random.default_rng(seed);P=[];m,t,b=newmat('pet');N=t.nodes;L=t.links;tc=N.new('ShaderNodeTexCoord');g=N.new('ShaderNodeTexGradient');uv=N.new('ShaderNodeUVMap') if 0 else None;ln=N.new('ShaderNodeVectorMath');ln.operation='LENGTH';L.new(tc.outputs['Object'],ln.inputs[0]);r=N.new('ShaderNodeMapRange');r.inputs[1].default_value=2;r.inputs[2].default_value=R;L.new(ln.outputs['Value'],r.inputs[0]);x=N.new('ShaderNodeMix');x.data_type='RGBA';x.inputs[6].default_value=(*c2,1);x.inputs[7].default_value=(*c1,1);L.new(r.outputs[0],x.inputs['Factor']);L.new(x.outputs[2],b.inputs['Base Color']);b.inputs['Subsurface Weight'].default_value=.4;b.inputs['Subsurface Scale'].default_value=.6;b.inputs['Roughness'].default_value=.55;w=N.new('ShaderNodeTexNoise');w.inputs['Scale'].default_value=1.2;L.new(tc.outputs['Object'],w.inputs[0]);_nm(b,L,w.outputs[0],.4,.2)
    v=[];F=[]
    for ring in range(2):
        for i in range(n):
            a=(i+ring*.5)*2*math.pi/n+rn.normal(0,.04);o0=len(v);nu,nv=12,7;l=R*(1-.12*ring)*rn.uniform(.93,1.05);tw=rn.normal(0,.12)
            for j in range(nu+1):
                u=j/nu;wd=2.3*math.sin(math.pi*min(1,.12+u*.80))**.75*(9/n)**.3
                for k in range(nv+1): s=(k/nv*2-1);z=1.5*math.sin(u*2.2)+.5*ring-1.6*u*u-.30*(1-s*s)*1.0+tw*s*wd+.12*math.sin(k*2.0+i);q=V((2.0+u*(l-2.0),s*wd,z));v.append((q.x*math.cos(a)-q.y*math.sin(a),q.x*math.sin(a)+q.y*math.cos(a),q.z))
            for j in range(nu):
                for k in range(nv): q=o0+j*(nv+1)+k;F.append((q,q+1,q+nv+2,q+nv+1))
    me=bpy.data.meshes.new('pet');me.from_pydata(v,[],F);P.append(obj(me,m,smooth=True));ym=plain((.80,.46,.04),.7);y2=plain((.95,.68,.12),.8);P.append(ball(2.7,plain((.45,.30,.04),.8),(0,0,.4),(1,1,.55)))
    for i in range(230): f=i/230;a=i*2.39996;q=2.6*math.sqrt(f);z=.4+2.7*.55*math.sqrt(max(0,1-(q/2.75)**2));h=.5+.35*rn.random();o=cyl(.10,.07,h,ym,(q*math.cos(a),q*math.sin(a),z+h/2),(rn.normal(0,8)-math.degrees(q*.12*math.sin(a)),rn.normal(0,8)+math.degrees(q*.12*math.cos(a)),0),n=7);P+=[o,ball(.13,y2,(q*math.cos(a),q*math.sin(a),z+h))]
    P.append(limb([(0,0,0),(.6,.3,-9),(0,1.5,-24)],[1.0,.8,.8],plain((.10,.20,.05),.6)));return par(P,empty())
def O1():  # the males just sip nectar
    world((.20,.32,.17),.8);sun((-.5,-.6,.7),2.6,(1,.93,.8));f=bloom();f.rotation_euler=(rad(14),rad(-6),0);m,D=mosquito(1,'bite',0);D['wings'].still(64,14,0);D['stylet'].hide_render=True
    # males have feathery feelers: long hairs added to the head
    hm=plain((.10,.075,.05),.5);H=D['head'];rn=np.random.default_rng(4)
    for s in(-1,1):
        for i in range(210): k=rn.random();p=V((s*.15,-.45,.12)).lerp(V((s*.72,-2.15,.34)),k)+V((0,0,.16*math.sin(k*3)));a=rn.uniform(0,6.28);l=.62*(1-.45*k);d=V((math.cos(a),-.55,math.sin(a)));limb([p,p+d*l*.5+V((0,-.05,0)),p+d*l+V((0,-.25*l,0))],[.008,.006,.002],hm,H,2)
    m.location=(.6,2.6,2.05);m.rotation_euler=(rad(10),0,rad(10));area((-14,-10,16),(0,0,3),8,3600,(1,.92,.80));area((14,10,13),(0,0,3),8,3200,(.7,.85,1));bg(((.04,.12,.02),(.30,.42,.10)),60,30,8,(4,11),50,50,(.4,1.1));c=cam((9,-10,5),(0,0,2),42,13,18);D_=2.2
    def up(t): D['head'].rotation_euler=(rad(-3+4*math.sin(t*5)),0,rad(2*math.sin(t*3)));k=sm(t/2.1);shotcam(c,(lr(-10,-8.2,k),lr(-12.5,-11.6,k),lr(8.6,7.6,k)),(.2,.9,lr(3.2,3.5,k)),t,44,(.4,.6,3.8),6,0,28)
    return up,D_
def P1():  # one hundred out of 3,500
    world((.012,.016,.022),1);box(9,9,.1,plain((.02,.022,.026),.95),(0,0,-.06),bev=0);v=[];F=[]
    def quad_(P): i=len(v);v.extend(P);F.append(tuple(range(i,i+len(P))))
    # flat little mosquito sign
    for a,b in(((0,-.012),(0,.030)),): pass
    pts=[(.0,-.018),(.006,-.010),(.006,.004),(.004,.030),(0,.036),(-.004,.030),(-.006,.004),(-.006,-.010)];quad_([(x,y,.012) for x,y in pts]);quad_([(-.0012,-.034,.012),(.0012,-.034,.012),(.0012,-.016,.012),(-.0012,-.016,.012)])
    for s in(-1,1):
        quad_([(s*.004,-.004,.013),(s*.030,.006,.016),(s*.034,.012,.016),(s*.026,.014,.015),(s*.005,.002,.013)][::s])
        for y0,y1,y2 in((-.008,-.020,-.034),(0,.002,.004),(.006,.022,.040)):
            for (xa,ya),(xb,yb) in(((.004,y0),(.018,y1)),((.018,y1),(.030,y2))): d=.0011;quad_([(s*xa,ya-d,.012),(s*xb,yb-d,.012),(s*xb,yb+d,.012),(s*xa,ya+d,.012)][::s])
    me=bpy.data.meshes.new('ic');me.from_pydata(v,[],F);wm,t,b=newmat('w');b.inputs['Base Color'].default_value=(.55,.60,.66,1);b.inputs['Emission Color'].default_value=(.55,.65,.78,1);b.inputs['Emission Strength'].default_value=.28;me.materials.append(wm);m2=me.copy();m2.materials.clear();rm,t,rb_=newmat('r');rb_.inputs['Base Color'].default_value=(.8,.05,.03,1);rb_.inputs['Emission Color'].default_value=(1,.06,.03,1);m2.materials.append(rm);W,H_=50,70;rn=np.random.default_rng(7);pick=set(rn.choice(W*H_,100,replace=False).tolist());Rd=[]
    for j in range(H_):
        for i in range(W): n=j*W+i;o=link(bpy.data.objects.new('i',m2 if n in pick else me));o.location=((i-(W-1)/2)*.085,(j-(H_-1)/2)*.098,0);n in pick and Rd.append(o)
    area((-2,-3,5),(0,0,0),3,150,(1,.95,.9));c=cam((0,-3,6),(0,0,0),46,7,8);D=2.45
    def up(t):
        k=sm((t-1.05)/.35);rb_.inputs['Emission Strength'].default_value=.05+7*k;rb_.inputs['Base Color'].default_value=(lr(.55,.8,k),lr(.60,.05,k),lr(.66,.03,k),1);rb_.inputs['Emission Color'].default_value=(lr(.55,1,k),lr(.65,.05,k),lr(.78,.03,k),1)
        for o in Rd: o.scale=[1+.75*k]*3;o.location.z=.06*k
        q=t/D;shotcam(c,(0,lr(-.55,-1.6,sm(q*1.15)),lr(.95,8.4,sm(q*1.15))),(0,lr(.0,-.15,sm(q*1.15)),0),t,46,(0,0,0),.6,lr(-3,2,q),29)
    return up,D
def P2():  # those hundred spread disease
    world((.05,.004,.004),1);m,D=mosquito(1,'fly',.55);area((-14,-10,12),(0,0,0),7,5200,(1,.35,.22));area((12,9,9),(0,0,0),7,6200,(1,.20,.12));area((2,-15,3),(0,0,0),5,1100,(1,.75,.65));R,pm=cells(26,9,((-13,13),(8,30),(-15,15)));c=cam((0,-14,0),(0,0,0),40,13,18);T_=1.55
    def up(t):
        m.location=(.2*math.sin(t*4),0,.5+.25*math.sin(t*6));m.rotation_euler=(rad(-10),rad(4*math.sin(t*3)),rad(-26));D['wings'].beat(t*151)
        for o,p,v,f,s in R: o.location=p+V((0,0,t*s));o.rotation_euler=(f[0]+t*v.x,f[1]+t*v.y,f[2])
        shotcam(c,(-1.4+.6*t,-14.5+1.6*t,.3),(0,0,-.6),t,44,(0,-1.2,.2),6,-2,30)
    return up,T_
def button():
    world((.05,.07,.10),.7);md=plain((.10,.11,.12),.28,.9);R=plain((.60,.012,.010),.20,0,1);box(1.6,1.0,.05,plain((.03,.032,.036),.25,.2,.5),(0,.1,-.025));P=[box(.26,.26,.05,md,(0,0,.025),bev=.02,seg=4),cyl(.092,.088,.03,plain((.55,.56,.58),.2,1),(0,0,.062))]
    for i in range(12): s=i%2;a=box(.03,.262,.004,plain((.65,.42,.02),.5) if s else plain((.02,.02,.02),.5),(0,0,.0505),bev=0);a.location.x=(i-5.5)*.0215;a.scale=(.72,.995,1)
    bt=lathe([(0,.034),(.030,.033),(.055,.028),(.070,.016),(.074,0),(0,0)],R,(0,0,.076));return bt
def Q1():  # one button
    bt=button();area((-.7,-.8,1.1),(0,0,.1),.4,17,(1,.86,.70));area((.8,.5,.8),(0,0,.1),.35,18,(.45,.68,1));c=cam((0,-.7,.4),(0,0,.08),36,.7,2.8);D=1.45
    def up(t): k=sm(t/1.4);shotcam(c,(lr(.16,.05,k),lr(-.80,-.52,k),lr(.42,.33,k)),(0,0,.075),t,36,(0,-.03,.10),.4,2,31)
    return up,D
def Q2():  # a hand comes down
    bt=button();h=make('guy');h.rig.location=(.10,.62,-.92);area((-.7,-.8,1.1),(0,0,.1),.4,17,(1,.86,.70));area((.8,.5,.9),(0,0,.1),.35,18,(.45,.68,1));area((-.5,.0,1.2),(0,.5,.6),.4,8,(1,.86,.7));c=cam((0,-.7,.4),(0,0,.08),36,.7,2.4);D=1.75
    def up(t):
        k=sm(t/1.2);h.reset();h.stand();h.spine(14,0,0);h.head(18,0,0);h.look(8,0);h.expr({'worry':.5});z=lr(.30,.155,k)+.004*math.sin(t*19);hold(h,'R',(.015,.145,z+.075),pole=(-1,.3,.2),fingers=(-.05,-1,-.42),palm=(0,-.25,-1));h.curl('R',0,34,each=[4,74,80,84]);h.apply();shotcam(c,(.30-.04*t,-.62,.30),(0,.02,.13),t,38,(0,0,.13),.45,0,32)
    return up,D
def Q3():  # would you?
    world((.05,.07,.10),.7);h=make('guy',hi=1);h.rig.location=(0,.62,-.02);wall(5,2.7,paint((.05,.08,.10)),(0,2.2,0),0);area((-1.1,-.9,2.0),(0,.55,1.6),.6,30,(1,.86,.70));area((1.1,.9,1.9),(0,.6,1.6),.5,34,(.45,.68,1));area((0,-.2,1.0),(0,.55,1.6),.25,5,(1,.16,.10));c=cam((0,-.7,1.6),(0,.6,1.6),32,1.2,2.0);D=.85
    def up(t): h.reset();h.stand();h.head(7,0,3*math.sin(t*2));h.look(11-9*sm((t-.35)/.2),0);h.expr({'confused':.7,'worry':.5},mouth_compression=.4,eye_closure=blink(t,.3));h.apply();f=face_at(h);shotcam(c,(f.x+.08,f.y-1.02+.08*t,f.z-.02),(f.x,f.y,f.z-.07),t,33,f,.6,0,33)
    return up,D
def Q4():  # the last one waits on the button
    bt=button();m,D=mosquito(.0060,'bite',.4,fine=1);D['wings'].still(64,12,0);m.location=(.004,.0,.1105);m.rotation_euler=(0,0,rad(-28));area((-.35,-.4,.45),(0,0,.12),.2,4.4,(1,.86,.70));area((.4,.25,.35),(0,0,.12),.2,5.5,(.45,.68,1));c=cam((0,-.3,.2),(0,0,.12),36,.3,4.5);T_=3.0
    def up(t): D['head'].rotation_euler=(rad(3*math.sin(t*5)),0,rad(22*sm((t-.7)/.3)-30*sm((t-1.7)/.3)));k=sm(t/2.9);shotcam(c,(lr(-.10,-.045,k),lr(-.23,-.135,k),lr(.18,.150,k)),(.002,-.002,lr(.115,.121,k)),t,34,m.location+V((0,-.004,.012)),.12,0,34)
    return up,T_
FN=dict(A=A,B=B,C=C,E=E,F1=F1,F2=F2,G1=G1,G2=G2,G3=G3,H1=H1,H2=H2,H3=H3,I1=I1,I2=I2,J1=J1,J2=J2,K1=K1,K2=K2,K3=K3,L1=L1,L2=L2,L3=L3,M1=M1,M2=M2,M3=M3,N1=N1,N2=N2,O1=O1,P1=P1,P2=P2,Q1=Q1,Q2=Q2,Q3=Q3,Q4=Q4)
SPEED=1.0
CUTS=[('A',0,0),('B',2.0,0),('C',3.42,0),('E',5.46,0),('F1',6.84,0),('F2',8.36,0),('G1',9.74,0),('G2',11.32,0),('G3',12.86,0),('H1',15.2,0),('H2',16.6,0),('H3',17.42,0),('I1',18.62,0),('I2',20.3,0),('J1',24.2,0),('J2',25.88,0),('K1',28.2,0),('K2',29.7,0),('K3',31.4,0),('L1',33.55,0),('L2',35.24,0),('L3',36.76,0),('M1',39.0,0),('M2',40.92,0),('M3',42.6,0),('N1',45.17,0),('N2',50.2,0),('O1',51.9,0),('P1',53.96,0),('P2',56.4,0),('Q1',57.88,0),('Q2',59.3,0),('Q3',61.0,0),('Q4',61.8,0)]
