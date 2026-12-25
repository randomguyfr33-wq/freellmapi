# "What if all the ice on Earth melted?"
from ground import *
ST=film('stop')
CAST['dad']=dict(CAST['randy'],age=40,skin='middleage_caucasian_male')
CAST['grey']=dict(CAST['doc'],outfit='male_casualsuit04',tex={},shoes='shoes06')
W1,W2=(.006,.055,.075),(.05,.055,.045)
def cliff(x=(-60,60),y=20,h=22,seed=0,mat=None,back=90,nx=220,sc=1.0):  # front of a glacier: cracked, leaning blocks
    xs=np.linspace(*x,nx);u=np.linspace(0,1,90);X,U=np.meshgrid(xs,u);cell=np.floor(X/4.5*sc+1.2*pn(X*.1*sc+seed,U*3));o=.9*np.sin(cell*12.9+seed)+1.6*fb(X*.12*sc+seed,U*2,5);gap=np.exp(-((X/4.5*sc+1.2*pn(X*.1*sc+seed,U*3)-cell-.5)/.5)**8);top=h*(1+.10*np.sin(cell*7.1+seed)+.12*fb(X*.05*sc,0*X+seed,3));Y=y+o*1.2/sc-(1-gap)*-2.2/sc+U*1.5;Z=top*U**.9;f1=grid(np.zeros(2),np.zeros(2),None,None) if 0 else None
    v=np.stack([X,Y,Z],-1).reshape(-1,3);n,m=nx,90;i=np.arange(n*m).reshape(m,n);f=np.stack([i[:-1,:-1],i[:-1,1:],i[1:,1:],i[1:,:-1]],-1).reshape(-1,4);M=mat or icemat(.45*sc);a=mesh(v,f,M);yb=np.linspace(0,1,70);X2,B=np.meshgrid(xs,yb);t_=top[-1][None]*(1-0*B);Y2=Y[-1][None]+B**1.3*back;Z2=t_*(1-B*.0)+B*h*.35+.7*fb(X2*.12*sc,Y2*.12*sc,5)*np.clip(B*8,0,1)-1.0*np.clip(1-np.abs(np.sin(Y2*.35*sc+2*fb(X2*.05,Y2*.05,3)))*4,0,1)*np.clip(B*6,0,1);v=np.stack([X2,Y2,Z2],-1).reshape(-1,3);i=np.arange(n*70).reshape(70,n);f=np.stack([i[:-1,:-1],i[:-1,1:],i[1:,1:],i[1:,:-1]],-1).reshape(-1,4);b=mesh(v,f,M);return a,b
def A():  # the ice breaks
    sky(24,-60,.15,.45,.52,3.8,seed=4);cliff(seed=1);s,m=sea(90,14,.6,1,8,W1,.25,3,2,(-90,-70,-.2));LD.far((.004,.03,.04),-1);g=np.random.default_rng(3);bl=[berg(1,i,5,1.25,icemat(.8)) for i in range(5)];K=[(-3.0,16.5,9,5.4,.10),(1.6,16.6,11,4.8,.30),(4.6,16.8,8,4.2,.5),(-6.4,16.8,8,3.8,.42),(-.6,16.0,17,3.2,.2)];fl=[berg(float(q),i+7,4,.6) for i,q in enumerate(g.uniform(.4,1.6,12))]
    for i,o in enumerate(fl): o.location=(g.uniform(-14,14),g.uniform(-4,13),0)
    S=Smoke(90,(.80,.84,.86),(.42,.50,.54),2);c=cam((0,-26,5),(0,16,9),50,42,14);Q=[(int(g.integers(5)),g.uniform(-1,1),g.uniform(0,1),g.uniform(.6,1.5)) for _ in range(90)];D=2.0
    def up(t):
        m.time=t*1.3
        for o,(x,y,z,r,t0) in zip(bl,K): u=max(0,t-t0);o.scale=(r*.62,r*.5,r);o.location=(x,y-1.6*u-1.2*u*u,max(-r*1.2,z-4.9*u*u*1.1));o.rotation_euler=(rad(-16*u),rad((x)*3*u),x)
        for i,(k,a,p,q) in enumerate(Q):
            x,y,z,r,t0=K[k];hit=t0+math.sqrt(max(.1,z-1)/5.4)*.86;u=(t-hit-.25*p);S.set(i,(x+a*(2.2+3.4*max(0,u)),y-2-2.0*max(0,u)*q,.8+(9*q*max(0,u)-4.9*max(0,u)**2)+1.2*q),(1.2+2.6*max(0,u))*q,.95*sm(u/.08)*(1-sm((u-.7)/1.0)),1,a+u)
        k=t/D;shotcam(c,(lr(-2,0,k),lr(-24,-21,k),lr(4.2,4.8,k)),(0,16,9.5),t,50,(0,16,8),1.6+2*(t>1),0,1)
    return up,D
def A2():  # the white planet turns blue
    S=(-.75,-1,.55);world((0,0,0),0);stars(800,300,2);SPC.sunlight(S,4.6);e=SPC.earth(1,sun=S,lights=2,clouds=.5);m=next(q for q in bpy.data.materials if q.name.startswith('earth'));t_=m.node_tree;b=t_.nodes['Principled BSDF'];old=b.inputs['Base Color'].links[0].from_socket;x=nd(t_,'SeparateXYZ');tc=nd(t_,'TexCoord').outputs['Object'];t_.links.new(tc,x.inputs[0]);n=fbm(t_,tc,5,10,.62,.4);on=nd(t_,'Value');la=mth(t_,'ADD',x.outputs[2],mth(t_,'MULTIPLY',mth(t_,'SUBTRACT',n,.5),.30));w=ramp(t_,mth(t_,'ADD',mth(t_,'MULTIPLY',mth(t_,'SUBTRACT',la,on.outputs[0]),12),.5),((0,(0,0,0)),(1,(1,1,1))));t_.links.new(mixc(t_,w,old,(.80,.85,.90)),b.inputs['Base Color']);c=cam((0,-4,0),(0,0,0),42,4,8);D=1.95
    def up(t): on.outputs[0].default_value=lr(.80,1.35,sm((t-.15)/1.6));e.rotation_euler=SPC.face(-50-6*t,48);k=t/D;shotcam(c,(lr(.35,.1,k),lr(-3.7,-3.2,k),.5),(0,0,.05),t,42,(0,-1,0),.4,0,2)
    return up,D
def range_(seed=0,snow=.45,h=60,y0=60,floor_=None,x=(-200,200),far=520):  # snowy mountains round a valley
    k,t,b=newmat('mt');v=nd(t,'TexCoord').outputs['Object'];z=nd(t,'SeparateXYZ');t.links.new(v,z.inputs[0]);g=nd(t,'NewGeometry');q=nd(t,'SeparateXYZ');t.links.new(g.outputs['Normal'],q.inputs[0]);n=fbm(t,v,.09,11,.66,.3);r=ramp(t,n,((.3,(.055,.052,.052)),(.7,(.19,.175,.165))));f=ramp(t,mth(t,'ADD',mth(t,'ADD',q.outputs[2],mth(t,'MULTIPLY',mth(t,'SUBTRACT',n,.5),.7)),mth(t,'MULTIPLY',z.outputs[2],.35/h)),((1.0-snow,(0,0,0)),(1.12-snow,(1,1,1))));t.links.new(mixc(t,f,r,(.82,.86,.92)),b.inputs['Base Color']);b.inputs['Roughness'].default_value=.85;bump(t,b,n,.9,2.5)
    H=lambda X,Y:np.clip(np.maximum((np.abs(X)-14)/60,(Y-far*.62)/90),0,1.6)**.8*h*(.45+.75*ridge(X*.011+seed,Y*.011,7)*.62)-1.5;grid(np.linspace(*x,340),np.linspace(-20,far,380),H,k);return H
def B1():  # every glacier
    sky(26,-50,.15,.40,.55,3.9,seed=2);range_(3,.55,80);m,t,b=newmat('gl');v=nd(t,'TexCoord').outputs['Object'];x=nd(t,'SeparateXYZ');t.links.new(v,x.inputs[0]);w=fbm(t,v,.05,5,.5);st=mth(t,'ADD',mth(t,'MULTIPLY',mth(t,'SINE',mth(t,'ADD',mth(t,'MULTIPLY',x.outputs[0],.42),mth(t,'MULTIPLY',w,9))),.5),.5);f=fbm(t,v,.5,10,.66);t.links.new(ramp(t,mth(t,'ADD',mth(t,'MULTIPLY',st,.45),mth(t,'MULTIPLY',f,.6)),((.24,(.12,.13,.14)),(.40,(.36,.58,.68)),(.62,(.78,.86,.90)),(.9,(.86,.90,.93)))),b.inputs['Base Color']);b.inputs['Roughness'].default_value=.6;bump(t,b,f,.8,.6);grid(np.linspace(-26,26,200),np.linspace(-20,340,560),lambda X,Y:1.0+Y*.045+1.6*(1-(X/26)**2)+1.1*fb(X*.16,Y*.16,5)-1.3*np.clip(1-np.abs(np.sin(Y*.55+3*fb(X*.06,Y*.06,3)+.02*X*X))*3.5,0,1),m);c=cam((0,-16,9),(0,60,10),50,50,20);D=1.35
    def up(t): k=t/D;shotcam(c,(lr(-6,-3,k),lr(-16,-9,k),lr(12,13.5,k)),(1,90,14),t,54,(0,40,8),1,0,3)
    return up,D
