# "What if the Yellowstone supervolcano erupted today?"
from ground import *
import ground;ground.TB=160   # ash columns are hundreds of cards deep
IC=film('ice');ST=IC.ST
ASH=((.30,.285,.27),(.045,.042,.040))   # lit and shaded ash
CAST['dad']=dict(CAST['randy'],age=40,skin='middleage_caucasian_male')
CAST['green']=dict(CAST['guy'],outfit='male_casualsuit02',tex={'male_casualsuit02':'tee_green.jpg'})
CAST['ranger']=dict(CAST['worker_'],outfit='male_casualsuit03',tex={}) if 'worker_' in CAST else CAST['randy']
LEAD='green'
class Column:
    """an ash column: rolling cauliflower smoke rising from (x,y,z0), r0 wide at the foot, spreading into an umbrella at height H"""
    def __init__(s,at,H,r0,n=420,seed=0,um=1.0,cols=ASH,fire=0):
        g=np.random.default_rng(seed);s.at=V(at);s.H=H;s.r0=r0;s.um=um;s.S=Smoke(n,*cols,seed,range(5));s.K=[(g.uniform(0,1),g.uniform(0,6.283),g.uniform(.25,1),g.uniform(.8,1.25)) for _ in range(n)]
        s.F=Smoke(int(n*.12),(1.0,.34,.06),(.30,.035,.004),seed+1,range(5)) if fire else None;s.f=[(g.uniform(0,1),g.uniform(0,6.283),g.uniform(.2,1)) for _ in range(int(n*.12))]
    def set(s,t,grow=1.0,v=.10,a=1.0,light=1.0,wind=0):  # grow 0..1 = how much of the height is reached
        top=s.H*max(.02,grow)
        for i,(p,b,q,w) in enumerate(s.K):
            u=(p+t*v*w)%1;z=u**.8*top;k=z/s.H;umb=max(0,(k-.70)/.30);R=s.r0*(1+2.2*k+3.0*k*k)+s.um*s.H*.62*umb**1.4;x=math.cos(b+t*.15)*R*q;y=math.sin(b+t*.15)*R*q;r=s.r0*(.75+2.5*k)*w+s.H*.10*umb;lt=light*(1.0-.38*x/(R+1e-6)*q)*(.72+.45*k)
            s.S.set(i,(s.at.x+x+wind*k*k*s.H,s.at.y+y,s.at.z+z*(1-.10*umb*q)+r*.3),r*1.25,a*min(1,u*14+.15)*min(1,(1-u)*7),lt,b+t*.25*(1 if i%2 else -1),1.0+.6*umb)
        if s.F:
            for i,(p,b,q) in enumerate(s.f): u=(p+t*.75)%1;z=u*s.H*.17*min(1,grow*3);R=s.r0*(.8+u)*q;s.F.set(i,(s.at.x+R*math.cos(b),s.at.y+R*math.sin(b)-s.r0*.8,s.at.z+z),s.r0*(.35+.55*u),a*(1-u)**1.2*min(1,u*8),1.3*(1-u)+.15,b+t)
def ashfall(n,box_=(3,5,3.4),seed=0,c=(.42,.41,.39)):  # flakes drifting down
    g=np.random.default_rng(seed);M=[plain(c,.95),plain(tuple(q*.6 for q in c),.95)];S=[(ball(float(g.uniform(.003,.010)),M[i%2],sc=(1,1,.5)),g.uniform(-box_[0],box_[0]),g.uniform(-2,box_[1]),g.uniform(0,box_[2]),g.uniform(.45,.9),g.uniform(0,6)) for i in range(n)]
    def f(t,c=(0,0,0)):
        for o,x,y,z,v,r in S: o.location=(c[0]+x+.18*math.sin(t*1.3+r)+.25*t,c[1]+y,c[2]+(z-v*t)%box_[2])
    return f
def ashmat(sc=1.0): 
    m,t,b=newmat('ashg');v=nd(t,'TexCoord').outputs['Object'];f=fbm(t,v,2.0*sc,11,.68);t.links.new(ramp(t,f,((.3,(.15,.145,.14)),(.7,(.30,.29,.275)))),b.inputs['Base Color']);b.inputs['Roughness'].default_value=1;b.inputs['Specular IOR Level'].default_value=.05;bump(t,b,f,.6,.03/sc);return m
def gloom(el=20,s=.085,sun=1.0,tint=(1,.80,.62)): return sky(el,-62,s,.95,.34,sun,cloudc=(.36,.33,.31),dust=3,seed=5,tint=tint,scol=(1,.72,.48),soft=6)
def park(el=26,az=-55,smoke=0,g_=1,col=((.13,.15,.045),(.06,.075,.022)),sunp=3.9,cloud=.45):  # meadow, river, pine hills, far mountains
    sky(el,az,.16,cloud,.52,sunp,seed=6);gm=lawn(*col,.3);riv=lambda Y:4+7*np.sin(Y*.045)+.10*Y;H=lambda X,Y:.35*fb(X*.12,Y*.12,4)+np.clip((Y-70)/110,0,1)**1.3*(16+26*fb(X*.012+3,Y*.012,5))-1.3*np.exp(-((X-riv(Y))/2.6)**2)*(Y<75);grid(np.linspace(-130,130,260),np.linspace(-14,240,260),H,gm);box(200,110,.02,plain((.02,.06,.075),.04,0,1),(0,25,-.62),bev=0);IC.range_(5,.30,46,x=(-420,420),far=640) if 0 else None
    k,t,b=newmat('mt3');v=nd(t,'TexCoord').outputs['Object'];z=nd(t,'SeparateXYZ');t.links.new(v,z.inputs[0]);n=fbm(t,v,.035,11,.66,.3);t.links.new(mixc(t,ramp(t,mth(t,'ADD',mth(t,'DIVIDE',z.outputs[2],80),mth(t,'MULTIPLY',mth(t,'SUBTRACT',n,.5),.9)),((.50,(0,0,0)),(.66,(1,1,1)))),ramp(t,n,((.3,(.055,.075,.075)),(.7,(.13,.15,.15)))),(.78,.82,.88)),b.inputs['Base Color']);b.inputs['Roughness'].default_value=.95;grid(np.linspace(-420,420,240),np.linspace(250,560,120),lambda X,Y:np.clip((Y-250)/120,0,1)**.8*88*(.30+.62*ridge(X*.0042+1,Y*.0042,7)*.62),k);r=np.random.default_rng(4);P=[]
    for i in range(150):
        x=r.uniform(-95,95);y=r.uniform(34,130)
        if abs(x-float(riv(np.array(y))))<7: continue
        P.append((pine((x,y,float(H(np.array(x),np.array(y)))-.3),r.uniform(7,13),i%9,n=420,c=(.020,.050,.022)),x,y))
    if g_: grass(26000,lambda g,n:(g.uniform(-7,7,n),g.uniform(-7,10,n)),(.10,.32),.004,(.26,.25,.08),(.10,.11,.035),z=lambda x,y:H(x,y),bend=1)
    return H,P
def geyser(at=(0,30,0),h=14,seed=0,n=150):
    S=Smoke(n,(.90,.92,.94),(.52,.58,.64),seed);g=np.random.default_rng(seed);K=[(g.uniform(0,1),g.normal(0,1),g.uniform(.7,1.2),i<n*.55) for i in range(n)]
    def f(t,k=1.0):
        for i,(p,a,q,jet) in enumerate(K):
            if jet: u=(p+t*.55*q)%1;z=h*k*(1-(1-u*1.15)**2) if u<.87 else h*k*.98*(1-(u-.87)*3);S.set(i,(at[0]+a*(.22+.8*u),at[1]+a*.1,at[2]+z+.4),(.45+1.5*u),.95*min(1,u*12)*(1-u)**.4,1.05,a+t)
            else: u=(p+t*.16*q)%1;S.set(i,(at[0]+a*(1.0+2.2*u)+9*u*u,at[1]+1+a,at[2]+h*k*(.35+1.15*u)),(1.4+4.2*u),.55*min(1,u*6)*(1-u),1,a+u*2)
    return f
def A():  # a quiet morning
    H,P=park();f=geyser((-5,46,0),11,1);m,t,b=newmat('fur');v=nd(t,'TexCoord').outputs['Object'];n=fbm(t,v,9,9,.7);t.links.new(ramp(t,n,((.3,(.025,.014,.008)),(.7,(.12,.070,.038)))),b.inputs['Base Color']);b.inputs['Roughness'].default_value=1;bump(t,b,n,1,.05);Ch=ST.chain;B=[]
    for x,y,r,s in((-1.2,9,-62,1.0),(2.6,13,-78,.92),(5.4,20,60,.95)): o=[LD.meta(Ch((0,1.05,1.18,.36),(0,.45,1.22,.44),(0,-.25,1.36,.56),(0,-.75,1.28,.46),(0,-1.05,1.05,.34))+Ch((0,-1.05,1.00,.32),(0,-1.42,.80,.24),(0,-1.62,.66,.15))+Ch((0,-.85,.80,.30),(0,-.95,.60,.18)),m,.05)]+[LD.meta(Ch((q*.24,yy,.95,.22),(q*.25,yy+.04,.50,.11),(q*.25,yy,.06,.08)),m,.04) for q in(-1,1) for yy in(-.45,.95)]+[tube([(q*.20,-1.30,1.02),(q*.36,-1.32,1.08),(q*.38,-1.34,1.24)],.030,plain((.03,.028,.025),.4)) for q in(-1,1)]+[tube([(0,1.38,1.2),(0,1.52,1.0),(0,1.50,.70)],.022,m)];e=par(o,empty((x,y,float(H(np.array(x),np.array(y)))),(0,0,r)));e.scale=(s,)*3;B.append((e,x,y))
    c=cam((0,-5,1.6),(0,40,6),50,12,4);D=1.4
    def up(t):
        f(t+5)
        for i,(e,x,y) in enumerate(B): e.location.x=x+.10*t*(-1)**(i==2)
        k=t/D;shotcam(c,(lr(-.6,-.2,k),lr(-1.6,-.9,k),1.7),(.3,40,6.4),t,50,(0,10,1.2),.7,0,1)
    return up,D
def A2():  # and then
    H,P=park(24,-55,g_=1,sunp=3.4);C=Column((4,215,8),150,15,430,1,fire=1);G=Smoke(70,(.36,.32,.28),(.10,.085,.07),4);g=np.random.default_rng(3);K=[(g.uniform(-1,1),g.uniform(0,1),g.uniform(.7,1.3)) for _ in range(70)];c=cam((0,-5,1.6),(0,100,40),56,90,8);D=2.5
    def up(t):
        gr=1-math.exp(-t*1.15);C.set(t*1.8+2,min(1,gr*1.05+.03),.16)
        for i,(x,p,q) in enumerate(K): R=6+66*sm(t/2.4)*(.6+.4*p);G.set(i,(4+x*R*1.5,205-14*p,9+5*q),(9+8*sm(t/2))*q,.9*sm(t/.4),1,x*3+t*.5)
        s=quake(t,.25,1,.7);k=t/D;shotcam(c,(lr(-.5,.3,k)+.05*s*math.sin(t*51),-1.4,1.75+.05*s*math.cos(t*43)),(3,100,lr(14,42,sm(k))),t,lr(52,62,k),(0,120,30),1.2,2.5*s*math.sin(t*39),2)
    return up,D
