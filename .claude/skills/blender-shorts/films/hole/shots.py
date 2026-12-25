# "What if you dug a hole straight through the Earth?"
from ground import *
import ground;ground.ARCH=(.2,.80)
HR=.62  # radius of the hole
def _rim(X,Y): r=np.hypot(X,Y);return .30*np.exp(-((r-1.25)/.36)**2)*(1+.55*fb(X*1.6+4,Y*1.6,4))+.03*fb(X*.7,Y*.7,4)*np.clip(r-1.5,0,1)
def holeground(mat_grass,R=HR,far=45,seed=0,glowc=(1,.30,.06),depth=26,glo=1.5):
    n=180;rs=np.concatenate([np.linspace(R,2.6,46),np.geomspace(2.75,far,40)]);a=np.linspace(0,2*np.pi,n,endpoint=False);RR,A=np.meshgrid(rs,a);w=np.clip(1-(RR-R)/.35,0,1);rr=RR+w*.025*np.sin(A*3+1)+w*.04*pn(np.cos(A)*4+9,np.sin(A)*4);rr[:,0]*=.995;X=rr*np.cos(A);Y=rr*np.sin(A);Z=_rim(X,Y)-.05*w;Z[:,0]-=.55
    v=np.stack([X,Y,Z],-1).reshape(-1,3);m=len(rs);i=np.arange(n*m).reshape(n,m);j=np.roll(i,-1,0);f=np.stack([i[:,:-1],i[:,1:],j[:,1:],j[:,:-1]],-1).reshape(-1,4)
    k,t,b=newmat('mixg');tc=nd(t,'TexCoord').outputs['Object'];ln=nd(t,'VectorMath',operation='LENGTH');t.links.new(tc,ln.inputs[0]);q=fbm(t,tc,2.4,9,.65);e=mth(t,'ADD',ln.outputs['Value'],mth(t,'MULTIPLY',mth(t,'SUBTRACT',q,.5),2.2));s=ramp(t,mth(t,'DIVIDE',e,4),((.46,(0,0,0)),(.53,(1,1,1))));dc=ramp(t,q,((.3,(.055,.033,.02)),(.7,(.15,.092,.052))));gc=ramp(t,fbm(t,tc,.6,8,.7),((.3,mat_grass[1]),(.7,mat_grass[0])));t.links.new(mixc(t,s,dc,gc),b.inputs['Base Color']);b.inputs['Roughness'].default_value=.95;b.inputs['Specular IOR Level'].default_value=.15;vo=nd(t,'TexVoronoi');vo.inputs['Scale'].default_value=16;t.links.new(tc,vo.inputs['Vector']);bump(t,b,mth(t,'ADD',mth(t,'MULTIPLY',q,1.5),mth(t,'MULTIPLY',vo.outputs[0],-.4)),.9,.05)
    G=mesh(v,f,k);shaft(R*1.05,depth,top=-.30,glo=glo,glowc=glowc)
    g=np.random.default_rng(3);cl=dirt((.16,.10,.058),(.06,.036,.021),4)  # loose clods
    for q in range(46): a=g.uniform(0,6.28);r=g.uniform(.95,2.1);x,y=r*math.cos(a),r*math.sin(a);o=puff(cl,q,3,.3);o.location=(x,y,float(_rim(np.array(x),np.array(y)))+.01);s=g.uniform(.015,.065);o.scale=(s*1.2,s,s*.8);o.rotation_euler=(a,r,a)
    return G
def shaft(R,depth,top=0,glo=1.5,glowc=(1,.30,.06),n=96,bore=0):
    zs=np.concatenate([np.linspace(0,3,50),np.linspace(3.1,depth,90)]);a=np.linspace(0,2*np.pi,n,endpoint=False);Z,A=np.meshgrid(zs,a);r=R*(1+.10*fb(np.cos(A)*2+Z*.35,np.sin(A)*2+Z*.9,5)*np.clip(Z*1.5,.15,1)+(.025*np.sin(A*3+1)/R+.04*pn(np.cos(A)*4+9,np.sin(A)*4)/R)*np.exp(-Z*2)+.05*np.exp(-Z*3));v=np.stack([r*np.cos(A),r*np.sin(A),top-Z],-1).reshape(-1,3);m=len(zs);i=np.arange(n*m).reshape(n,m);j=np.roll(i,-1,0);f=np.stack([i[:,:-1],j[:,:-1],j[:,1:],i[:,1:]],-1).reshape(-1,4)
    k,t,b=newmat('sh');tc=nd(t,'TexCoord').outputs['Object'];mp=nd(t,'Mapping');mp.inputs['Scale'].default_value=(1,1,4);t.links.new(tc,mp.inputs[0]);q=fbm(t,mp.outputs[0],1.5,11,.65,.3);x=nd(t,'SeparateXYZ');t.links.new(tc,x.inputs[0]);d=mth(t,'DIVIDE',mth(t,'MULTIPLY',x.outputs[2],-1),depth);c=ramp(t,d,((0,(.11,.066,.038)),(.05,(.15,.085,.045)),(.14,(.16,.12,.09)),(.5,(.10,.085,.08)),(1,(.09,.05,.04))));t.links.new(mixc(t,1,c,ramp(t,q,((.3,(.4,.4,.4)),(.7,(1.4,1.4,1.4)))),'MULTIPLY'),b.inputs['Base Color']);b.inputs['Roughness'].default_value=.95;bump(t,b,q,1,.10)
    if glo: t.links.new(ramp(t,d,((.25,(0,0,0)),(.7,tuple(y*.25 for y in glowc)),(1,glowc))),b.inputs['Emission Color']);b.inputs['Emission Strength'].default_value=glo;o=cyl(R*1.1,R*1.1,.05,glow(glowc,glo*4),(0,0,top-depth),n=48)
    return mesh(v,f,k)
GR=((.085,.135,.032),(.035,.062,.015))
def garden(blades=52000,near=(-3.4,3.4,-4.2,3.4),hour=0):
    sky(34,-62,.16,.45,.50,3.9);holeground(GR)
    def wh(g,n): x=g.uniform(near[0],near[1],n);y=g.uniform(near[2],near[3],n);r=np.hypot(x,y);k=r+.5*fb(x*1.2,y*1.2,3)>1.95;return x[k],y[k]
    grass(blades,wh,(.05,.13),.0022,z=lambda x,y:_rim(x,y));house((.8,8.5,0),0,(.50,.52,.50),11,7,2.9,1);fence((-14,7.4,0),(-4.9,7.4,0));fence((6.5,7.4,0),(14,7.4,0),seed=2);tree((-6.0,9.8,0),7,3,n=9000);tree((9,12,0),9,5,n=9000);tree((-11,16,0),10,8,n=8000)
def shovel():
    w=wood((.34,.20,.10),(.20,.11,.05),1,.45,'Z');s=plain((.30,.31,.32),.38,1);bl=grid(np.linspace(-1,1,17),np.linspace(0,1,17),lambda X,Y:.018*X**2-.02*Y,s);me=bl.data
    for v in me.vertices: x,y,z=v.co;v.co=(x*.105*(1-max(0,y-.55)**2*3.6),z,-y*.29)
    bl.modifiers.new('so','SOLIDIFY').thickness=.003;return par([bl,cyl(.015,.017,.98,w,(0,.0,.47)),cyl(.019,.019,.16,s,(0,0,.03)),cyl(.014,.014,.15,w,(0,0,1.0),(0,90,0)),cyl(.016,.016,.02,s,(-.07,0,1.0),(0,90,0)),cyl(.016,.016,.02,s,(.07,0,1.0),(0,90,0))],empty())
def A():  # digging in the garden
    garden();h=make('guy');h.rig.location=(-.95,.42,.22);h.rig.rotation_euler=(0,0,rad(62));sv=shovel();c=cam((0,-3,1),(0,0,1),40,3,2.8);D=2.4
    dg=dirt((.16,.10,.058),(.06,.036,.021),4);cl=[puff(dg,i,3,.3) for i in range(22)];rn=np.random.default_rng(1);C=[(rn.uniform(-.09,.09),rn.uniform(-.09,.09),rn.uniform(.015,.05),rn.uniform(-.5,.5,3)) for _ in cl]
    def up(t):
        h.reset();k=.5-.5*math.cos(t*2*math.pi/1.6);dn=1-k;M=h.rig.rotation_euler.to_matrix();o=V(h.rig.location);h.loc=V((0,-.02,-.13*dn-.04));h.rot('root',10,0,0);h.spine(12+26*dn,0,6*dn);h.head(4+10*dn,0,0);h.look(6,0)
        for sd,s,y in(('L',1,-.20),('R',-1,.16)): a=h.H['foot.'+sd];h.leg(sd,(s*.16,a.y+y,a.z),pole=(s*.3,-1,0),foot=(0,0,s*14))
        tip=V((.04,-.84-.06*k,-.16+.46*k));top=V((-.13,-.34-.10*k,1.00+.05*k));d=(top-tip).normalized();sv.location=o+M@tip;q=basis(M@d,M@V((0,-1,0)));sv.rotation_mode='QUATERNION';sv.rotation_quaternion=Matrix((q.col[2],q.col[1]*-1,q.col[0])).transposed().to_quaternion()
        hold(h,'R',o+M@(tip+d*1.0)+M@V((-.02,.05,.05)),pole=(-1,.05,.25),fingers=M.inverted()@(M@V((.35,-.75,-.5))),palm=(.2,-.3,-1));hold(h,'L',o+M@(tip+d*(.74+.15*dn))+M@V((.035,.06,.0)),pole=(1,.3,-.3),fingers=(-.25,-.90,.30),palm=(-1,.1,-.1));h.curl('L',62,40);h.curl('R',62,40)
        h.expr({'tired':.25,'smile':.35},mouth_open=.1);h.apply()
        for b,(x,y,s,r) in zip(cl,C): b.location=o+M@(tip+V((x,y*1.0-.02,.02))-d*.12);b.scale=(s,s,s*.8);b.rotation_euler=r*6
        z=t/D;shotcam(c,(1.55-.25*z,-2.75+.2*z,.95),(-.35,.25,.74),t,46,(-.9,.4,1.1),.8,0,1)
    return up,D