def B2():  # every ice sheet
    H=ST.polar(12,seed=2);bl=[berg(float(r),i,5,.8,icemat(.9)) for i,r in enumerate((3.2,2.1,4.4,1.6))]
    for o,p in zip(bl,((-7,24,0),(6,17,-.2),(13,38,0),(-3.6,12,-.3))): o.location=p
    P=[]
    for i,(x,y,r) in enumerate(((-.7,1.8,18),(.65,1.2,-20),(1.7,3.4,-8),(-1.9,4.2,14))): e,pose=LD.penguin(1);e.location=(x,y,float(H(np.array(x),np.array(y))));e.rotation_euler=(0,0,rad(r));P.append((pose,i))
    c=cam((0,-4,1.2),(0,2,.8),48,5,3.2);D=1.5
    def up(t):
        for p,i in P: p(t,math.sin(t*1.6+i*1.7),max(0,math.sin(t*3+i*2.1)-.5))
        k=t/D;shotcam(c,(lr(-.5,0,k),lr(-3.6,-3.2,k),1.25),(.1,3,1.25),t,50,(0,1.5,.8),.7,0,4)
    return up,D
def B3():  # running into the sea
    sky(20,-55,.14,.45,.52,3.6,seed=6);cliff((-60,60),16,17,5);s,m=sea(90,14,.7,1,8,W1,.35,3,2,(-90,-70,-.2));LD.far((.004,.03,.04),-1);S=Smoke(260,(.82,.87,.90),(.46,.55,.60),3);g=np.random.default_rng(4);F=[(-9.5,1.0),(-2.2,1.6),(5.4,1.2),(11.5,.8)];K=[(int(g.choice(4,p=(.2,.4,.25,.15))),g.uniform(0,1),g.normal(0,1),g.uniform(.6,1.3),g.random()<.30) for _ in range(260)];c=cam((0,-22,5),(0,14,7),50,34,14);D=2.6;yf=[]
    dg=None
    def up(t):
        m.time=t*1.2
        for i,(f,p,a,q,mist) in enumerate(K):
            x,w=F[f];u=(t*.62*q+p)%1
            if mist: S.set(i,(x+a*1.6*w,12.6-2.2*u,.8+2.6*u),(1.1+1.7*u)*w,.55*min(1,u*6)*(1-u),1,a+u)
            else: z=17.5*(1-u*u)-.3;S.set(i,(x+a*.28*w*(1+u),14.4-1.9*u-1.0,z),(.55+.75*u)*w,.85*min(1,u*8)*(1-.35*u),1,a+u*2,.7)
        k=t/D;shotcam(c,(lr(-4,-1.5,k),lr(-20,-17,k),lr(4.5,4.0,k)),(-.6,14,7.6),t,50,(0,14,7),1.0,0,5)
    return up,D
def C1():  # already in the water
    sky(30,-62,.15,.40,.55,4,seed=5);LD.far((.02,.12,.16),-60);bg=box(400,1,130,None,(0,60,-65),bev=0);m,t,b=newmat('deep');z=nd(t,'SeparateXYZ');t.links.new(nd(t,'NewGeometry').outputs['Position'],z.inputs[0]);b.inputs['Base Color'].default_value=(0,0,0,1);b.inputs['Specular IOR Level'].default_value=0;t.links.new(ramp(t,mth(t,'ADD',mth(t,'DIVIDE',z.outputs[2],14),1),((0,(.001,.012,.028)),(.55,(.004,.070,.115)),(1,(.05,.30,.38)))),b.inputs['Emission Color']);b.inputs['Emission Strength'].default_value=1;bg.data.materials.append(m)
    top=berg(2.3,3,6,.62,icemat(1.0));top.location=(0,4,.35);bot=berg(4.6,5,6,1.0,icemat(.7,(.35,.72,.80),(.02,.20,.30)));bot.location=(.3,4.5,-4.7);cp=berg(2.4,8,6,.55,icemat(.8,(.45,.78,.85),(.03,.25,.35)));cp.location=(0,4,-.55)
    s,om=sea(60,14,.35,.9,6,(.010,.10,.13),.15,3,2,(-60,-1.0,0),.05);k,t,b=newmat('veil');t.nodes.remove(b);x=nd(t,'SeparateXYZ');t.links.new(nd(t,'NewGeometry').outputs['Position'],x.inputs[0]);e=nd(t,'Emission');t.links.new(ramp(t,mth(t,'ADD',mth(t,'DIVIDE',x.outputs[2],10),1),((0,(.001,.020,.045)),(1,(.03,.22,.29)))),e.inputs[0]);tr=nd(t,'BsdfTransparent');mx=nd(t,'MixShader');t.links.new(ramp(t,mth(t,'ADD',mth(t,'DIVIDE',x.outputs[2],10),1),((0,(.80,.80,.80)),(1,(.30,.30,.30)))),mx.inputs[0]);t.links.new(tr.outputs[0],mx.inputs[1]);t.links.new(e.outputs[0],mx.inputs[2]);t.links.new(mx.outputs[0],t.nodes['Material Output'].inputs[0]);xs=np.linspace(-14,14,120);fr=mesh(np.zeros((240,3)),[(i,i+1,i+121,i+120) for i in range(119)],k,smooth=False);fr.visible_shadow=False;ln=mesh(np.zeros((240,3)),[(i,i+1,i+121,i+120) for i in range(119)],glow((.55,.85,.92),.9),smooth=False);ln.visible_shadow=False;area((0,2,8),(0,4,-4),9,900,(.45,.85,1));bb=[ball(float(q),plain((.6,.85,.9),.05,0,1,.8)) for q in np.random.default_rng(2).uniform(.02,.07,34)];g=np.random.default_rng(3);K=[(g.uniform(-3.5,3.5),g.uniform(0,3),g.uniform(0,8)) for _ in bb];c=cam((0,-9,0),(0,4,-1),50,12,8);D=3.8
    def up(t):
        om.time=t*1.2;w=.07*np.sin(xs*1.1+t*2.2)+.04*np.sin(xs*2.7-t*3.1);b_=.05*math.sin(t*1.4)
        fr.data.vertices.foreach_set('co',np.concatenate([np.stack([xs,0*xs-1.2,0*xs-40],1),np.stack([xs,0*xs-1.2,w],1)]).astype(np.float32).ravel());fr.data.update();ln.data.vertices.foreach_set('co',np.concatenate([np.stack([xs,0*xs-1.21,w-.022],1),np.stack([xs,0*xs-1.21,w+.012],1)]).astype(np.float32).ravel());ln.data.update()
        for o,z in((top,.35),(bot,-4.7),(cp,-.55)): o.location.z=z+b_;o.rotation_euler=(rad(1.2*math.sin(t*.9)),rad(1.5*math.sin(t*.7)),0)
        for o,(x,y,z) in zip(bb,K): q=(z+t*.9)%8;o.location=(x+.1*math.sin(t*4+z),y,-8+q);o.hide_render=q>7.7
        k=sm(t/D);shotcam(c,(lr(-.5,.3,k),lr(-8.6,-10.6,k),lr(.55,-1.0,k)),(0,4,lr(.35,-2.6,k)),t,52,(0,3,-1),.6,0,6)
    return up,D
def C2():  # ice on land
    sky(24,-55,.15,.45,.52,3.9,seed=8);rk=rock((.26,.23,.20),(.09,.08,.07),.5);grid(np.linspace(-60,60,240),np.linspace(-22,18,130),lambda X,Y:.6*fb(X*.18,Y*.18,6)+np.clip((Y+6)*.10,-1.5,3),rk);cliff((-50,50),12,19,9);h=make('worker_',outfit='male_casualsuit03',tex={});LD.puffer(h,(.03,.12,.22),.032);z=.15;h.rig.location=(1.1,2.0,z);h.rig.rotation_euler=(0,0,rad(160));hardhat(h,(.62,.10,.06));S=Smoke(40,(.80,.86,.90),(.45,.54,.60),3);g=np.random.default_rng(5);K=[(g.uniform(0,1),g.normal(0,1),g.uniform(.7,1.3)) for _ in range(40)];c=cam((0,-9,2),(0,8,7),52,12,5);D=2.75
    def up(t):
        h.reset();h.stand();h.spine(-4,0,0);h.head(-18+3*math.sin(t),0,8*math.sin(t*.8));h.apply()
        for i,(p,a,q) in enumerate(K): u=(t*.7*q+p)%1;S.set(i,(-4.2+a*.22*(1+u),9.6-1.2*u,18*(1-u*u)+.6),(.35+.6*u),.7*min(1,u*8)*(1-.4*u),1,a+u*2,.7)
        k=t/D;shotcam(c,(lr(-.6,0,k),lr(-6.4,-5.4,k),1.7),(.2,8,lr(5.4,6.6,k)),t,56,(1.1,2,1.4),.7,0,7)
    return up,D