def B(D=4.35):  # under the park
    sky(26,-55,.16,.45,.52,3.8,seed=6);L=80;m,t,b=newmat('sect');v=nd(t,'NewGeometry').outputs['Position'];x=nd(t,'SeparateXYZ');t.links.new(v,x.inputs[0]);n=fbm(t,v,.055,11,.66,.5);n2=fbm(t,v,.35,8,.62);X=mth(t,'DIVIDE',x.outputs[0],34);Z=mth(t,'DIVIDE',mth(t,'ADD',x.outputs[2],40),13.5);r=mth(t,'ADD',mth(t,'SQRT',mth(t,'ADD',mth(t,'MULTIPLY',X,X),mth(t,'MULTIPLY',Z,Z))),mth(t,'MULTIPLY',mth(t,'SUBTRACT',n,.5),.75));inn=ramp(t,r,((.86,(1,1,1)),(1.02,(0,0,0))));halo_=ramp(t,r,((.95,(1,1,1)),(1.65,(0,0,0))));vein=ramp(t,n2,((.50,(0,0,0)),(.68,(1,1,1))))
    lay=ramp(t,mth(t,'ADD',mth(t,'DIVIDE',x.outputs[2],-L),mth(t,'MULTIPLY',mth(t,'SUBTRACT',n,.5),.12)),((0,(.10,.065,.04)),(.03,(.25,.17,.10)),(.12,(.33,.28,.22)),(.22,(.17,.13,.11)),(.36,(.27,.21,.17)),(.60,(.13,.10,.09)),(1,(.08,.055,.05))),'LINEAR');rk=mixc(t,1,lay,ramp(t,n2,((.3,(.5,.5,.5)),(.7,(1.25,1.25,1.25)))),'MULTIPLY');n3=fbm(t,v,1.7,12,.72);vk=nd(t,'TexVoronoi',feature='DISTANCE_TO_EDGE');vk.inputs['Scale'].default_value=.55;t.links.new(v,vk.inputs['Vector']);rk=mixc(t,1,rk,ramp(t,n3,((.32,(.42,.42,.42)),(.66,(1.25,1.25,1.25)))),'MULTIPLY');rk=mixc(t,1,rk,ramp(t,vk.outputs[0],((0,(.80,.80,.80)),(.09,(1,1,1)))),'MULTIPLY');t.links.new(mixc(t,inn,rk,(.12,.05,.03)),b.inputs['Base Color']);hot=mixc(t,vein,(.16,.010,.001),(1,.17,.012));pu=nd(t,'Value');pu.outputs[0].default_value=1;e=mixc(t,1,mixc(t,inn,mixc(t,halo_,(0,0,0),(.16,.014,.002)),hot),(1,1,1),'MULTIPLY');t.links.new(e,b.inputs['Emission Color']);t.links.new(mth(t,'MULTIPLY',pu.outputs[0],.95),b.inputs['Emission Strength']);b.inputs['Roughness'].default_value=.9;bump(t,b,mth(t,'ADD',n2,mth(t,'MULTIPLY',n3,.6)),.9,.8)
    XX,ZZ=np.meshgrid(np.linspace(-90,90,300),np.linspace(-L,0,150));top=1.2*fb(XX*.05,0*XX+2,4);z=ZZ+(1+ZZ/L)*top;YY=.8*fb(XX*.12,ZZ*.12,5);i=np.arange(XX.size).reshape(XX.shape);mesh(np.stack([XX,YY,z],-1).reshape(-1,3),np.stack([i[:-1,:-1],i[:-1,1:],i[1:,1:],i[1:,:-1]],-1).reshape(-1,4),m);Ht=lambda X,Y:1.2*fb(X*.05,0*X+2,4)*np.exp(-Y/30)+np.clip(Y/90,0,1)*10*np.abs(fb(X*.02,Y*.02,5))*1.6;grid(np.linspace(-90,90,200),np.linspace(-.6,120,100),Ht,lawn((.10,.13,.04),(.045,.06,.02),.2));g=np.random.default_rng(3);[pine((x_,y,float(Ht(np.array(x_),np.array(y)))-.2),g.uniform(3,5.5),i%8,n=260) for i,(x_,y) in enumerate(zip(g.uniform(-60,60,90),g.uniform(1.5,60,90)))];gy=geyser((-7,3,1),7,2,90);bb=[ball(float(q),glow((1,.30,.03),2.6)) for q in g.uniform(.12,.45,40)];K=[(g.uniform(-24,24),g.uniform(-7,5),g.uniform(0,6)) for _ in bb];area((0,-30,-30),(0,0,-20),20,2600,(1,.55,.30));area((-40,-60,30),(0,0,-20),30,30000,(1,.92,.82));c=cam((0,-60,0),(0,0,-10),50,60,20)
    def up(t):
        gy(t+4);pu.outputs[0].default_value=1+.22*math.sin(t*2.6)
        for o,(x_,z_,p) in zip(bb,K): u=(t*.35+p)%1;o.location=(x_+.6*math.sin(t+p*5),-1.2,-40+z_+5*u);o.scale=[math.sin(u*math.pi)]*3
        k=sm(t/3.4);shotcam(c,(lr(-3,2,k),lr(-24,-74,k),lr(6,-14,k)),(lr(-5,0,k),0,lr(3.5,-23,k)),t,lr(48,54,k),(0,0,-20),.9,0,3)
    return up,D
def C():  # Old Faithful
    H,P=park(28,-55);cr=rock((.55,.50,.42),(.33,.28,.22),.5);grid(np.linspace(-9,9,90),np.linspace(12,30,90),lambda X,Y:-.4+1.7*np.exp(-((X)**2+(Y-21)**2)/18)+.12*fb(X,Y,4),cr);f=geyser((0,21,1.2),15,2,190);h=make(LEAD);w=make('woman');h.rig.location=(-.55,1.3,float(H(np.array(-.5),np.array(1.3))));w.rig.location=(.50,1.55,float(H(np.array(.5),np.array(1.5))));h.rig.rotation_euler=(0,0,rad(176));w.rig.rotation_euler=(0,0,rad(190));c=cam((0,-3,1.6),(0,21,6),50,5,4);D=2.85
    def up(t):
        f(t+3,lr(.55,1.0,sm(t/1.4)))
        for q,s in((h,1),(w,-1)): q.reset();q.stand();q.spine(-3,0,0);q.head(-14,0,7*s+4*math.sin(t+s))
        a=sm((t-.7)/.4);h.arm('R',(h.fk('upperarm01.R')[1]+V((-.09,-.03,-.52))).lerp(h.fk('upperarm01.R')[1]+V((-.02,-.45,.22)),a),pole=(-1,.4,-.4),fingers=V((0,-.1,-1)).lerp(V((.05,-.92,.38)),a),palm=V((1,.1,0)).lerp(V((.2,.1,-1)),a));h.curl('R',0,10,0,[lr(18,4,a),lr(18,60,a),lr(18,64,a),lr(18,66,a)]);h.apply();w.apply();k=t/D;shotcam(c,(lr(.2,-.1,k),lr(-2.6,-2.0,k),1.62),(.0,21,lr(5.8,6.8,k)),t,52,(0,21,6),.7,0,4)
    return up,D
def cone(at,h,r,seed=0,lava=0,snow=.0):
    k,t,b=newmat('cone');v=nd(t,'TexCoord').outputs['Object'];z=nd(t,'SeparateXYZ');t.links.new(v,z.inputs[0]);n=fbm(t,v,.10,11,.66,.3);d=ramp(t,n,((.3,(.040,.034,.032)),(.7,(.13,.105,.095))));t.links.new(mixc(t,ramp(t,mth(t,'ADD',mth(t,'DIVIDE',z.outputs[2],h),mth(t,'MULTIPLY',mth(t,'SUBTRACT',n,.5),.5)),((1.0-snow,(0,0,0)),(1.08-snow,(1,1,1)))) if snow else 0,d,(.80,.83,.88)),b.inputs['Base Color']);b.inputs['Roughness'].default_value=.95;bump(t,b,n,.8,3)
    A_=lambda X,Y:np.hypot(X,Y);H=lambda X,Y:h*np.clip(1-A_(X,Y)/r,0,1)**1.55*(1+.10*fb(np.arctan2(Y,X)*3+seed,A_(X,Y)*.02,5))-h*.16*np.exp(-(A_(X,Y)/(r*.075))**2);o=grid(np.linspace(-r,r,220),np.linspace(-r,r,220),H,k,at);return o,H
def D1():  # the kind you have in mind
    sky(10,-160,.10,.6,.47,1.6,cloudc=(1,.70,.52),seed=8,scol=(1,.62,.35));LD.far((.035,.045,.02),-1);grid(np.linspace(-120,120,90),np.linspace(-14,150,90),lambda X,Y:2*fb(X*.03,Y*.03,4),lawn((.05,.065,.025),(.025,.032,.012),.2));o,H=cone((0,185,-2),82,115,1);C_=Column((0,185,66),80,5.5,240,3,.5,((.42,.33,.29),(.09,.07,.065)),1);lv=glow((1,.13,.008),2.2);g=np.random.default_rng(3)
    for a0 in(-1.75,-1.35,-2.15): 
        p=[];a=a0
        for r_ in np.linspace(9,64,16): a+=g.normal(0,.05);x,y=r_*math.cos(a),r_*math.sin(a);p.append((x,185+y,float(H(np.array(x),np.array(y)))-1.8))
        tube(p,.85,lv)
    bm_=[puff(rock(sc=.6),i,3,.3) for i in range(22)];hot=[ball(.55,glow((1,.22,.02),4)) for _ in range(46)];K=[(g.uniform(0,1),g.uniform(0,6.28),g.uniform(4,13),g.uniform(16,34)) for _ in hot];[setattr(b_,'hide_render',True) for b_ in bm_];l=area((0,150,90),(0,185,60),14,60000,(1,.35,.10));c=cam((0,-10,4),(0,185,50),50,150,20);D=2.45
    def up(t):
        C_.set(t+4,1,.12)
        for o_,(p,a,r_,v) in zip(hot,K): u=((p+t*.42)%1)*3.6;o_.location=(r_*u*math.cos(a),185+r_*u*math.sin(a)*.6,68+v*u-9.8*u*u*.95);o_.hide_render=o_.location.z<18
        k=t/D;shotcam(c,(lr(-6,-1,k),lr(-12,-6,k),4),(0,185,lr(52,58,k)),t,48,(0,185,50),1.2,0,5)
    return up,D
