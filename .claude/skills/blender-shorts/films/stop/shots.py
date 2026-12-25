# "What if the Earth suddenly stopped spinning?"
from ground import *
CAST['dad']=dict(CAST['randy'],age=40,skin='middleage_caucasian_male')
CAST['green']=dict(CAST['guy'],outfit='male_casualsuit02',tex={'male_casualsuit02':'tee_green.jpg'})
LEAD='friend'
def space(S=(-1,-.55,.3),p=4.5,n=900): world((0,0,0),0);stars(n,300,2);SPC.sunlight(S,p);return S
def A():  # it spins, then it stops dead
    S=space();e=SPC.earth(1,sun=S,lights=2.4);c=cam((0,-4,0),(0,0,0),40,4,8);rn=[];D=2.0
    def up(t):
        w=min(t,1.25);sh=quake(t,1.25,1,3.2);e.rotation_euler=SPC.face(-60-150*w+2.2*sh*math.sin(t*44),14)
        for i,o in enumerate(rn): o.rotation_euler=(rad(14),0,rad(150*w));o.hide_render=t>1.25
        k=t/D;shotcam(c,(lr(.5,.25,k)+.05*sh*math.sin(t*61),lr(-4.5,-4.0,k),.9+.05*sh*math.cos(t*53)),(0,0,-.05),t,40,(0,-1,0),.4,4*sh*math.sin(t*37),1)
    return up,D
def A2():  # and somebody notices
    sky(34,-62,.16,.45,.50,3.9);R=street_(3,seed=3);h=make(LEAD);h.rig.location=(.10,.2,0);c=cam((0,-3,1.5),(0,0,1.4),42,2.4,2.4);cu=par([cyl(.030,.038,.10,plain((.60,.42,.25),.7),(0,0,.05),n=28),cyl(.040,.040,.012,plain((.85,.84,.80),.5),(0,0,.105),n=28)],empty());D=1.55
    def up(t):
        s=quake(t,.18,1,2.4);h.reset();h.stand();sw=math.sin(t*15)*s;h.loc=V((.10*s*math.sin(t*9),0,-.03*s));h.spine(4,9*sw,0);h.head(-4,-8*sw,lr(0,-22,sm((t-.55)/.3)));h.look(0,-6)
        p=V((-.16,-.16,1.12))+V((.12*sw,0,.03*sw));cu.location=p-V((0,0,.05));cu.rotation_euler=(rad(10*sw),rad(16*sw),0);hold(h,'R',p+V((-.058,.082,-.008)),pole=(-1,.5,-.7),fingers=(.32,-.94,.03),palm=(.94,.32,0));h.curl('R',40,10);q,pp=h.fk('upperarm01.L');h.arm('L',pp+V((.34,-.12,-.16+.1*sw)),pole=(.6,.6,-.6),fingers=(.8,-.4,.2),palm=(0,-.2,-1));h.curl('L',12,8,5)
        h.expr({'shock':.75*sm((t-.15)/.12)},eye_closure=blink(t,.02));h.apply();shotcam(c,(-.15+.05*sw,-2.05+.05*t,1.46+.03*sw),(.03,.2,1.36),t,44,face_at(h),.7+2*s,3*sw,2)
    return up,D
def beach(el=30,az=-40,seaz=-.35,wv=.7,seed=1,palms=1,w=60):
    sky(el,az,.16,.45,.52,4.0,seed=6);s,m=sea(w,15,wv,1.1,8,(.010,.10,.12),.30,seed,2,(-w,3.2,seaz));LD.far((.012,.085,.105),seaz-.55)
    G_=lambda X,Y:.42-.17*np.clip(Y+1,-30,30)*.9+.04*fb(X*.7,Y*.7,5);grid(np.linspace(-40,40,220),np.linspace(-14,9,130),G_,dirt((.62,.50,.34),(.46,.36,.23),2.5,.95))
    if palms: LD.palm((-2.3,2.6,.0),6.4,1.4,2,-20);LD.palm((3.0,3.4,-.1),7.2,-1.2,5,25);LD.palm((-4.4,4.6,-.2),6.6,.9,8,10)
    return m,G_
def B1():  # sitting still on the equator, at a thousand miles an hour
    m,G_=beach();h=make(LEAD);z0=float(G_(np.array(0.),np.array(0.)));wd=wood((.42,.27,.14),(.26,.15,.07),1,.6);cv=fabric((.62,.60,.55),500);e=empty((.0,.0,z0),(0,0,-16));par([box(.55,.52,.04,cv,(0,-.02,.40),(6,0,0),bev=.015),box(.55,.04,.80,cv,(0,.38,.78),(-24,0,0),bev=.015)]+[box(.04,.95,.05,wd,(s*.30,.0,.36),(6,0,0)) for s in(-1,1)]+[box(.04,.05,.95,wd,(s*.30,.36,.74),(-24,0,0)) for s in(-1,1)]+[box(.04,.04,.40,wd,(s*.30,y,.19)) for s in(-1,1) for y in(-.38,.42)]+[box(.07,.55,.03,wd,(s*.31,-.02,.62)) for s in(-1,1)],e);h.rig.location=(.0,.10,z0-.45);h.rig.rotation_euler=(0,0,rad(-16));gl=lathe([(0,0),(.030,0),(.034,.12),(.031,.12),(.027,.01),(0,.01)],clear_((.85,.97,.97),.08,.8,.03));ju=cyl(.028,.030,.085,plain((.85,.35,.03),.2),n=28);area((-1.4,-2.2,1.8),(0,0,1.0),1,34,(1,.93,.82));c=cam((0,-2.6,1.2),(0,0,1),44,2.6,2.6);D=1.9
    def up(t):
        m.time=t+2;h.reset();h.rot('root',-16,0,0);h.loc=V((0,0,0))
        for sd,s in(('L',1),('R',-1)): a=h.H['foot.'+sd];h.leg(sd,(s*.12,-.62,a.z+.46),foot=(0,0,s*8))
        h.spine(-4,0,0);h.head(4,0,-8+4*math.sin(t*1.3));h.look(4,-3);M=h.rig.rotation_euler.to_matrix();o=V(h.rig.location);p=o+M@V((-.27,-.18,1.24+.02*math.sin(t*2)));gl.location=p-V((0,0,.06));ju.location=p-V((0,0,.012));hold(h,'R',p+M@V((-.055,.082,-.01)),pole=(-1,.5,-.6),fingers=(.32,-.94,.03),palm=(.94,.32,0));h.curl('R',44,12);h.arm('L',(.31,-.18,1.115),pole=(1,.5,-.3),fingers=(0,-1,-.08),palm=(0,0,-1));h.curl('L',14,8)
        h.expr({'smile':.95},eye_closure=blink(t,.8));h.apply();k=t/D;shotcam(c,(lr(-.75,-.6,k),lr(-2.7,-2.45,k),1.45),(.02,.0,1.02),t,46,face_at(h),.6,0,3)
    return up,D
def ringE(lat,r=1.012,c=(1,.55,.12),s=3,w=.006): return tube([(r*math.cos(rad(lat))*math.cos(a),r*math.cos(rad(lat))*math.sin(a),r*math.sin(rad(lat))) for a in np.linspace(0,6.2832,100)],w,glow(c,s))
def B2():
    S=space((-.7,-1,.35));e=SPC.earth(1,sun=S,lights=2);rg=ringE(0);dt=[ball(.034*(1-i/16),glow((1,.72,.25),9*(1-i/16)**1.5+.3)) for i in range(16)];c=cam((0,-4,0),(0,0,0),40,4,8);D=2.45;tl=rad(12)
    def up(t):
        e.rotation_euler=SPC.face(-110+0-62*t,12);rg.rotation_euler=(tl,0,0)
        for i,o in enumerate(dt): a=rad(-150+62*(t-i*.022)*1.0);p=V((1.03*math.cos(a),1.03*math.sin(a),0));o.location=Matrix.Rotation(tl,3,'X')@p
        k=t/D;shotcam(c,(lr(.3,-.2,k),lr(-3.5,-3.1,k),lr(.45,.35,k)),(0,0,0),t,42,(0,-1,0),.5,-4,4)
    return up,D
def daycity(seed=3,h=1.0,ped=True,wet=0):  # avenue by day: glass and stone towers
    sky(38,-70,.16,.45,.52,4.0,seed=9);g=np.random.default_rng(seed);M=[winmat(i,0,0,w,(2.1,1.8,2.6,1.6)[i%4],3.3,1) for i,w in enumerate(((.36,.33,.29),(.20,.10,.075),(.42,.42,.41),(.15,.17,.19),(.30,.22,.15)))];box(300,600,.1,asphalt(),(0,240,-.05),bev=0);cn=rock((.36,.35,.33),(.25,.245,.23),2);B=[]
    for s in(-1,1):
        box(5,600,.16,cn,(s*9.5,240,.02),bev=.01);y=-20
        while y<420: w,d=g.uniform(16,24),g.uniform(16,24);hh=g.uniform(22,70)*h*(1.7 if g.random()<.25 else 1);x=s*(12+w/2);B.append(box(w,d,hh,M[int(g.integers(5))],(x,y+d/2,hh/2),bev=0));box(w+.3,d+.3,4.2,plain((.10,.10,.10),.3,0,.4),(x,y+d/2,2.1),bev=.05);box(w*.45,d*.45,4,plain((.30,.29,.27),.8),(x,y+d/2,hh+2),bev=0);y+=d+g.uniform(0,1)
    for i in range(40): box(.15,3,.006,plain((.68,.68,.64),.8),(0,-20+i*8,.004),bev=0)
    P=[lamppost((s*7.6,4+i*20,0),6.5,0,-s) for i in range(4) for s in(-1,1)];return B,P