CAST['worker_']=dict(male=1,age=46,muscle=.6,weight=.58,height=.55,skin='middleage_caucasian_male',eyes='grey',brow='eyebrow001',outfit='male_worksuit01',shoes='shoes02',st=dict(style='crop',color=(.10,.07,.05),seed=9,scale=.8),d={'head/head-square':.4,'eyes/*-eye-scale-incr':.35})
def D_():  # ice cubes in a drink
    SL.kitchen();table((0,-.05,0),1.25,.75,.76,wood((.30,.17,.09),(.17,.085,.04),1,.32));h=make('woman');h.rig.location=(.10,.62,-.36);gm,t,b=newmat('glass');b.inputs['Base Color'].default_value=(.96,.99,1,1);b.inputs['Transmission Weight'].default_value=1;b.inputs['Roughness'].default_value=.02;b.inputs['IOR'].default_value=1.25;wm,t,b=newmat('drink');b.inputs['Base Color'].default_value=(.72,.90,.95,1);b.inputs['Transmission Weight'].default_value=1;b.inputs['Roughness'].default_value=.0;b.inputs['IOR'].default_value=1.12;im,t,b=newmat('cube');b.inputs['Base Color'].default_value=(.86,.94,.97,1);b.inputs['Transmission Weight'].default_value=.55;b.inputs['Roughness'].default_value=.18;b.inputs['IOR'].default_value=1.2;b.inputs['Coat Weight'].default_value=1;v=nd(t,'TexCoord').outputs['Object'];bump(t,b,fbm(t,v,40,4,.6),.3,.004)
    G=empty((-.10,-.22,.76));par([lathe([(0,0),(.040,0),(.046,.145),(.0435,.145),(.038,.008),(0,.008)],gm,n=64),lathe([(0,.009),(.0375,.009),(.0418,.108),(0,.108)],wm,n=64)],G);cu=[box(.030,.030,.028,im,bev=.005,seg=4) for _ in range(5)];K=[(-.014,-.012,.100,.3),(.016,-.006,.104,1.2),(-.002,.018,.098,2.2),(.010,.014,.078,.8),(-.016,.006,.074,1.7)];area((.5,1.45,1.9),(0,.0,.9),1.1,70,(.85,.93,1));area((-1.6,-1.0,1.9),(0,.2,1),1.0,44,(1,.90,.78));c=cam((0,-1,1),(0,0,.9),34,.8,2.6);D=2.35
    def up(t):
        for o,(x,y,z,r) in zip(cu,K): o.location=V(G.location)+V((x+.002*math.sin(t*2+r),y+.002*math.cos(t*2.3+r),z+.0025*math.sin(t*3+r*2)));o.rotation_euler=(.35*math.sin(r*5)+.05*math.sin(t*2+r),.3*math.cos(r*4),r+.12*t)
        h.reset();sit(h,.13,-.42,.36,4);h.spine(12,0,0);h.head(12,0,6);h.look(10,4);hold(h,'L',(.26,.02,.80),pole=(1,.5,-.5),fingers=(-.7,-.7,0),palm=(0,0,-1));h.curl('L',14,8);hd=face_at(h);hold(h,'R',hd+V((-.075,-.005,-.17)),pole=(-1,.1,-1),fingers=(.35,-.10,.9),palm=(.6,.5,.4));h.curl('R',50,26);h.expr({'calm':1,'smile':.35},eye_closure=blink(t,.9));h.apply();k=t/D;shotcam(c,(lr(-.34,-.24,k),lr(-.80,-.68,k),lr(1.00,.97,k)),(-.03,.05,.915),t,40,(-.10,-.24,.85),.4,0,8)
    return up,D
def flat_ruler(loc,h,w=1.6): return pic(w,h,TEX+'feet.png',loc,(90,0,0),em=.12)
def E():  # 216 feet
    B,P=ST.daycity(5,1.0);s,m=sea(120,14,.9,1.0,8,(.010,.055,.065),.25,4,2,(-120,-60,0));tw=box(10,10,73.2,winmat(9,0,0,(.40,.36,.30),1.67,3.66,1),(0,44,36.6),bev=0);r=flat_ruler((0,38.9,36.6),73.2,3.4);sg=pic(9,2.8,TEX+'ft216.png',(0,38.5,70.5),(90,0,0),em=.5);sg.hide_render=True;fo=dustwall(4,(20,6,1),3,(.80,.84,.86),(.5,.56,.6),(1.5,3));c=cam((0,-20,40),(0,44,30),50,60,20);D=4.25
    def up(t):
        z=lr(2,65.8,sm((t-.1)/3.0));m.time=t*1.2;s.location.z=z;k=t/D;sg.hide_render=t<3.0;shotcam(c,(lr(5,-3,k),lr(-8,-2,k),z+lr(9,8,k)),(0,44,z+lr(9,1.5,sm(t/3.2))),t,54,(0,44,z),1.0,0,9)
    return up,D
def F():  # as tall as a twenty-storey building
    sky(32,-60,.16,.45,.5,4,seed=9);tw=box(17,15,73.2,winmat(9,0,0,(.42,.38,.32),2.1,3.66,1),(0,44,36.6-65.8),bev=0);box(17.6,15.6,1.2,plain((.30,.29,.27),.8),(0,44,73.2-65.8),bev=0);rf=73.2-65.8+.6;box(4,4,3,plain((.32,.31,.29),.8),(4.5,47,rf+1.5));g=np.random.default_rng(3);M=[winmat(i,0,0,w,2.1,3.3,1) for i,w in enumerate(((.30,.28,.25),(.20,.10,.075),(.36,.36,.36)))]
    for i in range(16): w,d,h_=g.uniform(14,22),g.uniform(14,22),g.uniform(3,30);x=g.uniform(-70,70);y=g.uniform(80,190);box(w,d,h_*2,M[i%3],(x,y,0),bev=0)
    s,m=sea(120,15,.9,1.1,9,(.010,.055,.065),.30,4,2,(-120,-40,0));LD.far((.008,.04,.05),-2);h=make('friend');k_=make('woman');h.rig.location=(-2.2,37.6,rf);k_.rig.location=(-.8,37.4,rf);[box(.05,.05,1.0,plain((.4,.4,.4),.4,.6),(x,36.7,rf+.5)) for x in np.linspace(-8.2,8.2,14)];[box(16.6,.05,.05,plain((.4,.4,.4),.4,.6),(0,36.7,rf+z)) for z in(.5,1.0)];c=cam((0,10,8),(0,40,6),46,30,14);D=3.1
    def up(t):
        m.time=t+2
        for q,s_ in((h,1),(k_,-1)): q.reset();q.stand();w=math.sin(t*7+s_);[(lambda sd,x:(q.arm(sd,q.fk('upperarm01.'+sd)[1]+V((x*(.20+.10*w*x),-.08,.46)),pole=(x,.3,0),fingers=(x*.2+.2*w,-.1,1),palm=(0,-1,0)),q.curl(sd,10,6,6)))(sd,x) for sd,x in(('L',1),('R',-1))];q.head(-4,0,8*s_);q.expr({'shock':.8,'worry':.4});q.apply()
        k=t/D;shotcam(c,(lr(-9,-6,k),lr(10,14,k),lr(5.0,8.0,k)),(-1.2,40,lr(3.0,5.6,k)),t,50,(-1.5,37.5,rf+1),1.5,1.5*math.sin(t*1.6),10)
    return up,D
def newyork(seed=5,wl=0,n=70):  # towers of an island city standing in water
    g=np.random.default_rng(seed);M=[winmat(i,.0,0,w,(2.1,2.6,1.8,2.2)[i%4],3.4,1) for i,w in enumerate(((.33,.30,.26),(.19,.10,.075),(.40,.40,.40),(.13,.16,.19)))]
    for i in range(n):
        x=g.uniform(-190,190);y=g.uniform(0,150);w,d=g.uniform(15,28),g.uniform(15,28);h=g.uniform(25,95)*(1+1.5*math.exp(-((x-30)/55)**2)*g.random());box(w,d,h*2,M[int(g.integers(4))],(x,190+y,0),bev=0)
        if h>105: box(w*.5,d*.5,18,M[2],(x,190+y,h+9),bev=0);cyl(1,.2,34,plain((.5,.5,.5),.4,.6),(x,190+y,h+34),n=8)
def G1():
    sky(28,-60,.15,.50,.50,3.9,seed=7);newyork();s,m=sea(150,15,1.4,1.1,10,(.010,.055,.065),.30,4,2,(-150,-40,0));LD.far((.008,.04,.05),-3);c=cam((0,-20,14),(0,190,30),46,120,30);gl=[box(.5,.05,.12,plain((.75,.76,.78),.6),bev=0) for _ in range(6)];D=2.1
    def up(t):
        m.time=t*1.1;k=t/D
        for i,o in enumerate(gl): a=math.sin(t*9+i*2);o.scale=(1.6,1,1);o.location=(-9+i*3.4+3*t,24+i*3,13+1.4*math.sin(i*2)+.3*a);o.rotation_euler=(0,.5*a,.4)
        shotcam(c,(lr(-24,-8,k),lr(-30,-22,k),lr(9,11,k)),(6,190,38),t,48,(0,120,20),1.3,0,11)
    return up,D