def cutearth(lon=-95,cut=(-52,38),sunp=(-3,-4,2.2),pw=5,**k):
    world((0,0,0),0);stars(1300,300,2);e,P=earth(lon=lon,cut=cut,sun=(-.6,-.7,.4),**k);l=bpy.data.lights.new('sun','SUN');l.energy=pw;l.angle=.01;o=link(bpy.data.objects.new('sun',l));o.rotation_euler=(-V(sunp)).to_track_quat('-Z','Y').to_euler();return e
def bore(z0=-1.02,z1=1.02,r=.011,y=-.012):  # the hole through the planet, seen in the cut
    return cyl(r,r,z1-z0,plain((.004,.003,.003),.9),(0,y,(z0+z1)/2),n=20),
def B():
    cutearth();bore();c=cam((0,-4,1),(0,0,0),30,4,8);D=1.1
    def up(t): k=t/D;shotcam(c,(lr(1.2,.9,k),lr(-5.0,-4.1,k),lr(1.35,1.1,k)),(0,0,-.10),t,40,(0,-.5,0),.4,0,2)
    return up,D
def E1():
    cutearth();bore();b=ball(.028,glow((.75,.95,1),14));tr=[ball(.02*(1-i/14),glow((.45,.8,1),7*(1-i/14)**2+.2)) for i in range(14)];c=cam((0,-4,1),(0,0,0),30,4,8);D=2.25
    def z(t): return .98*math.cos(math.pi*cl((t+.25)/2.5))
    def up(t):
        b.location=(0,-.04,z(t))
        for i,o in enumerate(tr): o.location=(0,-.04,z(t-.022*(i+1)))
        k=t/D;shotcam(c,(lr(.55,.9,k),lr(-3.9,-3.6,k),lr(.7,.35,k)),(0,0,lr(.02,-.12,k)),t,42,(0,-.3,0),.4,0,3)
    return up,D

def C1():  # he looks down into it
    garden(30000);h=make('guy');h.rig.location=(0,1.22,.25);c=cam((0,-3,1),(0,0,1),40,3,2.8);D=.7
    def up(t):
        h.reset();h.rot('root',12,0,0);h.spine(26,0,0);h.head(18,0,4);h.look(12,0)
        for sd,s in(('L',1),('R',-1)): a=h.H['foot.'+sd];h.leg(sd,(s*.15,a.y,a.z),pole=(s*.3,-1,0),foot=(0,0,s*12));h.arm(sd,(s*.21,-.32,.62),pole=(s,.6,.1),fingers=(-s*.25,-.35,-1),palm=(0,.9,-.3));h.curl(sd,22,12)
        h.expr({'shock':.45,'worry':.3},eye_closure=blink(t,.3));h.apply();f=face_at(h);k=t/D;shotcam(c,(lr(.35,.28,k),lr(-.55,-.45,k),lr(.34,.40,k)),(0,.62,1.02),t,62,f,.7,0,4)
    return up,D
def C2():  # seen from inside the hole: he jumps
    sky(34,-62,.16,.45,.50,3.9);holeground(GR);h=make('guy');area((0,0,-2.4),(0,0,1),.5,16,(1,.62,.35));c=cam((0,0,-4),(0,0,1),40,3,3.5);D=1.35
    def up(t):
        k=max(0,t-.38);cr=sm(t/.3)*(1-sm((t-.34)/.14));z=.24+.9*k*2.0-4.9*k*k;y=lr(1.12,-.02,sm((t-.3)/.42));h.rig.location=(0,y,z);h.reset();h.loc=V((0,0,-.22*cr));h.spine(24*cr-6*(k>0),0,0);h.head(26*cr+8,0,0);h.rot('root',14*cr,0,0);w=sm(k/.25)
        for sd,s in(('L',1),('R',-1)): f=h.H['foot.'+sd];b=.10*math.sin(t*13+s);h.leg(sd,(s*(.13+.09*w),f.y-(.10+b)*w,f.z+(.30+.12*s*math.sin(t*9))*w),pole=(s*.3,-1,0),foot=(18*w,0,s*10));q,p=h.fk('upperarm01.'+sd);h.arm(sd,(p+V((s*.18,-.12+.3*cr,-.48))).lerp(p+V((s*.42,-.08,.30+b)),w),pole=(s,.5,-.3),fingers=V((0,-.2,-1)).lerp(V((s*.6,-.1,.8)),w),palm=(0,-1,-.1));h.curl(sd,14,8,5)
        h.expr({'shock':.9*w,'worry':.4*(1-w)});h.apply();shotcam(c,(.05,-.12,-4.6),(0,.10,0),t,38,(0,0,.4),.8,3*t,5)
    return up,D
def longshaft(R,L,stretch=1,heat=0,seed=0):
    zs=np.linspace(-L/2,L/2,int(L*2.2));a=np.linspace(0,2*np.pi,72,endpoint=False);Z,A=np.meshgrid(zs,a);r=R*(1+.13*fb(np.cos(A)*1.6+seed,np.sin(A)*1.6+Z*.5/stretch,4)+.05*fb(np.cos(A)*5,np.sin(A)*5+Z*1.5/stretch,3));v=np.stack([r*np.cos(A),r*np.sin(A),Z],-1).reshape(-1,3);m=len(zs);i=np.arange(72*m).reshape(72,m);j=np.roll(i,-1,0);f=np.stack([i[:,:-1],j[:,:-1],j[:,1:],i[:,1:]],-1).reshape(-1,4);k,t,b=newmat('ls');tc=nd(t,'TexCoord').outputs['Object'];mp=nd(t,'Mapping');mp.inputs['Scale'].default_value=(1,1,1.4/stretch);t.links.new(tc,mp.inputs[0]);q=fbm(t,mp.outputs[0],2.0,10,.66,.3)
    t.links.new(ramp(t,q,((.3,(.045,.032,.027)),(.7,(.22,.155,.115)))) if not heat else ramp(t,q,((.3,(.05,.02,.012)),(.7,(.22,.09,.05)))),b.inputs['Base Color']);b.inputs['Roughness'].default_value=.9;bump(t,b,q,1,.16)
    if heat: t.links.new(ramp(t,q,((.50,(0,0,0)),(.60,(.9,.13,.012)),(.74,(1,.50,.12)))),b.inputs['Emission Color']);b.inputs['Emission Strength'].default_value=heat
    return mesh(v,f,k)
def D1():  # falling away from us
    world((.02,.02,.03),1);w=longshaft(1.75,280,4);S=streaks(70,(1.45,1.62),60,(1,.62,.36),3,1,(.004,.010),(1.2,4));h=make('guy');area((.5,-.6,4.0),(0,0,0),1.0,130,(.62,.76,1));area((0,.4,-7),(0,0,0),2.2,420,(1,.45,.15));c=cam((0,0,3.4),(0,0,0),40,3,3);D=2.55;bt=cyl(2.6,2.6,.1,glow((1,.36,.07),5),(0,0,-34));area((0,0,-33),(0,0,0),2.5,5000,(1,.40,.12))
    def up(t):
        v=26*t+9*t*t;w.location.z=-40+v
        for o,z in S: o.location.z=(z+v*1.3)%60-46
        fall(h,t);h.expr({'shock':1.05},mouth_open=.12*math.sin(t*9));h.look(-4,0);h.rig.rotation_mode='XYZ';h.rig.rotation_euler=(rad(-74+7*math.sin(t*2.1)),rad(6*math.sin(t*1.7)),rad(14*t-12));h.rig.location=V((0,0,0))-h.rig.rotation_euler.to_matrix()@V((0,0,1.05))+V((.06*math.sin(t*3),-.05,-.55*t));h.apply();shotcam(c,(.05*math.sin(t*2),-.55,2.9),(0,.08,0),t,48,face_at(h),2.6,8*math.sin(t*1.3),6)
    return up,D
def D2():  # close on his face
    world((.02,.02,.03),1);w=longshaft(1.6,190,9);S=streaks(80,(1.1,1.5),50,(1,.66,.40),4,2,(.004,.012),(2,6));h=make('guy',hi=1);area((-.7,-1.2,1.0),(0,0,0),.6,30,(.80,.88,1));area((.9,.6,-1.1),(0,0,0),.8,60,(1,.42,.14));area((-.9,.9,.2),(0,0,0),.6,22,(.5,.7,1));c=cam((0,-1,0),(0,0,0),30,1,2.4);D=2.1
    def up(t):
        v=60*t;w.location.z=-30+v*.8
        for o,z in S: o.location.z=(z+v*1.4)%50-25
        fall(h,t,.8,1);sh=math.sin(t*41)*.5;h.head(4+2*math.sin(t*6),4*math.sin(t*5)+sh,-6);h.look(3+4*math.sin(t*4),4*math.sin(t*3));h.expr({'shock':1.0},mouth_open=.12+.08*math.sin(t*17),mouth_retraction=.10+.06*math.sin(t*37),eye_opened_up=.2,eye_closure=blink(t,1.1)*.8);h.rig.rotation_euler=(rad(30),rad(8*math.sin(t*2)),0);h.rig.location=(0,0,0);h.apply();f=face_at(h);h.rig.location=-f;shotcam(c,(.16,-.86+.10*t,-.28),(0,0,-.055),t,36,(0,0,0),3.2,6*math.sin(t*2.2),7)
    return up,D