def C():  # New York
    daycity(5,1.2);yl=(.72,.42,.02);cs=[(carbody((x,0,0),r,q),x,y,v) for x,y,v,r,q in((-2,14,-6,0,yl),(2,2,6,180,yl),(-5.2,26,-5,0,(.05,.05,.055)),(5.2,18,5,180,(.40,.41,.42)),(-2,40,-6,0,(.30,.03,.03)),(2,34,6,180,(.06,.12,.22)))];h=make('woman');h.rig.location=(-.25,.2,.1);box(5,14,.16,rock((.36,.35,.33),(.25,.245,.23),2),(.4,-1.0,.02),bev=.01);c=cam((0,-3,1.5),(0,0,1.4),44,2.6,2.6);D=3.3;ph=box(.074,.010,.152,plain((.02,.02,.022),.2,0,.6),bev=.004)
    def up(t):
        for o,x,y,v in cs: o.location=(x,(y+v*t-(-6))%60-6+8,0)
        yy=1.5-1.15*t;h.rig.location=(-.12,yy,.1);walk(h,t*.92,step=.27,arms=.20,lean=3,wide=.08);h.head(1,0,8*math.sin(t*1.2));h.look(0,4*math.sin(t*1.7));h.expr({'smile':.45},eye_closure=blink(t,.7,2.4));h.apply();ph.hide_render=True;f=face_at(h);shotcam(c,(.42,yy-2.55,1.42),(.08,yy,1.30),t,50,f,1.2,0,5)
    return up,D
def D1():
    SL.kitchen();table((0,-.05,0),1.25,.75,.76,wood((.30,.17,.09),(.17,.085,.04),1,.32));h=make('green');h.rig.location=(0,.62,-.42);m=mug();c=cam((0,-1.4,1.3),(0,.5,1.2),30,1.5,2.0);area((.5,1.45,1.9),(0,.3,1.1),1.1,55,(.85,.93,1));area((-1.6,-1.0,1.9),(0,.5,1.1),1.0,34,(1,.90,.78));area((1.7,-.9,1.3),(0,.5,1.0),1.4,8,(.8,.9,1));D=1.7
    def up(t):
        h.reset();sit(h);g=kf(t,(0,1),(.55,1),(1.0,0),(2,0));h.spine(6,0,0);h.head(lr(3,-6,g),0,0);h.look(lr(0,8,g),0);f=face_at(h);p=(V((-.10,.12,.86))).lerp(f+V((-.012,-.085,-.115)),g);m.location=p-V((0,0,.05));m.rotation_euler=(rad(-26*g),0,rad(200));hold(h,'R',p+V((-.066,.070,-.010+.0*g)),pole=(-1,.4,-.7),fingers=(.42,-.90,.05),palm=(.90,.42,0));h.curl('R',44,14);hold(h,'L',(.30,.16,.80),pole=(1,.5,-.5),fingers=(-.6,-.8,0),palm=(0,0,-1));h.curl('L',16,8);h.expr({'calm':g,'smile':.9*(1-g)},eye_closure=.55*g+blink(t,1.3));h.apply();k=t/D;shotcam(c,(lr(-.42,-.34,k),lr(-1.15,-1.05,k),1.32),(.0,.5,1.08),t,40,f,.6,0,6)
    return up,D
def D2():  # like coffee on a smooth flight
    cabin();world((.55,.68,.9),.5);area((1.6,-.6,1.6),(0,0,1.0),.9,120,(1,.88,.72));area((-1.3,-1.2,1.9),(0,.1,1.0),.8,34,(1,.86,.70));box(.1,9,9,glow((.55,.72,1),1.6),(4,0,1),bev=0);h=make('woman');gr=plain((.55,.55,.54),.45);tr=box(.42,.27,.018,gr,(0,-.36,.70),bev=.008);box(.03,.03,.35,gr,(-.19,-.5,.55));box(.03,.03,.35,gr,(.19,-.5,.55));m=mug();c=cam((0,-1.3,1.2),(0,0,1),40,1.3,2.4);D=2.4
    def up(t):
        h.rig.location=(0,.10,-.34);h.reset();sit(h,.11,-.44,.34,-6);h.spine(5,0,0);n=sm((t-1.1)/.4);h.head(lr(18,-2,n),0,lr(4,-6,n));h.look(lr(12,0,n),0);j=.0012*math.sin(t*31);m.location=(.09,-.36,.709+j);m.rotation_euler=(0,0,rad(-30));[(hold(h,sd,(s*.13-.02,-.235,.735),pole=(s,.6,-.4),fingers=(-s*.35,-.9,-.05),palm=(0,0,-1)),h.curl(sd,16,8)) for sd,s in(('L',1.25),('R',-1))];h.expr({'smile':.7*n,'calm':1-n},eye_closure=blink(t,.6,2.0));h.apply();k=t/D;shotcam(c,(lr(-.46,-.34,k),lr(-1.10,-1.0,k),lr(1.22,1.28,k)),(.05,-.08,.98),t,50,(.09,-.36,.75) if t<1.0 else face_at(h),.5,0,7)
    return up,D
def E():  # ground, sea and air turning together
    sky(26,-35,.16,.45,.50,4.0,seed=8);LD.far((.010,.05,.065),-2.0);s,m=sea(220,16,1.3,1.0,12,(.008,.055,.070),.25,4,2,(-440,-60,-1.2));H=lambda X,Y:-14+np.clip((X+6+14*fb(Y*.018,0*X,3))*.55,0,1e9)**.72*2.1+7*np.clip((X-14)/60,0,1)*ridge(X*.014,Y*.014,6)+1.2*fb(X*.07,Y*.07,5)+9
    k,t_,b=newmat('coast');v=nd(t_,'TexCoord').outputs['Object'];x=nd(t_,'SeparateXYZ');t_.links.new(v,x.inputs[0]);n=fbm(t_,v,.12,9,.65);t_.links.new(ramp(t_,mth(t_,'ADD',mth(t_,'MULTIPLY',x.outputs[2],.05),mth(t_,'MULTIPLY',mth(t_,'SUBTRACT',n,.5),.5)),((-.0,(.48,.39,.26)),(.06,(.42,.34,.22)),(.13,(.10,.14,.045)),(.42,(.045,.085,.028)),(.75,(.20,.19,.16)))),b.inputs['Base Color']);b.inputs['Roughness'].default_value=.95;bump(t_,b,n,.7,1.0);grid(np.linspace(-20,170,240),np.linspace(-70,420,420),H,k);g=np.random.default_rng(3)
    for i in range(150): x=g.uniform(22,75);y=g.uniform(-40,150);z=float(H(np.array(x),np.array(y)));pine((x,y,z-.4),g.uniform(4,8),i%7,n=260,c=(.03,.07,.025))
    CL=Smoke(30,(.95,.94,.93),(.50,.55,.64),2);P=[(g.uniform(-160,160),g.uniform(110,330),g.uniform(44,74),g.uniform(7,15)) for _ in range(30)];c=cam((0,-60,30),(0,60,0),44,100,20);D=4.1
    def up(t):
        m.time=t+1
        for i,(x,y,z,r) in enumerate(P): CL.set(i,((x+7*t+170)%340-170,y,z),r,.9,1,0,1.9)
        k=t/D;shotcam(c,(lr(-26,-6,k),lr(-66,-52,k),lr(22,27,k)),(lr(-2,6,k),60,2),t,50,(0,60,0),1.5,lr(-2,1,k),8)
    return up,D
def F1():  # the ground stops
    sky(34,-62,.16,.45,.50,3.9);R=street_(4,seed=3,blades=22000);W=windbits(90,(14,7,3.5),1);h=make(LEAD);h.rig.location=(-.6,5.2,0);h.rig.rotation_euler=(0,0,rad(12));bk=plain((.012,.011,.010),1);g=np.random.default_rng(5);cr=[]
    for s0 in range(5):
        x,y=g.uniform(-2.6,2.6),-1.5+s0*2.2;p=[(x,y,.006)]
        for i in range(9): x+=g.normal(0,.28)+(.12 if x<0 else -.12);y+=g.uniform(.15,.5)*(1 if s0%2 else .7);p.append((x,y,.006))
        w=np.r_[0,g.uniform(.03,.09,8),0];v=[(a,b-q,c_) for (a,b,c_),q in zip(p,w)]+[(a+.03,b+q,c_) for (a,b,c_),q in zip(p,w)];cr.append(mesh(v,[(i,i+1,i+11,i+10) for i in range(9)],bk,smooth=False))
    c=cam((0,-4,1.5),(0,4,1.4),48,6,3.2);D=2.3
    def up(t):
        s=quake(t,.55,1,1.0);a=sm((t-.5)/.5)
        for i,o in enumerate(cr): o.scale=(1,sm((t-.55-i*.05)/.25)+1e-3,1);o.hide_render=t<.55
        for i,o in enumerate(R['trees']): o_=8*s*math.sin(t*10+i)+26*a;[setattr(q,'rotation_euler',(0,rad(o_*(1 if q.type=='MESH' else 1)),0)) for q in o]
        for i,o in enumerate(R['posts']): o.rotation_euler=(rad(3*s*math.sin(t*12+i)),rad(5*s*math.sin(t*13+i*2)+3*a),0)
        for i,o in enumerate(R['cars']): o.location.x=(-2.25,2.25,-2.25,2.25)[i]+1.6*sm((t-.6-.05*i)/1.4);o.location.z=.10*abs(math.sin(t*16+i))*s;o.rotation_euler.z=rad((0,180,0,180)[i]+14*a*(-1)**i)
        W(t,14*a+.01,(0,4,0));h.reset();h.stand();j=math.sin(t*17)*s;h.loc=V((.22*a,0,-.10*a));h.spine(8*a,-24*a+7*j,0);h.head(0,10*a,20*a);
        for sd,q in(('L',1),('R',-1)): f=h.H['foot.'+sd];h.leg(sd,(q*(.10+.14*a),f.y-.06*q*a,f.z),pole=(q*.4,-1,0),foot=(0,0,q*14));_,p=h.fk('upperarm01.'+sd);h.arm(sd,(p+V((q*.09,-.03,-.52))).lerp(p+V((q*.42,-.15,.05+.12*j*q)),a),pole=(q,.5,-.4),fingers=V((0,-.1,-1)).lerp(V((q,-.3,.2)),a),palm=V((-q,.1,0)).lerp(V((0,-.4,-1)),a));h.curl(sd,14,8,5)
        h.expr({'shock':.9*a});h.apply();k=t/D;shotcam(c,(.35+.10*s*math.sin(t*47),lr(-1.2,-.7,k),1.25+.09*s*math.cos(t*41)),(-.1,5,1.25),t,50,(-.5,5.2,1.4),1.2,3.5*s*math.sin(t*33),9)
    return up,D