def liberty(loc,s=20.6):  # the copper lady, from a posed person; feet at loc
    m,t,b=newmat('copper');v=nd(t,'TexCoord').outputs['Object'];f=fbm(t,v,3.0,10,.66,.4);t.links.new(ramp(t,f,((.30,(.055,.17,.14)),(.55,(.14,.36,.29)),(.75,(.27,.50,.41)))),b.inputs['Base Color']);b.inputs['Roughness'].default_value=.7;bump(t,b,f,.4,.02);h=make('woman',outfit='mindfront_kimono',tex={},hair=('toigo_curled_under_bob',(.3,.3,.3)))
    h.reset();h.stand();h.arm('R',(-.20,-.06,2.02),pole=(-1,.1,.0),fingers=(0,-.15,1),palm=(1,0,0));h.curl('R',70,40);h.arm('L',(.25,-.22,1.10),pole=(1,.5,-.5),fingers=(-.3,-.8,.5),palm=(-.9,.1,.1));h.curl('L',40,20);h.head(-2,0,0);h.apply();P=[o for o in bpy.data.objects if o.parent==h.rig]
    for o in P:
        for i in range(len(o.data.materials)): o.data.materials[i]=m
    q=[lathe([(0,-.14),(.020,-.13),(.026,.0),(.060,.05),(.066,.065),(.045,.065),(0,.06)],m,n=24)];q[0].location=(-.185,-.075,2.13);gd=plain((.75,.50,.14),.25,1);fl=puff(gd,2,4,.35);fl.scale=(.050,.050,.085);fl.location=(-.185,-.075,2.26);E=h.eyeh;cr=[box(.022,.012,.20,m,(E.x+.125*math.sin(rad(a))*1.5,E.y+.085,E.z+.10+.125*math.cos(rad(a))*1.35),(0,a,0),bev=.003) for a in range(-75,76,25)];bd=tube([(E.x+.108*math.cos(a),E.y+.10-.118*math.sin(a),E.z+.085) for a in np.linspace(-.3,3.44,20)],.016,m);tb=box(.24,.05,.36,m,(.27,-.20,1.30),(-14,0,18),bev=.008);rb=[]
    for o in q+[fl,bd,tb]+cr: o.parent=h.rig
    h.rig.scale=(s,s,s);h.rig.location=loc;return h
def G2():  # up to her waist
    sky(26,-65,.15,.50,.50,4.0,seed=7);newyork(8);s,m=sea(150,15,1.3,1.1,10,(.010,.055,.065),.30,4,2,(-150,-40,0));LD.far((.008,.04,.05),-3);liberty((0,60,-20.6));S=Smoke(26,(.82,.85,.87),(.5,.56,.6),2);g=np.random.default_rng(2);K=[(g.uniform(-6,6),g.uniform(0,1)) for _ in range(26)];c=cam((0,-10,8),(0,60,10),46,62,24);D=2.1
    def up(t):
        m.time=t*1.1
        for i,(x,p) in enumerate(K): u=(t*.6+p)%1;S.set(i,(x,56-1.5*abs(x)*0,.2+1.3*u),1.1+1.2*u,.5*(1-u)*min(1,u*5),1,x)
        k=t/D;shotcam(c,(lr(-10,-6,k),lr(4,8,k),lr(5,7,k)),(0,60,lr(9,11.5,k)),t,44,(0,60,12),1.4,1.2*math.sin(t*1.4),12)
    return up,D
def mapshot(lon,lat,dist,D,k0=.2,k1=1.0,fov=36,lvl=2.4,cl=.18,to=(0,0),seed=0):
    e,on=drown(lvl,cl);c=cam((0,-4,0),(0,0,0),fov,4,10)
    def up(t): on.default_value=sm((t-k0)/max(.1,k1-k0));e.rotation_euler=SPC.face(lon,lat);k=t/D;shotcam(c,(lr(-.05,.05,k),-1-lr(dist*1.12,dist,sm(k)),0),(to[0],-1,to[1]),t,fov,(0,-1,0),.05,0,13+seed)
    return up,D
def twater(size=60,wave=.8,seed=4): return sea(size,15,wave,1.0,8,(.012,.055,.062),.30,seed,2,(-size,-20,0))
def I1():  # London
    sky(18,-70,.13,.9,.45,2.8,cloudc=(.80,.80,.82),seed=3);s,m=twater(90,1.0);LD.far((.012,.05,.055),-2);st=rock((.42,.33,.20),(.25,.19,.115),.9);dk=plain((.05,.055,.06),.5);gd=plain((.62,.43,.13),.3,1);P=[box(8,8,60,st,(0,60,-8),bev=.1)]+[box(1.0,1.0,60,st,(sx*4,60+sy*4,-8)) for sx in(-1,1) for sy in(-1,1)]+[box(.35,8.3,52,st,(x,60,-10)) for x in(-2.4,-1.2,0,1.2,2.4)]+[box(9.6,9.6,1.0,st,(0,60,22.5)),box(9.0,9.0,9.0,st,(0,60,27)),box(9.8,9.8,.9,st,(0,60,31.9)),box(7.6,7.6,3.4,st,(0,60,34)),cyl(5.6,2.9,5.6,dk,(0,60,38.4),(0,0,45),4),cyl(2.6,2.5,2.2,st,(0,60,42.2),(0,0,45),4),cyl(2.9,.05,8.5,dk,(0,60,47.4),(0,0,45),4)]+[cyl(.45,.05,3.2,st,(sx*4.6,60+sy*4.6,33.6),n=8) for sx in(-1,1) for sy in(-1,1)];f=disc(3.4,TEX+'face.png',(0,55.42,27),(90,0,0),em=.35);rm=lathe([(3.4,0),(3.75,0),(3.75,.25),(3.4,.25)],gd,n=48);rm.rotation_euler=(rad(90),0,0);rm.location=(0,55.5,27)
    bk=plain((.02,.02,.022),.5);[par([box(w,.06,l,bk,(0,0,l/2-.3))],empty((0,55.3,27),(0,a,0))) for w,l,a in((.32,2.2,305),(.22,3.1,55))];br=winmat(3,0,0,(.30,.24,.16),2.4,4,1);[box(24,16,26,br,(x,74+3*i,-2),bev=0) for i,x in enumerate((-22,20,46,-48))];[box(18,14,8,plain((.09,.09,.10),.6),(x,74+3*i,13),(0,45,0),bev=0) for i,x in enumerate(())];c=cam((0,-10,8),(0,60,20),46,60,24);D=1.4
    def up(t): m.time=t*1.1;k=t/D;shotcam(c,(lr(-12,-9,k),lr(6,10,k),lr(4,5,k)),(0,60,21),t,46,(0,60,20),1.2,1.2*math.sin(t*1.7),16)
    return up,D
def I2():  # Shanghai
    sky(14,-70,.12,.8,.46,2.6,cloudc=(.90,.78,.70),seed=6);s,m=twater(90,1.0,6);LD.far((.012,.05,.055),-2);cn=plain((.55,.54,.52),.5);pk=plain((.48,.12,.14),.22,.3,.6);P=[cyl(1.5,1.2,70,cn,(sx,70+sy,20),n=20) for sx,sy in((-3,-2),(3,-2),(0,3.4))]+[ball(8.5,pk,(0,70,14)),ball(5.4,pk,(0,70,52)),cyl(1.6,1.2,24,cn,(0,70,64),n=20),ball(2.2,pk,(0,70,76)),cyl(.6,.08,22,cn,(0,70,88),n=12)];g=np.random.default_rng(2);M=[winmat(i,0,0,w,2.3,3.4,1) for i,w in enumerate(((.16,.20,.24),(.34,.34,.35),(.10,.14,.17)))]
    for i in range(26): x=g.uniform(-95,95);y=g.uniform(95,170);w=g.uniform(12,22);box(w,w,g.uniform(50,150),M[i%3],(x,y,0),bev=0)
    cyl(14,7,190,M[2],(38,112,10),n=48);c=cam((0,-10,8),(0,70,30),50,70,24);D=1.0
    def up(t): m.time=t*1.1+3;k=t/D;shotcam(c,(lr(14,11,k),lr(2,6,k),lr(4,5,k)),(4,70,36),t,54,(0,70,30),1.2,1.2*math.sin(t*1.7+1),17)
    return up,D
def I3():  # Bangkok
    sky(16,-60,.13,.45,.5,3.0,cloudc=(1,.86,.72),seed=5,scol=(1,.72,.45));s,m=twater(60,.6,7);LD.far((.02,.05,.045),-2);gd=plain((.80,.52,.13),.24,1);wh=plain((.62,.60,.55),.5);rd=shingle((.36,.09,.03));gr=plain((.05,.22,.12),.4);chd=lathe([(8,-3),(7.6,1),(7.8,1.4),(7.0,2.2),(6.6,5),(5.2,8.5),(3.2,11),(2.4,12),(2.7,12.6),(2.0,13.2),(2.2,13.8),(1.6,14.4),(1.75,15),(1.2,15.8),(1.3,16.3),(.8,18),(.35,22),(.1,27),(0,28)],gd,(9,46,0),48)
    def hall(x,y,s): 
        for i,(w,z,h_) in enumerate(((13,2.2,5.6),(10.4,4.6,5.4),(7.6,7.0,5.0))):
            for q in(-1,1): o=box(w*.60,18-3*i,.25,rd,(x+q*w*.215*s,y,z+h_*.42),(0,q*52,0),bev=0);b=box(w*.60,.5,.45,gd,(x+q*w*.215*s,y-9+1.5*i,z+h_*.42),(0,q*52,0),bev=.1)
            box(w*.55,.3,h_*.55,gr,(x,y-8.6+1.5*i,z+h_*.20),bev=0)
        box(11.5,17,8,wh,(x,y,-1.5),bev=0);[cyl(.35,.35,9,gd,(x+q,y-8.9,-1),n=14) for q in(-4.6,-2.8,2.8,4.6)];cyl(.3,.02,3.4,gd,(x,y-7.2,14.2),(12,0,0),8)
    hall(-5,48,1);LD.palm((-15,40,-3),11,1.5,3,20);LD.palm((19,38,-3),10,-1.2,5,40);c=cam((0,-4,5),(0,46,8),48,44,16);D=1.25
    def up(t): m.time=t*1.1+5;k=t/D;shotcam(c,(lr(-6,-4,k),lr(2,5,k),lr(2.6,3.2,k)),(1.0,46,9.2),t,50,(0,46,8),.9,1.0*math.sin(t*1.7),18)
    return up,D