def D3():  # side on, a blur
    world((.02,.02,.03),1);w=longshaft(2.3,170,16,seed=3);S=streaks(120,(1.2,2.1),70,(1,.60,.32),6,4,(.004,.014),(4,11));h=make('guy');area((-1.0,-1.8,1.4),(0,0,0),.8,70,(.75,.85,1));area((.3,.6,-1.7),(0,0,0),.8,90,(1,.42,.14));c=cam((0,-1.8,0),(0,0,0),50,2,2.8);D=1.2
    def up(t):
        v=110*t;w.location.z=-55+v*.9
        for o,z in S: o.location.z=(z+v*1.5)%70-35
        h.reset();sh=.02*math.sin(t*50);h.spine(-6,0,0);h.head(-12,0,10);h.look(0,8)
        for sd,s in(('L',1),('R',-1)): q,p=h.fk('upperarm01.'+sd);h.arm(sd,p+V((s*.13+sh,.10,.50)),pole=(s,.4,.2),fingers=(s*.1,.2,1),palm=(0,-1,0));h.curl(sd,16,8);f=h.H['foot.'+sd];h.leg(sd,(s*.10+sh*.5,f.y+.10,f.z+.05),pole=(0,-1,0),foot=(42,0,s*6))
        h.expr({'shock':.9},mouth_open=.2);h.rig.rotation_euler=(rad(4),rad(8*math.sin(t*3)),rad(28));h.rig.location=(0,0,-1.15+.1*math.sin(t*4));h.apply();shotcam(c,(0,-1.95,-.15),(0,0,.02),t,62,(0,-.1,.4),3.4,5*math.sin(t*3),8)
    return up,D
def E2():  # slowing down, past the glow, on the way up
    world((.03,.015,.01),1);w=longshaft(2.5,60,1.6,heat=1.6,seed=5);h=make('guy');area((0,-.2,-3.4),(0,0,0),1.6,150,(1,.42,.12));area((-.8,-1.2,2.0),(0,0,.4),.8,42,(1,.78,.58));c=cam((0,-1.4,1.8),(0,0,0),50,2,2.6);D=2.2;bt=cyl(2.6,2.6,.1,glow((1,.55,.18),7),(0,0,-16));g=np.random.default_rng(4);E_=[(ball(float(g.uniform(.004,.012)),glow((1,.5,.14),12)),g.uniform(-1.2,1.2),g.uniform(-1.2,1.2),g.uniform(0,5),g.uniform(.6,1.4)) for _ in range(60)]
    def up(t):
        v=14*t-2.6*t*t;w.location.z=8-v
        for o,x,y,z,q in E_: o.location=(x,y,(z-v*.22*q)%5-2.4)
        h.reset();h.spine(-10,3*math.sin(t*2),0);h.head(-16,0,5*math.sin(t*1.5));h.look(-6,0)
        for sd,s in(('L',1),('R',-1)): b=math.sin(t*4+s);q,p=h.fk('upperarm01.'+sd);h.arm(sd,p+V((s*(.33+.03*b),-.20,.30+.06*b)),pole=(s,.5,-.4),fingers=(s*.35,-.3,.9),palm=(0,-1,.2));h.curl(sd,14,8,5);f=h.H['foot.'+sd];h.leg(sd,(s*.14,f.y+.02+.10*b,f.z+.10+.06*b),pole=(s*.2,-1,0),foot=(36,0,s*8))
        h.expr({'shock':.45,'smile':.3},eyebrows_up=.4);h.rig.rotation_euler=(rad(8),rad(5*math.sin(t*1.8)),rad(-14+10*t));h.rig.location=(0,.1,-1.35+.12*math.sin(t*1.2));h.apply();shotcam(c,(.22,-1.75,1.15),(0,0,.0),t,56,face_at(h),1.8,4*math.sin(t*1.6),9)
    return up,D
def sheep(loc,rz=0,seed=0):
    w=puffmat((.62,.59,.52),(.36,.33,.28),sc=9);k=plain((.03,.026,.024),.7);b=puff(w,seed,5,.20);b.scale=(.31,.50,.30);b.location=(0,0,.62);t_=puff(w,seed+1,4,.2);t_.scale=(.14,.14,.12);t_.location=(0,-.44,.93);hd=ball(.11,k,(0,-.56,.84),(.8,1.5,.95));hd.rotation_euler=(rad(28),0,0);nk=puff(w,seed+2,4,.12);nk.scale=(.16,.25,.17);nk.location=(0,-.40,.76);nk.rotation_euler=(rad(-38),0,0);P=[b,t_,nk,hd]+[cyl(.034,.026,.60,k,(x,y,.30),n=12) for x in(-.13,.13) for y in(-.27,.27)]+[ball(.05,k,(s*.12,-.47,.90),(1.5,.5,.6)) for s in(-1,1)]+[ball(.013,plain((.9,.75,.2),.1,0,1),(s*.062,-.655,.875)) for s in(-1,1)];return par(P,empty(loc,(0,0,rz)))
def hillside(blades=60000,sunaz=-50,el=22):
    sky(el,sunaz,.16,.45,.52,4.0,seed=4);g2=((.11,.15,.035),(.045,.075,.018));holeground(g2);hm=lawn((.085,.13,.035),(.045,.075,.02),.12);grid(np.linspace(-260,260,300),np.linspace(26,420,240),lambda X,Y:-3+np.clip((Y-26)/200,0,1)**1.1*(24+22*fb(X*.011+2,Y*.010,5)*2.2)+3*fb(X*.03,Y*.03,3),hm)
    def wh(g,n): x=g.uniform(-3.6,3.6,n);y=g.uniform(-4.2,4,n);r=np.hypot(x,y);k=r+.5*fb(x*1.2,y*1.2,3)>1.95;return x[k],y[k]
    grass(blades,wh,(.06,.16),.0022,(.15,.20,.04),(.05,.085,.018),z=lambda x,y:_rim(x,y));[tree((x,y,0),h_,s,n=6000,leaf=(.05,.10,.03)) for x,y,h_,s in((-11,30,6,11),(13,38,7,12),(4,52,7,13),(-22,46,8,14))]
def F1():
    hillside();h=make('guy');S=[sheep((-1.45,2.9,0),38,0),sheep((1.6,3.6,0),-42,2),sheep((-.5,6.4,0),70,4),sheep((3.0,8,0),-60,1)];dg=dirt((.16,.10,.058),(.06,.036,.021),4);cl=[puff(dg,i,3,.3) for i in range(40)];g=np.random.default_rng(3);C=[(g.uniform(0,6.28),g.uniform(.3,1.6),g.uniform(2.4,4.8),g.uniform(.012,.05),g.uniform(-5,5,3)) for _ in cl];c=cam((0,-4,1),(0,0,1),45,4,3.2);D=2.05
    def up(t):
        z=-1.95+3.9*t-1.75*t*t;h.rig.location=(0,.0,z);h.rig.rotation_euler=(0,rad(6*math.sin(t*3)),rad(-6+16*t));h.reset();u=sm((t-.25)/.5);h.spine(-8*u,0,0);h.head(4-12*u,0,8*math.sin(t*2.4))
        for sd,s in(('L',1),('R',-1)): b=math.sin(t*10+s*1.4);q,p=h.fk('upperarm01.'+sd);h.arm(sd,(p+V((s*.06,-.05,.52))).lerp(p+V((s*.44,-.12,.20+.12*b)),u),pole=(s,.5,.0),fingers=V((0,0,1)).lerp(V((s*.8,-.2,.5)),u),palm=(0,-1,.1));h.curl(sd,14,8,5);f=h.H['foot.'+sd];h.leg(sd,(s*.13,f.y-.10*b*u-.05,f.z+(.16+.08*b)*u),pole=(s*.2,-1,0),foot=(26,0,s*8))
        h.expr({'shock':1-.4*sm((t-1.2)/.5),'grin':.6*sm((t-1.2)/.5)});h.apply();k_=max(0,t-.12)
        for b,(a,v,vz,s_,r) in zip(cl,C): q=k_*1.0;zz=-.1+vz*q-4.9*q*q;b.location=((.2+v*q)*math.cos(a),(.2+v*q)*math.sin(a),max(zz,float(_rim(np.array((.2+v*q)*math.cos(a)),np.array((.2+v*q)*math.sin(a)))) if .2+v*q>HR else -9 if zz<-.4 else zz));b.scale=(s_,s_,s_*.8);b.rotation_euler=r*q
        for i,s_ in enumerate(S): s_.location.z=.10*max(0,math.sin((t-.45-i*.07)*9))*(.45+i*.07<t<.8+i*.07)
        k=t/D;shotcam(c,(lr(-.55,-.35,k),lr(-4.5,-4.2,k),lr(.72,.8,k)),(0,0,lr(1.0,1.18,k)),t,46,(0,0,1.2),1.0,0,10)
    return up,D
def F2():  # the stopwatch
    sky(26,-50,.16,.45,.52,4.0,seed=4);g2=((.11,.15,.035),(.045,.075,.018));floor(14,14,lawn(*g2));grass(26000,lambda g,n:(g.uniform(-.9,.9,n),g.uniform(-.5,1.3,n)),(.03,.09),.0016,(.15,.20,.04),(.05,.085,.018));bk=plain((.02,.021,.024),.45,0,.3);yl=plain((.75,.45,.02),.4);P=[cyl(.085,.085,.03,bk,(0,0,0),(90,0,0),64),cyl(.090,.090,.018,yl,(0,.004,0),(90,0,0),64),cyl(.012,.012,.03,yl,(0,0,.10),n=24),cyl(.010,.010,.025,bk,(.062,0,.078),(0,40,0),24),box(.128,.004,.062,plain((.004,.006,.005),.1,0,1),(0,-.0155,0),bev=.004)]
    scr=[pic(.118,.052,TEX+f'sw{i}.png',(0,-.0182,0),(90,0,0),em=1.5) for i in range(24)];w=par(P+scr,empty((0,0,.105),(-16,0,8)));c=cam((0,-.5,.2),(0,0,.1),30,.5,2.6);D=2.1
    def up(t):
        n=min(23,int(t/1.0*23)) if t<1.0 else 23
        for i,o in enumerate(scr): o.hide_render=i!=n
        k=t/D;shotcam(c,(lr(.10,.05,k),lr(-.62,-.48,k),lr(.17,.15,k)),(0,0,.095),t,33,(0,-.02,.105),.35,lr(3,0,k),11)
    return up,D