def F2():  # the air does not
    sky(22,-62,.14,.9,.44,2.8,cloudc=(.72,.68,.62),seed=5);R=street_(4,seed=6,cars=False,blades=16000);W=windbits(170,(14,8,5),2);DW=dustwall(16,(26,14,3),1);c=cam((0,-4,1.5),(0,4,1.4),50,9,3.2);D=1.55;bn=[box(.9,.02,.5,plain((.5,.09,.07),.6),bev=0) for _ in range(3)]
    def up(t):
        W(t+1,30,(0,5,0));DW(t+1,17,(0,20,0))
        for i,o in enumerate(R['trees']): a=46+7*math.sin(t*13+i*1.7);[setattr(q,'rotation_euler',(rad(4*math.sin(t*9+i)),rad(a*(1.0)),0)) for q in o]
        for i,o in enumerate(R['posts']): o.rotation_euler=(0,rad(9+3*math.sin(t*19+i)),0)
        for i,o in enumerate(bn): x=(t*17+i*5)%18-8;o.location=(x,3+i*2.2,2.2+.8*math.sin(t*7+i*2));o.rotation_euler=(t*9+i,t*7,t*5)
        shotcam(c,(-.6+.4*t,-1.6,1.35),(.3,6,2.0),t,54,(0,8,2),4.0,-4+3*math.sin(t*8),10)
    return up,D
def flyman(h,t,seed=0,tilt=62):  # dragged sideways through the air, feet trailing
    h.reset();h.spine(-6,8*math.sin(t*5+seed),10*math.sin(t*3.1));h.head(-10,6*math.sin(t*6),14*math.sin(t*4));h.look(0,6*math.sin(t*5))
    for sd,s in(('L',1),('R',-1)): a=math.sin(t*12+s*1.4+seed);b=math.cos(t*10+s);q,p=h.fk('upperarm01.'+sd);h.arm(sd,p+V((s*(.34+.05*b),-.12+.08*a,.22+.16*a)),pole=(s,.5,-.2),fingers=(s*.6,-.2,.6),palm=(0,-1,.1));h.curl(sd,14,8,6);f=h.H['foot.'+sd];h.leg(sd,(s*(.16+.05*b),f.y-.14+.18*a*s,f.z+.16+.10*b*s),pole=(s*.3,-1,0),foot=(30,0,s*8))
def place(h,rot,at,pivot=(0,0,1.0)): h.rig.rotation_euler=[rad(q) for q in rot];h.rig.location=V(at)-h.rig.rotation_euler.to_matrix()@V(pivot)
def G1():  # and neither do you
    sky(34,-62,.16,.45,.50,3.9);R=street_(3,seed=3,blades=22000);W=windbits(70,(12,5,3),4);h=make(LEAD);c=cam((0,-3.4,1.4),(0,.4,1.2),50,3.4,2.8);D=1.5
    def up(t):
        W(t,18*sm((t-.25)/.3)+.01,(0,2,0));u=max(0,t-.38);x=-.75+7.5*u*u*.75;tl=62*sm(u/.42);z=1.0+.62*sm(u/.6);a=sm(u/.25)
        if u<=0: h.reset();h.stand();b=sm((t-.12)/.25);h.spine(0,-14*b,0);h.head(0,6*b,22*b);h.look(0,10*b);[(lambda sd,s:(h.arm(sd,h.fk('upperarm01.'+sd)[1]+V((s*(.09+.25*b),-.05,-.52+.30*b)),pole=(s,.5,-.4),fingers=(s*b,-.1,-1+b),palm=(-s*(1-b),0,-b)),h.curl(sd,14,8)))(sd,s) for sd,s in(('L',1),('R',-1))]
        else: flyman(h,t)
        place(h,(0,tl,lr(8,-6,a)),(x,.4,z));h.expr({'shock':.95*sm((t-.12)/.15)},mouth_open=.1);h.apply();sk=quake(t,.38,1,3);shotcam(c,(lr(-.55,.6,sm(u/1.1)),-3.1,1.35),(lr(-.65,x*.9+.25,a),.4,lr(1.12,1.4,a)),t,52,(x,.3,1.3),1.2+2*sk,-4*a,11)
    return up,D
def G2():  # sideways past the houses
    sky(34,-62,.16,.45,.50,3.9);box(400,200,.1,lawn((.085,.135,.032),(.035,.062,.015)),(0,60,-.05),bev=0);S=[]
    for i in range(7): o=house((0,7,0),0,HC[i%6],10,7,2.8,1+i%2,(.085,.08,.08),seed=i);S.append((o,i*15.0))
    T_=[]
    for i in range(7): T_.append((tree((0,4.4,0),6,i,n=3600),i*15+7.5))
    W=windbits(80,(9,2.5,2.5),3);h=make(LEAD,hi=0);c=cam((0,-3,1.6),(0,0,1.6),50,3,2.6);D=1.5
    def up(t):
        v=34
        for o,x in S: o.location.x=(x-v*t+30)%105-45
        for o,x in T_:
            for q in o: q.location.x=(x-v*t+30)%105-45
        W(t,9,(0,0,1.6));flyman(h,t+1,1);place(h,(8,70+6*math.sin(t*4),-14),(.05*math.sin(t*6),0,1.85+.10*math.sin(t*5)));h.expr({'shock':1},mouth_open=.1*math.sin(t*15));h.apply();f=face_at(h);shotcam(c,(.75,-2.75,1.75),(.30,0,1.85),t,50,f,2.2,5*math.sin(t*3),12)
    return up,D
def G3():  # overtaking a jet
    sky(14,200,.13,.40,.56,4.6,cs=.8,soft=1,seed=3);cl=clouds_(-26);p=plane_();h=make(LEAD);area((-5,-12,7),(0,-6,2),4,900,(1,.92,.8));W=streaks(40,(.5,7),60,(1,1,1),.9,3,(.004,.010),(1,3));c=cam((0,-20,2),(0,0,0),44,20,5);D=1.95
    def up(t):
        y=lr(3.2,-7.5,sm(t/1.9));p.location=(6.5,16,-1.2);p.rotation_euler=(0,rad(2*math.sin(t)),rad(-3));flyman(h,t,2);place(h,(62,0,8+6*math.sin(t*3)),(-1.15,-8.8+y*.55,1.9+.15*math.sin(t*5)));h.expr({'shock':.8,'grin':.0});h.apply();shotcam(c,(-2.6,-17.0,2.6),(.6,-2,1.3),t,46,face_at(h),1.8,-3,13)
        for o,z in W: o.location.y=(z+t*70)%60-20;o.rotation_euler=(rad(90),0,0);o.location.z=o.location.z if t else o.location.z
    return up,D
def clouds_(z,seed=2):
    m,t,b=newmat('cd');b.inputs['Base Color'].default_value=(.88,.88,.91,1);b.inputs['Roughness'].default_value=1;b.inputs['Specular IOR Level'].default_value=0;v=nd(t,'TexCoord').outputs['Object'];bump(t,b,fbm(t,v,.09,5,.5),.5,2.0)
    def H(X,Y): q=fb(X*.012+seed,Y*.012,6,.55);bl=1-np.abs(pn(X*.06,Y*.06));b2=1-np.abs(pn(X*.15+9,Y*.15));return z+9*(1.6*q+.62*bl**2+.28*b2**2)-6.3
    return grid(np.linspace(-420,420,360),np.linspace(-70,900,400),H,m)