def J1():  # the Netherlands
    sky(16,-60,.14,.7,.46,3.2,cloudc=(.95,.92,.90),seed=8);s,m=twater(60,.45,8);LD.far((.018,.05,.048),-2);th=dirt((.20,.14,.085),(.10,.07,.045),2);wd=wood((.16,.09,.05),(.08,.045,.025),1,.7);wh=plain((.62,.61,.57),.6);A_=[]
    for x,y,sc in((-2.5,34,1.0),(13,62,1.0),(-19,78,1.0)):
        P=[cyl(3.6,2.3,11,th,(0,0,4.5),n=8),cyl(3.9,3.9,.3,wd,(0,0,2.6),n=8),ball(2.45,th,(0,0,10.2),(1,1.15,.75)),cyl(.22,.22,3.4,wd,(0,-2.4,10.6),(90,0,0),12)];hb=empty((0,-3.7,10.6));Q=[]
        for a in range(4): e=empty((0,0,0),(0,a*90,0));q=[box(.18,.16,7.6,wd,(0,0,3.8))]+[box(1.5,.05,.07,wh,(.72,0,1.3+i*.62)) for i in range(11)]+[box(.05,.05,6.4,wh,(dx,0,4.4)) for dx in(.75,1.46)];par(q,e);e.parent=hb
        e=empty((x,y,-3.2));hb.parent=e;par(P,e);A_.append(hb)
    h=house((8.5,40,-3.6),-10,(.42,.16,.09),9,7,2.8,1,(.30,.10,.05));tl=[cyl(.03,.03,.6,plain((.06,.16,.04),.6),n=8) for _ in range(12)];g=np.random.default_rng(3);fl=[ball(.11,plain(tuple(float(v) for v in q),.4),sc=(.8,.8,1.2)) for q in g.choice([(.65,.05,.05),(.75,.45,.03),(.60,.12,.35)],12)];K=[(g.uniform(-3,3.5),g.uniform(3,11),g.uniform(0,6)) for _ in fl];[bpy.data.objects.remove(o) for o in tl];c=cam((0,-4,3),(0,36,6),48,34,12);D=3.0
    def up(t):
        m.time=t*1.1+1
        for i,b in enumerate(A_): b.rotation_euler=(0,rad(24*t+i*31),0)
        for o,(x,y,r) in zip(fl,K): o.location=(x+.2*t,y,.06+.05*math.sin(t*2+r));o.rotation_euler=(1.2+.2*math.sin(t+r),r,r)
        k=t/D;shotcam(c,(lr(-3,-.5,k),lr(-1,2,k),lr(1.5,1.9,k)),(.6,36,lr(5.8,6.4,k)),t,50,(-2,34,6),.9,.9*math.sin(t*1.5),19)
    return up,D
def K2_():  # beach in the outback
    sky(30,-60,.17,.35,.56,4.6,seed=4);gm=dirt((.50,.17,.055),(.30,.085,.03),.7);G_=lambda X,Y:np.where(Y>0,0,0)+1.4-.12*np.clip(20-Y,-60,40)*.0+(.6*fb(X*.05,Y*.05,5)+.09*(X+6))+np.clip((Y-60)/100,0,1)*3;grid(np.linspace(-26,120,240),np.linspace(-14,240,240),G_,gm);rk=rock((.46,.15,.05),(.20,.06,.025),.12,.4,.95);U=grid(np.linspace(-1,1,140),np.linspace(-1,1,110),lambda X,Y:np.clip(1-(np.abs(X)**3.4+np.abs(Y)**2.6),0,1)**.32*(1+.05*fb(X*6,Y*6,4)),rk);U.scale=(46,24,15);U.location=(22,150,3);s,m=sea(80,15,.55,1,7,(.014,.10,.12),.30,3,2,(-110,-30,.85));g=np.random.default_rng(3);grass(5000,lambda g,n:(g.uniform(2,24,n),g.uniform(-4,40,n)),(.15,.45),.004,(.36,.30,.13),(.20,.15,.06),z=lambda x,y:G_(x,y),bend=1.2)
    fu=puffmat((.30,.17,.09),(.20,.105,.055),sc=5)
    def roo(loc,rz,sc=1): 
        mt,t,b=newmat('roo');b.inputs['Base Color'].default_value=(.24,.135,.07,1);b.inputs['Roughness'].default_value=.95;b.inputs['Sheen Weight'].default_value=.4;Ch=ST.chain;P=[LD.meta(Ch((0,.12,.62,.22),(0,.02,.88,.20),(0,-.06,1.12,.14),(0,-.12,1.32,.085),(0,-.16,1.46,.085),(0,-.27,1.45,.065),(0,-.38,1.41,.040))+Ch((.12,.10,.55,.17),(.15,-.16,.36,.10),(.15,.16,.12,.05))+Ch((-.12,.10,.55,.17),(-.15,-.16,.36,.10),(-.15,.16,.12,.05))+Ch((.15,.16,.10,.05),(.15,-.24,.035,.035))+Ch((-.15,.16,.10,.05),(-.15,-.24,.035,.035))+Ch((.09,-.14,1.08,.05),(.10,-.26,.94,.03),(.08,-.34,.98,.022))+Ch((-.09,-.14,1.08,.05),(-.10,-.26,.94,.03),(-.08,-.34,.98,.022))+Ch((0,.26,.55,.13),(0,.55,.26,.08),(0,.95,.08,.05),(0,1.35,.05,.03)),mt,.022)]+[ball(.05,mt,(s_*.055,-.10,1.60),(.55,.35,1.7)) for s_ in(-1,1)]+[ball(.013,plain((.01,.01,.01),.08,0,1),(s_*.062,-.225,1.485)) for s_ in(-1,1)]+[ball(.018,plain((.02,.015,.012),.4),(0,-.418,1.41))];e=par(P,empty(loc,(0,0,rz)));e.scale=(sc,)*3;return e
    R=[roo((1.0,6,float(G_(np.array(1.0),np.array(6.)))),-70),roo((3.6,9.5,float(G_(np.array(3.6),np.array(9.5)))),-110,.85),roo((5.6,16,float(G_(np.array(5.6),np.array(16.)))),-60,1)];z0=[r.location.z for r in R];c=cam((0,-3,2),(1,10,2),48,9,5);D=2.0
    def up(t):
        m.time=t+2;u=(t*1.5)%1;R[1].location.x=3.6-1.5*t;R[1].location.z=z0[1]-.12*t+.55*4*u*(1-u);R[1].rotation_euler.x=rad(10*math.cos(u*6.28));k=t/D;shotcam(c,(lr(.6,1.0,k),lr(-1.6,-.9,k),2.35),(1.0,14,2.9),t,50,(1,6,2),.7,0,20)
    return up,D