def G1():  # pumping the air out
    garden(42000);ch=plain((.55,.56,.58),.35,.9);yl=plain((.62,.34,.02),.4,.0,.4);bk=plain((.02,.02,.022),.6);cyl(.86,.90,.07,ch,(0,0,.18),n=64);cyl(.20,.20,.16,ch,(0,0,.27),n=40);[cyl(.028,.028,.03,bk,(.76*math.cos(a),.76*math.sin(a),.23),n=6) for a in np.linspace(0,6.283,13)[:-1]]
    ho=tube([(0,0,.30),(0,0,.95),(.15,.45,1.30),(.42,1.1,1.25),(.55,1.6,.95)],.105,plain((.10,.10,.105),.5));rb=[]
    pm=empty((1.05,2.0,0),(0,0,-16));P=[box(1.5,.8,.75,yl,(0,0,.66),bev=.05,seg=4),box(1.6,.9,.10,bk,(0,0,.24)),cyl(.27,.27,.06,bk,(-.32,-.42,.66),(90,0,0),48),box(.42,.02,.30,plain((.16,.17,.18),.4,.6),(.40,-.41,.72),bev=.01),cyl(.05,.05,.5,ch,(.5,.15,1.25)),box(.3,.02,.05,glow((.2,1,.3),2),(.40,-.425,.92),bev=.01)]+[box(.42,.012,.02,bk,(.40,-.425,.62+.06*i)) for i in range(5)]
    fan=empty((-.32,-.455,.66));F_=[box(.05,.01,.22,ch,(.11*math.sin(a),0,.11*math.cos(a)),(0,math.degrees(a),0)) for a in np.linspace(0,6.283,7)[:-1]]+[cyl(.045,.045,.03,ch,(0,-.005,0),(90,0,0),24)];par(F_,fan);wh=[cyl(.19,.19,.12,bk,(x,y,.19),(90,0,0),32) for x in(-.55,.55) for y in(-.42,.42)];par(P+wh+[fan],pm);gd=disc(.155,TEX+'vac.png',(0,-.4725,.385),(68,0,0),em=.15);nd_=box(.008,.004,.11,plain((.7,.04,.02),.4),(0,0,.045),bev=.001);ne=par([nd_],empty((0,-.482,.389),(-22,0,0)));ne.rotation_mode='YXZ';cyl(.17,.17,.05,bk,(0,-.445,.375),(68,0,0),48)
    h=make('guy');h.rig.location=(-.86,1.12,.04);h.rig.rotation_euler=(0,0,rad(22));c=cam((0,-4,1),(0,0,1),45,4,3.0);D=3.1
    def up(t):
        j=.006*math.sin(t*70);pm.location=(1.05+j,2.0,.004*math.sin(t*83));fan.rotation_euler=(0,-t*21,0);ne.rotation_euler=(rad(-22),rad(lr(120,-128,sm((t-.4)/2.0))+2*math.sin(t*31)),0);h.reset();h.stand();h.spine(6,0,0);w=sm((t-1.9)/.35);h.head(lr(12,-2,w),0,lr(-16,-14,w));h.look(lr(8,0,w),lr(-6,2,w))
        q,p=h.fk('upperarm01.R');h.arm('R',V((-.27,.02,.93)).lerp(p+V((-.06,-.36,-.10)),w),pole=(-1,.4,-.6),fingers=V((.8,-.45,-.35)).lerp(V((.75,-.65,.05)),w),palm=V((.55,.8,0)).lerp(V((.65,.75,0)),w));h.curl('R',lr(30,74,w),lr(8,-22,w));h.arm('L',(.27,.02,.93),pole=(1,.6,0),fingers=(-.8,-.45,-.35),palm=(-.55,.8,0));h.curl('L',30,14)
        h.expr({'calm':1-w,'smile':.8*w},eye_closure=blink(t,1.1,2.4));h.apply();k=t/D;shotcam(c,(lr(-.45,-.20,k),lr(-3.9,-3.55,k),lr(1.55,1.45,k)),(lr(-.04,.02,k),.55,.86),t,50,(-.7,1.0,1.1),.7,0,12)
    return up,D
def G2():  # stuck in the middle
    world((.03,.015,.01),1);w=longshaft(3.0,40,1.1,heat=1.7,seed=8);h=make('guy');area((0,-.3,-2.6),(0,0,0),1.8,80,(1,.45,.14));area((0,.3,3.2),(0,0,0),1.6,60,(1,.5,.18));area((-.7,-1.5,.6),(0,0,.2),.7,24,(1,.82,.66));c=cam((0,-1.6,.2),(0,0,0),50,2,2.6);D=2.75
    def up(t):
        y=.17*math.sin(t*2.6);h.reset();h.spine(8,4*math.sin(t*1.3),0);h.rot('root',0,0,0);tr=sm((t-.9)/.4);h.head(4,0,lr(24,-24,tr));h.look(2,lr(9,-9,tr))
        for sd,s in(('L',1),('R',-1)): b=math.sin(t*2.1+s);q,p=h.fk('upperarm01.'+sd);h.arm(sd,p+V((s*(.36+.02*b),-.20,-.10+.05*b)),pole=(s*.6,.6,-.6),fingers=(s*.75,-.55,.2),palm=(0,-.35,.95));h.curl(sd,16,8,4);f=h.H['foot.'+sd];h.leg(sd,(s*.17,f.y-.20+.05*b,f.z+.26+.03*b*s),pole=(s*.4,-1,0),foot=(26,0,s*10))
        h.expr({'confused':1.0,'worry':.25},mouth_compression=.25,eye_closure=blink(t,.95,2.1));h.rig.rotation_euler=(rad(6),rad(9*math.sin(t*.9)),rad(8*math.sin(t*.8)));h.rig.location=(0,0,-1.12+y);h.apply();f=face_at(h);shotcam(c,(.12+f.x*.7,-2.1+.12*t,.22),(f.x*.7,0,.05),t,50,f,.8,3*math.sin(t),13)
    return up,D
def clouds(z=-9,seed=0,ext=420,amp=9,c=(.86,.87,.90)):
    m,t,b=newmat('cd');b.inputs['Base Color'].default_value=(*c,1);b.inputs['Roughness'].default_value=1;b.inputs['Specular IOR Level'].default_value=0;v=nd(t,'TexCoord').outputs['Object'];bump(t,b,fbm(t,v,.09,5,.5),.5,2.0)
    def H(X,Y): q=fb(X*.012+seed,Y*.012,6,.55);bl=1-np.abs(pn(X*.06,Y*.06));b2=1-np.abs(pn(X*.15+9,Y*.15));return z+amp*(1.6*q+.62*bl**2+.28*b2**2)-amp*.7
    return grid(np.linspace(-ext,ext,420),np.linspace(-70,ext*2.2,460),H,m)
def H1():
    sky(9,200,.13,.40,.56,5.2,cs=.8,soft=9);clouds(-20);p=plane_();c=cam((30,-40,6),(0,0,0),30,50,20);D=1.75
    def up(t): p.location=(0,-6*t,0);p.rotation_euler=(rad(-1.5),rad(3+math.sin(t)),rad(0));k=t/D;shotcam(c,(lr(-15,-17,k),lr(-52,-58,k),lr(7,6,k)),(-1,lr(-3.5,-11,k),-1.5),t,43,(0,0,0),3,-3,14)
    return up,D
def seat(h,f=-.40): h.rig.location=(0,.10,-.40);h.reset();sit(h,.11,f,.40,-6)
def H2():  # hours and hours
    cabin();world((.55,.68,.9),.5);area((1.6,-.6,1.6),(0,0,1.0),.9,60,(1,.90,.78));area((-1.3,-1.2,1.9),(0,.1,1.0),.8,34,(1,.86,.70));box(.1,9,9,glow((.55,.72,1),1.6),(4,0,1),bev=0);h=make('guy');c=cam((0,-1.3,1.2),(0,0,1),40,1.3,2.0);D=1.45
    def up(t):
        seat(h);h.spine(10,6,0);n=math.sin(t*1.8);h.head(6+2*n,14,-6);h.look(6,-3);rest(h,.17,-.20,.60)
        for s,sd in((1,'L'),(-1,'R')): h.arm(sd,(s*.115,-.17,1.155),pole=(s,.5,-.3),fingers=(-s*.62,-.75,-.22),palm=(0,0,-1));h.curl(sd,18,8)
        y=kf(t,(0,.0),(.35,1),(1.0,1),(1.4,.3));h.expr({'tired':1.0*(1-y),'yawn':y});h.apply();shotcam(c,(-.42,-1.12+.05*t,1.30),(.05,.0,1.02),t,46,face_at(h),.5,1,15)
    return up,D
def I1():  # grabs the edge
    hillside(70000,-50,24);h=make('guy',hi=1);area((.9,-2.2,1.2),(0,0,.5),.8,18,(1,.9,.78));c=cam((0,-2,.5),(0,0,.3),45,2,2.4);D=1.7
    def up(t):
        g=sm((t-.10)/.18);dr=kf(t,(0,.30),(.28,.0),(.42,-.09),(.60,-.05),(1.7,-.10));h.rig.location=(0,-.24,-1.20+dr);h.reset();h.spine(8,0,0);h.head(-13,3*math.sin(t*3),0);h.look(-3,0)
        for sd,s in(('L',1),('R',-1)): q=V((s*.30,-.74,.115));hold(h,sd,(V((s*.36,-.45,.72))).lerp(q,g),pole=(s*1.0,.4,-.35),fingers=V((0,-.4,1)).lerp(V((-s*.12,-1,-.10)),g),palm=V((0,-1,0)).lerp(V((0,-.10,-1)),g));h.curl(sd,lr(6,20,g),8,5);f=h.H['foot.'+sd];h.leg(sd,(s*.12,f.y+.08*math.sin(t*9+s),f.z+.05),foot=(30,0,0))
        h.expr({'shock':.75*(1-sm((t-.5)/.4)),'worry':1.0*sm((t-.5)/.4)},mouth_parling=.6*sm((t-.5)/.4),nose_compression=.4*g,mouth_retraction=.4*g);h.apply();k=t/D;shotcam(c,(lr(.35,.25,k),lr(-2.35,-2.1,k),lr(.66,.62,k)),(0,-.1,.40),t,38,face_at(h),1.2,0,16)
    return up,D