def H1():  # a tornado, for scale
    sky(9,-160,.10,1.0,.36,1.0,cloudc=(.52,.55,.58),dust=2,seed=7,scol=(1,.85,.65));gm=lawn((.16,.17,.05),(.07,.085,.025),.12);G_=lambda X,Y:1.6*fb(X*.02,Y*.02,4);grid(np.linspace(-120,120,160),np.linspace(-14,260,200),G_,gm);grass(42000,lambda g,n:(g.uniform(-7,7,n),g.uniform(-9,8,n)),(.15,.45),.004,(.24,.22,.07),(.09,.09,.03),z=lambda x,y:G_(x,y),bend=1.2);tw=tornado(58,1.8,20,seed=2);hs=house((-15,52,0),12,(.50,.12,.09),8,7,3.4,1,(.10,.10,.11));W=windbits(70,(12,8,4),5,(.22,.20,.07));area((-60,-20,40),(0,60,20),30,26000,(1,.86,.66));LD.far((.10,.11,.04),-2);c=cam((0,-10,1.6),(0,50,18),54,50,10);D=2.5
    def up(t):
        tw(t,1,(lr(9,4,t/D),70,0));W(t,11,(0,-2,.2));k=t/D;shotcam(c,(lr(-1,0,k),lr(-10,-8.5,k),1.7),(2,50,18),t,58,(0,60,15),2.2,1.5*math.sin(t*3),14)
    return up,D
def H2():  # winds sweeping the whole planet
    S=space((-.8,-.9,.35),4.2);e=SPC.earth(1,sun=S,lights=2);m=bpy.data.materials.new('wind');m.use_nodes=True;t_=m.node_tree;t_.nodes.remove(t_.nodes['Principled BSDF']);tc=nd(t_,'TexCoord').outputs['Object'];mp=nd(t_,'Mapping');mp.name='mv';t_.links.new(tc,mp.inputs[0]);mp.inputs['Scale'].default_value=(1.2,1.2,9);f=fbm(t_,mp.outputs[0],1.5,9,.62,.6);x=nd(t_,'SeparateXYZ');t_.links.new(tc,x.inputs[0]);la=ramp(t_,mth(t_,'ABSOLUTE',x.outputs[2]),((.25,(1,1,1)),(.92,(0,0,0))));al=mth(t_,'MULTIPLY',ramp(t_,f,((.40,(0,0,0)),(.62,(.95,.95,.95)))),la);on=nd(t_,'Value');on.outputs[0].default_value=0;b=nd(t_,'BsdfDiffuse');t_.links.new(ramp(t_,f,((.4,(.30,.22,.15)),(.7,(.72,.60,.45)))),b.inputs[0]);tr=nd(t_,'BsdfTransparent');mx=nd(t_,'MixShader');t_.links.new(mth(t_,'MULTIPLY',al,on.outputs[0]),mx.inputs[0]);t_.links.new(tr.outputs[0],mx.inputs[1]);t_.links.new(b.outputs[0],mx.inputs[2]);t_.links.new(mx.outputs[0],t_.nodes['Material Output'].inputs[0]);w=sph(1.014,m,160,80);c=cam((0,-4,0),(0,0,0),40,4,8);D=1.2;e.rotation_euler=SPC.face(-70,8)
    def up(t): on.outputs[0].default_value=sm((t+.15)/.7);w.rotation_euler=(0,0,t*1.5);k=t/D;shotcam(c,(lr(.2,-.1,k),lr(-3.4,-2.9,k),.5),(0,0,0),t,42,(0,-1,0),.8,3,15)
    return up,D
def storm(el=20,seed=5): sky(el,-62,.14,.9,.42,2.4,cloudc=(.66,.60,.53),dust=2,seed=seed)
def I1():  # cars
    storm();R=street_(4,seed=9,cars=False,blades=12000);W=windbits(130,(14,6,4),2);DW=dustwall(12,(26,10,2),1);C_=[carbody((0,0,0),0,q) for q in((.30,.03,.025),(.05,.10,.20),(.45,.45,.46))];c=cam((0,-5,1.2),(0,4,1.6),50,7,3);D=1.3
    def up(t):
        W(t+1,26,(0,4,0));DW(t+1,15,(0,16,0))
        for i,o in enumerate(R['trees']): [setattr(q,'rotation_euler',(0,rad(50+7*math.sin(t*13+i)),0)) for q in o]
        for i,(o,(x0,y,z,v,w,r)) in enumerate(zip(C_,((-3.4,4.6,1.7,5.2,4.4,.4),(-6.5,8.5,2.6,7,5.0,1.5),(-9,14,3.2,9,3.6,2.4)))): a=r+w*t;o.location=(x0+v*t,y,z+.7*math.sin(t*2.6+i)-0*t);R_=Matrix.Rotation(a,3,'Y')@Matrix.Rotation(rad(24+20*i)+t*.7,3,'Z');o.rotation_euler=R_.to_euler();o.location=V(o.location)-R_@V((0,0,.7))
        shotcam(c,(-.2+.3*t,-2.6,1.15),(lr(-.4,.5,t/D),5,2.0),t,54,(0,5,2),3.4,4*math.sin(t*6),16)
    return up,D
def I2():  # trees
    storm(18,6);R=street_(3,seed=12,cars=False,blades=20000);W=windbits(140,(14,6,4),6);DW=dustwall(12,(26,10,2),3);T_=tree((0,0,0),6.5,21,n=9000);e=empty();par(T_,e);g=np.random.default_rng(4);rt=dirt((.12,.075,.045),(.05,.03,.02),3);Q=[]
    for i in range(16): a=i*.39;Q.append(tube([(0,0,0),(.35*math.cos(a),.35*math.sin(a),-.10),(.75*math.cos(a+.2),.75*math.sin(a+.2),-.38-.2*g.random())],.05*g.uniform(.5,1),rt))
    b=puff(rt,1,4,.3);b.scale=(.62,.62,.34);b.location=(0,0,-.16);par(Q+[b],e);cl=[puff(rt,i,3,.3) for i in range(26)];K=[(g.uniform(-.7,.7),g.uniform(-.5,.5),g.uniform(1.5,4.5),g.uniform(2,7),g.uniform(.03,.10)) for _ in cl];c=cam((0,-5,1.2),(0,4,1.6),50,7,3);D=.95
    def up(t):
        W(t+2,26,(0,4,0));DW(t+2,15,(0,16,0));u=max(0,t-.12);e.location=(-1.6+9*u*u,5,-.05+2.1*u);e.rotation_euler=(0,rad(24+80*sm(u/.8)),0)
        for i,o in enumerate(R['trees']): [setattr(q,'rotation_euler',(0,rad(50+7*math.sin(t*13+i)),0)) for q in o]
        for o,(x,y,vz,vx,s) in zip(cl,K): o.location=(-1.6+x+vx*u,5+y,max(-.3,vz*u-4.9*u*u));o.scale=(s,s,s*.8);o.rotation_euler=(u*9,x*9,u*7);o.hide_render=u<=0
        shotcam(c,(-.3+.3*t,-2.4,1.1),(lr(-.9,.6,t/D),5,2.3),t,56,(0,5,2),3.0,3*math.sin(t*7),17)
    return up,D
def I3(D=2.95):  # a house comes apart
    storm(24,7);box(400,300,.1,lawn((.085,.135,.032),(.035,.062,.015)),(0,120,-.05),bev=0);hs=house((0,9,0),0,(.50,.47,.38),10,7,2.9,1,(.10,.055,.045),doorc=(.05,.10,.16));bpy.context.view_layer.update();P=[]
    fl=wood((.20,.11,.055),(.10,.05,.025),1,.5,'X',.13);box(10,7,.1,fl,(0,12.5,.05),bev=0);sd=siding((.50,.47,.38))
    for o in list(hs.children_recursive):
        if o.type!='MESH' and o.type!='EMPTY': continue
        if o.parent!=hs: continue
        if o.type=='MESH' and o.location.z<1 and o.dimensions.z<.5 and min(o.dimensions.x,o.dimensions.y)>1: continue
        P.append(o)
    big=[o for o in P if o.type=='MESH' and max(o.dimensions)>9.5 and o.dimensions.y>5 and o.dimensions.z>2]
    for o in big:  # the solid body becomes separate wall panels
        P.remove(o);bpy.data.objects.remove(o)
        for i in range(5):
            for y in(0.07,6.93): q=box(1.98,.12,2.9,sd,(-4+i*2,y,1.45),bev=0);q.parent=hs;P.append(q)
        for i in range(3):
            for s in(-1,1): q=box(.12,2.3,2.9,sd,(s*4.94,1.17+i*2.33,1.45),bev=0);q.parent=hs;P.append(q)
    inn=[sofa((-1.5,11.5,.1),0,(.35,.07,.05)),table((1.6,12,.1)),stand((3.2,14,.1))];g=np.random.default_rng(3);A_=[]
    for o in P: L=o.location.copy();hgt=L.z;A_.append((o,L,o.rotation_euler.copy(),1.15-.22*min(4.5,hgt)+.08*(L.x+5)/1+g.uniform(0,.45),V((g.uniform(5,10),g.uniform(-3.5,2),g.uniform(3,7.5)*(1.2 if hgt>2.5 else .8))),V(g.normal(0,2.4,3))))
    bits=[box(float(g.uniform(.1,1.2)),.02,float(g.uniform(.05,.16)),(sd,shingle((.10,.055,.045)),wood())[i%3],bev=0) for i in range(90)];Bk=[(g.uniform(-5,5),g.uniform(0,6),g.uniform(.3,4.6),g.uniform(.3,2.4),g.uniform(6,12),g.uniform(-2,3),g.uniform(1,7),g.normal(0,6,3)) for _ in bits];W=windbits(130,(16,7,5),6);DW=dustwall(12,(30,10,2.5),2);tr=tree((-9,16,0),7,3,n=6000);c=cam((0,-6,1.6),(0,9,2.4),52,15,4)
    def up(t):
        W(t+1,28,(0,4,0));DW(t+1,17,(0,24,0));[setattr(q,'rotation_euler',(0,rad(48+7*math.sin(t*12)),0)) for q in tr]
        for o,L,r,t0,v,w in A_: u=max(0,t-t0);o.location=L+v*u+V((4*u*u,0,-2.2*u*u));sh=.02*math.sin(t*40+L.x*3)*(t<t0);o.rotation_euler=(r.x+w.x*u+sh,r.y+abs(w.y)*u+sh,r.z+w.z*u)
        for o,(x,y,z,t0,vx,vy,vz,r) in zip(bits,Bk): u=max(0,t-t0);o.hide_render=u<=0;o.location=(x+vx*u+3*u*u,9+y+vy*u,z+vz*u-2.6*u*u);o.rotation_euler=r*u
        for i,o in enumerate(inn): u=max(0,t-1.75-i*.12);o.location.x=(-1.5,1.6,3.2)[i]+7*u*u;o.location.z=.1+2.6*u;o.rotation_euler=(u*1.2,u*2.2,u)
        k=t/D;shotcam(c,(lr(-1.4,-.2,k),lr(-7.4,-6.4,k),1.6),(lr(.2,1.8,k),9.5,2.9),t,54,(0,9,2),2.4,2.5*math.sin(t*5),18)
    return up,D