def L_():  # people on the move
    sky(16,-120,.13,.8,.45,2.6,cloudc=(.80,.78,.76),seed=5,scol=(1,.80,.60));box(300,300,.1,lawn((.11,.12,.045),(.05,.06,.022),.3),(0,120,-.12),bev=0);box(7,300,.1,asphalt(),(0,120,-.05),bev=0);[box(.12,2,.006,plain((.62,.58,.45),.8),(0,-14+i*5,.002),bev=0) for i in range(50)];g=np.random.default_rng(3);P=[]
    def case(c,w=.38,h=.56): return par([box(w,.24,h,plain(c,.4,0,.3),(0,0,.08+h/2),bev=.05,seg=4)]+[cyl(.010,.010,1.02-h,plain((.6,.6,.62),.25,1),(x,.06,.08+h+(1.02-h)/2),n=10) for x in(-.07,.07)]+[box(.18,.032,.03,plain((.03,.03,.03),.5),(0,.06,1.10),bev=.012)],empty())
    H=[('dad',-.62,.0,0,(.42,.06,.04),{}),('woman',.42,.55,.35,(.06,.16,.26),{}),('friend',-1.55,2.6,.6,(.12,.14,.10),{}),('sci',1.55,2.9,.15,(.30,.22,.10),{}),('grey',.1,4.3,.8,(.20,.05,.16),{}),('guy',-2.4,5.4,.3,(.05,.05,.06),{})];CAST['sci']=dict(CAST['woman'],outfit='toigo_female_suit',tex={},hair=('toigo_blunt_bob',(.10,.055,.035)),eyes='brown')
    for n,x,y,ph,cc,kw in H: P.append((make(n,**kw),x,y,ph,case(cc)))
    [carbody((-1.9+(i%2)*3.8*0,16+i*7,0),0,((.3,.03,.03),(.4,.4,.42),(.05,.1,.2),(.42,.36,.2))[i%4],1.5) for i in range(7)];area((-3,-4,3),(0,1,1.2),2,70,(1,.86,.70));c=cam((0,-4,1.5),(0,2,1.2),46,4,2.8);D=3.4
    def up(t):
        for i,(h,x,y,ph,cs) in enumerate(P):
            yy=y+1.2-.92*t;h.rig.location=(x,yy,0);walk(h,t*.84+ph,step=.24,arms=.13,lean=7,wide=.08);s=1 if x>0 else -1;sd='L' if s>0 else 'R';h.arm(sd,h.fk('upperarm01.'+sd)[1]+V((s*.10,.16,-.44)),pole=(s,.3,-.2),fingers=(0,.25,-1),palm=(-s*.2,.9,.2));h.curl(sd,62,30);h.head(6 if i%2 else 2,0,(6,-10,14,-6,8,0)[i]+4*math.sin(t*1.3+i));h.look(0,4*math.sin(t+i));h.expr({'worry':.8,'tired':.35},eye_closure=blink(t,.5+.37*i%1.5,2.2+.3*i%1));h.apply();q,w=h.fk('wrist.'+sd);w=V(h.rig.location)+w;cs.location=(w.x,w.y+.10-.06,w.z-1.17);cs.location.z=max(-.03,min(.02,cs.location.z))
        k=t/D;shotcam(c,(lr(.35,.1,k),lr(-3.5,-4.3,k),1.45),(-.05,1.0,1.18),t,50,(0,1.2-.92*t,1.5),1.2,0,21)
    return up,D
def M1():  # no need to check the floor tomorrow
    world((.10,.16,.32),.14);wd=wood();wall(5,2.7,paint((.10,.16,.20)),(0,1.35,0),0,(1.15,1.55,1.0,1.2),plain((.6,.59,.55),.5));pic(3.4,3.4,TEX+'night.png',(1.3,3.2,1.9),(90,0,0),em=1.0);floor(6,5,wood((.16,.08,.04),(.08,.035,.017),1,.38,'X',.13));b=bed(wd=wd);b.rotation_euler=(0,0,rad(90));b.location=(.1,.52,0);soft(.44,.68,.19,fabric((.60,.62,.66)),(-.72,.55,.60),seed=2);soft(1.1,1.3,.16,fabric((.055,.095,.17),700),(.72,.62,.56),wr=.05,seed=6);stand((-1.38,1.0,0),wd);lamp((-1.38,1.0,.6),1.7);h=make('green');CAST;h.rig.location=(-.10,.02,-.33);area((-1.5,-1.4,1.9),(0,.1,1.0),.9,34,(1,.76,.50));area((1.6,-.6,1.9),(0,.1,1.0),.8,26,(.48,.66,1));c=cam((0,-1.9,1.2),(0,.1,.8),46,2,2.4);D=3.05
    def up(t):
        h.reset();a=sm((t-.15)/.5);n=sm((t-1.55)/.4);h.rot('root',2,0,0)
        for sd,s in(('L',1),('R',-1)): f=h.H['foot.'+sd];d=sm((t-(.35 if s>0 else .75))/.35);h.leg(sd,(s*.12,-.47-.02*s,f.z+.33+.20*(1-d)),foot=(-18*(1-d),0,s*6));hold(h,sd,(-.10+s*.30,-.06,.60),pole=(s,.7,.1),fingers=(s*.3,-1,-.2),palm=(0,0,-1));h.curl(sd,14,8)
        h.spine(lr(20,3,n),0,0);h.head(lr(22,-4,n),0,0);h.look(lr(14,0,n),0);h.expr({'worry':.8*(1-n),'smile':.85*n},eye_closure=blink(t,.6,1.6,2.5));h.apply();k=t/D;shotcam(c,(lr(.35,.15,k),lr(-1.95,-1.75,k),1.15),(-.08,.05,.80),t,50,face_at(h),.6,0,22)
    return up,D
CAST['green']=dict(CAST['guy'],outfit='male_casualsuit02',tex={'male_casualsuit02':'tee_green.jpg'})
def M2():  # five thousand years
    world((.12,.14,.18),.25);SL.desk();gm,t,b=newmat('hg');b.inputs['Base Color'].default_value=(.97,.99,1,1);b.inputs['Transmission Weight'].default_value=1;b.inputs['Roughness'].default_value=.02;b.inputs['IOR'].default_value=1.12;sd=dirt((.72,.50,.25),(.52,.34,.16),14);wd=wood((.26,.12,.05),(.13,.055,.022),1,.3,'Z');br=plain((.62,.42,.13),.22,1);pr=[(.050,.018),(.062,.05),(.058,.085),(.036,.118),(.010,.142),(.0065,.150),(.010,.158),(.036,.182),(.058,.215),(.062,.25),(.050,.282)];lathe(pr,gm,n=64);[cyl(.078,.078,.016,wd,(0,0,z),n=48) for z in(.009,.291)];[cyl(.006,.006,.27,br,(.066*math.cos(a),.066*math.sin(a),.15),n=14) for a in(.5,2.6,4.7)];R=lambda z:np.interp(z,[p[1] for p in pr],[p[0] for p in pr])*.95;up_=lathe([(0,0)]*14,sd,n=48);lo=lathe([(0,0)]*14,sd,n=48);jt=cyl(.0014,.0018,.10,sd,(0,0,.10),n=10);A=np.linspace(0,2*np.pi,48,endpoint=False);area((.6,-.6,.6),(0,0,.15),.4,22,(1,.88,.70));area((-.7,.5,.6),(0,0,.15),.4,20,(.55,.72,1));c=cam((0,-.7,.25),(0,0,.15),34,.7,3);D=2.5
    def prof(o,p): o.data.vertices.foreach_set('co',np.array([(r*math.cos(a),r*math.sin(a),z) for r,z in p for a in A],np.float32).ravel());o.data.update()
    def up(t):
        k=sm(t/D)*.75+.12;zt=lr(.235,.165,k);zz=np.linspace(.152,zt,12);prof(up_,[(R(z),z) for z in zz]+[(R(zt)*.5,zt-.010),(0,zt-.022)]);h_=lr(.006,.058,k);prof(lo,[(R(.022),.018)]+[(min(R(.018+h_*q),(1-q)*.085+.002),.018+h_*q) for q in np.linspace(0,1,12)]+[(0,.018+h_)]);jt.location=(.0004*math.sin(t*60),0,.10);shotcam(c,(lr(.20,-.08,t/D),lr(-.74,-.60,t/D),.23),(0,0,.150),t,34,(0,-.04,.15),.35,0,23)
    return up,D
def N2_():  # still very, very cold
    H=ST.polar(8,-130,seed=5);h=make('woman',outfit='female_casualsuit02',tex={});h2=None;LD.puffer(h,(.36,.04,.05),.030);z=float(H(np.array(0.),np.array(.4)));h.rig.location=(0,.4,z);hb=fabric((.55,.53,.48),500);ht=lathe([(0,.150),(.05,.142),(.092,.105),(.113,.045),(.118,-.02),(.118,-.05),(.126,-.05),(.126,.0),(.110,.050)],hb,n=40);ht.scale=(.92,1.08,1);onhead(h,ht,(0,.075,.066),(-6,0,0));S=Smoke(12,(.85,.90,.95),(.62,.70,.78),1,range(5,8));fl=[(ball(float(q),plain((.95,.96,1),.8))) for q in np.random.default_rng(1).uniform(.004,.011,170)];g=np.random.default_rng(2);K=[(g.uniform(-2.4,2.4),g.uniform(-1.6,4),g.uniform(0,3)) for _ in fl];area((-1.6,-2.2,2.0),(0,.3,1.3),1,44,(1,.90,.80));c=cam((0,-1.8,1.4),(0,.4,1.3),44,2.1,2.4);D=3.1
    def up(t):
        for o,(x,y,q) in zip(fl,K): o.location=((x+2.4*t+2.4)%4.8-2.4,y,(q-.9*t)%3)
        sh=.6*math.sin(t*47);h.reset();h.stand();h.spine(9,sh,sh);h.head(6+sh,sh*1.4,-5+4*math.sin(t*.9))
        for sd,s in(('L',1),('R',-1)): h.arm(sd,(-s*.105,-.205,1.13+(.03 if s>0 else -.03)),pole=(s,.3,-.7),fingers=(-s*.9,.02,.42),palm=(s*.1,.95,.2));h.curl(sd,20,10)
        h.expr({'worry':.6},mouth_parling=.55,mouth_retraction=.2+.12*math.sin(t*50),eye_slit=.5,eye_closure=blink(t,.7,1.9,2.6));h.apply();f=face_at(h)
        for i in range(12): u=(t/1.35+i/12*.35)%1;S.set(i,f+V((.02*math.sin(i*3)+.10*u,-.09-.30*u,-.075+.08*u)),.03+.13*u,.30*sm(u/.1)*(1-sm((u-.25)/.55)),1,i+u)
        k=t/D;shotcam(c,(lr(-.30,-.15,k),lr(-1.55,-1.25,k),1.45),(.03,.4,1.33),t,42,f,.7,0,24)
    return up,D