def D2():  # three times before: the whole planet, three blasts
    S=(-.7,-1,.55);ST.space(S,4.4,800);e=SPC.earth(1,sun=S,lights=0,clouds=.55);e.rotation_euler=SPC.face(-110,40);c=cam((0,-4,0),(0,0,0),40,4,8);S_=[Smoke(46,(.50,.46,.42),(.13,.115,.10),i,range(5)) for i in range(3)];g=np.random.default_rng(5);K=[(g.uniform(0,6.28),g.uniform(0,1)**.6,g.uniform(.7,1.3)) for _ in range(46)];fl=[ball(.02,glow((1,.42,.10),7)) for _ in range(3)];P=[(-.085,.035),(.0,.095),(.085,.06)];D=2.3
    def up(t):
        for i,((x,z),sm_,f_) in enumerate(zip(P,S_,fl)):
            u=t-.12-i*.55;y=-math.sqrt(1-x*x-z*z);n=V((x,y,z));f_.location=n*1.005;f_.hide_render=not 0<u<.16;f_.scale=[.6+u*6]*3 if u>0 else [1]*3
            for j,(a,q,w) in enumerate(K): R=.050*(1-math.exp(-max(0,u)*2.0))*q;p=(n+V((R*math.cos(a)*1.25,0,R*math.sin(a)))).normalized()*(1.02+.02*w);sm_.set(j,p,(.010+.020*sm(u/1.2))*w,.92*sm(u/.10) if u>0 else 0,1.0-.35*q*math.cos(a),a+u*.5)
        k=t/D;shotcam(c,(lr(.12,-.05,k),lr(-2.35,-2.15,k),.10),(0,-1,.03),t,34,(0,-1,0),.3+1.2*max(0,1-abs(((t-.12)%.55)-.04)/.1)*(t<1.4),0,6)
    return up,D
def flowwall(n,seed=0,c=(.40,.37,.34),d=(.075,.068,.062)):  # a wall of hot ash rolling towards the camera
    S=Smoke(n,c,d,seed,range(5));g=np.random.default_rng(seed);K=[(g.uniform(-1,1),g.uniform(0,1),g.uniform(0,1),g.uniform(.75,1.3)) for _ in range(n)]
    def f(t,y,H,w=50,z=lambda x,y:0,a=1.0):
        for i,(x,h,b,q) in enumerate(K): roll=t*1.6*q+i;X=x*w;Y=y+b*H*2.0+H*.35*abs(x)**2+1.2*math.sin(roll);Zb=z(X,Y);S.set(i,(X,Y,Zb+H*(h**.9)*(.62+.55*b)*(1+.18*math.sin(roll*.7))+H*.10),H*(.24+.20*b)*q,a,(.62+.55*h)*(1-.12*x),x*3+t*(.9 if i%2 else -.9),1.15)
    return f
def E1():  # hours
    H,P=park(18,-55,g_=1,sunp=2.6,cloud=.8);hz=lambda x,y:float(H(np.array(x),np.array(y)));F=flowwall(340,2);C=Column((10,330,10),170,30,120,4);LV=windbits(70,(10,6,4),4,(.10,.11,.05));c=cam((0,-6,2),(0,60,14),54,50,12);D=2.6
    def up(t):
        y=lr(150,24,(t/D)**.85);F(t,y,lr(24,20,t/D),62,hz);C.set(t+6,1,.05)
        for q,x,yy in P:
            u=(yy-y)/9
            for o in q: o.rotation_euler=(rad(-88*sm(-u+1.0)) if u>0 and u<1 or u<=0 and 0 else (0 if u>1 else rad(-88)),0,0);o.hide_render=u>1e9
        for q,x,yy in P:
            u=(yy-y)
            for o in q: a=0 if u<-6 else rad(-80*sm((u+6)/7));o.rotation_euler=(a if o.type=='MESH' else 0,0,0);o.hide_render=u>4
        LV(t,6*sm(t/2)+.01,(0,2,.2));k=t/D;shotcam(c,(lr(-.8,.2,k),lr(-5,-6,k),1.9),(1.5,60,lr(12,11,k)),t,54,(0,50,8),1.4+1.8*k,1.6*k*math.sin(t*17),7)
    return up,D
def E2():  # what is left
    gloom(14,.075,.9);am=ashmat(.4);H=lambda X,Y:.4*fb(X*.10,Y*.10,5)+np.clip((Y-50)/90,0,1)*14*np.abs(fb(X*.02,Y*.02,5));grid(np.linspace(-90,90,220),np.linspace(-12,160,200),H,am);g=np.random.default_rng(5);bk=dirt((.035,.030,.028),(.012,.010,.010),3)
    for i in range(46): x=g.uniform(-34,34);y=g.uniform(5,75);h=g.uniform(3,9);t_=cyl(.17,.05,h,bk,(x,y,float(H(np.array(x),np.array(y)))+h/2-.2),(g.normal(0,5),g.normal(0,7),0),10);[tube([(x,y,z),(x+.7*math.cos(a),y+.7*math.sin(a),z+.1)],.022,bk) for z,a in zip(np.linspace(h*.4,h*.85,3),g.uniform(0,6.28,3))] if y<34 else None
    [(lambda q:(setattr(q,'rotation_euler',(0,rad(90),g.uniform(0,3)))))(cyl(.18,.10,g.uniform(4,7),bk,(x,y,.25),n=12)) for x,y in((-1.8,4),(2.4,6.5),(-4,9),(4.6,12))];S=Smoke(34,(.36,.34,.32),(.16,.15,.14),2);K=[(g.uniform(-22,22),g.uniform(8,50),g.uniform(0,1)) for _ in range(34)];em=[ball(float(q),glow((1,.22,.03),6)) for q in g.uniform(.01,.03,60)];Q=[(g.uniform(-5,5),g.uniform(1,10)) for _ in em];[setattr(o,'location',(x,y,float(H(np.array(x),np.array(y)))+.01)) for o,(x,y) in zip(em,Q)];f=ashfall(110,(3,6,3.4),1);c=cam((0,-5,1.4),(0,20,3),50,10,5);D=1.15
    def up(t):
        f(t,(0,-1,0))
        for i,(x,y,p) in enumerate(K): u=(p+t*.12)%1;S.set(i,(x+3*u,y,.6+7*u),1.2+3.4*u,.34*min(1,u*5)*(1-u),1,x+u)
        k=t/D;shotcam(c,(lr(-.7,-.2,k),lr(-4.6,-4.0,k),1.5),(.2,20,3.3),t,52,(0,9,2),.8,0,8)
    return up,D
def F_():  # the ash arrives
    gloom(16,.10,1.5);R=street_(4,seed=7,blades=16000,lit=0);CL=Smoke(90,(.20,.185,.175),(.030,.027,.026),4,range(5));g=np.random.default_rng(3);K=[(g.uniform(-1,1),g.uniform(0,1),g.uniform(0,1),g.uniform(.8,1.3)) for _ in range(90)];h=make(LEAD);h.rig.location=(.05,.9,0);f=ashfall(150,(2.4,5,3.2),2);area((-1.6,-2.4,2.2),(0,.9,1.4),1,40,(1,.80,.62));c=cam((0,-2,1.4),(0,.9,1.5),46,2.8,2.6);D=2.5
    def up(t):
        f(t,(0,0,0));a=sm((t+.4)/2.6)
        for i,(x,q,b,w) in enumerate(K): CL.set(i,(x*75+6*t,lr(150,40,a*.8+q*.2)+30*b,18+34*q*a+20*b),(13+8*q)*w,.96*sm(a*3-q),.7+.5*q,x*3+t*.2,1.5)
        h.reset();h.stand();n=sm((t-.4)/.5);m=sm((t-1.45)/.35);h.spine(-2*n,0,0);h.head(-17*n+20*m,0,lr(-4,6,m));h.look(-7*n+12*m,0);_,p=h.fk('upperarm01.R');q=(p+V((-.09,-.03,-.52))).lerp(p+V((.0,-.36,-.12)),m);h.arm('R',q,pole=(-1,.5,-.6),fingers=V((0,-.1,-1)).lerp(V((.25,-.95,.10)),m),palm=V((1,.1,0)).lerp(V((0,.1,1)),m));h.curl('R',lr(16,10,m),8,2);h.expr({'worry':.8,'shock':.25*n*(1-m)},eye_closure=blink(t,1.4));h.apply();k=t/D;shotcam(c,(lr(-.30,-.15,k),lr(-1.75,-1.5,k),lr(1.15,1.38,k)),(.03,.9,lr(1.52,1.45,k)),t,41,face_at(h),.8,0,9)
    return up,D
def buried(seed=9,z=.98):  # a street under more than three feet of ash
    gloom(15,.10,1.3);R=street_(4,seed=seed,trees=False,blades=0);am=ashmat(.7);g=np.random.default_rng(3);CP=[(float(o.location.x),float(o.location.y)) for o in R['cars']];H=lambda X,Y:z+.14*fb(X*.35,Y*.35,5)+.10*np.exp(-((np.abs(X)-10.2)/2.0)**2)+sum(.20*np.exp(-(((X-a)/1.25)**2+((Y-b)/2.6)**2)**2) for a,b in CP)
    grid(np.linspace(-12,12,200),np.linspace(-10,70,360),H,am);[box(11.2,4.9,.16,am,(0,0,0),bev=.03) for _ in ()]
    for h in R['houses']:
        for o in h.children:
            if o.type=='MESH' and o.dimensions.x>9 and o.rotation_euler.x!=0 and o.dimensions.y>3: q=o.copy();q.data=o.data.copy();link(q);q.data.materials.clear();q.data.materials.append(am);q.matrix_parent_inverse=o.matrix_parent_inverse.copy();q.location=o.location+V((0,0,.12))
    for i in range(4): t_=tree((g.choice((-6.6,6.6)),9+i*12,0),6,i,bare=True)
    for o in R['cars']: 
        y=o.location.y;x=o.location.x;b=puff(am,int(y),4,.12);b.location=(x,y+.12,1.40);b.scale=(.66,1.02,.20)
    return H
def G1():
    H=buried();f=ashfall(150,(3,6,3.4),1);h=make('dad');h.rig.location=(-.35,1.6,float(H(np.array(-.35),np.array(1.6)))-.33);sv=IC.ST and film('hole').shovel();am=ashmat(1.5);cl=[puff(ashmat(9),i,4,.12) for i in range(6)];S=Smoke(14,(.40,.385,.37),(.20,.19,.18),3);area((-2,-2.2,3.4),(-.3,1.6,2.0),1,60,(1,.82,.64));bd=fabric((.12,.20,.30),600);c=cam((0,-3,2.2),(0,1.6,1.7),48,4.2,2.8);D=2.0
    def up(t):
        f(t,(0,0,1));h.reset();k=.5-.5*math.cos((t+.35)*2*math.pi/1.7);dn=1-k;M=h.rig.rotation_euler.to_matrix();o=V(h.rig.location);h.spine(14+24*dn,0,8*dn);h.head(4+8*dn,0,0);h.look(6,0)
        for sd,s in(('L',1),('R',-1)): a=h.H['foot.'+sd];h.leg(sd,(s*.15,a.y,a.z),pole=(s*.3,-1,0),foot=(0,0,s*12))
        tip=V((.12,-.94-.06*k,.38+.26*k));top=tip+V((-.24,.64,.73));d=(top-tip).normalized();sv.location=o+tip;q=basis(d,V((0,-1,0)));sv.rotation_mode='QUATERNION';sv.rotation_quaternion=Matrix((q.col[2],q.col[1]*-1,q.col[0])).transposed().to_quaternion();hold(h,'R',o+tip+d*1.0+V((-.02,.05,.05)),pole=(-1,.05,.25),fingers=(.35,-.75,-.5),palm=(.2,-.3,-1));hold(h,'L',o+tip+d*.74+V((.035,.05,0)),pole=(1,.3,-.3),fingers=(-.75,-.55,-.2),palm=(-.25,-.2,1));h.curl('L',62,40);h.curl('R',62,40)
        for i,b in enumerate(cl): b.location=o+tip+V((.07*math.cos(i*2.4),.07*math.sin(i*2.4)-.02,.02+.004*i))-d*.10;b.scale=(.075,.075,.032);b.rotation_euler=(i,i,0)
        for i in range(14): u=(t*.8+i/14)%1;S.set(i,o+V((.05+.3*math.sin(i*3)*u,-.75-.3*u,.55+.6*u)),.10+.22*u,.20*min(1,u*6)*(1-u),1,i+u)
        h.expr({'worry':.6,'tired':.6},mouth_open=.10);h.apply();z=t/D;shotcam(c,(lr(1.0,.7,z),lr(-2.3,-1.9,z),2.35),(-.15,1.7,1.78),t,42,(-.3,1.6,1.9),.9,0,10)
    return up,D