def I4():  # everything flies
    storm(18,8);DW=dustwall(14,(26,9,5),4);W=windbits(170,(13,5,6),8);LD.far((.10,.09,.05),-3);h=make(LEAD);O=[sofa((0,0,0),0,(.35,.07,.05)),carbody((0,0,0),0,(.42,.42,.44)),chair((0,0,0)),table((0,0,0)),chair((0,0,0)),par([box(.38,.24,.56,plain((.42,.06,.04),.35,0,.4),bev=.05,seg=4)],empty())];K=[(-4.0,3.0,2.7,5.6,1.8,(.4,0,.2)),(-9,10,3.8,9,2.2,(0,.4,.5)),(-1.6,2.2,.9,5.0,3.6,(1,0,0)),(-7,5,1.4,7,2.6,(0,1,.3)),(-5.6,3.4,3.9,6.4,3.9,(0,0,1)),(-3.0,1.6,3.0,5.8,4.5,(1,1,0))];lk=None;c=cam((0,-3.6,1.8),(0,3,2),54,5,3);D=1.3
    def up(t):
        t=t+.22;W(t,24,(0,2,.2));DW(t,17,(0,16,0))
        for o,(x,y,z,v,w,r) in zip(O,K): o.location=(x+v*t,y,z+.35*math.sin(t*3+x));o.rotation_euler=(r[0]+w*t*.7,r[1]+w*t,r[2]+.5*t)
        flyman(h,t,3);place(h,(10,64+14*t,10),(-1.9+2.5*t,1.2,1.75+.25*math.sin(t*4)));h.expr({'shock':1});h.apply();shotcam(c,(0,-2.9,1.7),(.1,3,2.0),t,58,face_at(h),3.2,-5+5*t,19)
    return up,D
def J1():  # the ocean keeps going
    sky(16,-150,.12,.9,.46,2.0,cloudc=(.62,.62,.64),seed=4);S=Surge((-60,60),190,120,watermat((.006,.045,.055),deep=(.002,.012,.016)),3,75,9);s,m=sea(90,14,1.0,1.2,11,(.006,.035,.042),.35,7,2,(-90,-80,-.3));LD.far((.006,.03,.038),-1.4);c=cam((0,-30,3),(0,20,6),54,40,12);sp=dustwall(10,(50,8,4),3,(.86,.89,.90),(.6,.66,.70),(2,5),.96);D=2.3
    def up(t): m.time=t*1.5;S.set(t,lr(26,2,t/D),lr(9,13,t/D),.35);k=t/D;shotcam(c,(lr(-6,-3,k),-32,lr(3.2,4.4,k)),(lr(2,0,k),10,6.5),t,54,(0,16,5),2.2,2*math.sin(t*2),20)
    return up,D
def J2():  # over the coast
    sky(22,-60,.14,.9,.46,2.8,cloudc=(.72,.70,.68),seed=5);gm=dirt((.52,.42,.29),(.38,.30,.20),1.2);G_=lambda X,Y:np.clip(.9-.05*(Y-0),-3,2.2)+.05*fb(X*.4,Y*.4,4);grid(np.linspace(-60,60,120),np.linspace(-20,70,120),G_,gm);H_=[house((x,y,float(G_(np.array(x),np.array(y)))-.1),r,HC[i],9,7,2.8,1+i%2,seed=i) for i,(x,y,r) in enumerate(((-12,10,172),(1.5,14,185),(14,9,190),(-13,-3,176),(11,-5,170)))];pa=[];n0=set(bpy.data.objects)
    for i,(x,y) in enumerate(((-6.5,18),(7.5,19),(-17,17),(-1.2,3.5),(5.8,2.0),(18,18))): LD.palm((x,y,float(G_(np.array(x),np.array(y)))),7+i%3,.8*(-1)**i,i,20*i)
    S=Surge((-60,60),190,90,watermat((.010,.07,.080),deep=(.004,.022,.026)),6,60,8);S.sp=.62;g=np.random.default_rng(2);db=[box(float(g.uniform(.3,2.2)),float(g.uniform(.1,.4)),.06,wood(),bev=0) for _ in range(30)];K=[(g.uniform(-18,18),g.uniform(0,1),g.uniform(0,6)) for _ in db];c=cam((0,-26,9),(0,10,3),50,34,12);D=2.95
    def up(t):
        k=t/D;y=lr(40,-9,k**1.12);H=lr(11,8,k);S.set(t,y,H,.30)
        for i,h in enumerate(H_): hy=(10,14,9,-3,-5)[i];u=max(0,(hy+1-y)/16);h.location.y=hy-5*u*u;h.rotation_euler.x=rad(-13*min(1.6,u));h.location.z=float(G_(np.array(0.),np.array(float(hy))))-.1+1.2*min(1,u)
        for o,(x,p,r) in zip(db,K): o.location=(x*1.6,y+1-1.5*p+.6*math.sin(t*3+r),max(.4,H*.18*p+.7+.5*math.sin(t*6+r)));o.rotation_euler=(t*3+r,r,t*2+r);o.hide_render=y>10
        shotcam(c,(lr(-4,1,k),lr(-30,-27,k),lr(15,14,k)),(0,lr(12,3,k),lr(3.0,2.4,k)),t,52,(0,8,3),2.0,1.5*math.sin(t*4),21)
    return up,D
def K1():  # where would you go?
    SL.livingroom();table((.16,-.36,0),1.0,.55,.52,wood());e,P=earth((.24,-.36,.80),.17,lon=-40,tilt=0,clouds=0,sun=(1,0,0),relief=.3);bpy.data.objects.remove(P[-1]);br=plain((.5,.34,.12),.25,1);gb=par([tube([(.24+.195*math.sin(a),-.36,.80+.195*math.cos(a)) for a in np.linspace(.2,3.34,24)],.008,br),cyl(.09,.11,.025,br,(.24,-.36,.533)),cyl(.012,.012,.07,br,(.24,-.36,.58))],empty());h=make('woman');h.rig.location=(-.12,.34,-.255);area((-1.5,-1.9,2.0),(0,.2,1.0),1.0,62,(1,.90,.78));area((1.7,-.9,1.7),(0,.2,1.0),.6,20,(.65,.78,1));c=cam((0,-1.6,1.2),(0,.2,1),44,1.7,2.2);D=1.45;r0=e.rotation_euler.z
    def up(t):
        e.rotation_euler.z=r0+rad(80*t);h.reset();sit(h,.13,-.62,.255,2);h.spine(12,0,-4);h.head(10,-7,-14);h.look(6,-8);hold(h,'L',(.17,-.18,.985),pole=(1,.4,-.6),fingers=(-.05,-.95,-.10),palm=(-.1,0,-1));h.curl('L',14,8);hd=face_at(h);hold(h,'R',hd+V((-.055,-.005,-.185)),pole=(-1,.1,-1),fingers=(.45,-.15,.9),palm=(.4,.7,.3));h.curl('R',54,26);h.expr({'confused':.7,'calm':.3},eye_closure=blink(t,.7));h.apply();shotcam(c,(.12-.05*t,-1.70+.05*t,1.16),(.05,.1,.96),t,46,hd,.6,0,22)
    return up,D
def polar(el=9,az=-140,au=0,seed=0):
    sky(el,az,.13,.40,.55,2.4,cs=.8,seed=3);s=snowm();H=lambda X,Y:.10*fb(X*.5,Y*.5,5)+.05*np.abs(pn(X*2.0+Y*.6,Y*.5))+np.clip((Y-60)/160,0,1)*46*np.abs(fb(X*.010+3,Y*.010,6))**.8;grid(np.concatenate([np.linspace(-260,-12,70),np.linspace(-11.8,11.8,150),np.linspace(12,260,70)]),np.concatenate([np.linspace(-14,16,170),np.linspace(16.5,420,130)]),H,s);return H