def O_():  # a mile of ice
    sky(24,-55,.15,.40,.55,3.9,seed=3);m,t,b=newmat('core');v=nd(t,'NewGeometry').outputs['Position'];z=nd(t,'SeparateXYZ');t.links.new(v,z.inputs[0]);mp=nd(t,'Mapping');mp.inputs['Scale'].default_value=(.10,.10,1.3);t.links.new(v,mp.inputs[0]);n=fbm(t,mp.outputs[0],.16,10,.62,.2);n2=fbm(t,v,.10,9,.66);d=mth(t,'DIVIDE',z.outputs[2],160);t.links.new(mixc(t,1,ramp(t,mth(t,'ADD',d,mth(t,'MULTIPLY',mth(t,'SUBTRACT',n,.5),.22)),((0,(.10,.09,.08)),(.03,(.035,.16,.24)),(.35,(.10,.36,.50)),(.75,(.42,.68,.78)),(1,(.84,.89,.92)))),ramp(t,mth(t,'ADD',mth(t,'MULTIPLY',n,.7),mth(t,'MULTIPLY',n2,.3)),((.30,(.55,.55,.55)),(.70,(1.15,1.15,1.15)))),'MULTIPLY'),b.inputs['Base Color']);b.inputs['Roughness'].default_value=.4;b.inputs['Coat Weight'].default_value=.3;bump(t,b,n2,.8,2.5);X=np.linspace(-150,150,300);Z=np.linspace(0,161,240);XX,ZZ=np.meshgrid(X,Z);YY=80+5*fb(XX*.035,ZZ*.02,6)-3*np.abs(pn(XX*.09,ZZ*.05));i=np.arange(XX.size).reshape(XX.shape);mesh(np.stack([XX,YY,ZZ],-1).reshape(-1,3),np.stack([i[:-1,:-1],i[:-1,1:],i[1:,1:],i[1:,:-1]],-1).reshape(-1,4),m);sm_=snowm();grid(X,np.linspace(79,260,80),lambda a,b_:161+2*fb(a*.03,b_*.03,4)+(b_-79)*.03,sm_);grid(np.linspace(-150,150,120),np.linspace(-60,84,90),lambda a,b_:1.2*fb(a*.06,b_*.06,5),rock((.22,.20,.18),(.08,.075,.07),.25))
    tw=winmat(3,.0,0,(.34,.33,.32),.55,.40,1);P=[box(5.6,4.6,26,tw,(8,58,13),bev=0),box(4.2,3.6,8,tw,(8,58,30),bev=0),box(2.6,2.4,4,tw,(8,58,36),bev=0),cyl(.5,.08,6,plain((.5,.5,.5),.4,.6),(8,58,41),n=10)];g=np.random.default_rng(2);[box(float(g.uniform(2.5,5)),4,float(q),tw,(float(x),float(g.uniform(50,66)),float(q)/2),bev=0) for x,q in zip(np.linspace(-26,34,15),g.uniform(4,15,15)) if abs(x-8)>4];c=cam((0,-30,5),(0,70,20),52,90,30);D=3.2
    def up(t): k=sm(t/3.0);shotcam(c,(lr(2,-3,k),lr(8,-26,k),lr(4,10,k)),(lr(7,1,k),75,lr(14,92,k)),t,lr(46,66,k),(8,58,20),.8,0,25)
    return up,D
def P1():  # water at the door
    sky(12,-70,.12,.8,.45,2.2,cloudc=(.85,.78,.74),seed=4);h_=house((0,2.0,0),0,(.36,.42,.46),10,7,2.9,1,(.10,.10,.11),doorc=(.42,.06,.04),lit=1.4);s,m=wade(.05,24,.10,(.035,.045,.042),4,(-24,-10,0));bt=[plain((.62,.45,.05),.35,0,.6),plain((.03,.03,.03),.6)];B=par([lathe([(0,0),(.055,.0),(.060,.02),(.050,.06),(.048,.20),(.058,.30),(.052,.30),(.044,.20),(0,.05)],bt[0],n=28)],empty((.42,1.25,.185)));B2=B.copy();[link(o_) for o_ in ()];tp=box(.55,.35,.02,fabric((.30,.20,.11),300),(0,1.55,.19));bl=ball(.11,plain((.65,.08,.05),.4),(0,0,0));dk=par([box(.5,.24,.02,wood(),(0,0,0))],empty());c=cam((0,-2.4,.8),(0,2,.8),46,3,2.8);D=2.5
    def up(t): z=lr(.02,.20,sm(t/2.2));m.time=t*1.6;s.location.z=z;bl.location=(-.75+.22*t,.3+.1*math.sin(t*2),z+.05+.02*math.sin(t*4));bl.rotation_euler=(t,t*.6,0);dk.location=(.55-.1*t,-.35,z+.02+.012*math.sin(t*3));dk.rotation_euler=(.05*math.sin(t*3),.04*math.cos(t*2.5),.4+t*.1);k=t/D;shotcam(c,(lr(-.45,-.2,k),lr(-2.7,-2.2,k),lr(.72,.78,k)),(.05,2,lr(.95,1.0,k)),t,48,(0,1.6,.8),.7,.8*math.sin(t*1.7),26)
    return up,D
def P2_():  # a few feet of it
    sky(20,-62,.13,.9,.45,2.6,cloudc=(.80,.79,.78),seed=5);R=street_(4,seed=9,blades=0);R['cars'][1].location.y=7;s,m=wade(.62,30,.16,(.055,.058,.045),5,(-30,-12,0));h=make('dad');bn=[par([cyl(.24,.28,.8,plain((.06,.16,.09),.5),(0,0,.4),n=20),cyl(.30,.30,.06,plain((.05,.13,.07),.5),(0,0,.83),n=20)],empty()),box(.7,.35,.05,wood())];bx=box(.44,.34,.30,plain((.42,.28,.15),.8),bev=.01);S=Smoke(16,(.62,.63,.60),(.40,.42,.40),2,range(5,8));c=cam((0,-4,1.5),(0,2,1.1),46,4,2.8);D=2.8
    def up(t):
        m.time=t*1.5;yy=2.6-.75*t;h.rig.location=(-.18,yy,-.02);walk(h,t*.70,step=.22,arms=.05,lean=9,wide=.12,lift=.14);p=V((-.18,yy-.36,1.20+.02*math.sin(t*4.4)));bx.location=p;[(hold(h,sd,p+V((x*.235,.06,-.09)),pole=(x,.6,-.5),fingers=(-x*.25,-.85,.45),palm=(-x*.8,-.1,.6)),h.curl(sd,24,12)) for sd,x in(('L',1),('R',-1))];h.head(6,0,6*math.sin(t*1.4));h.look(4,0);h.expr({'worry':.9,'tired':.3},eye_closure=blink(t,.7,2.0));h.apply()
        for i,(o,x,y,v) in enumerate(((bn[0],1.7,3.4,.5),(bn[1],-1.6,1.2,.35))): o.location=(x+.12*math.sin(t+i),y-v*t,.40 if i==0 else .66+.03*math.sin(t*3));o.rotation_euler=(rad(70 if i==0 else 3*math.sin(t*2)),rad(6*math.sin(t*2)),t*.3+i)
        for i in range(16): u=(t*.9+i/16)%1;S.set(i,(-.18+(-1)**i*(.16+.5*u),yy-.1+.6*u,.66+.03*u),.10+.16*u,.22*(1-u),1,i,2.4)
        k=t/D;shotcam(c,(lr(.35,.1,k),yy-3.0+.1*t,1.42),(-.05,yy+.5,1.12),t,50,face_at(h),1.2,.8*math.sin(t*2),27)
    return up,D
def Q():  # since 1880
    sky(20,-60,.14,.5,.5,3.4,seed=6);s,m=sea(24,15,.14,1.0,4,(.012,.060,.070),.20,3,2,(-24,-8,0));LD.far((.010,.05,.06),-1);wd=wood((.24,.17,.11),(.12,.085,.055),2,.85,'Z');cyl(.16,.17,4,wd,(0,2.2,.6),n=28);cyl(.15,.16,4,wd,(1.9,3.4,.4),n=20);cyl(.15,.16,4,wd,(-2.1,4.2,.4),n=20);IN=.0254*1.6;rl=pic(.13,24*IN,TEX+'inch.png',(0,2.028,.12+12*IN-.05),(90,0,0),em=.05);a=pic(.34,.106,TEX+'y1880.png',(.27,2.02,0),(90,0,0),em=.12);b_=pic(.34,.106,TEX+'ynow.png',(.27,2.02,0),(90,0,0),em=.12);z0=.07+6*IN;a.location.z=z0+.03;b_.location.z=z0+8.5*IN+.06;mk=[box(.20,.006,.010,glow(c_,1.0),(0,2.015,z),bev=0) for c_,z in(((.1,.3,.6),z0),((.9,.1,.06),z0+8.5*IN))];gl=par([ball(.10,plain((.80,.80,.79),.6),(0,0,.16),(.8,1.6,.85)),ball(.052,plain((.82,.82,.81),.6),(0,-.17,.26)),cyl(.012,.002,.07,plain((.75,.45,.05),.4),(0,-.245,.25),(98,0,0),10),ball(.10,plain((.38,.40,.42),.6),(0,.06,.185),(.86,1.7,.62)),ball(.008,plain((.01,.01,.01),.1),(.043,-.195,.275)),ball(.008,plain((.01,.01,.01),.1),(-.043,-.195,.275))]+[cyl(.006,.006,.10,plain((.75,.45,.05),.4),(x,0,.04),n=8) for x in(-.03,.03)],empty((0,2.2,2.6),(0,0,-50)));c=cam((0,-.4,.8),(0,2.2,.5),42,2.4,3);D=4.3
    def up(t):
        z=z0+8.5*IN*sm((t-1.0)/1.9);s.location.z=z-.012;m.time=t*1.3;b_.hide_render=mk[1].hide_render=t<2.3;gl.rotation_euler=(0,0,rad(-50+18*math.sin(t*1.2)));k=t/D;shotcam(c,(lr(-.40,-.12,k),lr(.35,.62,k),lr(.72,.66,k)),(.10,2.2,z0+.14),t,40,(0,2.03,z0+.1),.6,.6*math.sin(t*1.3),28)
    return up,D