def G2():  # only the top of the car
    H=buried(9,1.02);f=ashfall(150,(3,6,3.4),2);rl=pic(.16,1.25,TEX+'inch.png',(0,0,0),(90,0,0));bpy.data.objects.remove(rl);c=cam((0,-4,2),(-2.2,9,1.2),48,8,4);D=1.95
    def up(t): f(t,(-1,0,1));k=t/D;shotcam(c,(lr(1.4,.5,k),lr(1.8,2.8,k),lr(2.35,2.15,k)),(-2.6,9.6,lr(1.35,1.5,k)),t,50,(-2.2,9,1.2),.8,0,11)
    return up,D
def H_():  # Los Angeles
    gloom(24,.14,2.2,(1,.88,.76));R=street_(3,seed=14,trees=False,blades=0,gr=((.15,.15,.12),(.09,.09,.075)));am=ashmat(1.2);grid(np.linspace(-3.2,3.2,60),np.linspace(-10,50,240),lambda X,Y:.004+.018*fb(X*1.2,Y*1.2,4)+.01,am);[LD.palm((s*6.7,y,0),9.5+(i%2),.6*(-1)**i,i+1,i*40) for i,(s,y) in enumerate(((-1,7),(1,11),(-1,18),(1,24),(-1,31),(1,37)))];[setattr(R['cars'][1],'location',(2.9,12,0))];wt=plain((.60,.60,.58),.5);cyl(.52,.52,.03,wt,(.82,.55,.905),n=64);cyl(.035,.035,.90,wt,(.82,.55,.45),n=20);cyl(.26,.28,.03,wt,(.82,.55,.015),n=32);AR=np.linspace(0,1,26);TH=np.linspace(0,2*np.pi,73);d_=mesh([(.82+.512*a*math.cos(q),.55+.512*a*math.sin(q),.920+.026*min(1,(1-a)*9)**.5*(1+.10*float(fb(np.array(a*math.cos(q)*5),np.array(a*math.sin(q)*5),4)))*(1-.97*math.exp(-(((a*math.cos(q)*.512+.35)/.095)**2+max(0,abs(a*math.sin(q)*.512-.13)-.17)**2/.003)**2))) for a in AR for q in TH],[(i*73+j,i*73+j+1,(i+1)*73+j+1,(i+1)*73+j) for i in range(25) for j in range(72)],am);h=make('woman');h.rig.location=(0,.92,0);h.rig.rotation_euler=(0,0,rad(62));cl=soft(.16,.12,.05,fabric((.42,.09,.07),500),seed=3);f=ashfall(120,(2.6,5,3.2),3);S=Smoke(8,(.52,.50,.47),(.30,.29,.27),1);area((-1.2,-1.6,2.2),(.5,1.0,1.2),1,44,(1,.90,.76));c=cam((0,-2.2,1.6),(.6,1.2,1.1),48,3,2.8);D=2.85
    def up(t):
        f(t);w=math.sin(t*6.5);h.reset();h.stand();h.spine(20,0,-4+3*w);n=sm((t-1.75)/.35);h.head(lr(8,-6,n),0,lr(0,-34,n));h.look(lr(6,0,n),0);p=V((.47+.01*w,.68+.14*w,.952));cl.location=p-V((0,0,.012));cl.rotation_euler=(0,0,.3*w);hold(h,'L',p+V((-.10,.045,.035)),pole=(.6,.7,-.3),fingers=(-.15,-1,-.18),palm=(0,-.1,-1));h.curl('L',10,8);h.arm('R',(-.225,.015,.90),pole=(-1,.55,0),fingers=(.75,-.55,-.35),palm=(.6,.8,0));h.curl('R',28,12);h.expr({'confused':.5*(1-n),'worry':.8*n},eye_closure=blink(t,.7,1.8));h.apply()
        for i in range(8): u=(t*1.3+i/8)%1;S.set(i,p+V((.1*math.sin(i*3)*u,-.05-.2*u,.03+.20*u)),.05+.13*u,.35*(1-u)*min(1,u*6),1,i)
        k=t/D;shotcam(c,(lr(-.35,-.15,k),lr(-1.75,-1.55,k),1.60),(.45,1.1,1.18),t,50,face_at(h),.7,0,12)
    return up,D
def I1():  # a handful of it
    gloom(22,.12,1.6);LD.far((.13,.125,.12),-1.5);h=make(LEAD,st=None);h.rig.location=(0,.62,-1.30);am=ashmat(42);pl=[puff(am,i,5,.10) for i in range(4)];gr=[ball(float(q),plain((.10,.095,.09) if i%3 else (.45,.44,.42),.6)) for i,q in enumerate(np.random.default_rng(1).uniform(.0004,.0011,240))];g=np.random.default_rng(2);K=[(g.normal(0,.020),g.normal(0,.020),g.uniform(0,1.4),g.uniform(.3,1)) for _ in gr];area((-.5,-.6,.8),(0,0,0),.4,7,(1,.88,.74));area((.6,.3,.6),(0,0,0),.4,6,(.6,.75,1));bokeh(0,1,(0,1),(0,1),(0,1));c=cam((0,-.5,.4),(0,0,0),34,.6,3);D=1.6
    def up(t):
        h.reset();hold(h,'R',(-.085,.075,-.035),pole=(-1,.4,-.7),fingers=(.72,-.68,.06),palm=(.08,.12,1));h.curl('R',20,22,0,[14,18,22,26]);h.apply()
        for i,b in enumerate(pl): a=i*2.4;r=.030*math.sqrt(i/12);b.location=(-.030+.35*r*math.cos(a),.022+.35*r*math.sin(a),-.006);b.scale=(.036,.031,.011);b.rotation_euler=(0,0,i)
        for o,(x,y,p,v) in zip(gr,K): z=.36-((t*v*.55+p*.4)%.36);o.location=(x*1.2-.030,y*1.2+.022,z+.008)
        k=t/D;shotcam(c,(lr(.06,.0,k),lr(-.40,-.32,k),lr(.30,.25,k)),(-.015,.0,.012),t,36,(0,-.005,.018),.45,0,13)
    return up,D
def I2():  # not like snow
    ST.polar(14,-130,seed=4);h=make('guy',outfit='male_casualsuit03',tex={});LD.puffer(h,(.03,.12,.22),.032);h.rig.location=(0,.4,.1);g=np.random.default_rng(2);m=plain((.96,.97,1),.8);fl=[ball(float(q),m) for q in g.uniform(.005,.013,190)];K=[(g.uniform(-1.6,1.6),g.uniform(-.2,3),g.uniform(0,3)) for _ in fl];hb=fabric((.55,.53,.48),500);ht=lathe([(0,.122),(.045,.116),(.085,.090),(.108,.045),(.115,.004),(.122,.004),(.125,-.018),(.122,-.040),(.112,-.040)],hb,n=48);ht.scale=(.90,1.10,1);ht.modifiers.new('ss','SUBSURF').render_levels=2;onhead(h,ht,(0,.075,.070),(-8,0,0));area((-1.5,-2.0,2.0),(0,.3,1.4),1,38,(1,.90,.80));c=cam((0,-1.6,1.4),(0,.4,1.4),42,2,2.2);D=2.35
    def up(t):
        for o,(x,y,q) in zip(fl,K): o.location=(x+.12*math.sin(t*1.5+q*4),y,(q-.42*t)%3)
        h.reset();h.stand();h.spine(-3,0,0);h.head(-15+3*math.sin(t*1.2),4*math.sin(t*.9),0);h.look(-6,0);_,p=h.fk('upperarm01.L')
        for sd,s in(('L',1),('R',-1)): _,p=h.fk('upperarm01.'+sd);h.arm(sd,p+V((s*.0,-.36,-.10+.02*math.sin(t*2+s))),pole=(s,.5,-.6),fingers=(-s*.1,-.93,.30),palm=(-s*.1,.2,1));h.curl(sd,14,8,3)
        h.expr({'smile':1.0},eye_closure=blink(t,1.0));h.apply();k=t/D;shotcam(c,(lr(-.25,-.10,k),lr(-1.45,-1.2,k),1.50),(0,.4,1.46),t,40,face_at(h),.6,0,14)
    return up,D
def I3():  # crushed rock and glass
    world((.10,.13,.18),.5);gs=clear_((.62,.72,.74),.30,.95,.05);rk=rock((.30,.28,.26),(.10,.09,.085),4);g=np.random.default_rng(4);S=[]
    for i in range(64):
        q=g.uniform(.04,.17)
        if i%5<3:  # a curved broken shard
            n=int(g.integers(4,7));a=np.sort(g.uniform(0,6.283,n));r=g.uniform(.6,1.2,n);v=[(r[j]*math.cos(a[j])*1.5,r[j]*math.sin(a[j])*.7,.25*(r[j]*math.cos(a[j]))**2) for j in range(n)];v+=[(x*.93,y*.93,z+.12) for x,y,z in v];me=bpy.data.meshes.new('sh');me.from_pydata(v,[],[tuple(range(n))[::-1],tuple(range(n,2*n))]+[(j,(j+1)%n,n+(j+1)%n,n+j) for j in range(n)]);o=obj(me,gs);m_=o.modifiers.new('b','BEVEL');m_.width=.03;m_.segments=2
        else: o=berg(1,i,3,.8,rk)
        o.scale=(q,q,q);S.append((o,g.uniform(-.75,.75),g.uniform(-.5,1.4),g.uniform(-1.1,1.1),g.normal(0,1,3)))
    area((-1.2,-1.4,1.4),(0,0,0),.7,34,(1,.88,.72));area((1.4,.4,.9),(0,0,0),.6,40,(.50,.72,1));area((0,1.6,-1.2),(0,0,0),.8,26,(1,.45,.2));c=cam((0,-1.5,0),(0,0,0),42,1.5,2.2);D=2.45
    def up(t):
        for o,x,y,z,r in S: o.location=(x+.03*math.sin(t+r[0]*3),y,z-.16*t+.1);o.rotation_euler=(r[0]*3+t*r[1]*.8,r[1]*3+t*r[2]*.7,r[2]*3+t*.4)
        k=t/D;shotcam(c,(lr(.15,-.10,k),lr(-1.55,-1.25,k),.05),(0,0,0),t,44,(0,-.1,0),.5,lr(-4,3,k),15)
    return up,D