def K2():
    H=polar(11);P=[]
    for i,(x,y,r,s) in enumerate(((-1.35,1.2,24,1.0),(-.5,2.6,-8,1.0),(.75,.9,-22,.95),(1.7,3.2,-30,1.0),(-2.4,4.2,30,1),(.3,5.2,5,1),(2.9,6.0,-12,.95),(-.95,7.5,10,1))): e,pose=LD.penguin(s);e.location=(x,y,float(H(np.array(x),np.array(y))));e.rotation_euler=(0,0,rad(r));P.append((pose,i))
    c=cam((0,-4,1.2),(0,2,.8),48,5,3.2);D=2.15
    def up(t):
        for p,i in P: p(t,math.sin(t*1.1+i*1.7),max(0,math.sin(t*2+i*2.1)-.6))
        k=t/D;shotcam(c,(lr(-.4,.1,k),lr(-3.7,-3.2,k),1.15),(.05,2,.86),t,50,(-.4,1.6,.8),.7,0,23)
    return up,D
def K3():  # one very calm visitor
    H=polar(13,-130,seed=1);h=make(LEAD,outfit='male_casualsuit03',tex={});LD.puffer(h,(.55,.12,.03),.032);z=float(H(np.array(-.35),np.array(.4)));h.rig.location=(-.38,.4,z);h.rig.rotation_euler=(0,0,rad(10));e,pose=LD.penguin(1.0);e.location=(.42,.15,z);e.rotation_euler=(0,0,rad(-12));hb=fabric((.10,.14,.20),500);ht=lathe([(0,.135),(.05,.128),(.090,.095),(.109,.04),(.112,-.02),(.112,-.045),(.119,-.045),(.119,.0),(.106,.045)],hb,n=40);ht.scale=(.90,1.08,1);onhead(h,ht,(0,.078,.072),(-6,0,0));area((-1.6,-2.2,2.0),(0,.3,1.1),1,40,(1,.92,.82));c=cam((0,-2.5,1.3),(0,.3,1),46,2.7,2.6);fl=[(ball(float(q),plain((.95,.96,1),.8))) for q in np.random.default_rng(1).uniform(.004,.010,70)];g=np.random.default_rng(2);K=[(g.uniform(-2,2),g.uniform(-1.5,4),g.uniform(0,3)) for _ in fl];D=2.7
    def up(t):
        for o,(x,y,q) in zip(fl,K): o.location=((x+.5*t+2)%4-2,y,(q-.6*t)%3)
        pose(t,lr(0,-.9,sm((t-.9)/.4)),0);h.reset();h.stand();n=sm((t-1.3)/.4);h.spine(0,0,0);h.head(lr(0,12,n),0,lr(-6,30,n));h.look(lr(0,8,n),lr(0,6,n))
        for sd,s in(('L',1),('R',-1)): h.arm(sd,(s*.10,-.235,1.02),pole=(s,.4,-.5),fingers=(-s*.85,-.35,.15),palm=(0,.95,-.1));h.curl(sd,24,12)
        h.expr({'smile':.55+.4*n},eye_closure=blink(t,.6,2.1));h.apply();k=t/D;shotcam(c,(lr(.05,.0,k),lr(-2.55,-2.3,k),1.30),(.0,.3,1.06),t,48,face_at(h),.6,0,24)
    return up,D
def L1():  # one side bright, one side dark
    S=space((-1,-.12,.15),5);e=SPC.earth(1,sun=S,lights=3.2);e.rotation_euler=SPC.face(10,14);c=cam((0,-4,0),(0,0,0),42,4,8);D=2.3
    def up(t): k=t/D;shotcam(c,(lr(-.35,.55,k),lr(-3.9,-3.6,k),.5),(0,0,0),t,42,(0,-1,0),.4,0,25)
    return up,D
def L2():  # six months of sun
    sky(58,-70,.17,.25,.60,6.2,cs=.8,scol=(1,.93,.80));m=dirt((.62,.42,.24),(.46,.29,.15),.6);G_=lambda X,Y:np.clip((Y-8)/40,0,1)*9*np.abs(fb(X*.03,Y*.03,4))*1.6+.03*fb(X*.8,Y*.8,4)+.012*np.sin(X*9+3*fb(X,Y,3)*3);grid(np.linspace(-70,70,260),np.linspace(-8,160,260),G_,m);h=make(LEAD);h.rig.location=(0,.2,0);hb=fabric((.62,.55,.40),500);sw=[ball(.0042,plain((.75,.80,.85),.03,0,1,.5)) for _ in range(9)];area((-1.2,-2,1.0),(0,.2,1.4),1,18,(1,.85,.65));c=cam((0,-1.8,1.5),(0,.2,1.45),42,2,2.4);D=1.65
    def up(t):
        h.reset();h.stand();b=math.sin(t*5);h.spine(9+1.5*b,0,0);w=kf(t,(0,0),(.45,1),(1.15,1),(1.6,.3));h.head(lr(4,-8,w),0,-4);h.look(lr(0,-6,w),0);f=face_at(h);_,p=h.fk('upperarm01.R');hold(h,'R',(V(h.rig.location)+p+V((-.10,-.10,-.46))).lerp(f+V((-.135,-.015,.035)),w),pole=(-1,-.1,-.6),fingers=V((0,-.2,-1)).lerp(V((.92,-.25,.28)),w),palm=V((1,.1,0)).lerp(V((-.15,-.35,-1)),w));h.curl('R',12,6);h.expr({'tired':.5,'worry':.35},mouth_open=.16+.05*b,eye_slit=.5);h.apply();shotcam(c,(.18,-1.62+.05*t,1.50),(0,.2,1.42),t,40,f,.7,0,26)
        g=np.random.default_rng(3);M=h.fk('head')[0]
        for i,o in enumerate(sw): o.hide_render=True
    return up,D
def L3():  # six months of night
    world((.020,.032,.075),1.0);SPC.stars(1.0,SPC.galaxy(15,32,50),.12);R=street_(4,seed=3,gm=snowm(),trees=False,cars=False,blades=0,lit=1.6);s=snowm();grid(np.linspace(-3.2,3.2,60),np.linspace(-8,60,200),lambda X,Y:.09+.05*fb(X*.8,Y*.8,4),s)
    for h_ in R['houses']: pass
    [box(9,3,.16,s,(0,0,0),bev=.05) for _ in range(0)];[pine((x,y,0),6+i%3,i,snow=.5,n=900) for i,(x,y) in enumerate(((-6.6,3),(6.9,8),(-6.8,17),(6.6,22),(-6.5,31)))];cb=carbody((-2.0,7.5,.05),0,(.25,.27,.30));box(1.5,2.0,.18,s,(-2.0,7.7,1.52),bev=.08,seg=4);box(1.6,1.1,.12,s,(-2.0,6.0,1.0),(4,0,0),bev=.05,seg=4);area((-8,-6,12),(0,8,0),10,3200,(.45,.62,1));area((6,2,9),(0,9,0),8,900,(.45,.62,1));fl=[ball(float(q),plain((.95,.96,1),.8)) for q in np.random.default_rng(1).uniform(.006,.014,90)];g=np.random.default_rng(2);K=[(g.uniform(-4,4),g.uniform(-2,10),g.uniform(0,5)) for _ in fl];c=cam((0,-3,1.6),(0,10,2),52,9,4);D=1.8
    def up(t):
        for o,(x,y,q) in zip(fl,K): o.location=((x+.6*t+4)%8-4,y,(q-.9*t)%5)
        k=t/D;shotcam(c,(lr(.6,.3,k),lr(-3.4,-2.6,k),1.55),(-.2,10,2.5),t,52,(0,8,1.5),.7,0,27)
    return up,D
def drained(k0=0):  # the planet as its seas move to the poles; returns the empty and the slider 0..1
    S=space((-.7,-1,.4),4.6);e=SPC.earth(1,sun=S,lights=0,clouds=.55);m=next(q for q in bpy.data.materials if q.name.startswith('earth'));t=m.node_tree;b=t.nodes['Principled BSDF'];old=b.inputs['Base Color'].links[0].from_socket;ro=b.inputs['Roughness'].links[0].from_socket;W=next(n for n in t.nodes if n.type=='TEX_IMAGE' and n.image and n.image.name.startswith('water'));T_=next(n for n in t.nodes if n.type=='TEX_IMAGE' and n.image and n.image.name.startswith('topo'));tc=nd(t,'TexCoord').outputs['Object'];x=nd(t,'SeparateXYZ');t.links.new(tc,x.inputs[0]);n=fbm(t,tc,4.5,10,.62,.4);on=nd(t,'Value');la=mth(t,'ABSOLUTE',x.outputs[2]);edge=mth(t,'ADD',la,mth(t,'MULTIPLY',mth(t,'SUBTRACT',n,.5),.34))
    # 'wet' = the new sea: everything beyond about 35 degrees; 'dry' = the bared sea floor near the equator
    sl=mth(t,'SUBTRACT',1.25,mth(t,'MULTIPLY',on.outputs[0],.67));wet=ramp(t,mth(t,'ADD',mth(t,'MULTIPLY',mth(t,'SUBTRACT',edge,sl),9),.5),((0,(0,0,0)),(1,(1,1,1))));dr=mth(t,'MULTIPLY',on.outputs[0],.62);dry=ramp(t,mth(t,'ADD',mth(t,'MULTIPLY',mth(t,'SUBTRACT',dr,edge),9),.5),((0,(0,0,0)),(1,(1,1,1))))
    sea_=ramp(t,W.outputs[0],((.35,(0,0,0)),(.65,(1,1,1))));fl=ramp(t,n,((.30,(.15,.12,.085)),(.5,(.30,.235,.155)),(.72,(.46,.38,.27))));c=mixc(t,mth(t,'MULTIPLY',dry,sea_),old,fl);c=mixc(t,wet,c,(.005,.024,.062));t.links.new(c,b.inputs['Base Color']);on.outputs[0].default_value=k0;return e,on.outputs[0]