def alp(shore=0,seed=4):  # mountain town; with shore=1 the sea has come up to it
    sky(30,-55,.16,.40,.54,4.2,seed=9);H0=lambda X,Y:np.clip((Y+4)*.13,-6,60)+.8*fb(X*.05,Y*.05,4);gm=lawn((.075,.125,.032),(.035,.062,.016),.35);k=None;grid(np.linspace(-110,110,200),np.linspace(-40,95,150),H0,gm);kk,t,b=newmat('mt2');v=nd(t,'TexCoord').outputs['Object'];z=nd(t,'SeparateXYZ');t.links.new(v,z.inputs[0]);n=fbm(t,v,.05,11,.66,.3);t.links.new(mixc(t,ramp(t,mth(t,'ADD',mth(t,'DIVIDE',z.outputs[2],110),mth(t,'MULTIPLY',mth(t,'SUBTRACT',n,.5),1.0)),((.42,(0,0,0)),(.55,(1,1,1)))),ramp(t,n,((.3,(.050,.060,.045)),(.7,(.17,.165,.155)))),(.84,.87,.92)),b.inputs['Base Color']);b.inputs['Roughness'].default_value=.9;bump(t,b,n,.9,4);grid(np.linspace(-260,260,280),np.linspace(90,420,200),lambda X,Y:12+np.clip((Y-90)/130,0,1)**.8*105*(.30+.72*ridge(X*.0065+2,Y*.0065,7)*.62),kk);g=np.random.default_rng(seed);hs=[]
    for i,(x,y,r) in enumerate(((-9,24,14),(6,27,-10),(-1.5,38,4),(15,37,-18),(-19,36,20),(8,50,-6),(-10,52,10),(22,53,-14),(-26,54,16))): hs.append(house((x,y,float(H0(np.array(float(x)),np.array(float(y))))-.2),r,((.24,.13,.065),(.50,.46,.38),(.30,.17,.09))[i%3],9,8,2.7,2,(.13,.06,.045),0,(.16,.07,.03),i))
    ch=box(4,4,11,plain((.58,.56,.50),.7),(1,62,float(H0(np.array(1.),np.array(62.)))+5));cyl(3.1,.05,9,plain((.18,.07,.05),.6),(1,62,float(H0(np.array(1.),np.array(62.)))+15),(0,0,45),4)
    for i in range(70): x=g.uniform(-60,60);y=g.uniform(20,92);(abs(x)>12 or y>66) and pine((x,y,float(H0(np.array(x),np.array(y)))-.3),g.uniform(6,11),i%9,n=620)
    return H0
def R1():
    H0=alp();grass(16000,lambda g,n:(g.uniform(-8,8,n),g.uniform(-6,10,n)),(.08,.25),.004,(.14,.20,.05),(.05,.09,.02),z=lambda x,y:H0(x,y),bend=1);c=cam((0,-9,4),(0,34,10),48,34,12);h=make('friend');h.rig.location=(-.9,-3.2,float(H0(np.array(-.9),np.array(-3.2))));h.rig.rotation_euler=(0,0,rad(168));D=2.95
    def up(t): h.reset();h.stand();h.head(-4,0,10*math.sin(t*.9));h.arm('L',(.225,.015,.95),pole=(1,.55,0),fingers=(-.75,-.55,-.35),palm=(-.6,.8,0));h.arm('R',(-.225,.015,.95),pole=(-1,.55,0),fingers=(.75,-.55,-.35),palm=(.6,.8,0));h.apply();k=t/D;shotcam(c,(lr(-.2,.3,k),lr(-8.2,-7.4,k),2.3),(.2,34,lr(9.5,10.5,k)),t,50,(0,-3,1.5) if 0 else (0,24,6),.8,0,29)
    return up,D
def R2():  # tomorrow's beach house
    H0=alp(1);sd=dirt((.60,.50,.35),(.44,.35,.23),2.5);z_=lambda X,Y:np.clip(1.15+(Y-6)*.115,-3,9)+.03*fb(X*.7,Y*.7,4)+.25*fb(X*.08,Y*.08,3);grid(np.linspace(-60,60,240),np.linspace(-16,17,160),z_,sd);s,m=sea(40,15,.35,1.0,6,(.010,.10,.12),.30,3,2,(-40,-78,.42));h=make('friend');x0,y0=-.15,3.0;z0=float(z_(np.array(x0),np.array(y0)));wd=wood((.42,.27,.14),(.26,.15,.07),1,.6);cv=fabric((.10,.28,.42),500);e=empty((x0,y0,z0),(0,0,8));par([box(.55,.52,.04,cv,(0,-.02,.40),(6,0,0),bev=.015),box(.55,.04,.80,cv,(0,.38,.78),(-24,0,0),bev=.015)]+[box(.04,.95,.05,wd,(s_*.30,.0,.36),(6,0,0)) for s_ in(-1,1)]+[box(.04,.05,.95,wd,(s_*.30,.36,.74),(-24,0,0)) for s_ in(-1,1)]+[box(.04,.04,.40,wd,(s_*.30,y,.19)) for s_ in(-1,1) for y in(-.38,.42)]+[box(.07,.55,.03,wd,(s_*.31,-.02,.62)) for s_ in(-1,1)],e);h.rig.location=(x0,y0+.10,z0-.45);h.rig.rotation_euler=(0,0,rad(8));um=lathe([(0,.55),(.5,.42),(1.05,.12),(1.25,0),(1.24,-.02),(.5,.40),(0,.53)],fabric((.62,.10,.07),500),(x0+1.05,y0+.7,z0+1.85),10);cyl(.02,.02,2.4,plain((.75,.75,.74),.4),(x0+1.05,y0+.7,z0+1.1),n=10);area((-1.4,.4,2.8),(x0,y0,1.6),1.2,46,(1,.93,.82));c=cam((0,-1,1.8),(0,3,1.5),48,4,3.2);D=3.8
    def up(t):
        m.time=t+2;h.reset();h.rot('root',-16,0,0)
        for sd,s_ in(('L',1),('R',-1)): a=h.H['foot.'+sd];h.leg(sd,(s_*.12,-.62,a.z+.46),foot=(0,0,s_*8));h.arm(sd,(s_*.31,-.18,1.115),pole=(s_,.5,-.3),fingers=(0,-1,-.08),palm=(0,0,-1));h.curl(sd,14,8)
        n=sm((t-1.6)/.4);h.spine(-4,0,0);h.head(4,0,lr(20,-4,n));h.look(4,lr(8,0,n));h.expr({'confused':.7*(1-n),'smile':1.0*n},eye_closure=blink(t,1.0,2.7));h.apply();k=t/D;shotcam(c,(lr(-.75,-.45,k),lr(-.75,-.35,k),z0+1.35),(.20,6,z0+lr(1.45,1.60,k)),t,54,face_at(h),.7,0,30)
    return up,D
FN=dict(A=A,A2=A2,B1=B1,B2=B2,B3=B3,C1=C1,C2=C2,D=D_,E=E,F=F,G1=G1,G2=G2,H=lambda:mapshot(-83,27.5,.62,1.8,.45,1.25,seed=0),I1=I1,I2=I2,I3=I3,J0=lambda:mapshot(7,54,.55,1.5,.1,.9,seed=1),J1=J1,K1=lambda:mapshot(136,-27,1.35,2.1,.3,1.6,seed=2),K2=K2_,L=L_,M1=M1,M2=M2,N1=lambda:ST.K2(),N2=N2_,O=O_,P1=P1,P2=P2_,Q=Q,R1=R1,R2=R2)
SPEED=1.0
CUTS=[('A',0,0),('A2',1.88,0),('B1',3.74,0),('B2',5.0,0),('B3',6.36,0),('C1',8.92,0),('C2',12.68,0),('D',15.36,0),('E',17.62,0),('F',21.85,0),('G1',24.95,0),('G2',27.05,0),('H',29.1,0),('I1',30.82,0),('I2',32.2,0),('I3',33.2,0),('J0',34.6,0),('J1',36.04,0),('K1',37.53,0),('K2',39.45,0),('L',41.23,0),('M1',44.53,0),('M2',47.48,0),('N1',50.0,0),('N2',52.0,0),('O',55.6,0),('P1',58.7,0),('P2',61.16,0),('Q',63.95,0),('R1',68.12,0),('R2',71.0,0)]