def J():  # do not breathe it in
    gloom(17,.10,1.4);R=street_(3,seed=7,blades=0,trees=False,gr=((.20,.195,.185),(.12,.115,.11)));h=make(LEAD,hi=0);h.rig.location=(0,.6,0);mk=fabric((.40,.53,.60),900);mm=mesh([(x*.066*(1-.25*abs(v)),-.062*(1-(x*.95)**2)-.006*(1-v*v),v*.050-.010) for v in np.linspace(-1,1,13) for x in np.linspace(-1,1,17)],[(j*17+i,j*17+i+1,(j+1)*17+i+1,(j+1)*17+i) for j in range(12) for i in range(16)],mk);mm.modifiers.new('s','SOLIDIFY').thickness=.002;st=[tube([(s*.064,-.006,z),(s*.080,.045,z*.5+.012),(s*.084,.085,.045)],.0018,plain((.85,.85,.84),.6)) for s in(-1,1) for z in(.02,-.045)];f=ashfall(260,(2.2,4,3.0),3);S=Smoke(34,(.30,.285,.27),(.12,.113,.107),4);g=np.random.default_rng(4);K=[(g.uniform(-4,4),g.uniform(1.8,7),g.uniform(.2,2.8),g.uniform(.6,1.3)) for _ in range(34)];area((-1.5,-1.9,2.1),(0,.6,1.5),.9,46,(1,.82,.64));area((1.6,1.6,2),(0,.6,1.5),.8,30,(.7,.8,1));c=cam((0,-1.2,1.5),(0,.6,1.45),42,1.8,2.2);D=2.4;ms=par([mm]+st,empty());ms.parent=None;onhead(h,ms,(0,-.036,-.068),(0,0,0))
    def up(t):
        f(t)
        for i,(x,y,z,r) in enumerate(K): S.set(i,((x+1.3*t+4)%8-4,y,z),r,.55,1,x+t*.3,1.5)
        cg=max(0,math.sin((t-.25)*8.5))*(.25<t<.98 or 1.35<t<2.1);h.reset();h.stand();h.spine(8+9*cg,0,0);h.head(6+9*cg,0,5);h.look(2,0);hd=face_at(h);M=h.fk('head')[0];hold(h,'R',hd+V((-.045,-.135,-.185)),pole=(-1,.1,-.9),fingers=(.62,.10,.78),palm=(.15,.95,-.1));h.curl('R',42,24);h.expr({'worry':.7},eye_slit=.7*cg+.3,eyebrows_down=.5*cg,eye_closure=.55*cg+blink(t,1.15));h.apply();k=t/D;shotcam(c,(lr(-.32,-.18,k),lr(-1.30,-1.08,k),1.48),(.02,.6,1.42),t,42,hd,.9,0,16)
    return up,D
def K1():  # engines
    gloom(20,.12,1.8);R=street_(3,seed=11,blades=0,trees=False,cars=False,gr=((.20,.195,.185),(.12,.115,.11)));cr=carbody((.75,1.9,0),14,(.05,.11,.22));am=ashmat(1.2);hd=empty((.75,1.9,0),(0,0,14));pt=plain((.05,.11,.22),.28,.25,1);hv=box(1.45,.95,.035,pt,(0,-.475,0),bev=.02);hg=empty((0,-1.0,.95),(-58,0,0));hv.parent=hg;hg.parent=hd;bay=box(1.22,.78,.02,plain((.012,.012,.013),.5),(0,-1.40,.835),(8,0,0),bev=0);bay.parent=hd;[(lambda o:setattr(o,'parent',hd))(q) for q in(box(.55,.45,.12,plain((.20,.20,.21),.4,.7),(0,-1.42,.86),(8,0,0),bev=.03),cyl(.12,.12,.10,plain((.35,.06,.04),.4),(.40,-1.36,.875),n=24),box(.30,.22,.14,plain((.03,.03,.035),.5),(-.42,-1.42,.86),(8,0,0),bev=.02))];h=make('dad');h.rig.location=(-.42,.22,0);h.rig.rotation_euler=(0,0,rad(66));S=Smoke(46,(.34,.325,.31),(.10,.095,.09),3);g=np.random.default_rng(4);K=[(g.uniform(0,1),g.normal(0,1)) for _ in range(46)];f=ashfall(120,(2.6,5,3.2),4);area((-1.6,-2.2,2.4),(0,.6,1.2),1,60,(1,.84,.66));c=cam((0,-2.6,1.6),(.2,.8,1.1),48,3,2.8);D=1.5
    def up(t):
        f(t);b=V((1.05,.45,1.0))
        for i,(p,a) in enumerate(K): u=(p+t*.55)%1;S.set(i,b+V((a*.16*(1+u)+.35*u,.1*a,1.7*u)),.14+.55*u,.75*min(1,u*8)*(1-u)**.7,1,a*3+u*2)
        w=math.sin(t*13);h.reset();h.stand();h.spine(14,0,-6);h.head(4,0,-10);h.arm('L',h.eyeh+V((.06,-.36+.03*w,-.10)),pole=(1,.4,-.6),fingers=(-.6,-.2,.75),palm=(0,-1,-.1));h.curl('L',8,6,4);h.arm('R',(-.225,.015,.95),pole=(-1,.55,0),fingers=(.75,-.55,-.35),palm=(.6,.8,0));h.curl('R',28,12);h.expr({'angry':.5,'worry':.5},eye_slit=.4);h.apply();k=t/D;shotcam(c,(lr(-.55,-.35,k),lr(-2.35,-2.1,k),1.62),(.28,.8,1.14),t,50,face_at(h),.8,0,17)
    return up,D
def K2():  # water
    SL.kitchen();[bpy.data.objects.remove(q) for q in list(bpy.data.objects) if (q.location-V((.6,4.2,1.9))).length<.01];box(6,.02,5,glow((.33,.30,.275),.75),(.6,4.6,2.2));box(6,.02,1.6,plain((.10,.095,.09),.9),(.6,4.5,.18));[cyl(.03,.02,2.4,plain((.03,.028,.025),.9),(x,4.3,1.6),(0,q,0)) for x,q in((-.6,6),(.1,-5),(.9,9),(1.5,-7))];ch=plain((.62,.63,.64),.15,1);box(.62,.42,.03,plain((.45,.46,.47),.25,.9),(0,.95,.925),bev=.01);bs=box(.54,.34,.012,plain((.30,.31,.32),.3,.9),(0,.95,.932));tube([(0,1.14,.93),(0,1.14,1.16),(0,1.08,1.24),(0,.98,1.24),(0,.94,1.19)],.013,ch);cyl(.022,.022,.05,ch,(0,1.14,.95),n=24);[(cyl(.016,.016,.05,ch,(s*.11,1.14,.955),n=20),box(.07,.014,.012,ch,(s*.13,1.12,.985),bev=.004)) for s in(-1,1)];wt,t,b=newmat('mud');v=nd(t,'TexCoord').outputs['Object'];mp=nd(t,'Mapping');mp.name='mv';t.links.new(v,mp.inputs[0]);mp.inputs['Scale'].default_value=(1,1,.18);n=fbm(t,mp.outputs[0],60,6,.6);t.links.new(ramp(t,n,((.3,(.055,.050,.045)),(.7,(.20,.185,.165)))),b.inputs['Base Color']);b.inputs['Roughness'].default_value=.12;b.inputs['Coat Weight'].default_value=1;bump(t,b,n,.6,.01);st=cyl(.0085,.0070,.26,wt,(0,.94,1.055),n=24);gl=lathe([(0,0),(.033,0),(.040,.12),(.0375,.12),(.031,.006),(0,.006)],clear_((.88,.96,1),.05,.8,.03),(0,.94,.94),48);wl=lathe([(0,0),(.030,0),(.0365,1),(0,1)],wt,(0,.94,.947),48);dr=[ball(float(q),wt) for q in np.random.default_rng(2).uniform(.002,.005,24)];g=np.random.default_rng(3);K=[(g.uniform(0,6.28),g.uniform(.1,.35),g.uniform(.3,.7),g.uniform(0,1)) for _ in dr];area((.9,.3,1.8),(0,.95,1.0),.6,30,(1,.90,.76));area((-.8,.2,1.5),(0,.95,1.0),.5,16,(.65,.80,1));c=cam((0,.1,1.3),(0,.95,1.06),34,.9,2.8);D=1.7
    def up(t):
        mp.inputs['Location'].default_value=(0,0,t*2.6);lv=lr(.012,.100,cl(t/1.5));wl.scale=(1,1,lv);on=.5+.5*math.sin(t*21)*(.2<t<.45);st.scale=(lr(.6,1,on),lr(.6,1,on),1)
        for o,(a,v,vz,p) in zip(dr,K): u=((t*2.4+p)%1)*.22;o.location=(v*u*math.cos(a),.94+v*u*math.sin(a),.947+lv+vz*u-4.9*u*u)
        k=t/D;shotcam(c,(lr(-.26,-.16,k),lr(.28,.38,k),lr(1.26,1.20,k)),(0,.95,1.055),t,36,(0,.93,1.05),.4,0,18)
    return up,D
def K3():  # crops
    gloom(14,.10,1.4);am=ashmat(.5);grid(np.linspace(-40,40,160),np.linspace(-8,120,260),lambda X,Y:.10*np.sin(X*2*np.pi/.8)*.5+.05*fb(X*.8,Y*.8,4)+.03,am);g=np.random.default_rng(5);LV=[]
    lf=lambda c:(lambda m:m)(plain(c,.8));Ms=[plain((.17,.15,.085),.85),plain((.24,.23,.21),.95),plain((.12,.115,.05),.85)];stm=plain((.16,.14,.07),.9);T0=[]
    for v_ in range(5):
        P=[tube([(0,0,0),(.02,.01,.8),(.10*(-1)**v_,.04,1.55)],.014,stm)];
        for j in range(7):
            a=j*2.6+v_;z=.25+j*.18;L=.62+.1*g.random();n=9;w=.045;V_=[]
            for i in range(n): u=i/(n-1);r=L*u*(1-.35*u);h=z+.30*u-1.05*u*u*L;V_+=[(r*math.cos(a)-w*math.sin(a)*(1-u)**.6,r*math.sin(a)+w*math.cos(a)*(1-u)**.6,h),(r*math.cos(a)+w*math.sin(a)*(1-u)**.6,r*math.sin(a)-w*math.cos(a)*(1-u)**.6,h)]
            P.append(mesh(V_,[(2*i,2*i+1,2*i+3,2*i+2) for i in range(n-1)],Ms[(j+v_)%3]))
        ear=cyl(.030,.016,.22,plain((.22,.19,.11),.9),(.05*(-1)**v_,.02,.95),(0,18*(-1)**v_,0),12);P.append(ear);T0.append(P)
    for r in range(-9,10):
        for i in range(26):
            y=-.6+i*.46+g.normal(0,.05);x=r*.8+.4+g.normal(0,.04)
            if abs(x)<.35 and y<1: continue
            e=empty((x,y,0),(g.normal(0,7),g.normal(0,9),g.uniform(0,360)));e.scale=[g.uniform(.8,1.15)]*3
            for o in T0[int(g.integers(5))]: q=o.copy();link(q);q.parent=e
    for P in T0:
        for o in P: o.hide_render=True
    h=make('worker_');h.rig.location=(-.10,2.9,0);f=ashfall(150,(2.4,5,3.0),4);area((-2,-1.4,3),(0,2.9,1.4),1.2,90,(1,.80,.60));c=cam((0,-1.6,1.6),(0,2.9,1.2),48,4.4,3);D=1.7
    def up(t):
        f(t);h.reset();h.stand();h.spine(8,0,0);n=sm((t-.4)/.4);h.head(lr(4,16,n),0,-6);h.look(8,0);p=V((.18,2.52,1.18));hold(h,'L',p,pole=(1,.5,-.6),fingers=(.1,-.95,.0),palm=(-.4,.1,.9));h.curl('L',34,20);h.arm('R',(-.225,.015,.95),pole=(-1,.55,0),fingers=(.75,-.55,-.35),palm=(.6,.8,0));h.curl('R',28,12);h.expr({'sad':.9},eye_closure=blink(t,.9));h.apply();k=t/D;shotcam(c,(lr(.35,.15,k),lr(-1.3,-.7,k),1.55),(-.02,2.9,1.24),t,48,face_at(h),.7,0,19)
    return up,D