def M1():
    e,on=drained();c=cam((0,-4,0),(0,0,0),42,4,8);D=2.55
    def up(t): on.default_value=sm((t+.1)/2.5)*.86;e.rotation_euler=SPC.face(-28-4*t,6);k=t/D;shotcam(c,(lr(-.2,.2,k),lr(-3.9,-3.6,k),.25),(0,0,0),t,42,(0,-1,0),.4,0,28)
    return up,D
def M2():
    e,on=drained(1);c=cam((0,-4,0),(0,0,0),42,4,8);D=3.05
    def up(t): on.default_value=lr(.88,1,sm(t/1.2));e.rotation_euler=SPC.face(60-26*t,2);k=t/D;shotcam(c,(lr(-.55,.15,k),lr(-2.55,-3.1,k),lr(.45,.25,k)),(lr(-.1,0,k),0,0),t,42,(0,-1,0),.4,lr(-4,0,k),29)
    return up,D
def N1():  # phew
    SL.livingroom();h=make('woman');h.rig.location=(0,.34,-.255);area((-1.5,-1.9,2.0),(0,.2,1.0),1.0,66,(1,.90,.78));area((1.7,-.9,1.7),(0,.2,1.0),.6,20,(.65,.78,1));c=cam((0,-1.5,1.2),(0,.2,1),42,1.7,2.0);D=2.0
    def up(t):
        h.reset();sit(h,.13,-.62,.255,-3);g=kf(t,(0,1),(.35,1),(.95,0),(2,0));h.spine(lr(-6,6,1-g),0,0);h.head(lr(-9,2,1-g),0,0);h.look(lr(-6,0,1-g),0);hold(h,'R',(-.03,.10,1.02),pole=(-1,.4,-.6),fingers=(.85,-.15,.35),palm=(.1,1,0));h.curl('R',12,6);hold(h,'L',(.20,.0,.62),pole=(1,.5,-.5),fingers=(-.2,-1,-.1),palm=(0,0,-1));h.curl('L',14,8);h.expr({'worry':.5*g,'smile':1.0*(1-g)},mouth_open=.14*g,eye_closure=.8*kf(t,(.3,0),(.5,1),(.8,1),(1.0,0))+blink(t,1.6));h.apply();shotcam(c,(.10,-1.35+.06*t,1.20),(0,.2,1.06),t,42,face_at(h),.6,0,30)
    return up,D
def N2():  # still turning
    S=space((-1,-.7,.3));e=SPC.earth(1,sun=S,lights=2.4);mo=SPC.moon(.12,(1.75,3.2,.75));c=cam((0,-4,0),(0,0,0),42,4,8);D=2.7
    def up(t): e.rotation_euler=SPC.face(-100-16*t,16);k=t/D;shotcam(c,(lr(.45,.15,k),lr(-4.0,-3.7,k),.6),(.05,0,.05),t,42,(0,-1,0),.4,0,31)
    return up,D
def N3():  # two thousandths of a second
    world((.10,.12,.16),.3);SL.desk();gd=plain((.62,.42,.13),.2,1);wh=plain((.80,.79,.75),.5);bk=plain((.02,.02,.022),.4);f=disc(.150,TEX+'face.png',(0,-.018,0),(90,0,0),r_:=0,.45) if 0 else disc(.150,TEX+'face.png',(0,-.018,0),(90,0,0));rm=lathe([(.150,0),(.168,.004),(.172,.03),(.160,.05),(0,.05)],gd,n=64);rm.rotation_euler=(rad(-90),0,0);rm.location=(0,-.012,0);H=[par([box(w,.004,l,m,(0,0,l/2-.012),bev=.001)],empty((0,y,0))) for w,l,m,y in((.011,.085,bk,-.022),(.008,.125,bk,-.027),(.004,.135,plain((.7,.05,.03),.4),-.032))];cyl(.009,.009,.012,gd,(0,-.032,0),(90,0,0));e=par([f,rm]+H,empty((0,0,.185),(-7,0,0)));[box(.03,.09,.05,gd,(x,.02,.02),(0,0,0),bev=.01) for x in(-.08,.08)];lb=[pic(.215,.0526,TEX+f'ms{i}.png',(0,-.19,.034),(74,0,0),em=1.4) for i in range(12)];box(.30,.05,.085,bk,(0,-.155,.040),(-16,0,0),bev=.012,seg=4);area((-.7,-.8,.9),(0,0,.15),.4,16,(1,.90,.76));area((.8,-.2,.7),(0,0,.15),.4,10,(.6,.76,1));c=cam((0,-.9,.3),(0,0,.15),34,.9,3);D=3.7
    def up(t):
        for q,v in zip(H,(304,55+.1*t,6*math.floor(t*1.0+20)+0)): q.rotation_euler=(0,rad(v),0)
        n=int(cl((t-.6)/1.4)*11);[setattr(o,'hide_render',i!=n) for i,o in enumerate(lb)];k=t/D;shotcam(c,(lr(.16,.04,k),lr(-.88,-.70,k),.30),(0,-.03,lr(.165,.140,k)),t,36,(0,-.05,.15),.35,0,32)
    return up,D
def chain(*P,n=7):  # balls along a line of (x,y,z,r) points, close enough to merge into a smooth limb
    R=[]
    for p,q in zip(P,P[1:]): R+=[tuple(lr(u,v,i/n) for u,v in zip(p,q)) for i in range(n)]
    return R+[P[-1]]
def trex(s=1):  # a big two-legged hunter; about 4 m high; faces -y
    m,t,b=newmat('rex');v=nd(t,'TexCoord').outputs['Object'];n=fbm(t,v,1.3,8,.65);vo=nd(t,'TexVoronoi');vo.inputs['Scale'].default_value=20;t.links.new(v,vo.inputs['Vector']);t.links.new(mixc(t,ramp(t,n,((.40,(0,0,0)),(.62,(1,1,1)))),(.060,.048,.030),(.17,.13,.075)),b.inputs['Base Color']);b.inputs['Roughness'].default_value=.6;bump(t,b,mth(t,'ADD',mth(t,'MULTIPLY',vo.outputs[0],-.5),mth(t,'MULTIPLY',n,.8)),.6,.02);P=[]
    P.append(LD.meta(chain((0,-1.12,3.42,.34),(0,-.88,3.16,.42),(0,-.45,2.86,.56),(0,.05,2.68,.66),(0,.55,2.62,.68),(0,1.05,2.62,.54),(0,1.6,2.64,.40),(0,2.3,2.70,.27),(0,3.1,2.80,.17),(0,4.1,2.92,.06)),m,.075))
    hd=chain((0,-1.10,3.50,.34),(0,-1.45,3.68,.33),(0,-1.85,3.68,.27),(0,-2.25,3.62,.20))+chain((.15,-1.30,3.62,.25),(.12,-1.80,3.62,.20),(.08,-2.22,3.58,.17))+chain((-.15,-1.30,3.62,.25),(-.12,-1.80,3.62,.20),(-.08,-2.22,3.58,.17))+[(.17,-1.55,3.90,.09),(-.17,-1.55,3.90,.09)];P.append(LD.meta(hd,m,.05));jw=LD.meta(chain((.12,-1.30,3.34,.15),(.10,-1.80,3.24,.11),(.05,-2.20,3.22,.09))+chain((-.12,-1.30,3.34,.15),(-.10,-1.80,3.24,.11),(-.05,-2.20,3.22,.09)),m,.045);th=plain((.70,.64,.50),.35)
    T_=[cyl(.026,.002,.12+.03*(i%2),th,(q*(.245-.10*i/8),-1.62-i*.085,3.42+.012*i),(180,0,0),8) for q in(-1,1) for i in range(8)]+[ball(.042,plain((.60,.33,.03),.08,0,1),(q*.262,-1.56,3.80)) for q in(-1,1)]+[ball(.020,plain((.01,.01,.01),.1),(q*.294,-1.58,3.805),(.6,.5,1.6)) for q in(-1,1)]
    for q in(-1,1):
        d=.30*q;P.append(LD.meta(chain((q*.36,.50,2.50,.46),(q*.44,.28,2.00,.38),(q*.46,.0+d*.5,1.52,.24))+chain((q*.46,.0+d*.5,1.52,.24),(q*.46,.34+d*.6,1.08,.17),(q*.46,.56+d,.70,.12))+chain((q*.46,.56+d,.70,.12),(q*.46,.40+d,.34,.11),(q*.46,.18+d,.13,.13))+chain((q*.46,.18+d,.12,.12),(q*.46,-.24+d,.07,.07))+chain((q*.46,.12+d,.11,.10),(q*.26,-.14+d,.07,.06))+chain((q*.46,.12+d,.11,.10),(q*.66,-.14+d,.07,.06)),m,.05));P.append(LD.meta(chain((q*.36,-.62,2.62,.13),(q*.40,-.86,2.42,.08),(q*.37,-1.04,2.50,.05)),m,.03));P+=[cyl(.034,.004,.15,plain((.03,.03,.03),.4),(q*.46+e*.20,-.30+d+abs(e)*.10,.06),(78,0,0),8) for e in(-1,0,1)]
    P.append(jw);e=par(P+T_,empty());e.scale=(s,s,s);return e,jw,P[1],T_