def I2():  # and slips
    h=None;sky(24,-50,.16,.45,.52,4.0,seed=4);holeground(((.11,.15,.035),(.045,.075,.018)),glo=2.4);h=make('guy');area((0,-.3,2.6),(0,0,0),1,60,(.75,.86,1));area((0,.0,-4),(0,0,0),.8,60,(1,.45,.14));c=cam((0,-.4,2.3),(0,0,0),45,2,2.6);D=2.3
    def up(t):
        g=1-sm((t-.40)/.16);k=max(0,t-.45);z=-1.22-4.2*k*k-.4*k;h.rig.rotation_euler=(rad(-14*(1-g)),0,0);h.rig.location=(0,lr(-.24,.04,sm((t-.42)/.3)),z);h.reset();h.spine(6-10*(1-g),0,0);h.head(-34*g-26*(1-g),3*math.sin(t*6),0);h.look(-8,0)
        for sd,s in(('L',1),('R',-1)):
            a=V((s*.29,-.74,.115));q,p=h.fk('upperarm01.'+sd);b=.08*math.sin(t*13+s)
            if g>.5: hold(h,sd,a+V((0,.10*sm(t/.4),0)),pole=(s,.4,-.3),fingers=(-s*.1,-1,-.05),palm=(0,-.1,-1));h.curl(sd,22,10)
            else: h.arm(sd,p+V((s*(.22+b),-.12,.46+b)),pole=(s,.5,-.2),fingers=(s*.2,-.15,1),palm=(0,-1,.2));h.curl(sd,12,6,6)
            f=h.H['foot.'+sd];h.leg(sd,(s*.15,f.y-.06+b,f.z+.10),pole=(s*.2,-1,0),foot=(28,0,0))
        h.expr({'shock':1.0*(1-g)+.3*g,'worry':.8*g},mouth_open=.25*(1-g));h.apply();shotcam(c,(.12,lr(-1.42,-.80,sm((t-.3)/1.0)),lr(1.12,1.55,sm((t-.3)/1.0))),(0,lr(-.18,0,sm((t-.4)/.5)),lr(.30,-1.3,sm((t-.45)/.6))),t,46,face_at(h),1.5,6*t,17)
    return up,D
def J1():  # a scientist with bad news
    world((.30,.34,.42),.12);wall(5,2.8,paint((.09,.13,.14)),(0,1.5,0),0);wd=wood((.20,.10,.05),(.10,.045,.02),1,.35);g=np.random.default_rng(5)
    for z in(.55,1.0,1.45,1.9,2.35): box(4.4,.30,.035,wd,(0,1.33,z),bev=.004);x=-2.1;[None for _ in ()]
    for z in(.57,1.02,1.47,1.92):
        x=-2.1
        while x<2.1:
            w=g.uniform(.025,.06);hh=g.uniform(.22,.36)
            if g.random()<.93: box(w,.20,hh,plain(tuple(float(q) for q in g.choice([(.22,.05,.04),(.05,.10,.16),(.10,.13,.07),(.30,.22,.10),(.06,.05,.05),(.35,.32,.26)])),.6),(x+w/2,1.33,z+hh/2),bev=.003)
            x+=w+.004
    table((0,-.10,0),1.7,.75,.78,wd);e,P=earth((.31,-.10,1.03),.15,lon=-60,tilt=0,clouds=0,sun=(1,0,0),relief=.3);bpy.data.objects.remove(P[-1]);br=plain((.5,.34,.12),.25,1);tube([(.31+.17*math.sin(a),-.10,1.03+.17*math.cos(a)) for a in np.linspace(.2,3.34,24)],.008,br);cyl(.08,.10,.025,br,(.31,-.10,.792));cyl(.012,.012,.07,br,(.31,-.10,.83));area((.9,-1.2,1.2),(.31,-.1,1.03),.4,6,(1,.92,.82))
    h=make('doc');h.rig.location=(-.06,.66,0);area((-1.5,-1.3,2.1),(0,.4,1.3),.9,46,(1,.86,.68));area((1.6,.2,1.9),(0,.5,1.3),.6,22,(.6,.76,1));lamp((-.62,-.05,.78),1.2);c=cam((0,-1.6,1.5),(0,.5,1.3),35,1.6,2.0);D=3.45
    def up(t):
        h.reset();h.stand();sh=math.sin(t*5.2)*sm((t-.7)/.3)*(1-sm((t-2.4)/.4));h.spine(6,0,0);h.head(6,0,9*sh);h.look(0,-5*sh);p=sm((t-2.1)/.4)
        hold(h,'L',V((.20,.30,.86)).lerp(V((.27,.13,1.235)),p),pole=(1,.5,-.4),fingers=V((.1,-1,-.15)).lerp(V((.35,-.85,.12)),p),palm=V((0,0,-1)).lerp(V((-.3,-.2,-.9)),p));h.curl('L',lr(10,34,p),lr(6,20,p),0,[lr(10,4,p),lr(10,46,p),lr(10,52,p),lr(10,56,p)]);hold(h,'R',(-.40,.34,.855),pole=(-1,.5,-.4),fingers=(.1,-1,-.15),palm=(0,0,-1));h.curl('R',10,6)
        tk=max(0,math.sin(t*12))*(t<.6 or t>2.3);h.expr({'worry':.55,'talk':.8*tk},eyebrows_up=.3,eye_closure=blink(t,.5,2.0,3.1));h.apply();k=t/D;shotcam(c,(lr(.20,.12,k),lr(-1.50,-1.28,k),1.48),(lr(.07,.05,k),.45,1.29),t,45,face_at(h),.6,0,18)
    return up,D
def J2():
    cutearth(lon=-60,glowk=.36,pw=1.6);c=cam((0,-3,.5),(0,0,0),30,3,6);D=1.6
    def up(t): k=sm(t/D);shotcam(c,(lr(.45,.22,k),lr(-2.3,-1.15,k),lr(.5,.22,k)),(0,0,0),t,42,(0,-.1,0),.25,0,19)
    return up,D
def J3():
    world((0,0,0),0);stars(500,300,4);o,mp=sunball(1,1.9);H_=halo(1,(1,.33,.05),.75,2.3,face=(0,-1,0));g=np.random.default_rng(3);c=cam((0,-4,0),(0,0,0),40,4,8);D=1.8
    for i in range(0): a=g.uniform(0,6.28);r=g.uniform(.10,.2);w=g.uniform(.12,.22);n=V((math.cos(a),0,math.sin(a)));q=V((-math.sin(a),0,math.cos(a)));tube([n*.97+q*w,n*(1+r*.8)+q*w*.9,n*(1+r*1.3),n*(1+r*.8)-q*w*.9,n*.97-q*w],.009,glow((1,.30,.05),6))
    def up(t): mp.inputs['Location'].default_value=(0,.02*t,.05*t);o.rotation_euler=(0,0,.06*t);k=t/D;shotcam(c,(lr(.2,.0,k),lr(-3.6,-3.1,k),.1),(0,0,0),t,42,(0,-1,0),.3,2*k,20)
    return up,D
def K1():  # what that pressure does
    world((.12,.15,.2),.25);floor(8,8,paint((.13,.13,.13),.8,.6,40));wall(8,4,paint((.10,.115,.12)),(0,2.2,0),0);n,m=128,90;a=np.linspace(0,2*np.pi,n,endpoint=False);zz=np.linspace(0,.88,m);Z,A=np.meshgrid(zz,a);R=.292+.012*np.exp(-((Z-.30)/.018)**2)+.012*np.exp(-((Z-.59)/.018)**2)+.010*np.exp(-((Z-.01)/.012)**2)+.010*np.exp(-((Z-.87)/.012)**2);mt,tt,bb=newmat('drum');v=nd(tt,'TexCoord').outputs['Object'];f_=fbm(tt,v,5,9,.7);tt.links.new(ramp(tt,f_,((.36,(.13,.05,.025)),(.44,(.02,.11,.24)),(.8,(.03,.15,.31)))),bb.inputs['Base Color']);bb.inputs['Roughness'].default_value=.38;bb.inputs['Metallic'].default_value=.35
    def ver(k):  # k 0..1 crushed
        d=k*(.62*np.abs(pn(np.cos(A)*1.7+3,np.sin(A)*1.7+Z*3.2))+.30*np.abs(pn(np.cos(A)*4,np.sin(A)*4+Z*8))+.10);r=np.clip(R*(1-.95*d-.18*k),.02,1);h=Z*(1-.36*k)+k*.03*np.sin(A*3)*Z;return np.stack([r*np.cos(A)*(1+.10*k),r*np.sin(A)*(1-.18*k),h],-1).reshape(-1,3)
    i=np.arange(n*m).reshape(n,m);j=np.roll(i,-1,0);F=np.stack([i[:,:-1],j[:,:-1],j[:,1:],i[:,1:]],-1).reshape(-1,4);top=np.stack([i[:,-1],j[:,-1],np.full(n,n*m),np.full(n,n*m)],-1);V0=np.vstack([ver(0),[[0,0,.86]]]);o=mesh(V0,F,mt);tp=mesh(V0,np.stack([i[:,-1],j[:,-1],np.full(n,n*m)],-1),mt);pl=plain((.24,.25,.26),.35,.9);cyl(.95,1.0,.10,pl,(0,0,-.03),n=64);area((-1.6,-1.5,2.2),(0,0,.4),.7,120,(1,.84,.62));area((1.6,.9,1.6),(0,0,.5),.6,110,(.45,.66,1));area((1.2,-1.8,.6),(0,0,.4),.8,10,(1,.5,.25));du=[];c=cam((0,-2,.8),(0,0,.4),35,2,2.6);D=3.0
    def up(t):
        k=kf(t,(0,0),(.55,.0),(.72,.45),(1.0,.52),(1.45,.55),(1.60,.86),(3.0,1.0));q=np.vstack([ver(k),[[0,0,.86*(1-.45*k)]]]).astype(np.float32)
        for x in(o,tp): x.data.vertices.foreach_set('co',q.ravel());x.data.update()
        s=max(0,1-abs(t-.68)/.14)+max(0,1-abs(t-1.55)/.14)
        for i,p in enumerate(du): a=i*.628;g=max(0,min(1,(t-.60)/.9));p.location=((.32+.55*g)*math.cos(a),(.32+.55*g)*math.sin(a),.07);z=.02+.13*g;p.scale=(z*1.5,z*1.5,z*(1-g)*.9+1e-4);p.hide_render=g<=0 or g>=1
        shotcam(c,(.35-.05*t,-2.0+.10*t,.86),(0,0,.39),t,36,(0,-.25,.45),.7+7*s,0,21)
    return up,D