def L1():  # wet ash
    gloom(18,.075,.6,(.80,.86,1));hs=house((0,3,0),0,(.42,.40,.34),11,7,2.8,1,(.20,.195,.19));am=ashmat(1.0);box(80,80,.1,ashmat(.6),(0,0,-.05),bev=0);wt,t,b=newmat('wetash');v=nd(t,'TexCoord').outputs['Object'];n=fbm(t,v,1.8,10,.68);t.links.new(ramp(t,n,((.3,(.10,.095,.09)),(.7,(.26,.25,.235)))),b.inputs['Base Color']);t.links.new(ramp(t,n,((.42,(.12,.12,.12)),(.6,(.75,.75,.75)))),b.inputs['Roughness']);bump(t,b,n,.7,.05);pk=7*.36;a=math.atan2(pk,3.5);U=grid(np.linspace(-5.6,5.6,160),np.linspace(0,4.35,70),lambda X,Y:.13+.06*fb(X*.9,Y*.9,5)-.10*np.clip(1-Y/.25,0,1)-.05*np.exp(-((np.sin(X*2.2+.8*fb(X,Y,2)))/.16)**2),wt);U.rotation_euler=(a,0,0);U.location=(0,3-.45,2.8-.45*pk/3.5+.06);g=np.random.default_rng(4);rm=clear_((.80,.88,.96),.35,.7,.1);R_=[(box(.0025,.0025,float(q),rm,bev=0),g.uniform(-3.6,3.6),g.uniform(-1.5,4.5),g.uniform(0,7),g.uniform(8,11)) for q in g.uniform(.10,.24,330)];S=Smoke(30,(.42,.44,.47),(.24,.26,.28),2,range(5,8));K=[(g.uniform(-3.5,3.5),g.uniform(0,3.4),g.uniform(0,1)) for _ in range(30)];sp=[ball(.012,rm) for _ in range(70)];Q=[(g.uniform(-3,3),g.uniform(.1,3.2),g.uniform(0,1),g.normal(0,.5)) for _ in sp];dp=[ball(.018,plain((.12,.115,.11),.05,0,1),sc=(.7,.7,1.6)) for _ in range(26)];area((-3,-4,5),(0,4,3),2,240,(.70,.82,1));area((3,-1,4),(0,4,3.4),1.2,90,(1,.80,.6));c=cam((0,-3,4),(0,5,3.6),46,7,4);D=1.8
    def up(t):
        for o,x,y,z,v in R_: o.location=(x-.05*((z-v*t)%7),y,(z-v*t)%7+.5);o.rotation_euler=(0,.05,0)
        for o,(x,y,p,vx) in zip(sp,Q): u=((t*3.1+p)%1)*.16;zz=2.8-.45*pk/3.5+y*pk/3.5+.22;o.location=(x+vx*u,3-.45+y,zz+1.1*u-4.9*u*u)
        for i,o in enumerate(dp): u=((t*1.3+i*.37)%1);o.location=(-3.2+i*.26,2.50,2.36-4.9*u*u*.6)
        for i,(x,y,p) in enumerate(K): S.set(i,(x,3+y,2.8+y*.72+.3),.4+.25*p,.05,1,x+t*.4,2)
        k=t/D;shotcam(c,(lr(-2.6,-2.0,k),lr(-5.2,-4.4,k),lr(2.5,2.8,k)),(.1,4.0,lr(2.75,2.95,k)),t,50,(0,3.2,2.9),.8,0,20)
    return up,D
def L2():  # the roof gives way
    world((.20,.24,.30),.25);wl=paint((.30,.28,.22));wall(6,2.7,wl,(0,3,0),0,None,plain((.5,.48,.44),.5));wall(6,2.7,wl,(-2.6,0,0),90);wall(6,2.7,wl,(2.6,0,0),-90);floor(6,7,wood((.18,.09,.045),(.09,.04,.02),1,.38,'X',.12));sofa((0,2.2,0),0,(.10,.17,.18));frame(.6,.5,TEX+'pic2.png',(0,2.98,1.75));ce=plain((.50,.49,.46),.9);pl=ashmat(2.2);g=np.random.default_rng(5);T_=[]
    for i in range(8):
        for j in range(8): x,y=-2.27+i*.65,-.3+j*.45;r=math.hypot(x*.9,(y-1.3));T_.append((box(.645,.445,.05,ce,(x,y,2.72),bev=0),V((x,y,2.72)),.30+.20*r+g.uniform(0,.06),V(g.normal(0,2.6,3)),r<1.75))
    bm_=[(box(.10,3.4,.16,wood((.24,.15,.085),(.13,.075,.04),1,.7,'Y')),x,.38+.12*abs(x),g.uniform(-1,1)) for x in(-1.1,-.35,.4,1.1)];cl_=[(puff(pl,i,4,.3),g.uniform(-1.3,1.3),g.uniform(.0,2.6),g.uniform(.33,1.0),g.uniform(.10,.34)) for i in range(80)];S=Smoke(80,(.36,.345,.33),(.12,.115,.11),3);K=[(g.uniform(-1.8,1.8),g.uniform(-.4,2.6),g.uniform(0,1),g.uniform(.7,1.4)) for _ in range(80)];area((0,1.2,5.2),(0,1.2,0),2.2,360,(.75,.84,1));area((-1.8,-1.6,1.9),(0,1.6,1.0),.9,60,(1,.82,.58));box(20,20,.1,glow((.35,.38,.42),.6),(0,1,9),bev=0);c=cam((0,-2.6,1.4),(0,1.4,1.4),52,4,3.2);D=1.75
    def up(t):
        for o,L,t0,w,f_ in T_:
            u=max(0,t-t0) if f_ else 0;o.location=L+V((0,0,-.10*sm((t-t0+.3)/.3)*f_-4.9*u*u));o.rotation_euler=w*u
            if o.location.z<.06: o.location.z=.06+.02*(L.x+3);o.rotation_euler=(w.x*.12,w.y*.10,w.z)
        for o,x,t0,r in bm_: u=max(0,t-t0);z=max(.35+.1*abs(r),2.80-4.9*u*u);o.location=(x+.2*r*min(1,u*2),1.2,z);o.rotation_euler=(rad(16*r*min(1,u*2.4)),rad(9*r*min(1,u*2)),rad(8*r*min(1,u*2)))
        for o,x,y,t0,s in cl_: u=max(0,t-t0);o.location=(x*(1+.12*u),y,max(s*.3+.10*max(0,1-abs(x)/1.4),2.95-4.9*u*u));o.scale=(s,s,s*.75);o.rotation_euler=(x*3+min(u,.75)*4,y*3,u*0);o.hide_render=u<=0
        for i,(x,y,p,q) in enumerate(K): u=max(0,t-.72-.35*p);S.set(i,(x*(1+1.0*u),y-.9*u*q,.25+1.1*u*q),(.20+.95*sm(u/1.0))*q,.80*sm(u/.10)*(1-.4*u) if u>0 else 0,1,x+u*1.5)
        s=quake(t,.80,1,2.2);k=t/D;shotcam(c,(.25+.03*s*math.sin(t*51),-2.75+.10*t,1.38+.03*s*math.cos(t*47)),(0,1.4,1.42),t,54,(0,1.6,1.2),1.0,1.6*s*math.sin(t*39),21)
    return up,D
def M1():  # nothing flies
    world((.30,.29,.28),.35);fl=plain((.26,.255,.25),.16,0,.5);box(16,9,.05,fl,(0,-1.5,-.025),bev=0);fr=plain((.10,.105,.11),.4,.5);gloom(14,.10,1.0);[box(.09,.12,4.2,fr,(x,2.6,2.1)) for x in(-4.8,-2.9,-1.0,.9,2.8,4.7)];box(12,.12,.12,fr,(0,2.6,3.1));box(12,.16,.25,fr,(0,2.6,.12));box(16,9,.1,plain((.30,.30,.30),.6),(0,-1.5,4.2));am=ashmat(.4);grid(np.linspace(-120,120,120),np.linspace(4,240,120),lambda X,Y:-2.6+.10*fb(X*.2,Y*.2,4),am);P=[]
    for x,y,r in((3.0,30,-62),(-26,70,-70),(24,95,-75)): p=plane_();p.location=(x,y,1.0);p.rotation_euler=(0,0,rad(r));P.append(p)
    # a coat of ash along the top of the nearest plane
    a_=lathe([(2.03*math.sin(q),2.03*math.cos(q)) for q in ()]+[(0,0),(0,0)],am) if 0 else None;v=[];
    for y in np.linspace(-13,13,50):
        for q in np.linspace(-1.15,1.15,16): v.append((2.05*math.sin(q),y,2.05*math.cos(q)))
    i=np.arange(800).reshape(50,16);co=mesh(np.array(v),np.stack([i[:-1,:-1],i[1:,:-1],i[1:,1:],i[:-1,1:]],-1).reshape(-1,4),am);co.parent=P[0]
    bd=box(2.05,.10,1.55,plain((.02,.02,.022),.4),(-.72,1.6,2.72),bev=.02);S_=[pic(1.95,1.4625,TEX+f'dep{i}.png',(-.72,1.545,2.72),(90,0,0),em=1.2) for i in(0,1)];h=make('woman');h.rig.location=(.42,.35,0);h.rig.rotation_euler=(0,0,rad(168));h2=make('dad');h2.rig.location=(-.95,.75,0);h2.rig.rotation_euler=(0,0,rad(192));cs=par([box(.38,.24,.56,plain((.06,.16,.26),.35,0,.4),(0,0,.36),bev=.05,seg=4)]+[cyl(.011,.011,.46,plain((.6,.6,.62),.25,1),(x,.06,.82),n=12) for x in(-.07,.07)]+[box(.20,.035,.035,plain((.03,.03,.03),.5),(0,.06,1.05),bev=.014)],empty((.95,.40,0),(0,0,50)));area((-2.4,-2.6,3.4),(0,.3,1.4),1.6,120,(1,.90,.78));f=ashfall(160,(6,14,6),5);c=cam((0,-3,1.4),(0,.8,1.7),50,3.4,3);D=2.3
    def up(t):
        f(t,(0,6,-1))
        S_[1].hide_render=t<.35;S_[0].hide_render=t>=.35
        for q,s in((h,1),(h2,-1)): q.reset();q.stand();n=sm((t-.9)/.4);q.spine(-2,0,0);q.head(-12+16*n,0,16*s);q.apply()
        k=t/D;shotcam(c,(lr(.45,.25,k),lr(-3.5,-3.1,k),1.50),(-.15,.9,1.92),t,54,(-.3,.8,1.8),.7,0,22)
    return up,D