def jungle(el=6,az=60):
    sky(el,az,.11,.5,.45,2.6,cloudc=(1,.72,.50),dust=2.0,scol=(1,.55,.26),seed=11);gm=lawn((.060,.085,.028),(.025,.040,.013),.4);G_=lambda X,Y:.10*fb(X*.4,Y*.4,4)+np.clip((Y-40)/120,0,1)*22*np.abs(fb(X*.012,Y*.012,5))*1.5;grid(np.linspace(-110,110,200),np.linspace(-12,200,200),G_,gm);grass(34000,lambda g,n:(g.uniform(-6,6,n),g.uniform(-6,12,n)),(.10,.42),.004,(.10,.17,.045),(.035,.065,.018),z=lambda x,y:G_(x,y),bend=1.3);g=np.random.default_rng(3)
    for i,(x,y) in enumerate(((-5.4,6),(6.2,9),(-8.5,14),(9.5,17),(-4.2,21),(13,27))): LD.palm((x,y,0),6.5+g.random()*4,g.uniform(-1,1),i+1,i*50)
    for i in range(12): x=g.uniform(-40,40);tree((x,g.uniform(28,50),0),g.uniform(7,12),i%5,(.045,.085,.025),n=2600,spread=1.3,size=.16)
def O1():
    jungle();e,jw,hd,T_=trex();e.location=(1.0,10,0);e.rotation_euler=(0,0,rad(-58));area((-6,-4,6),(0,9,3),4,600,(1,.72,.45));c=cam((0,-5,1.2),(0,10,2.6),50,14,4);D=2.45
    def up(t): e.location=(1.2-.55*t,10-.32*t,.04*abs(math.sin(t*3)));e.rotation_euler=(rad(1.2*math.sin(t*3)),rad(1.5*math.sin(t*1.5)),rad(-58));jw.rotation_euler=(0,0,0);k=t/D;shotcam(c,(lr(-.8,-.2,k),lr(-1.6,-.6,k),1.25),(.35,10,2.7),t,50,(0,9,3),.9,0,33)
    return up,D
def O2():
    jungle(8,40);e,jw,hd,T_=trex();e.location=(1.55,3.6,0);area((-3.5,-2.0,4.4),(0,1.6,3.5),1.6,260,(1,.80,.58));area((3.5,1.5,4.5),(0,1.6,3.5),1.2,120,(.55,.72,1));c=cam((0,-3,3),(0,1.5,3.5),44,4.6,3.2);D=1.8
    def up(t): g=sm((t-.35)/.4)*(1-sm((t-1.45)/.3));H_=V((0,-1.25,3.42));jw.rotation_euler=(rad(17*g),0,0);jw.location=H_-Matrix.Rotation(rad(17*g),3,'X')@H_;e.rotation_euler=(rad(-2*g),rad(1.5*math.sin(t*2)),rad(-56+7*t));shotcam(c,(-.75+.15*t,-1.9+.15*t,3.0),(-.05,2.4,3.35),t,46,(0,2.4,3.6),1.0+1.5*g,0,34)
    return up,D
def P1():  # so relax
    m,G_=beach(24,-48,palms=1,seed=3);h=make(LEAD);z0=float(G_(np.array(0.),np.array(0.)));st=[fabric(q,500) for q in((.62,.14,.10),(.72,.70,.64))];rope=plain((.55,.45,.30),.9);n=40;V_=[];hx=np.linspace(-1.25,1.25,n)
    def ham(sw): return [(x,y+sw*.6,z0+1.02-.42*(1-(x/1.25)**2)+.18*(y/.38)**2*(1-(abs(x)/1.25)**2)) for y in np.linspace(-.38,.38,13)*1.0 for x in hx]
    F=[(j*n+i,j*n+i+1,(j+1)*n+i+1,(j+1)*n+i) for j in range(12) for i in range(n-1)];o=mesh(ham(0),F,st[0]);o.data.materials.append(st[1]);[setattr(p,'material_index',(p.index//(n-1)//2)%2) for p in o.data.polygons];o.modifiers.new('s','SOLIDIFY').thickness=.008;tk=wood((.24,.17,.11),(.13,.09,.055),2,.9,'Z');[cyl(.13,.10,4.6,tk,(s*1.75,.15,z0+2.1),(0,-s*3,0)) for s in(-1,1)];R_=[tube([(s*1.25,y,z0+1.02),(s*1.5,y*.4+.05,z0+1.20),(s*1.68,.12,z0+1.36)],.008,rope) for s in(-1,1) for y in(-.36,-.18,0,.18,.36)];area((-1.0,-2.4,2.0),(0,0,1),1,30,(1,.92,.80));c=cam((0,-2.8,1.5),(0,0,.9),46,2.8,2.6);D=2.2;ti=plain((.15,.16,.18),.4)
    def up(t):
        m.time=t+4;sw=.05*math.sin(t*1.9);h.reset();h.rot('root',0,0,0);h.spine(22,0,0);h.head(20,0,24);h.look(2,6)
        for sd,s in(('L',1),('R',-1)): q,p=h.fk('upperarm01.'+sd);h.arm(sd,h.eyeh+V((s*.115,.205,-.02)),pole=(s,-.1,.15),fingers=(-s*.8,.35,.3),palm=(0,-1,.2));h.curl(sd,16,10);f=h.H['foot.'+sd];h.leg(sd,(s*.07+(0 if s>0 else .10),f.y-.02,f.z+(.02 if s>0 else .05)),pole=(0,-1,.1),foot=(30,0,s*8))
        h.expr({'smile':1.0,'sleep':.0},eye_closure=.55+.45*sm((t-.6)/.4)*(1-sm((t-1.6)/.3)));R=Matrix.Rotation(rad(-90),3,'X');Q=Matrix.Rotation(rad(90),3,'Z')@R;h.rig.rotation_euler=Q.to_euler();h.rig.location=V((.92,sw*.6,z0+.80));h.apply();o.data.vertices.foreach_set('co',np.array(ham(sw),np.float32).ravel());o.data.update();k=t/D;shotcam(c,(lr(-1.35,-1.15,k),lr(-2.35,-2.1,k),lr(1.85,1.75,k)),(-.52,0,z0+.74),t,46,face_at(h),.6,0,35)
    return up,D
def P2():  # and hold on to something
    sky(34,-62,.16,.45,.50,3.9);R=street_(3,seed=3,blades=24000);h=make(LEAD);X=.0;lp=lamppost((X,.0,0),5.6,0,1);W=windbits(10,(9,4,2),2);c=cam((0,-2.4,1.4),(0,0,1.3),44,2.3,2.4);D=3.95
    def up(t):
        W(t,2.2,(0,2,.3));n=1;h.rig.location=(-.05*n,lr(.60,.235,n),0);h.reset();h.stand();h.spine(lr(0,6,n),0,0);l=sm((t-1.5)/.35)*(1-sm((t-2.3)/.3));q_=sm((t-2.55)/.3);h.head(-2,lr(0,-9,n),lr(0,14,n)-32*l-38*q_);h.look(0,-14*l-10*q_)
        for sd,s in(('L',1),('R',-1)):
            _,p=h.fk('upperarm01.'+sd);a=V((s*.09,-.05,-.50))+p;b=V((-s*.085,-.360,(1.30 if s>0 else 1.10)));h.arm(sd,a.lerp(b,n),pole=(s,.25,-.45),fingers=V((0,-.1,-1)).lerp(V((-s*.95,.05,.05)),n),palm=V((-s,.1,0)).lerp(V((0,1,0)),n));h.curl(sd,lr(14,36,n),12);f=h.H['foot.'+sd];h.leg(sd,(s*lr(.095,.15,n),f.y-.07*n,f.z),pole=(s*.4,-1,0),foot=(0,0,s*18))
        h.expr({'worry':.55*(1-q_)*n,'smile':1.0*q_,'calm':1-n},eye_opened_up=.4*l,eye_closure=blink(t,.9,2.45,3.4));h.apply();k=t/D;shotcam(c,(lr(-1.45,-1.25,k),lr(-1.75,-1.40,k),1.50),(-.03,.12,lr(1.20,1.29,k)),t,48,face_at(h),.7,0,36)
    return up,D
FN=dict(A=A,A2=A2,B1=B1,B2=B2,C=C,D1=D1,D2=D2,E=E,F1=F1,F2=F2,G1=G1,G2=G2,G3=G3,H1=H1,H2=H2,I1=I1,I2=I2,I3=I3,I4=I4,J1=J1,J2=J2,K1=K1,K2=K2,K3=K3,L1=L1,L2=L2,L3=L3,M1=M1,M2=M2,N1=N1,N2=N2,N3=N3,O1=O1,O2=O2,P1=P1,P2=P2)
SPEED=1.0
CUTS=[('A',0,0),('A2',1.92,0),('B1',3.43,0),('B2',5.24,0),('C',7.64,0),('D1',10.9,0),('D2',12.5,0),('E',14.8,0),('F1',18.86,0),('F2',21.08,0),('G1',22.56,0),('G2',24.04,0),('G3',25.48,0),('H1',27.38,0),('H2',29.8,0),('I1',30.93,0),('I2',32.0,0),('I3',32.8,0),('I4',35.64,0),('J1',36.89,0),('J2',39.08,0),('K1',41.9,0),('K2',43.32,0),('K3',45.39,0),('L1',48.0,0),('L2',50.2,0),('L3',51.8,0),('M1',53.47,0),('M2',55.96,0),('N1',58.94,0),('N2',60.92,0),('N3',63.56,0),('O1',67.17,0),('O2',69.56,0),('P1',71.35,0),('P2',73.48,0)]