def K2():  # what you feel now
    garden(26000);h=make('guy',hi=1);h.rig.location=(0,-2.2,0);c=cam((0,-4,1.5),(0,-2.2,1.5),35,1.5,2.0);D=1.45
    def up(t):
        h.reset();h.stand();n=sm((t-.15)/.35);h.spine(2,0,0);h.head(lr(2,10,n)-14*sm((t-.8)/.3),4*n,4);h.look(lr(0,14,n)*(1-sm((t-.8)/.3)),0)
        for sd,s in(('L',1),('R',-1)): q,p=h.fk('upperarm01.'+sd);h.arm(sd,p+V((-s*.03,-.33,-.16)),pole=(s,.6,-.6),fingers=(-s*.05,-.75,.45),palm=(-s*.15,.25,1));h.curl(sd,20,10,3)
        h.expr({'confused':1.0},eyebrows_up=.2,eye_closure=blink(t,.75));h.apply();shotcam(c,(.10,-3.85+.08*t,1.50),(0,-2.2,1.36),t,42,face_at(h),.7,0,22)
    return up,D
def rig_(loc=(0,0,0),H=17,lit=1):  # drilling tower
    st=plain((.40,.09,.05),.5,.3);P=[];b=2.1;tp=.7
    def leg(s,q,z): k=z/H;w=lr(b,tp,k);return (s*w,q*w,z)
    for s in(-1,1):
        for q in(-1,1): P.append(tube([leg(s,q,0),leg(s,q,H/2),leg(s,q,H)],.085,st))
    N=8
    for i in range(N):
        z,y=H*i/N,H*(i+1)/N
        for (s,q),(u,v) in(((-1,-1),(1,-1)),((1,-1),(1,1)),((1,1),(-1,1)),((-1,1),(-1,-1))): P+=[tube([leg(s,q,z),leg(s,q,z),leg(u,v,y)],.032,st),tube([leg(u,v,z),leg(u,v,z),leg(s,q,y)],.032,st),tube([leg(s,q,y),leg(s,q,y),leg(u,v,y)],.036,st)]
    P+=[box(1.7,1.7,.25,st,(0,0,H+.1)),cyl(.09,.09,H,plain((.35,.36,.38),.35,.9),(0,0,H/2),n=16),box(.5,.5,.8,plain((.55,.38,.05),.5),(0,0,H*.52)),box(5.2,4.4,.5,plain((.16,.17,.18),.6),(0,0,.25))]
    if lit:
        for z in(H*.33,H*.66,H): P.append(ball(.13,glow((1,.80,.52),30),(lr(b,tp,z/H)+.1,-lr(b,tp,z/H)-.1,z)))
    return par(P,empty(loc))
def tundra(el=5,seed=0):
    sky(el,155,.13,.45,.46,1.6,cs=.9,cloudc=(.8,.75,.8),seed=2);s=snowm();grid(np.concatenate([np.linspace(-120,-10,40),np.linspace(-9.8,9.8,120),np.linspace(10,120,40)]),np.concatenate([np.linspace(-12,14,150),np.linspace(14.5,260,70)]),lambda X,Y:.16*fb(X*.35,Y*.35,5)+3.5*fb(X*.02+3,Y*.02,4)*np.clip((np.hypot(X,Y)-14)/60,0,1),s);g=np.random.default_rng(seed)
    for i in range(46): x=g.uniform(-60,60);y=g.uniform(24,80);pine((x,y,-.6),g.uniform(5,10),i,snow=.38,n=900)
def flakes(n,seed=1,y=(-3,6)):
    g=np.random.default_rng(seed);m=plain((.95,.96,1),.8);S=[(ball(float(g.uniform(.004,.011)),m),g.uniform(-2.5,2.5),g.uniform(*y),g.uniform(0,4),g.uniform(.6,1.1)) for _ in range(n)]
    def f(t):
        for o,x,yy,z,v in S: o.location=(x+.25*math.sin(t*1.4+z*3)-.5*t,yy,(z-v*t)%4)
    return f
CAST['worker']=dict(male=1,age=42,muscle=.6,weight=.58,height=.55,skin='middleage_caucasian_male',eyes='blue',brow='eyebrow001',outfit='male_worksuit01',shoes='shoes02',st=dict(style='crop',color=(.05,.03,.02),seed=5,scale=.8),d={'head/head-square':.4,'eyes/*-eye-scale-incr':.35,'chin/chin-width-incr':.25})
def L1():  # people really tried it
    tundra();rig_((1.2,9.5,0),15);fl=flakes(150,y=(.7,8));h=make('worker');hardhat(h);h.rig.location=(.02,.13,.02);h.rig.rotation_euler=(0,0,rad(20));p=plain((.33,.10,.05),.45,.4);cyl(.11,.11,1.0,p,(.30,-.42,.5),n=32);cyl(.17,.17,.05,p,(.30,-.42,1.0),n=32);wh=empty((.30,-.42,1.13));par([tube([(.19*math.cos(a),.19*math.sin(a),0) for a in np.linspace(0,6.2832,33)],.016,plain((.60,.05,.03),.4))]+[box(.36,.022,.016,plain((.60,.05,.03),.4),(0,0,0),(0,0,a)) for a in(0,60,120)]+[cyl(.02,.02,.16,p,(0,0,-.06))],wh);area((-1.5,-1.8,2.2),(0,0,1.3),.9,80,(1,.80,.55));area((1.6,.8,1.9),(0,0,1.3),.7,30,(.5,.68,1));c=cam((0,-2.8,1.5),(0,0,1.2),45,2.8,2.2);D=2.8
    def up(t):
        fl(t);a=.55*math.sin(t*2.2);wh.rotation_euler=(0,0,a);h.reset();h.stand();h.spine(13,0,5*math.sin(t*2.2));h.head(8-10*sm((t-1.6)/.4),0,2);h.look(6*(1-sm((t-1.6)/.4)),0)
        for sd,b in(('L',.15),('R',math.pi-.15)): q=V((.30+.19*math.cos(a+b),-.42+.19*math.sin(a+b),1.13));x=1 if sd=='L' else -1;hold(h,sd,q+V((x*.02,.095,.012)),pole=(x,.15,-.25),fingers=(-x*.15,-.95,-.22),palm=(0,-.2,-1));h.curl(sd,54,30)
        h.expr({'calm':1,'angry':.25},eye_closure=blink(t,.8,2.0));h.apply();k=t/D;shotcam(c,(lr(.55,.30,k),lr(-2.75,-2.45,k),1.35),(.04,0,1.18),t,45,face_at(h),.9,0,23)
    return up,D
def L2():
    tundra(4,3);r=rig_((0,16,0),17);ho=house((-8.5,21,0),0,(.30,.31,.33),9,6,3,1,(.6,.62,.66),1.3);fl=flakes(130,2,(-1,9));l=area((3,8,6),(0,16,6),2,900,(1,.72,.42));c=cam((0,-4,1.5),(0,14,7),50,18,9);D=1.35
    def up(t): fl(t);k=t/D;shotcam(c,(lr(-1.2,-.7,k),lr(-6,-5,k),lr(1.5,1.8,k)),(-.4,16,7.0),t,58,(0,16,7),.8,0,24)
    return up,D
def L3():  # the bit
    world((.03,.03,.04),1);rk=rock((.20,.17,.15),(.06,.05,.045),2.2,.3);mt=plain((.42,.42,.44),.32,1);w=shaft(.21,2.4,top=.75,glo=0,n=96);w.data.materials.clear();w.data.materials.append(rk);G=grid(np.linspace(-.3,.3,90),np.linspace(-.3,.3,90),lambda X,Y:-.43+.03*fb(X*9,Y*9,5)-.06*np.exp(-(X*X+Y*Y)/.02),rk);bt=empty((0,0,0));P=[cyl(.075,.075,1.4,mt,(0,0,.86),n=40),cyl(.13,.10,.16,mt,(0,0,.10),n=40)]
    for i in range(3):
        a=i*2.0944;co=empty((.075*math.cos(a),.075*math.sin(a),-.05),(0,0,math.degrees(a)));q=[lathe([(.0,-.13),(.03,-.12),(.06,-.07),(.085,.0),(.08,.04),(0,.05)],mt,n=30)]+[cyl(.013,.002,.03,plain((.72,.6,.32),.25,1),((r+.008)*math.cos(b),(r+.008)*math.sin(b),z),(0,90,math.degrees(b)),10) for r,z,m in((.083,.0,12),(.070,-.045,10),(.05,-.085,7)) for b in np.linspace(0,6.283,m+1)[:-1]];k=empty((0,0,0),(0,-52,0));par(q,k);k.parent=co;co.parent=bt;P.append(box(.05,.07,.16,mt,(.105*math.cos(a),.105*math.sin(a),.02),(0,0,math.degrees(a)),bev=.015));q0=k;co['s']=1
    par(P,bt);g=np.random.default_rng(2);C=[(puff(dirt((.24,.21,.18),(.1,.09,.08),6),i,3,.3),g.uniform(0,6.28),g.uniform(.03,.10),g.uniform(.6,1.9),g.uniform(.004,.013),g.uniform(0,.8)) for i in range(60)];area((-.3,-.5,.55),(0,0,-.1),.22,9,(1,.80,.55));area((.35,-.25,.5),(0,0,-.1),.2,9,(.55,.72,1));w.hide_render=False;c=cam((0,-.9,.3),(0,0,-.1),35,.8,3);D=1.7
    # open the front of the hole so the camera can see in
    bm=bmesh.new();bm.from_mesh(w.data);bmesh.ops.delete(bm,geom=[f for f in bm.faces if f.calc_center_median().y<-.05],context='FACES');bm.to_mesh(w.data);bm.free()
    def up(t):
        bt.rotation_euler=(0,0,-t*9);bt.location=(.002*math.sin(t*90),0,-.21-.02*t+.003*math.sin(t*77))
        for o,a,r,v,s,ph in C: u=(t*1.3+ph)%.8;o.location=((.07+r+u*.10)*math.cos(a+u),(.07+r+u*.10)*math.sin(a+u),-.40+v*u*.75-2.4*u*u*.6);o.scale=(s,s,s*.7);o.rotation_euler=(u*9,a,u*5)
        shotcam(c,(.10,-.80+.05*t,.16),(0,0,-.16),t,40,(0,-.10,-.22),2.2,0,25)
    return up,D