def M2():  # the planet dims
    S=(-.75,-1,.45);ST.space(S,4.6,800);e=SPC.earth(1,sun=S,lights=0,clouds=.5);e.rotation_euler=SPC.face(-85,28);L_=next(o for o in bpy.data.objects if o.type=='LIGHT');m=bpy.data.materials.new('veil');m.use_nodes=True;t_=m.node_tree;t_.nodes.remove(t_.nodes['Principled BSDF']);tc=nd(t_,'TexCoord').outputs['Object'];mp=nd(t_,'Mapping');mp.inputs['Scale'].default_value=(1,1,3.2);t_.links.new(tc,mp.inputs[0]);n=fbm(t_,mp.outputs[0],2.2,11,.62,.8);d=nd(t_,'VectorMath',operation='DOT_PRODUCT');src=V((-.18,-.86,.48)).normalized();t_.links.new(tc,d.inputs[0]);d.inputs[1].default_value=src;on=nd(t_,'Value');q=mth(t_,'ADD',d.outputs['Value'],mth(t_,'MULTIPLY',mth(t_,'SUBTRACT',n,.5),.75));al=mth(t_,'MULTIPLY',ramp(t_,mth(t_,'ADD',mth(t_,'MULTIPLY',mth(t_,'SUBTRACT',q,on.outputs[0]),3.0),.5),((0,(0,0,0)),(1,(1,1,1)))),ramp(t_,n,((.25,(.62,.62,.62)),(.6,(.96,.96,.96)))));b=nd(t_,'BsdfDiffuse');t_.links.new(ramp(t_,n,((.3,(.12,.105,.092)),(.7,(.42,.385,.345)))),b.inputs[0]);tr=nd(t_,'BsdfTransparent');mx=nd(t_,'MixShader');t_.links.new(al,mx.inputs[0]);t_.links.new(tr.outputs[0],mx.inputs[1]);t_.links.new(b.outputs[0],mx.inputs[2]);t_.links.new(mx.outputs[0],t_.nodes['Material Output'].inputs[0]);w=sph(1.016,m,192,96);c=cam((0,-4,0),(0,0,0),42,4,8);D=2.85
    def up(t): on.outputs[0].default_value=lr(1.05,-1.0,sm((t+.1)/2.7));L_.data.energy=lr(4.6,2.0,sm(t/2.6));e.rotation_euler=SPC.face(-85-3*t,28);k=t/D;shotcam(c,(lr(.3,-.1,k),lr(-3.5,-3.9,k),.5),(0,0,0),t,42,(0,-1,0),.4,0,23)
    return up,D
def N_():  # the last one
    world((.020,.024,.045),1.0);SPC.stars(.35,SPC.galaxy(-40,40,40),.10);G_=lambda X,Y:1.5*fb(X*.02,Y*.02,4)+np.clip((Y-60)/120,0,1)*14*np.abs(fb(X*.012,Y*.012,5));grid(np.linspace(-160,160,180),np.linspace(-14,260,200),G_,lawn((.045,.045,.030),(.020,.020,.014),.2));g=np.random.default_rng(4);[pine((x,y,float(G_(np.array(x),np.array(y)))-.3),g.uniform(6,12),i%8,n=360,c=(.010,.014,.010)) for i,(x,y) in enumerate(zip(g.uniform(-60,60,70),g.uniform(16,95,70)))];C=Column((0,210,4),165,17,430,5,1.1,((.19,.140,.118),(.020,.015,.016)),1);area((0,190,14),(0,120,10),30,300000,(1,.30,.07));area((-60,60,120),(0,210,90),40,80000,(.45,.55,.85));bl=glow((.75,.82,1),60);LT=[]
    for i in range(5):
        x,z=g.uniform(-22,22),g.uniform(78,108);p=[(x,186,z)]
        for j in range(11): x+=g.normal(0,3.4);z-=g.uniform(4,9);p.append((x,186,z))
        a=tube(p,.28,bl);a.data.splines[0].order_u=2;q=p[4];b_=[(q[0],186,q[2])]
        for j in range(5): b_.append((b_[-1][0]+g.uniform(2,6)*(1 if i%2 else -1),186,b_[-1][2]-g.uniform(1,6)))
        b2=tube(b_,.16,bl);b2.data.splines[0].order_u=2;LT.append((a,b2))
    zl=area((0,170,100),(0,210,90),30,1,(.70,.80,1));T_=[.35,.95,1.7,2.35,3.2,3.75];hot=[ball(.6,glow((1,.22,.02),4)) for _ in range(40)];K=[(g.uniform(0,1),g.uniform(-13,13),g.uniform(20,42)) for _ in hot];c=cam((0,-10,3),(0,200,60),54,120,20);D=4.3
    def up(t):
        C.set(t*1.3+5,1,.10,light=1.0);f_=0
        for i,(a,b) in enumerate(LT): on=any(j%5==i and 0<=t-q<.16 and not .05<t-q<.09 for j,q in enumerate(T_));a.hide_render=b.hide_render=True;f_=max(f_,on)
        zl.data.energy=900000*f_+1
        for o,(p,vx,v) in zip(hot,K): u=((p+t*.30)%1)*5;o.location=(vx*u,196,8+v*u-4.9*u*u);o.hide_render=o.location.z<4
        k=t/D;shotcam(c,(lr(-5,3,k),lr(-12,-4,k),3.2),(0,200,lr(56,66,k)),t,54,(0,190,60),1.3,.8*math.sin(t*3)+2*f_*math.sin(t*50),24)
    return up,D
def O_():  # slow lava
    sky(5,-150,.075,.6,.46,.9,cloudc=(.9,.55,.42),seed=9,scol=(1,.55,.30));k,t,b=newmat('lava');v=nd(t,'TexCoord').outputs['Object'];mp=nd(t,'Mapping');mp.name='mv';t.links.new(v,mp.inputs[0]);n=fbm(t,mp.outputs[0],1.1,10,.62,.8);vo=nd(t,'TexVoronoi',feature='DISTANCE_TO_EDGE');vo.inputs['Scale'].default_value=2.6;ad=nd(t,'VectorMath',operation='ADD');t.links.new(mp.outputs[0],ad.inputs[0]);cm=nd(t,'CombineXYZ');[t.links.new(mth(t,'MULTIPLY',n,.7),cm.inputs[i]) for i in range(3)];t.links.new(cm.outputs[0],ad.inputs[1]);t.links.new(ad.outputs[0],vo.inputs['Vector']);cr=ramp(t,vo.outputs[0],((.0,(1,1,1)),(.035,(.75,.75,.75)),(.12,(0,0,0))));at=nd(t,'Attribute');at.attribute_name='hot';h_=mth(t,'ADD',mth(t,'MULTIPLY',cr,mth(t,'ADD',.55,at.outputs['Fac'])),mth(t,'MULTIPLY',at.outputs['Fac'],ramp(t,n,((.57,(0,0,0)),(.72,(1,1,1))))));t.links.new(ramp(t,n,((.3,(.012,.010,.010)),(.7,(.055,.046,.043)))),b.inputs['Base Color']);b.inputs['Roughness'].default_value=.55;t.links.new(ramp(t,h_,((.05,(0,0,0)),(.35,(.45,.025,.002)),(.75,(.95,.10,.005)),(1.0,(1,.24,.02)))),b.inputs['Emission Color']);b.inputs['Emission Strength'].default_value=1.15;bump(t,b,mth(t,'ADD',mth(t,'MULTIPLY',n,1.2),mth(t,'MULTIPLY',cr,-.6)),.9,.12)
    xs=np.linspace(-9,9,220);u=np.linspace(0,1,150);X,U=np.meshgrid(xs,u);i=np.arange(X.size).reshape(X.shape);o=mesh(np.zeros((X.size,3)),np.stack([i[:-1,:-1],i[:-1,1:],i[1:,1:],i[1:,:-1]],-1).reshape(-1,4),k);A_=o.data.attributes.new('hot','FLOAT','POINT');gm=dirt((.12,.095,.07),(.05,.04,.03),1.2);grid(np.linspace(-14,14,120),np.linspace(-6,40,160),lambda X,Y:.06*fb(X,Y,4),gm);LD.far((.03,.03,.02),-1);grass(9000,lambda g,n:(g.uniform(-4,4,n),g.uniform(-4,3.0,n)),(.08,.26),.004,(.20,.17,.06),(.09,.08,.03),bend=1);g=np.random.default_rng(3);[pine((x,y,0),g.uniform(6,10),i,n=500,c=(.010,.014,.010)) for i,(x,y) in enumerate(((-9,24),(-5,30),(6,26),(10,31),(1.5,36)))];fl=[flame((0,0,0),.16,.030,1.6) for _ in range(0)];Q=[(g.uniform(-3,3),g.uniform(0,6)) for _ in fl];S=Smoke(26,(.36,.30,.27),(.13,.105,.095),2,range(5,8));area((0,3.2,1.6),(0,0,.2),3,50,(1,.36,.10));c=cam((0,-3.6,1.0),(0,3,.7),48,4.5,3.2);D=3.35
    def up(t):
        fr=1.9-.30*t;lb=.55*fb(xs*.35+3,0*xs+t*.10,3)+.28*fb(xs*1.3,0*xs+t*.2,3);y0=fr+lb*1.5;H=.62+.12*fb(xs*.6+2,0*xs+t*.12,3);a=np.minimum(U/.35,1)*np.pi/2;v=np.maximum(U-.35,0)/.65;Y=y0[None]+.42*(1-np.cos(a))+v**1.3*22;Z=H[None]*np.sin(a)**.75+.16*fb(X*.7,(Y+.30*t)*.7,5)*np.clip(v*8+.15,0,1)+v*1.6;o.data.vertices.foreach_set('co',np.stack([X,Y,Z],-1).astype(np.float32).ravel());hot=np.clip(1.15-(U/.35),0,1)*.75+.35*np.exp(-v*9);A_.data.foreach_set('value',hot.astype(np.float32).ravel());o.data.update();o.data.polygons.foreach_set('use_smooth',[True]*len(o.data.polygons));mp.inputs['Location'].default_value=(0,.30*t,0)
        for i,(f,(x,p)) in enumerate(zip(fl,Q)): yy=float(np.interp(x,xs,y0))-.05;w=.55+.45*math.sin(t*13+p)+.2*math.sin(t*23+p*2);f.location=(x,yy,.02);f.scale=(1,1,max(.15,w));f.rotation_euler=(.12*math.sin(t*9+p),.12*math.cos(t*8+p),0)
        for i in range(26): q=(t*.25+i/26)%1;x=-3.5+i*.28;S.set(i,(x+1.0*q,fr+.8+(i%5)*.5,.6+2.4*q),.35+1.0*q,.28*min(1,q*6)*(1-q),1,i+q)
        k=t/D;shotcam(c,(lr(-.55,.0,k),lr(-3.3,-3.5,k),lr(.95,.85,k)),(.05,3,lr(.62,.66,k)),t,48,(0,1.4,.4),.6,0,25)
    return up,D