def M1():  # down through the layers
    world((.12,.14,.18),.35);L=60;m,t,b=newmat('strata');tc=nd(t,'TexCoord').outputs['Object'];x=nd(t,'SeparateXYZ');t.links.new(tc,x.inputs[0]);n1=fbm(t,tc,.35,5,.6);n2=fbm(t,tc,3.0,11,.66,.4);d=mth(t,'DIVIDE',mth(t,'ADD',mth(t,'MULTIPLY',x.outputs[2],-1),mth(t,'MULTIPLY',mth(t,'SUBTRACT',n1,.5),2.6)),L)
    c0=[(.62,.64,.68),(.085,.05,.03),(.30,.17,.08),(.42,.33,.21),(.13,.10,.085),(.45,.39,.30),(.22,.10,.07),(.09,.10,.115),(.38,.31,.25),(.12,.085,.08),(.34,.14,.09),(.10,.075,.07),(.30,.24,.20),(.20,.07,.045)];st=[0,.012,.045,.085,.14,.20,.27,.335,.41,.49,.57,.66,.75,.85];col=ramp(t,d,list(zip(st,c0)),'CONSTANT');t.links.new(mixc(t,1,col,ramp(t,n2,((.28,(.35,.35,.35)),(.72,(1.35,1.35,1.35)))),'MULTIPLY'),b.inputs['Base Color']);b.inputs['Roughness'].default_value=.9;bump(t,b,n2,.8,.05)
    for s in(-1,1): grid(np.linspace(.13,7,90),np.linspace(0,L,700),lambda X,Y:.16*fb(X*.8+s*5,Y*.8,6)+.10*np.exp(-(X-.13)/.05),m,(0,0,0),True)  # placed below
    for o,s in zip(list(bpy.data.objects)[-2:],(-1,1)):
        co=np.empty(len(o.data.vertices)*3,np.float32);o.data.vertices.foreach_get('co',co);co=co.reshape(-1,3);co=np.stack([s*co[:,0],-co[:,2],-co[:,1]],1);o.data.vertices.foreach_set('co',co.ravel());o.data.update()
        if s>0: o.data.flip_normals()
    grid(np.linspace(-.3,.3,4),np.linspace(0,1,4),lambda X,Y:0*X,plain((.012,.01,.009),.9)).data.materials;bk=box(.5,.02,L,plain((.012,.01,.009),.9),(0,.32,-L/2),bev=0);pi=plain((.45,.46,.48),.3,1);pp=cyl(.055,.055,L,pi,(0,.10,-L/2),n=24);J_=par([cyl(.075,.075,.22,pi,(0,.10,-i*2.4),n=24) for i in range(int(L/2.4)+3)],empty());k_=area((-2.2,-3,1.2),(0,0,-.6),1.2,230,(1,.86,.66));k2=area((2.4,-2.4,-1.6),(0,0,-1),1,120,(.55,.70,1));k0=k_.location.copy(),k2.location.copy();c=cam((0,-4,0),(0,0,-1),45,4,4);D=3.2
    def up(t):
        z=-1.2-50*sm(t/3.35)**1.0;J_.location.z=-((t*3.5)%2.4);pp.rotation_euler=(0,0,-t*8);k_.location=k0[0]+V((0,0,z));k2.location=k0[1]+V((0,0,z));k2.data.color=(1,.45,.25) if 0 else (.55,.70,1);shotcam(c,(.45,-3.9,z+.5),(0,0,z-.25),t,46,(0,0,z),.6,0,26)
    return up,D
def M2():  # how hot it is down there
    world((.10,.12,.16),.3);bk=plain((.03,.03,.033),.45);br=plain((.55,.40,.16),.28,1);box(6,.3,4,rock((.17,.12,.10),(.05,.035,.03),1.2),(0,1.2,0),bev=0);g=pic(.34,.34,TEX+'gauge.png',(0,0,0),(90,0,0),em=.10,r=.4);R_=lathe([(.150,0),(.185,-.004),(.19,.02),(.175,.05),(0,.055)],br,n=64);R_.rotation_euler=(rad(-90),0,0);R_.location=(0,-.004,0);me=g.data;bm=bmesh.new();bmesh.ops.create_circle(bm,cap_ends=True,radius=.165,segments=64);uv=bm.loops.layers.uv.new()
    for f in bm.faces:
        for l in f.loops: l[uv].uv=(l.vert.co.x/.34+.5,l.vert.co.y/.34+.5)
    bm.to_mesh(me);bm.free();g.location.y=-.006;ne=par([box(.007,.003,.13,plain((.65,.03,.02),.4),(0,0,.05),bev=.001),cyl(.012,.012,.008,bk,(0,-.002,0),(90,0,0),24)],empty((0,-.014,0)));pi=plain((.28,.20,.16),.42,.9);cyl(.10,.10,2.4,pi,(0,.20,0),(0,90,0),40);cyl(.13,.13,.10,pi,(-.42,.20,0),(0,90,0),40);cyl(.13,.13,.10,pi,(.42,.20,0),(0,90,0),40);cyl(.03,.03,.14,br,(0,.10,0),(90,0,0),24);[cyl(.014,.014,.13,bk,(sx*.42,.20+.112*math.cos(a),.112*math.sin(a)),(0,90,0),6) for sx in(-1,1) for a in np.linspace(0,6.283,9)[:-1]]
    pm_=puffmat((.75,.76,.78),(.5,.51,.53),edge=.93);S=[(puff(pm_,i,4,.25),(i*.37)%1.0,((i*.61)%1-.5)*.5) for i in range(0)];area((-.9,-1.1,.9),(0,0,0),.5,20,(1,.84,.62));area((1.0,-.2,.6),(0,0,0),.4,14,(.55,.72,1));area((.2,.6,-.9),(0,.4,0),.5,14,(1,.35,.10));c=cam((0,-1,0),(0,0,0),30,1,2.8);D=3.5
    def up(t):
        a=lr(-128,-128+256*356/400,kf(t,(0,0),(.25,.1),(1.9,1.02),(2.2,.99),(3.6,1.0)))+.6*math.sin(t*23);ne.rotation_euler=(0,rad(a),0)
        for o,ph,x in S: u=(t*.45+ph)%1;s=.03+.15*u;o.location=(x+.05*math.sin(ph*20+t),.30,.12+.75*u);o.scale=(s,s,s*(1-.2*u));o.hide_render=u>.96;o.rotation_euler=(ph*7,t*.5+ph,0)
        k=t/D;shotcam(c,(lr(.20,.06,k),lr(-1.10,-.74,k),lr(.10,.03,k)),(0,0,lr(-.03,-.02,k)),t,38,(0,0,0),.4,lr(-3,0,k),27)
    return up,D
def N1():  # nine inches
    cm,t,b=newmat('conc');v=nd(t,'TexCoord').outputs['Object'];f=fbm(t,v,3,10,.7);t.links.new(ramp(t,f,((.3,(.12,.115,.105)),(.7,(.27,.26,.24)))),b.inputs['Base Color']);b.inputs['Roughness'].default_value=.9;bump(t,b,f,.7,.03);sky(38,-120,.15,.45,.5,4.5);R=.1143;n=96;a=np.linspace(0,2*np.pi,n,endpoint=False);rs=np.concatenate([[R,R+.001],np.geomspace(R+.01,3,30)]);RR,A=np.meshgrid(rs,a);X=RR*np.cos(A);Y=RR*np.sin(A);Z=.006*fb(X*6,Y*6,4);Z[:,0]=-.2;i=np.arange(n*len(rs)).reshape(n,-1);j=np.roll(i,-1,0);mesh(np.stack([X,Y,Z],-1).reshape(-1,3),np.stack([i[:,:-1],i[:,1:],j[:,1:],j[:,:-1]],-1).reshape(-1,4),cm);st=plain((.26,.12,.07),.6,.7);tube([((R+.005)*math.cos(q),(R+.005)*math.sin(q),.010) for q in np.linspace(0,6.2832,49)],.012,st);cyl(R,R,.01,plain((.002,.002,.002),1),(0,0,-1.3));cyl(R+.006,R+.006,1.3,plain((.05,.04,.035),.9),(0,0,-.70),n=96,caps=False);cv=par([cyl(.15,.15,.03,st,(0,0,.015),n=48)]+[cyl(.012,.012,.02,st,(.125*math.cos(q),.125*math.sin(q),.035),n=6) for q in np.linspace(0,6.283,13)[:-1]],empty((.33,.20,.012)))
    yl=plain((.7,.5,.03),.4);tp=pic(.40,.036,TEX+'tape.png',(.0,-.0,.0245),(0,0,0),r=.35);tp.location=(.0857,0,.0245);bx=box(.075,.04,.075,yl,(.32,0,.040),bev=.012,seg=4)
    h=make('worker',st=None);h.rig.location=(-.02,.62,0);grass(2500,lambda g,n:(g.uniform(-1.4,1.4,n),g.uniform(.9,2.2,n)),(.03,.10),.0018);c=cam((0,-.3,1.2),(0,0,0),40,1,3);D=1.95
    def up(t): h.reset();h.stand();h.spine(20,0,0);h.apply();s=sm(t/.7);tp.scale=(1,1,1);k=t/D;shotcam(c,(lr(.10,.05,k),lr(-.52,-.40,k),lr(1.02,.86,k)),(.035,.06,0),t,40,(0,0,.02),.7,lr(-4,0,k),28)
    return up,D