def P1():  # worried?
    SL.livingroom();h=make(LEAD);h.rig.location=(0,.40,-.40);area((-1.5,-1.9,2.0),(0,.3,1.0),1.0,60,(1,.88,.74));area((1.7,-.9,1.7),(0,.3,1.0),.6,18,(.65,.78,1));c=cam((0,-1.5,1.2),(0,.3,1),42,1.8,2.0);D=1.65
    def up(t):
        h.reset();sit(h,.15,-.46,.40,4);h.spine(12,0,0);h.head(4,0,6*math.sin(t*1.5));h.look(0,8*math.sin(t*3.2));w=.012*math.sin(t*24);hd=face_at(h)
        for sd,s in(('L',1),('R',-1)): h.arm(sd,(s*.045+w*s,-.30,1.16+w),pole=(s,.4,-.6),fingers=(-s*.55,-.35,.75),palm=(-s*.8,.2,.1));h.curl(sd,34,18)
        h.expr({'worry':1.0},eye_opened_up=.3,eye_closure=blink(t,.6,1.2));h.apply();shotcam(c,(.12,-1.38+.07*t,1.20),(0,.3,1.05),t,42,hd,.7,0,26)
    return up,D
def P2():  # the people who watch it
    world((.30,.34,.42),.12);wall(5,2.8,paint((.10,.13,.15)),(0,1.5,0),0);frame(1.1,.62,TEX+'seis.png',(-.75,1.46,1.75));bx=box(.98,.05,.63,plain((.012,.012,.014),.35),(.75,1.47,1.72));pic(.90,.56,TEX+'calm.png',(.75,1.44,1.72),em=1.2);table((0,-.05,0),1.7,.75,.78,wood((.20,.10,.05),(.10,.045,.02),1,.35));dr=cyl(.16,.16,.34,plain((.72,.70,.64),.7),(.36,-.05,.97),(0,90,0),48);mt=plain((.5,.51,.53),.3,.9);[box(.02,.24,.26,mt,(.36+s*.19,-.05,.91)) for s in(-1,1)];box(.46,.30,.03,mt,(.36,-.05,.795));ne=par([box(.004,.20,.004,mt,(0,-.10,0),bev=0),ball(.006,plain((.7,.05,.03),.4),(0,-.0,0))],empty((.36,.0,1.0)));h=make('doc');h.rig.location=(-.12,.66,0);area((-1.5,-1.3,2.1),(0,.4,1.3),.9,56,(1,.86,.68));area((1.6,.2,1.9),(0,.5,1.3),.6,24,(.6,.76,1));c=cam((0,-1.6,1.5),(0,.5,1.3),42,1.8,2.2);D=1.95
    def up(t):
        dr.rotation_euler=(t*.7,rad(90),0);ne.location.x=.36+.006*math.sin(t*37)+.004*math.sin(t*61);ne.location.y=-.21;h.reset();h.stand();n=sm((t-.9)/.35);h.spine(10,0,0);h.head(lr(18,-1,n),0,lr(14,2,n));h.look(lr(10,0,n),0);hold(h,'L',(.20,.30,.86),pole=(1,.5,-.4),fingers=(.1,-1,-.15),palm=(0,0,-1));h.curl('L',10,6);hold(h,'R',(-.38,.34,.855),pole=(-1,.5,-.4),fingers=(.1,-1,-.15),palm=(0,0,-1));h.curl('R',10,6);tk=max(0,math.sin(t*12))*(t>1.0);h.expr({'calm':1,'talk':.8*tk},eyebrows_up=.3*n,eye_closure=blink(t,.5,1.5));h.apply();k=t/D;shotcam(c,(lr(-.25,-.1,k),lr(-1.45,-1.25,k),1.50),(.05,.45,1.28),t,45,face_at(h),.6,0,27)
    return up,D
def P3():  # one red ball among 730,000
    world((.45,.50,.60),.35);g=np.random.default_rng(3);me=ball(.05,plain((.74,.74,.72),.32,0,.4)).data;r=.05;P=[]
    v=[];n=0;D_=5.2;xs=np.arange(-5.5,5.5,.098);ys=np.arange(-1.2,15,.085);X,Y=np.meshgrid(xs,ys);X=X+(np.arange(len(ys))%2)[:,None]*.049;X=X+g.normal(0,.008,X.shape);Y=Y+g.normal(0,.008,Y.shape);Z=.07*fb(X*.9,Y*.9,4)+.012*g.random(X.shape);pts=np.stack([X,Y,Z],-1).reshape(-1,3);d0=np.hypot(pts[:,0]-.0,pts[:,1]-.10);pts=np.concatenate([pts[d0>.158],[(.102*math.cos(q),.10+.102*math.sin(q),float(.07*fb(np.array(.102*math.cos(q))*.9,np.array(.10+.102*math.sin(q))*.9,4))+.004*(i%3)) for i,q in enumerate(np.linspace(.2,6.483,7)[:-1])]]);from money import instances;src=bpy.data.objects[-1];q=np.tile([1.,0,0,0],(len(pts),1));instances(pts,q,src,np.ones(len(pts)));src.location=(0,0,-9);z0=float(.07*fb(np.array(0.)*.9,np.array(.10)*.9,4));rb=ball(.05,plain((.62,.03,.02),.22,0,.8),(0,.10,z0+.028));box(20,20,.02,plain((.25,.25,.25),.9),(0,4,-.12),bev=0);area((-1.6,-1.4,2.4),(0,.5,0),1.0,90,(1,.90,.76));area((2.4,3.5,2.2),(0,1,0),1.4,120,(.60,.76,1));c=cam((0,-.6,.5),(0,.1,0),40,.8,3);D=3.45
    def up(t): k=sm((t-.15)/3.0);shotcam(c,(lr(.03,-.55,k),lr(-.32,-1.6,k),lr(.33,1.95,k)),(lr(0,.05,k),lr(.10,.95,k),lr(.03,0,k)),t,lr(38,52,k),(0,.10,.03),.4,0,28)
    return up,D
def Q1():  # all quiet
    H,P=park(30,-55);f=geyser((-6,48,0),9,3,110);h=make('dad');h.rig.location=(.45,1.4,float(H(np.array(.45),np.array(1.4))));h.rig.rotation_euler=(0,0,rad(18));tp=par([tube([(0,0,1.18),(.30*math.cos(a),.30*math.sin(a),.6),(.42*math.cos(a),.42*math.sin(a),0)],.014,plain((.05,.05,.055),.4,.6)) for a in(.5,2.6,4.7)]+[box(.30,.20,.16,plain((.70,.45,.05),.4,0,.3),(0,0,1.28),bev=.02),cyl(.035,.035,.10,plain((.02,.02,.022),.2,0,1),(-.14,-.05,1.30),(0,90,0),24),box(.14,.004,.09,glow((.25,1,.45),1.2),(.03,-.102,1.29),bev=0)],empty((-.20,1.05,float(H(np.array(-.2),np.array(1.0)))),(0,0,14)));tp.scale=(.80,.80,.80);area((-1.6,-1.8,2.2),(.2,1.3,1.4),1,34,(1,.92,.82));c=cam((0,-2,1.5),(0,1.4,1.3),48,3.2,3);D=1.95
    def up(t):
        f(t+2);h.reset();h.stand();n=sm((t-.8)/.35);h.spine(8,0,-6);h.head(lr(12,-3,n),0,lr(-22,-6,n));h.look(lr(6,0,n),0);hold(h,'R',(-.10,1.03,float(tp.location.z)+1.115),pole=(-1,.6,-.7),fingers=(-.15,-.95,-.2),palm=(.1,0,-1));h.curl('R',20,10);h.expr({'smile':.9*n,'calm':1-n},eye_closure=blink(t,.7,1.6));h.apply();k=t/D;shotcam(c,(lr(-.30,-.15,k),lr(-1.75,-1.45,k),1.55),(.08,1.5,1.34),t,48,face_at(h),.7,0,29)
    return up,D
def Q2():  # enjoy the view
    H,P=park(22,-55,cloud=.5);f=geyser((-8,58,0),12,4,130);h=make(LEAD);w=make('woman');z0=float(H(np.array(0.),np.array(1.6)));bk=wood((.17,.125,.09),(.055,.04,.03),3,.95);th=np.linspace(0,2*np.pi,57);xx=np.linspace(-1.35,1.35,120);A_,X_=np.meshgrid(th,xx);R_=.225+.012*fb(X_*1.2,np.cos(A_)*2+np.sin(A_)*3,4)+.010*np.abs(np.sin(A_*17+2*fb(X_*.8,A_*0,3)))*(np.abs(X_)<1.34);i_=np.arange(A_.size).reshape(A_.shape);mesh(np.stack([X_,1.75+R_*np.cos(A_),z0+.215+R_*np.sin(A_)],-1).reshape(-1,3),np.stack([i_[:-1,:-1],i_[:-1,1:],i_[1:,1:],i_[1:,:-1]],-1).reshape(-1,4),bk);[cyl(.222,.222,.02,wood((.42,.30,.18),(.25,.16,.09),4,.8),(q*1.345,1.75,z0+.215),(0,90,0),n=48) for q in(-1,1)];h.rig.location=(-.33,1.62,z0+.02);w.rig.location=(.36,1.62,z0+.06);c=cam((0,-2,1.4),(0,1.6,1.0),50,3.2,3);D=5.15
    def up(t):
        f(t+3)
        for q,s in((h,1),(w,-1)):
            q.reset();sit(q,.13,-.44,.0,4);n=sm((t-1.5)/.5)*(1-sm((t-3.6)/.5));q.spine(6,0,0);q.head(lr(-2,0,n),0,lr(10*s,26*s,n));q.look(0,lr(0,8*s,n))
            for sd,x in(('L',1),('R',-1)): a=q.H['foot.'+sd];q.leg(sd,(x*.13,-.46,a.z+.02),foot=(0,0,x*6));q.arm(sd,(x*.13,-.27,.63+(.02 if s<0 else 0)),pole=(x,.6,-.4),fingers=(-x*.25,-1,-.10),palm=(0,0,-1));q.curl(sd,16,8)
            q.loc=V((0,0,-.41 if s>0 else -.39));q.expr({'smile':.65+.35*n},eye_closure=blink(t,.8+.5*(s<0),2.6,4.1));q.apply()
        k=t/D;shotcam(c,(lr(-.55,.15,k),lr(-1.75,-2.35,k),lr(1.25,1.45,k)),(.0,1.8,lr(1.02,1.18,k)),t,44,face_at(h),.7,0,30)
    return up,D
FN=dict(A=A,A2=A2,B=B,C=C,D1=D1,D2=D2,E1=E1,E2=E2,F=F_,G1=G1,G2=G2,H=H_,I1=I1,I2=I2,I3=I3,J=J,K1=K1,K2=K2,K3=K3,L1=L1,L2=L2,M1=M1,M2=M2,N=N_,O=O_,P1=P1,P2=P2,P3=P3,Q1=Q1,Q2=Q2)
SPEED=1.0
CUTS=[('A',0,0),('A2',1.32,0),('B',3.67,0),('C',7.96,0),('D1',10.81,0),('D2',13.17,0),('E1',15.48,0),('E2',17.96,0),('F',19.08,0),('G1',21.55,0),('G2',23.5,0),('H',25.47,0),('I1',28.43,0),('I2',30.0,0),('I3',32.36,0),('J',34.71,0),('K1',37.12,0),('K2',38.6,0),('K3',40.28,0),('L1',41.9,0),('L2',43.72,0),('M1',45.46,0),('M2',47.72,0),('N',50.48,0),('O',54.78,0),('P1',58.04,0),('P2',59.64,0),('P3',61.56,0),('Q1',64.87,0),('Q2',66.84,0)]