def N2():
    sky(38,-120,.15,.45,.5,4.5);floor(20,20,rock((.22,.21,.19),(.12,.11,.10),1));[pine((x,y,0),7+i%3,i,n=1500) for i,(x,y) in enumerate(((-5,12),(-1.5,15),(3,13),(6.5,14),(-9,14)))];h=make('worker',hi=1);hardhat(h);h.rig.location=(0,.3,0);area((-.9,-1.0,1.0),(0,.2,1.5),.6,10,(1,.9,.8));c=cam((0,-.6,.5),(0,.2,1.5),45,1.3,2.4);D=1.55
    def up(t):
        h.reset();h.stand();h.spine(17,0,0);n=sm((t-.65)/.3);h.head(lr(20,9,n),6*math.sin(t*1.5),lr(0,5,n));h.look(lr(14,2,n),0)
        g=sm((t-.5)/.4);f=h.fk('head');q,p=h.fk('upperarm01.R');h.arm('R',(p+V((-.08,-.05,-.45))).lerp(p+V((.05,-.30,.15)),0),pole=(-1,.5,-.5),fingers=(0,-.2,-1),palm=(1,.1,0));h.curl('R',18,10);h.expr({'confused':1.0,'worry':.2},eye_closure=blink(t,.55));h.apply();shotcam(c,(.12,-.62,.98+.05*t),(0,.16,1.47),t,44,face_at(h),.7,0,29)
    return up,D
def O1():
    garden(42000);h=make('guy');h.rig.location=(-.92,.95,.12);h.rig.rotation_euler=(0,0,rad(26));sv=shovel();sv.location=(-1.40,.62,.36);sv.rotation_euler=(0,rad(-7),rad(20));c=cam((0,-3,1.2),(0,0,1),42,3,2.6);D=1.5
    def up(t):
        h.reset();h.stand();n=sm((t-.35)/.3);h.spine(lr(14,-3,n),0,0);h.head(lr(18,-4,n),0,lr(-6,-8,n));h.look(lr(10,0,n),0)
        for sd,s in(('L',1),('R',-1)): h.arm(sd,(s*.225,.015,.95),pole=(s*1.0,.55,.0),fingers=(-s*.75,-.55,-.35),palm=(-s*.6,.8,0));h.curl(sd,30,14)
        h.expr({'smile':1.0*n,'calm':1-n},eyebrows_up=.4*n,eye_closure=blink(t,.4));h.apply();shotcam(c,(lr(.35,.2,t/D),-2.75+.12*t,1.10),(-.66,.55,1.0),t,40,face_at(h),.7,0,30)
    return up,D
def O2():  # the scratch
    cutearth(lon=20,cut=(-50,40));b=cyl(.0035,.0035,.0045,glow((.65,.95,1),40),(0,-.012,.9985),n=16);r=tube([(.042*math.cos(a),-.10,1.0+.042*math.sin(a)) for a in np.linspace(0,6.2832,33)],.0022,glow((.7,.95,1),9));r.visible_shadow=False;c=cam((0,-1,1.2),(0,0,1),35,1,10);D=2.95
    def up(t):
        k=sm((t-.35)/2.2);s=lr(.45,1.7,k);r.scale=(1,1,1)
        shotcam(c,(lr(.06,.85,k),lr(-.50,-4.3,k),lr(1.12,1.25,k)),(0,0,lr(.985,-.05,k)),t,38,(0,-.05,1),.15,0,31)
    return up,D
def P1():  # airport
    world((.55,.68,.85),.4);sky(28,-70,.17,.45,.5,4.5);fl=plain((.30,.30,.30),.12,0,.5);box(16,9,.05,fl,(0,-1.5,-.025),bev=0);fr=plain((.10,.105,.11),.4,.5);[box(.09,.12,4.2,fr,(x,2.6,2.1)) for x in(-4.8,-2.9,-1.0,.9,2.8,4.7)];box(12,.12,.12,fr,(0,2.6,3.1));box(12,.16,.25,fr,(0,2.6,.12));box(16,9,.1,plain((.45,.45,.45),.6),(0,-1.5,4.2));box(240,200,.1,asphalt(),(0,104,-2.6),bev=0);p=plane_();p.location=(3.0,30,1.0);p.rotation_euler=(0,0,rad(-62));grid(np.linspace(-300,300,90),np.linspace(200,420,30),lambda X,Y:-3+6*np.abs(fb(X*.012,Y*.012,4))*np.clip((Y-200)/80,0,1),lawn((.07,.10,.04),(.035,.055,.02),.1))
    for x,l in((-6.2,2.2),(5.6,2.2),(0,1)): pass
    for x in(-6.0,6.0,): cyl(.18,.18,2.4,plain((.4,.4,.42),.3,.8),(3+x*.0,30,-1.4),n=16)
    h=make('guy');h.rig.location=(-.25,.3,0);h.rig.rotation_euler=(0,0,rad(152));cs=par([box(.38,.24,.56,plain((.42,.06,.04),.35,0,.4),(0,0,.36),bev=.05,seg=4)]+[box(.02,.245,.5,plain((.30,.04,.03),.4),(x,0,.36)) for x in(-.1,0,.1)]+[cyl(.011,.011,.46,plain((.6,.6,.62),.25,1),(x,.06,.82),n=12) for x in(-.07,.07)]+[box(.20,.035,.035,plain((.03,.03,.03),.5),(0,.06,1.05),bev=.014)]+[cyl(.03,.03,.03,plain((.03,.03,.03),.5),(x,y,.035),(0,90,0),16) for x in(-.14,.14) for y in(-.08,.08)],empty((.33,.36,0),(0,0,60)));area((-2.4,-2.6,3.4),(0,.3,1.2),1.6,130,(1,.92,.82));c=cam((0,-3,1.4),(0,.5,1.2),45,3,2.8);D=2.05
    def up(t):
        h.reset();h.stand();n=sm((t-.7)/.45);h.spine(0,0,14*n);h.head(-2,0,44*n);h.look(0,12*n);hold(h,'L',V((.31,.40,1.115)),pole=(1,.6,-.3),fingers=(.0,-.55,-.8),palm=(0,-.6,-.6)) if 0 else None
        h.expr({'smile':1.0*n},eye_closure=blink(t,.75));h.apply();k=t/D;shotcam(c,(lr(.55,.40,k),lr(-2.9,-2.65,k),1.42),(.12,.6,1.24),t,46,face_at(h),.7,0,32)
    return up,D
def P2():  # comfortable
    cabin();world((.55,.68,.9),.5);area((1.6,-.7,1.7),(0,0,1.0),.9,190,(1,.82,.60));area((-1.3,-1.2,1.9),(0,.1,1.0),.8,46,(1,.88,.74));box(.1,9,9,glow((.60,.76,1),2.0),(4,0,1),bev=0);h=make('guy');mg=cyl(.032,.038,.095,plain((.75,.75,.73),.35),n=32);jc=cyl(.034,.034,.004,plain((.75,.28,.02),.15),n=32);c=cam((0,-1.3,1.2),(0,0,1),40,1.3,2.0);D=3.35
    def up(t):
        seat(h);h.spine(-2,0,0);n=sm((t-1.3)/.45);h.head(lr(0,-2,n),lr(0,4,n),lr(34,-8,n));h.look(0,lr(12,-2,n));h.arm('L',(.20,-.18,1.06),pole=(1,.6,-.4),fingers=(-.1,-1,-.05),palm=(0,0,-1));h.curl('L',20,10);rs=.04*math.sin(t*1.2);p=V((-.17,-.30,.93+.05*n+rs*.3));mg.location=p;jc.location=p+V((0,0,.030));hold(h,'R',p+V((-.062,.082,-.012)),pole=(-1,.5,-.6),fingers=(.30,-.95,.05),palm=(.95,.30,0));h.curl('R',40,8)
        h.expr({'smile':lr(.5,1.1,n)},eye_closure=blink(t,1.2,2.6));h.apply();k=t/D;shotcam(c,(lr(-.40,-.30,k),lr(-1.30,-1.08,k),1.28),(.05,0,1.04),t,46,face_at(h),.5,0,33)
    return up,D
FN=dict(A=A,B=B,C1=C1,C2=C2,D1=D1,D2=D2,D3=D3,E1=E1,E2=E2,F1=F1,F2=F2,G1=G1,G2=G2,H1=H1,H2=H2,I1=I1,I2=I2,J1=J1,J2=J2,J3=J3,K1=K1,K2=K2,L1=L1,L2=L2,L3=L3,M1=M1,M2=M2,N1=N1,N2=N2,O1=O1,O2=O2,P1=P1,P2=P2)
SPEED=1.0
HI={'D1','D2','E1','E2','F1'}   # begun at the higher setting: keep each shot the same all through
CUTS=[('A',0,0),('B',2.05,0),('C1',3.1,0),('C2',3.75,0),('D1',5.05,0),('D2',7.55,0),('D3',9.6,0),('E1',10.8,0),('E2',13.0,0),('F1',15.18,0),('F2',17.2,0),('G1',19.25,0),('G2',22.38,0),('H1',25.08,0),('H2',26.78,0),('I1',28.2,0),('I2',29.9,0),('J1',32.2,0),('J2',35.62,0),('J3',37.18,0),('K1',38.95,0),('K2',41.9,0),('L1',43.3,0),('L2',46.05,0),('L3',47.4,0),('M1',49.0,0),('M2',52.14,0),('N1',55.7,0),('N2',57.65,0),('O1',59.16,0),('O2',60.62,0),('P1',63.52,0),('P2',65.56,0)]
