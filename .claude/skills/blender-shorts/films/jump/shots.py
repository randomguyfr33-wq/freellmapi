# What if everyone on Earth jumped at the same time?
from crowd import *
from town import *
from shop import *
import space as SP_, land as LD, nature as N_, bugs as BG
from scipy.ndimage import gaussian_filter
def field(el=40,az=-142,far=1):  # big open meadow
    sky(el,az,sun=3.6,clouds=.5);g=LD.ground((.060,.105,.028),(.105,.135,.042),1.2,.02,.95);box(3000,3000,.1,g,(0,0,-.05),bev=0)
    if far: treeline(170,-240,240,11,1);treeline(230,-300,300,16,3)
def hero(n,x,y,rz=0,**k): h=make(n,**k);h.rig.location=(x,y,0);h.rig.rotation_euler=(0,0,rad(rz));return h
def pose_jump(h,t,t0,up=.32,ready=.30):  # a smooth real jump for the people in front
    v=math.sqrt(2*G_AIR*up);T=2*v/G_AIR;a=t-t0;h.reset();h.stand();base=h.rig.location.z
    if a<-ready-.25 or a>T+.45: return 0
    if a<0: k=sm((a+ready+.10)/ready) if a<-.10 else 1-sm((a+.10)/.12);z=0;ar=lr(-1,-.5,k);f=-.8*k
    elif a<T: k=-.05;z=v*a-G_AIR*a*a/2;ar=1;f=.15
    else: k=.75*math.exp(-((a-T-.12)/.14)**2);z=0;ar=lr(1,-1,sm((a-T)/.35));f=.2
    q=sm((a+.06)/.12);tk=math.sin(math.pi*cl(a/T)) if 0<a<T else 0;h.loc=V((0,.10*k,-.24*k+z))
    for sd,s in(('L',1),('R',-1)): w=h.H['foot.'+sd];h.leg(sd,(s*.10,w.y+.12*tk,w.z+z+.10*tk),foot=(30*tk,0,s*9))
    h.spine(26*max(0,k)-6*tk,0,0);h.head(-14*max(0,k)-6*tk,0,0)
    if a>-ready-.1: arms(h,lr(-1,ar,q) if a<T else ar,lr(-.8*max(0,k),f,q) if a<T else f,.28)
    return z
# ---- everyone
def A1():
    field();P=packed(-9,9,.6,34,.62,1);C=Crowd(P,np.random.default_rng(2).normal(0,.16,len(P)),7,(p_stand,p_wait));w=(np.random.default_rng(3).random(len(P))<.45).astype(int);H=[hero('guy',.02,-.25,2),hero('woman',-.62,-.05,8),hero('friend',.66,.02,-8)];area((-2.6,-4.6,3.2),(0,0,1.4),1.6,150,(1,.93,.84));c=cam((0,-1,1.4),(0,.3,1.1),40,1.5,3.2);D=2.25;C(w)
    def up(t):
        for i,h in enumerate(H): h.reset();h.stand();h.spine(0,1.5*math.sin(t*2+i),0);h.head(-2+2*math.sin(t*1.6+i),0,(10,16,-14)[i]*math.sin(t*1.8+i*1.7));h.look(0,(0,6,-6)[i]);h.expr({'smile':.8},eye_closure=blink(t,.5+.4*i));h.apply()
        u=sm(t/D);shotcam(c,(lr(-.10,.10,u),lr(-1.7,-4.4,u),lr(1.62,3.3,u)),(.0,lr(1,6,u),lr(1.50,1.0,u)),t,lr(46,52,u),(0,-.2,1.5),1.0,lr(-1.5,1,u),131)
    return up,D
def A2():
    field();P=packed(-13,13,-4,46,.70,1);n=len(P);r=np.random.default_rng(2);C=Crowd(P,r.normal(0,.2,n),7);dl=r.normal(0,.045,n);up_=r.uniform(.26,.44,n);c=cam((0,-1,1.4),(0,.3,1.1),40,3,7);D=2.05
    def up(t): p,z=jump(t,.62+dl,up_);C(p,z);u=t/D;shotcam(c,(lr(-1.2,.6,u),lr(-9.2,-8.6,u),lr(2.7,2.3,u)),(0,6,lr(1.2,1.6,u)),t,50,(0,-3.5,1.2),1.2+2.5*math.exp(-abs(t-1.18)*7),lr(-2,1.5,u),132)
    return up,D
def B1():  # knock the planet out of its orbit?
    s=V((-1,-.15,.12)).normalized();SP_.stars(1.4,SP_.galaxy(20,25,50));e=SP_.earth(1,(0,0,0),s,seg=256);SP_.sunlight(s,4.8);c=cam((0,-1,1.4),(0,.3,1.1),40,3,22);S=SP_.sun_ball(2.6,(-13,16,1.2),2.2);SP_.glare(9,(-13,15.6,1.2),(1,.66,.32),1.4,.24,2.4);N=140;m=glow((.35,.65,1),3.2);O=[]
    R=V((-13,16,0));rr=R.length;a0=math.atan2(-R.y,-R.x);tube([(R.x+rr*math.cos(a0+q),R.y+rr*math.sin(a0+q),1.2*(1-math.cos(q))*.5) for q in np.linspace(-1.5,1.5,N)],.022,m);D=2.6
    def up(t): k=sm((t-.75)/.25);d=k*(.9*(1-math.exp(-max(0,t-.8)*2.2)))+.05*math.sin(t*30)*math.exp(-abs(t-.9)*7);e.location=(d*.50,-d*.5,d*.60);e.rotation_euler=SP_.face(-70+24*t+30*d,15,12*d);u=t/D;shotcam(c,(lr(1.6,.4,u),lr(-6.4,-7.4,u),lr(1.5,1.9,u)),(lr(-.25,.0,u),0,.10),t,42,None,.4+3*math.exp(-abs(t-.85)*5),lr(-5,3,u),133)
    return up,D
# ---- one place
@once
def states():  # outlines of the states (public domain census data), one unit = 1000 km
    d=json.load(open(os.path.join(os.path.dirname(MY.rstrip('/')),'data/usatlas/package/states-albers-10m.json')));k,b=d['transform']['scale'],d['transform']['translate'];A=[np.cumsum(np.array(a),0)*k+b for a in d['arcs']];S={}
    for g in d['objects']['states']['geometries']:
        L=[]
        for p in (g['arcs'] if g['type']=='MultiPolygon' else [g['arcs']]):
            q=np.concatenate([(A[i] if i>=0 else A[~i][::-1])[:-1] for i in p[0]]);L.append(np.stack([(q[:,0]-487)*.0048,-(q[:,1]-305)*.0048],-1))
        S[g['properties']['name']]=L
    return S
def slab(L,h,mat,side,z=0,shrink=.0,ctr=None):  # raised piece from outlines
    cu=bpy.data.curves.new('st','CURVE');cu.dimensions='2D';cu.fill_mode='BOTH';cu.extrude=h/2;cu.bevel_depth=min(.004,h*.2);cu.offset=-shrink
    for q in L:
        s=cu.splines.new('POLY');s.points.add(len(q)-1);s.use_cyclic_u=True
        for p,(x,y) in zip(s.points,q): p.co=(x-(ctr[0] if ctr is not None else 0),y-(ctr[1] if ctr is not None else 0),0,1)
    o=obj(cu,mat);o.location=((ctr[0] if ctr is not None else 0),(ctr[1] if ctr is not None else 0),z+h/2);return o
def usmap():
    world((.45,.52,.62),.25);box(14,10,.05,plain((.025,.075,.12),.22,0,.3),(0,0,-.03),bev=0);S=states();P=[(.50,.36,.20),(.24,.36,.25),(.58,.47,.24),(.27,.31,.42)];M=[plain(c,.7) for c in P]
    for i,(n,L) in enumerate(sorted(S.items())):
        if n in('Alaska','Hawaii','Rhode Island'): continue
        slab(L,.030,M[(i*7)%4],None,0,.0022)
    ri=S['Rhode Island'];a=np.concatenate(ri);ct=a.mean(0);R=slab(ri,.030,plain((.72,.05,.035),.45,0,.3),None,0,.0008,ct);area((-2.6,-3.0,3.6),(1.5,.4,0),1.0,230,(1,.92,.80));area((3.6,1.6,2.4),(1.7,.5,0),.8,150,(.62,.78,1));return R,ct
def C1():  # planes from everywhere
    sky(17,-118,sun=2.7,clouds=0);N_.cloudsea(-40,14000,30,5,(.72,.82,.95),(300,2600),760,.05,3.0);J_=N_.jet();N_.merge(J_) if False else None;K=[q for q in bpy.data.objects if q.parent==J_];bpy.context.view_layer.update();E_=[J_];r=np.random.default_rng(4)
    for i in range(11):
        e=empty();E_.append(e)
        for q in K: n=link(bpy.data.objects.new('j',q.data));n.matrix_local=q.matrix_local;n.parent=e;[n.modifiers.new(m.name,m.type) for m in []]
    X=[(0,0,0)]+[(r.uniform(-150,150),60+i*38,r.uniform(-14,34)) for i in range(11)];c=cam((0,-1,1.4),(0,.3,1.1),40,10,22);c.data.clip_end=6000;D=1.7
    def up(t):
        for i,(e,(x,y,z)) in enumerate(zip(E_,X)): tx=(260-x)*.10;e.location=(x*(1-.10*t)+34*t+(-8 if i==0 else 0),y-(-46*t),z+.4*math.sin(t*2+i));e.rotation_euler=(rad(-1),rad(3*math.sin(i)),rad(180-14+x*.05))
        u=t/D;shotcam(c,(lr(-26,-14,u),lr(-58,-28,u),lr(17,13,u)),(lr(8,20,u),40+46*t,2),t,46,(0,0,0),1.5,lr(4,-3,u),134)
    return up,D
def C2():  # and on foot
    field(38,-138);r=np.random.default_rng(5);n=520;P=np.stack([r.uniform(-7,7,n),r.uniform(-3,58,n),np.zeros(n)],-1)
    for _ in range(12):  # keep a little distance
        d=P[:,None,:2]-P[None,:,:2];q=np.hypot(d[...,0],d[...,1])+1e-6;f=np.where(q<.85,(.85-q)/q*.5,0);P[:,:2]+=(d*f[...,None]).sum(1)
    C=Crowd(P,r.normal(0,.10,n),8,WALK);ph=r.random(n);sp=r.normal(1.35,.10,n);c=cam((0,-1,1.4),(0,.3,1.1),40,3,5);D=1.8
    def up(t): Q=P.copy();Q[:,1]-=sp*t;u_=(ph+t*sp/1.10);C((u_*6).astype(int)%6,0,Q);u=t/D;shotcam(c,(lr(.8,.3,u),-9.6,lr(1.5,2.3,u)),(0,0,lr(1.25,1.0,u)),t,46,(0,-4,1.3),1.4,lr(2,-1,u),135)
    return up,D
def C3():  # one pin on the globe
    s=V((-.6,-.72,.38)).normalized();SP_.stars(1.1,SP_.galaxy(-20,35,55));e=SP_.earth(1,(0,0,0),s);SP_.sunlight(s,4.8);T=V((-71.5,41.6)) if False else (-71.5,41.6);m=glow((1,.62,.20),5);r=np.random.default_rng(3)
    def ll(lo,la,R=1.0): return V((math.cos(rad(la))*math.cos(rad(lo)),math.cos(rad(la))*math.sin(rad(lo)),math.sin(rad(la))))*R
    g=bpy.data.objects[e['ground']];A=[];b=ll(*T)
    for lo,la in((-122,38),(-99,19),(-58,-34),(-47,-23),(-74,5),(-90,30),(-3,40),(3,6),(18,-34),(-0,51),(12,42),(31,30),(37,55),(-114,51),(-157,21),(-80,9),(-17,15),(-68,10)):
        a=ll(lo,la);w=a.angle(b);pts=[(a.slerp(b,q))*(1.004+.30*w/1.6*math.sin(math.pi*q)) for q in np.linspace(0,1,40)];cu=tube(pts,.0045,m);cu.parent=e;d=cu.data;A.append(d)
    pn=empty(b);pn.parent=e;pn.rotation_euler=b.to_track_quat('Z','Y').to_euler();par([cyl(.007,.001,.16,plain((.7,.7,.72),.25,1),(0,0,.08)),ball(.052,plain((.75,.03,.02),.25,0,1),(0,0,.19))],pn);c=cam((0,-1,1.4),(0,.3,1.1),40,3,22);D=1.35
    def up(t):
        for i,d in enumerate(A): d.bevel_factor_end=sm((t+.25-.015*i)/.8)
        k=1-(1-cl((t-.45)/.25))**2;pn.scale=(k+1e-3,)*3;u=t/D;e.rotation_euler=SP_.face(lr(-52,-66,sm(u)),lr(24,34,u));shotcam(c,(0,lr(-4.9,-3.7,sm(u)),.12),(0,0,lr(.0,.05,u)),t,40,None,.3,lr(-3,1,u),136)
    return up,D
def D1():  # shoulder to shoulder
    field(44,-150);P=packed(-7,7,.42,26,.50,3);C=Crowd(P,np.random.default_rng(2).normal(0,.2,len(P)),7,(p_stand,p_wait));C((np.random.default_rng(3).random(len(P))<.5).astype(int));H=[hero('guy',0,0,0),hero('woman',-.44,.04,-6),hero('friend',.46,.03,6),hero('randy',-.90,.10,-4),hero('doc',.92,.10,4)];area((-2.0,-3.6,3.0),(0,0,1.4),1.4,110,(1,.93,.84));c=cam((0,-1,1.4),(0,.3,1.1),40,1.2,3.0);D=1.95
    def up(t):
        q=sm((t-.15)/.5)
        for i,h in enumerate(H):
            x=(0,-.44,.46,-.90,.92)[i];h.rig.location.x=x*lr(1.22,1.0,q)+.006*math.sin(t*9+i);h.reset();h.stand();h.spine(0,(0,-3,3,-2,2)[i]*q,0);h.head(-3,(0,5,-5,3,-3)[i]*q,(0,-18,18,-8,8)[i]*q);h.look(0,(8*math.sin(t*5),0,0,0,0)[i])
            if i==0:
                for sd,s in(('L',1),('R',-1)): h.arm(sd,V((s*.12,-.16,1.12)),pole=(s,.3,-.8),fingers=(-s*.5,-.2,.8),palm=(-s*.4,.9,0));h.curl(sd,30,16)
            h.expr(({'worry':.9*q,'smile':.5*(1-q)} if i==0 else {'smile':.9}),eye_opened_up=.4*q*(i==0),eye_closure=blink(t,.7+.2*i));h.apply()
        u=t/D;shotcam(c,(lr(.05,-.03,u),lr(-2.3,-1.7,u),1.60),(0,0,lr(1.40,1.46,u)),t,46,face_at(H[0]),.8+1.2*math.exp(-abs(t-.55)*8),lr(1.5,-1,u),137)
    return up,D
def inside(P,L):
    k=np.zeros(len(P),bool)
    for q in L:
        x,y=q[:,0],q[:,1];x2,y2=np.roll(x,1),np.roll(y,1);c=np.zeros(len(P),bool)
        for a,b,e,f in zip(x,y,x2,y2):
            if b==f: continue
            c^=((b>P[:,1])!=(f>P[:,1]))&(P[:,0]<(e-a)*(P[:,1]-b)/(f-b)+a)
        k|=c
    return k
def ripeople(ct,z,n=2600,s=.0045):  # tiny people standing all over the state
    L=states()['Rhode Island'];a=np.concatenate(L);r=np.random.default_rng(3);P=r.uniform(a.min(0),a.max(0),(n*3,2));k=inside(P,L);k&=inside(P+[.003,0],L)&inside(P-[.003,0],L);P=P[k][:n];C_=[(.70,.12,.08),(.08,.20,.45),(.80,.78,.72),(.75,.50,.10),(.08,.35,.20),(.03,.03,.04)];sk=[(.55,.32,.22),(.16,.075,.04),(.42,.24,.14)];O=[]
    for i,c in enumerate(C_):
        q=P[i::len(C_)];b=par([cyl(.30,.24,1.0,plain((.04,.07,.15),.7),(0,0,.5),n=8),cyl(.34,.36,.85,plain(c,.7),(0,0,1.35),n=8),ball(.27,plain(sk[i%3],.6),(0,0,2.05),(1,1,1.15))],empty());me=[]
        o=stash(joined(b));O.append((instances(np.concatenate([q,np.full((len(q),1),z)],1),yaw(r.uniform(0,6,len(q))),o,np.full(len(q),s)),q))
    return O
def joined(e):  # one mesh from the parts under an empty
    bpy.context.view_layer.update();ch=[o for o in bpy.data.objects if o.parent==e];bm=bmesh.new();mats=[]
    dg=bpy.context.evaluated_depsgraph_get()
    for o in ch:
        me=bpy.data.meshes.new_from_object(o.evaluated_get(dg));me.transform(o.matrix_world);b=len(mats);mats.append(o.data.materials[0])
        for p in me.polygons: p.material_index=b
        bm.from_mesh(me);bpy.data.objects.remove(o)
    me=bpy.data.meshes.new('jn');bm.to_mesh(me);bm.free();[me.materials.append(m) for m in mats]
    for p in me.polygons: p.use_smooth=True
    bpy.data.objects.remove(e);return obj(me,None)
def D2():
    R,ct=usmap();O=ripeople(ct,.056);c=cam((0,-1,1.4),(0,.3,1.1),40,.6,3.4);D=1.95;x,y=ct;c.data.clip_start=.002
    def up(t): k=1-(1-cl((t-.0)/.4))**3;R.location.z=.015+.026*k;[setattr(o,'location',(0,0,.026*(k-1))) for o,_ in O];u=sm(t/D);shotcam(c,(x+lr(-.05,.02,u),y-lr(.20,.42,u),lr(.17,.36,u)),(x,y,.045),t,40,(x,y,.055),.05,lr(-4,1,u),138)
    return up,D
def D3():  # the smallest state
    R,ct=usmap();O=ripeople(ct,.056);x,y=ct;c=cam((0,-1,1.4),(0,.3,1.1),40,2,8);D=2.1
    def up(t): u=sm((t-.05)/1.7);R.location.z=.041;shotcam(c,V((x+.02,y-.46,.40)).lerp(V((x-.34,y-2.1,3.6)),u),V((x,y,.045)).lerp(V((x-.42,y-.22,0)),u),t,lr(40,47,u),None,.3,lr(1,-2,u),139)
    return up,D
# ---- ready
def crowdset(gap=.62,y0=.8,kinds=6,poses=JUMP,x=8,y1=26): field(42,-146);P=packed(-x,x,y0,y1,gap,1);return P,Crowd(P,np.random.default_rng(2).normal(0,.12,len(P)),kinds,poses)
def E1():
    P,C=crowdset();C(0);h=hero('guy',0,0,0);w=hero('woman',-.60,.22,6);f=hero('friend',.60,.24,-6);area((-1.6,-2.6,2.6),(0,0,1.5),1.0,60,(1,.93,.84));c=cam((0,-1,1.4),(0,.3,1.1),40,1.0,2.4);D=.72
    def up(t):
        for q in(w,f): q.reset();q.stand();q.expr({'smile':.8});q.apply()
        k=sm((t-.10)/.2);h.reset();h.stand();h.spine(6*k,0,0);h.head(4-6*k,0,0);h.look(-2,0);h.expr({'smile':.5+.5*k},eyebrows_up=.8*k,mouth_open=.18*k);h.apply();u=t/D;shotcam(c,(lr(.05,.0,u),lr(-1.15,-1.0,u),1.58),(0,0,1.53),t,40,face_at(h),.8,lr(-1,.5,u),140)
    return up,D
def E2():  # three: feet
    P,C=crowdset(.62,.9);C(0);H=[hero('guy',.0,0,0),hero('woman',-.55,.10,4),hero('friend',.55,.08,-4)];area((-1.2,-1.8,1.2),(0,0,.2),.8,26,(1,.93,.84));c=cam((0,-1,1.4),(0,.3,1.1),40,1,3);D=.70
    def up(t):
        for i,h in enumerate(H): pose_jump(h,t,1.05+.02*i);h.apply()
        u=t/D;shotcam(c,(lr(-.55,.35,u),-1.25,.20),(lr(-.12,.05,u),0,.26),t,42,(0,-.05,.15),.7,lr(-2,2,u),141)
    return up,D
def E3():  # two: knees bend
    P,C=crowdset(.66,-3.2);r=np.random.default_rng(4);dl=r.normal(0,.03,len(P));c=cam((0,-1,1.4),(0,.3,1.1),40,3,6);D=.70
    def up(t): p,z=jump(t-.10,.82+dl,.3,.46);C(p,z);u=t/D;shotcam(c,(lr(1.4,.9,u),-6.4,lr(2.5,2.1,u)),(0,2,.9),t,50,(0,-3,1),.9,lr(3,1,u),142)
    return up,D
def E4():  # one
    P,C=crowdset();C(2);h=hero('woman',0,0,0);w=hero('guy',-.62,.2,6);f=hero('friend',.62,.22,-6);area((-1.6,-2.6,2.6),(0,0,1.2),1.0,60,(1,.93,.84));c=cam((0,-1,1.4),(0,.3,1.1),40,1.0,2.4);D=.70
    def up(t):
        for q in(h,w,f): pose_jump(q,t,.80,.32,.40);q.expr({'smile':1.0 if q is not h else .4,'determined':.0} if False else {'smile':.9},eyebrows_up=.5,mouth_open=.12);q.apply()
        u=t/D;shotcam(c,(lr(-.10,.0,u),lr(-1.75,-1.6,u),1.18),(0,0,1.26),t,44,face_at(h),1.0,lr(2,0,u),143)
    return up,D
def E5():  # jump! slowed down
    P,C=crowdset(.70,1.0,7,JUMP,9,30);r=np.random.default_rng(4);n=len(P);dl=r.normal(0,.03,n);up_=r.uniform(.40,.62,n);H=[hero('guy',.02,-.1,0),hero('woman',-.78,.15,8),hero('friend',.82,.12,-8)];area((-2.0,-3.4,1.4),(0,0,1.6),1.2,110,(1,.93,.84));c=cam((0,-1,1.4),(0,.3,1.1),40,1.0,3.2);D=.72
    def up(t):
        q=.02+t*.72;p,z=jump(q,-.05+dl,up_);C(np.where(p<3,3,p),z)
        for i,h in enumerate(H): pose_jump(h,q,-.03+.02*i,.62);h.expr({'grin':1.1},mouth_open=.45);h.apply()
        u=t/D;shotcam(c,(lr(-.35,-.2,u),lr(-3.3,-3.1,u),.32),(0,0,lr(1.35,1.62,u)),t,56,(0,-.1,1.6),1.5,lr(-3,-1,u),144)
    return up,D
# ---- did it move?
def F1():
    P,C=crowdset(.62,.9,6,(p_stand,p_wait));C((np.random.default_rng(3).random(len(P))<.5).astype(int));H=[hero('guy',0,0,0),hero('woman',-.62,.25,6),hero('friend',.62,.25,-6)];area((-1.6,-2.6,2.6),(0,0,1.4),1.0,66,(1,.93,.84));c=cam((0,-1,1.4),(0,.3,1.1),40,1.0,2.8);D=1.45
    def up(t):
        for i,h in enumerate(H):
            h.reset();h.stand();k=kf(t,(0,0),(.25,-1),(.62,-1),(.85,1),(1.3,1),(1.5,0));b=.7*math.exp(-t*12);h.spine(4+14*b,0,3*k)
            if i==0:
                h.head(lr(18,6,sm((t-.5)/.3)),0,24*k);h.look(8-6*sm((t-.5)/.3),6*k)
                for sd,s in(('L',1),('R',-1)): h.arm(sd,V((s*.44,-.20,1.12-.06*b)),pole=(s,.3,-.7),fingers=(s*.7,-.7,-.15),palm=(0,-.1,-1));h.curl(sd,8,4,6)
            else: h.head(12,0,-10*k*(1 if i==1 else -1))
            h.expr({'confused':.8 if i==0 else .4},eyebrows_up=.5,eye_closure=blink(t,.7+.2*i));h.apply()
        u=t/D;shotcam(c,(lr(.10,-.05,u),lr(-2.05,-1.85,u),1.50),(0,0,1.34),t,46,face_at(H[0]),.8+5*math.exp(-t*7),lr(-1,1,u),145)
    return up,D
def F2():  # technically, yes
    world((.40,.46,.55),.2);wl=paint((.16,.20,.24));wall(5,2.8,wl,(0,1.6,0),0);floor(6,6,wood((.13,.06,.03),(.065,.026,.013),1,.34));box(3.0,.03,1.5,plain((.030,.060,.050),.75),(0,1.53,1.55),bev=.004);[box(3.06,.045,.05,wood((.25,.13,.06),(.14,.07,.03),1,.4),(0,1.525,z),bev=.004) for z in(.80,2.31)]
    f=MY+'board.png';im=Image.new('RGB',(1600,800),(20,38,33));d=ImageDraw.Draw(im);W=(206,214,206);d.ellipse((160,190,560,590),outline=W,width=7);d.arc((230,190,490,590),0,360,fill=W,width=4);d.line((160,390,560,390),fill=W,width=4);d.arc((190,250,530,350),0,180,fill=W,width=4);d.arc((190,430,530,530),180,360,fill=W,width=4);[d.line((300+i*40,150,300+i*40,120),fill=(230,190,90),width=6) for i in range(4)];d.line((620,390,800,390),fill=(230,190,90),width=8);d.polygon([(800,370),(840,390),(800,410)],fill=(230,190,90));d.text((900,250),'m v = M V',font=FT(110,'DejaVuSerif-Italic') if os.path.exists('/usr/share/fonts/truetype/dejavu/DejaVuSerif-Italic.ttf') else FT(110),fill=W);d.text((900,430),'V = tiny',font=FT(110),fill=W);im.save(f);pic(2.9,1.42,f,(0,1.512,1.55),(90,0,0),r=.8)
    h=make('doc',outfit='toigo_suit_with_dinner_jacket') if False else make('doc');h.rig.location=(.05,.35,0);area((-1.4,-1.4,2.3),(0,.4,1.4),.9,52,(1,.90,.78));area((1.6,.9,2.1),(0,.4,1.5),.6,40,(.6,.78,1));c=cam((0,-1,1.4),(0,.3,1.1),40,.9,2.6);D=2.25
    def up(t):
        k=sm((t-.10)/.35);n=sm((t-1.36)/.15)*math.sin(max(0,t-1.36)*13)*math.exp(-max(0,t-1.36)*2.2);h.reset();h.stand();h.spine(3,0,-4);h.head(-2+8*n,5*k,4);h.look(0,0);hold(h,'R',V(h.rig.location)+V((-.20,-.34,1.30+.10*k+.01*math.sin(t*6))),pole=(-1,.2,-.9),fingers=(.10,-.12,1),palm=(.25,-1,-.1));h.curl('R',74,40,0,(4,76,80,80))
        h.expr({'smile':.55},eyebrows_up=.6*k,mouth_open=.12*max(0,math.sin(t*12)),eye_closure=blink(t,1.0));h.apply();u=t/D;f_=face_at(h);shotcam(c,(lr(-.10,.05,u),lr(-1.25,-1.1,u),1.52),(.0,.3,1.45),t,42,f_,.6,lr(-1.5,1,u),146)
    return up,D
def G():  # less than one atom
    world((.02,.03,.07),.6);r=np.random.default_rng(2);c=cam((0,-1,1.4),(0,.3,1.1),40,1,3.2);nu=[];M1=plain((.85,.10,.06),.25,0,1);M2=plain((.16,.24,.60),.25,0,1);N=[]
    for i in range(38): v=V(r.normal(size=3)).normalized()*.085*r.uniform(.6,1)**.5;N.append(ball(.030,M1 if i%2 else M2,v))
    e=par(N,empty());R_=[];E_=[]
    for i,(a,b,q) in enumerate(((70,10,.62),(70,70,.70),(72,130,.78),(12,40,.56))):
        o=empty((0,0,0),(a,0,b));t_=tube([(q*math.cos(k),q*math.sin(k),0) for k in np.linspace(0,2*math.pi,121)],.0024,glow((.30,.60,1),1.8));t_.parent=o;b_=ball(.024,glow((.55,.82,1),9),(q,0,0));b_.parent=o;E_.append((b_,q,1.0+.25*i,i*1.7));R_.append(o)
    SP_.glare(.55,(0,.05,0),(.35,.55,1),.8,0,2.6);SP_.starballs(260,4,26,.03);area((-1.2,-1.6,1.2),(0,0,0),.5,26,(1,.9,.8));area((1.3,-.4,.8),(0,0,0),.5,22,(.5,.7,1));ln=glow((1,.36,.10),5);A=box(.008,.004,.30,ln,(0,0,0),bev=0);B=box(.008,.004,.30,ln,(0,0,0),bev=0);H=box(1,.004,.006,ln,(0,0,0),bev=0);D=2.65
    def up(t):
        for b_,q,w,p in E_: b_.location=(q*math.cos(t*5*w+p),q*math.sin(t*5*w+p),0)
        e.rotation_euler=(t*.8,t*.5,t);k=sm((t-1.05)/.35);w=lr(1.70,.20,k);y=-.92;z=-.06;A.location=(-w/2,y,z);B.location=(w/2,y,z);H.scale=(w,1,1);H.location=(0,y,z);[setattr(q,'hide_render',t<.12) for q in(A,B,H)];u=t/D;shotcam(c,(lr(.35,-.2,u),lr(-3.3,-2.9,u),lr(.45,.2,u)),(0,0,0),t,42,(0,-.5,0),.35,lr(-5,3,u),147)
    return up,D
def balance(lp,ang,s=1):  # big brass scales; returns (beam empty, left pan, right pan)
    br=plain((.60,.38,.12),.24,1);dk=plain((.06,.05,.045),.4);cyl(.34,.40,.10,wood((.20,.10,.05),(.11,.05,.025),1,.3),(0,0,.05),n=72);lathe([(.0,.10),(.16,.10),(.14,.14),(.05,.20),(.035,.40),(.045,.90),(.030,1.40),(.05,1.62),(0,1.66)],br,(0,0,0),64);B=empty((0,0,1.60));b=tube([(x,0,.05-.09*abs(x/.9)**1.6) for x in np.linspace(-.92,.92,41)],.022,br);b.parent=B;ball(.05,br,(0,-.02,1.62));P=[]
    for s_ in(-1,1):
        p=empty();par([lathe([(0,0),(.20,.004),(.32,.03),(.345,.05),(.335,.05),(.31,.036),(.19,.012),(0,.010)],br,n=72)]+[tube([(.33*math.cos(a),.33*math.sin(a),.045),(0,0,.80)],.0045,br) for a in(.5,2.6,4.7)],p);P.append(p)
    def pose(a):
        B.rotation_euler=(0,rad(a),0)
        for p,s_ in zip(P,(-1,1)): x,z=s_*.92,-.04;p.location=(x*math.cos(rad(a))+z*math.sin(rad(a)),0,1.60-x*math.sin(rad(a))+z*math.cos(rad(a))-.80)
    return pose,P
def scaleset():
    world((.35,.42,.54),.2);floor(20,20,plain((.045,.055,.07),.18,0,.2));box(20,.1,10,paint((.10,.14,.18)),(0,3.4,4),bev=0);area((-2.6,-3.0,3.2),(0,0,1),1.2,190,(1,.92,.80));area((3.0,-.6,2.6),(0,0,1),1.0,140,(.6,.78,1));pose,P=balance(0,0);s=V((-.6,-.7,.5));e=SP_.earth(.30,(0,0,0),s,atm=0,lights=0);e.parent=P[0];e.location=(0,0,.31);X=[];r=np.random.default_rng(3);R=np.sqrt(r.random(260))*.27;a=r.uniform(0,6.283,260);X=np.stack([R*np.cos(a),R*np.sin(a),np.full(260,.013)+.03*(R/.32)**4],-1);C=Crowd(X,r.uniform(-.6,.6,260),5,JUMP,hair=1500)
    C.sc[:]=.030;[setattr(o,'parent',P[1]) for _,row in C.I for o in row];return pose,P,e,C,X
def H1():  # the Earth outweighs us
    pose,P,e,C,X=scaleset();c=cam((0,-1,1.4),(0,.3,1.1),40,2,5);D=3.75
    def up(t): k=sm((t-.10)/.55);w=math.exp(-max(0,t-.5)*2.6)*math.cos(max(0,t-.5)*8)*(t>.5);a=-(17*k+4*w*(t>.5));pose(a);C(0);e.rotation_euler=SP_.face(-90+16*t,22);u=t/D;r=sm((t-1.6)/1.6);shotcam(c,V((lr(-.7,-.2,u),lr(-5.7,-5.4,u),1.30)).lerp(V((-.35,-5.1,1.70)),r),V((0,0,1.12)).lerp(V((.02,0,1.15)),r),t,lr(46,50,r),(0,-.3,1.1),.8+1.5*math.exp(-abs(t-.62)*8),lr(-2,1,u),148)
    return up,D
def H2():  # all of us put together
    pose,P,e,C,X=scaleset();pose(-17);r=np.random.default_rng(7);n=len(X);ph=r.random(n)*.5;c=cam((0,-1,1.4),(0,.3,1.1),40,.6,4);c.data.clip_start=.005;D=1.9;q=P[1].location.copy()
    def up(t): p,z=jump((t+ph)%.95,.32,.30);C(p,z*.030);u=t/D;shotcam(c,(q.x+lr(-.22,-.06,u),q.y-lr(.85,.66,u),q.z+lr(.26,.17,u)),(q.x,q.y,q.z+.045),t,38,(q.x,q.y-.1,q.z+.05),.25,lr(3,-1,u),149)
    return up,D
# ---- a fly on a cruise ship
def ocean(size=40000,sc=1.0,c=(.004,.030,.050),wake=False,fade=170):  # wake: white water along a 288 m hull that points toward -y
    m,t,b=newmat('sea');T=SP_.NT(t);tc=T.n('TexCoord');h=None;far=T.m('DIVIDE',T.n('CameraData').outputs['View Distance'],fade*sc);fd=T.m('DIVIDE',1.,T.m('ADD',1.,T.m('POWER',far,1.5)))
    for s,w in((.020,1.0),(.09,.42),(.36,.16),(1.4,.05)): n=T.n('TexNoise');T.L.new(tc.outputs['Object'],n.inputs[0]);n.inputs['Scale'].default_value=s/sc;n.inputs['Detail'].default_value=3;n.inputs['Distortion'].default_value=.6;q=T.m('MULTIPLY',T.m('ABSOLUTE',T.m('SUBTRACT',n.outputs[0],.5)),-w*2);h=q if h is None else T.m('ADD',h,q)
    bp=T.n('Bump');T.L.new(fd,bp.inputs['Strength']);bp.inputs['Distance'].default_value=2.6*sc;T.L.new(h,bp.inputs['Height']);T.L.new(bp.outputs[0],b.inputs['Normal']);col=(*c,1);ro=T.ss(far,.3,6.,.08,.42);b.inputs['IOR'].default_value=1.33
    if wake:
        g=T.n('SeparateXYZ');T.L.new(T.n('NewGeometry').outputs['Position'],g.inputs[0]);X=T.m('ABSOLUTE',g.outputs[0]);Y=T.m('ADD',g.outputs[1],144.);w=T.m('MULTIPLY',T.m('POWER',T.m('MULTIPLY',Y,1/70,clamp=True),.62),14.6);d=T.m('SUBTRACT',X,w);sp=T.m('ADD',2.2,T.m('MULTIPLY',T.m('MAXIMUM',Y,0.),.050));e=T.m('SUBTRACT',1.,T.m('DIVIDE',d,sp),clamp=True);N=[]
        for k,dt in((.16,4),(.75,5)): n=T.n('TexNoise');T.L.new(tc.outputs['Object'],n.inputs[0]);n.inputs['Scale'].default_value=k;n.inputs['Detail'].default_value=dt;n.inputs['Distortion'].default_value=1.2;N.append(n.outputs[0])
        f=T.m('ADD',T.m('MULTIPLY',e,1.05),T.m('ADD',T.m('MULTIPLY',T.m('SUBTRACT',N[0],.5),1.5),T.m('MULTIPLY',T.m('SUBTRACT',N[1],.5),1.3)));f=T.m('MULTIPLY',T.ss(f,.42,.78),T.m('MULTIPLY',T.ss(e,.0,.25),T.ss(Y,-1.5,1.5)));col=T.mix(f,col,(.80,.85,.88,1));ro=T.m('ADD',ro,T.m('MULTIPLY',f,.5))
    T.put(b.inputs['Base Color'],col);T.put(b.inputs['Roughness'],ro);N_.haze(m,(.60,.70,.80),500*sc,9000*sc,.80);return box(size,size,.1,m,(0,0,-.05),bev=0)
def ship():  # 300 m liner, bow toward -y, own design
    wt=plain((.82,.83,.84),.3,0,.4);bl=plain((.018,.045,.11),.3,0,.6);rd=plain((.55,.05,.03),.4);gl=plain((.02,.035,.055),.08,0,.5);tk=wood((.34,.20,.10),(.22,.12,.06),30,.6);P=[]
    def hull(z0,z1,w0,w1,mat,L0=150,L1=150,n=60):
        v=[];F=[]
        def prof(w,L):
            a=[]
            for i in range(n+1): y=-L+2*L*i/n;k=min(1,((y+L)/70)**.62 if y<-L+70 else 1)*min(1,(1-max(0,(y-L+26)/26)**2*.42));a.append((w*k,y))
            return a
        A=prof(w0,L0);B=prof(w1,L1)
        for s in(1,-1): v+=[(s*x,y,z0) for x,y in A]+[(s*x,y,z1) for x,y in B]
        m=n+1;F+=[(i,i+1,m+i+1,m+i) for i in range(n)]+[(2*m+i+1,2*m+i,3*m+i,3*m+i+1) for i in range(n)]+[(m+i,m+i+1,3*m+i+1,3*m+i) for i in range(n)]+[(n,2*m+n,3*m+n,m+n)];me=bpy.data.meshes.new('hull');me.from_pydata(v,[],F);me.validate();o=obj(me,mat,smooth=False);P.append(o);return o
    hull(-4,9,14.5,17.5,bl,144,148);hull(9,13,17.5,18.4,wt,148,151);hull(13,13.3,18.0,18.0,tk,150,150);P.append(box(29.4,250,.7,rd,(0,6,.2),bev=0) if False else empty())
    for i in range(9):
        z=13+i*3.1;a,b=-98+i*5.2,128-i*4.6;w=33-(i>6)*3;P+=[box(w,b-a,3.1,wt,(0,(a+b)/2,z+1.55),bev=.3),box(w+.3,b-a-3,1.7,gl,(0,(a+b)/2,z+1.6),bev=0),box(w+2.2,b-a+1,.35,wt,(0,(a+b)/2,z+3.1),bev=0)]
        for s in(-1,1):
            for y in np.arange(a+4,b-4,7.5): P.append(box(1.5,.35,2.6,wt,(s*(w/2+.3),y,z+1.6),bev=0))
    P+=[box(38,7,3.2,wt,(0,-66,38),bev=.4),box(38.4,6.4,1.5,gl,(0,-66.4,38.4),bev=0)]
    for y in(28,56): f=lathe([(5.2,0),(4.6,12),(4.9,13),(4.2,13),(4.0,11)],bl,(0,y,41),48);f.rotation_euler=(rad(-14),0,0);q=lathe([(5.05,3.6),(4.86,7.4),(4.90,7.4),(5.09,3.6)],rd,(0,y,41),48);q.rotation_euler=(rad(-14),0,0);P+=[f,q]
    P.append(cyl(.3,.1,16,wt,(0,-52,48)));[P.append(box(2.6,9.5,2.4,plain((.75,.28,.03),.4),(s*17.6,y,17.2),bev=.8)) for s in(-1,1) for y in range(-70,100,17)]
    return par(P,empty())
def I2():
    sky(30,-135,sun=4.0,clouds=.55);o=ocean(wake=True);e=ship();c=cam((0,-1,1.4),(0,.3,1.1),40,20,22);c.data.clip_end=60000;D=1.65
    def up(t): e.rotation_euler=(rad(.3*math.sin(t*1.1)),rad(.5*math.sin(t*.9)),0);o.location.y=t*11;u=t/D;shotcam(c,(lr(-120,-104,u),lr(-262,-268,u),lr(46,40,u)),(lr(0,2,u),lr(-20,-30,u),20),t,44,None,1.0,lr(-2,1,u),151)
    return up,D
def fly(loc=(0,0,0),sc=1):  # house fly, about 8 mm, head toward -y
    gr=BG.shell((.030,.032,.036),(.070,.074,.080),2.0,.42,.35,30,.2);ab=BG.shell((.060,.045,.030),(.018,.016,.014),1.4,.40,.3,30,.25);ey=BG.eyemat((.24,.030,.016),(.40,.06,.03),20);dk=plain((.012,.012,.013),.35,0,.4);P=[]
    th=ball(1.45,gr,(0,0,2.5),(1,1.18,.98),64);a=ball(1.55,ab,(0,2.5,2.2),(1,1.35,.88),64);hd=ball(1.05,gr,(0,-2.25,2.35),(1.10,.72,.95),48);P+=[th,a,hd]
    for s in(-1,1): e=ball(.80,ey,(s*.66,-2.35,2.52),(.78,.80,1.12),64);e.rotation_euler=(0,rad(s*10),rad(s*-12));P.append(e)
    P+=[ball(.33,dk,(0,-2.85,1.75),(1,1,1.5)),ball(.34,dk,(0,-2.95,1.27),(1.3,1.1,.45))]+[tube([(s*.16,-2.95,2.6),(s*.20,-3.18,2.35),(s*.22,-3.2,2.0)],.065,dk) for s in(-1,1)]
    fm=BG.furmat((.012,.012,.013),.4,.3);P+=[BG.fur(o,n,L,.016,fm,(0,1,.0),.35,i) for i,(o,n,L) in enumerate(((th,420,.75),(a,420,.6),(hd,130,.4)))]
    for s in(-1,1):
        for i,(y,fy,x) in enumerate(((-.8,-2.6,2.0),(.1,.3,3.0),(.9,3.0,2.6))):
            K=[(s*.9,y,1.8),(s*(x*.62),(y+fy)/2-.1,2.75),(s*x*.92,fy*.86,.55),(s*x,fy,.10),(s*(x+.25),fy*1.12+(-.2 if i==0 else .1),.05)];P.append(BG.limb(K,[.20,.17,.10,.07,.05],dk))
    wf=TXT+'flywing2.png'
    if not os.path.exists(wf):
        im=Image.new('RGBA',(900,360),(180,186,196,84));d=ImageDraw.Draw(im);v=(52,40,30,235)
        for k in(((0,120),(300,40),(700,30),(880,150)),((0,140),(300,90),(650,90),(895,170)),((0,160),(320,150),(640,160),(890,200)),((0,180),(300,210),(560,260),(760,330)),((0,200),(200,260),(380,340))): d.line(k,fill=v,width=9,joint='curve')
        for a_,b_ in(((420,92),(430,152)),((520,160),(500,245)),((640,92),(690,170))): d.line((a_,b_),fill=v,width=7)
        im.save(wf)
    W=[]
    for s in(-1,1):
        n=40;pts=[(0,0)]+[(s*(1.55*math.sin(math.pi*q)**.72*(.55+.45*q)),5.2*q) for q in np.linspace(.03,1,n)]+[(0,5.1*q+.05*0) for q in(.97,.6,.3)];v=[(x,y,.10*math.sin(y*.6)) for x,y in pts];me=bpy.data.meshes.new('w');me.from_pydata(v,[],[tuple(range(len(v)))]);u_=me.uv_layers.new()
        for l in me.loops: x,y,_=v[l.vertex_index];u_.data[l.index].uv=(y/5.3,abs(x)/1.6)
        m,t,b=newmat('fw');i=t.nodes.new('ShaderNodeTexImage');i.image=bpy.data.images.load(wf,check_existing=True);t.links.new(i.outputs[0],b.inputs['Base Color']);t.links.new(i.outputs[1],b.inputs['Alpha']);b.inputs['Roughness'].default_value=.15;b.inputs['Specular IOR Level'].default_value=.8;o=obj(me,m);w=empty((s*.75,-.1,3.6));o.parent=w;W.append((w,s));P.append(w)
    e=par(P,empty(loc));e.scale=(sc,)*3
    def pose(open_=0,buzz=0):
        for w,s in W: w.rotation_euler=(rad(4-8*open_),rad(s*(-8-22*open_+buzz)),rad(s*(-(10+62*open_))))
    return e,pose
def I1():  # one unit = 1 mm
    sky(34,-135,sun=4.0,clouds=.4);o=ocean(4e7,1000,fade=40);o.location.z=-34000;wt=plain((.80,.81,.82),.22,0,1);r=cyl(24,24,4000,wt,(0,0,-24),(0,90,0),128);[cyl(11,11,1100,wt,(x,0,-600)) for x in(-420,420)];box(4000,9000,40,wood((.34,.20,.10),(.22,.12,.06),200,.6),(0,-4600,-1120),bev=0);e,pose=fly((0,0,0));e.rotation_euler=(0,0,rad(24));area((-26,-34,40),(0,0,3),16,42000,(1,.93,.82));area((30,10,26),(0,0,3),12,26000,(.7,.84,1));c=cam((0,-1,1.4),(0,.3,1.1),40,30,.1);c.data.clip_end=6e7;c.data.clip_start=1;D=2.6
    def up(t):
        k=sm(t/.75);p=V((8,27,10.5)).lerp(V((0,0,0)),k);a=1-sm((t-.72)/.16);e.location=(p.x,p.y,p.z+3*math.sin(math.pi*k));e.rotation_euler=(rad(-10*a),rad(8*a),rad(24+30*(1-k)));pose(a,45*math.sin(t*24*2.39*math.pi)*a);u=t/D;q=sm((t-1.3)/1.1);shotcam(c,(lr(-13,-4,u),lr(-26,-31,u),lr(9.5,11,u)),(lr(1,0,u),0,lr(3.2,2.6,u)),t,lr(36,32,u),(0,-1.5,2.6),1.0,lr(-3,2,u),150)
    return up,D
# ---- they really tried it
def J():  # newspaper
    desk();f=MY+'giantjump.png';im=Image.new('RGB',(1240,1640),(226,219,202));d=ImageDraw.Draw(im);K=(34,32,30);S='DejaVuSerif-Bold';d.text((620,95),'THE SCHOOL TIMES',font=FT(92,S),fill=K,anchor='mm');d.line((60,165,1180,165),fill=K,width=6);d.text((620,195),'FRIDAY 7 SEPTEMBER 2001',font=FT(34,S),fill=K,anchor='mm');d.line((60,225,1180,225),fill=K,width=3);d.text((620,340),'THE GIANT',font=FT(170,S),fill=K,anchor='mm');d.text((620,520),'JUMP',font=FT(210,S),fill=(150,28,22),anchor='mm');d.text((620,680),'A MILLION CHILDREN, ONE MINUTE',font=FT(54,S),fill=K,anchor='mm')
    d.rectangle((60,750,1180,1240),fill=(172,176,172));d.rectangle((60,1080,1180,1240),fill=(120,124,116));r=np.random.default_rng(3)
    for i in range(46): x=100+r.uniform(0,1040);y=1000+r.uniform(0,170);h=95+(y-1000)*.35;c=int(r.integers(30,96));d.ellipse((x-13,y-h-26,x+13,y-h),fill=(c+60,)*3);d.rounded_rectangle((x-16,y-h,x+16,y-h*.42),8,fill=(c,)*3);[d.line((x+s*12,y-h+8,x+s*34,y-h-38),fill=(c,)*3,width=9) for s in(-1,1)];[d.line((x+s*7,y-h*.45,x+s*12,y-18),fill=(c-20,)*3,width=11) for s in(-1,1)]
    for c in range(3):
        for j in range(15): d.rectangle((60+c*385,1285+j*22,60+c*385+(350 if j%5 else 240),1295+j*22),fill=(104,100,94))
    im.save(f);o=note(f,.31,.41,bend=.004,n=24);[note(f,.31,.41,(.003*i,.002*i,.0015*i),(0,0,rad(1.5*i-2)),.003) for i in range(3)];area((-.5,-.5,.75),(0,0,0),.3,8,(1,.90,.74));area((.6,.3,.5),(0,0,0),.25,4,(.65,.8,1));c=cam((0,-1,1.4),(0,.3,1.1),40,.5,5);D=2.1
    def up(t): k=1-(1-cl((t-.02)/.40))**3;o.location=(.0,-.35*(1-k),.0065+.30*(1-k));o.rotation_euler=(rad(-30*(1-k)),0,rad(-70*(1-k)-4));u=t/D;r_=sm((t-.4)/1.4);shotcam(c,V((-.05,-.34,.52)).lerp(V((.03,-.30,.485)),r_),V((0,.0,0)).lerp(V((.022,.030,0)),r_),t,lr(46,42,u),(0,.03,.005),.3+.8*math.exp(-abs(t-.42)*12),lr(-4,2,u),152)
    return up,D
def school():
    sky(38,-146,sun=3.5,clouds=.7);box(200,200,.1,asphalt(),(0,0,-.05),bev=0);b=bricks('sch',(.36,.15,.09),(.46,.21,.13),(.40,.37,.33),.23,.075,.010);box(46,8,7.2,b,(0,24,3.6),bev=0);box(47,9,.35,plain((.62,.61,.57),.6),(0,24,7.3),bev=.04);tr=plain((.78,.78,.74),.4)
    for i in range(12):
        x=-19.8+i*3.6
        if i in(5,6): continue
        for z in(1.9,5.2): box(2.2,.10,1.7,plain((.05,.075,.10),.08,0,.5),(x,19.96,z),bev=0);[box(.07,.16,1.7,tr,(x+q,19.94,z),bev=0) for q in(-1.1,0,1.1)];[box(2.27,.16,.07,tr,(x,19.94,z+q),bev=0) for q in(-.85,.2,.85)]
    box(3.6,.12,2.7,plain((.03,.10,.17),.35),(0,19.94,1.35),bev=.02);box(4.8,1.6,.20,tr,(0,19.4,2.95),bev=.02);pic(5.4,.9,sign('school',(('PRIMARY SCHOOL',150),),1500,250,(236,232,220),(28,36,60)),(0,19.93,4.1));ln=plain((.72,.70,.62),.8)
    [box(.09,14,.012,ln,(x,7,.004),bev=0) for x in(-8,8)];[box(16,.09,.012,ln,(0,y,.004),bev=0) for y in(0,14)];treeline(44,-70,70,11,2)
def kids(n0=230,seed=1):
    P=packed(-7,7,.9,16,1.02,seed);r=np.random.default_rng(seed);P[:,:2]+=r.normal(0,.08,(len(P),2));return P,Crowd(P,r.normal(0,.35,len(P)),5,JUMP,looks=KIDS)
def K1():
    school();P,C=kids();r=np.random.default_rng(3);n=len(P);ph=r.random(n);per=r.uniform(.92,1.10,n);c=cam((0,-1,1.4),(0,.3,1.1),40,2,4.5);D=3.25;area((-4,-6,4),(0,2,1),2,260,(1,.93,.84))
    def up(t): g=np.clip((t-.95)/.6,0,1);p,z=jump((t+ph*.9)%per,.34,.26);on=(t>1.0+ph*.8);C(np.where(on,p,0),np.where(on,z,0));u=t/D;shotcam(c,(lr(-2.6,1.0,u),lr(-4.6,-4.0,u),lr(1.9,1.25,u)),(0,3.2,lr(1.3,1.35,u)),t,52,(0,1.2,1.0),1.0,lr(-2,1,u),153)
    return up,D
def K2():
    school();r=np.random.default_rng(6);H=[hero('randy',-.02,-.15,0,**{**KIDS[0][1]}),hero('woman',-.74,.12,6,**KIDS[1][1]),hero('friend',.74,.10,-6,**KIDS[2][1])];P=packed(-7,7,1.1,16,1.02,1);C=Crowd(P,r.normal(0,.3,len(P)),5,JUMP,looks=KIDS);ph=r.random(len(P));area((-2.4,-3.6,2.6),(0,0,1),1.2,110,(1,.93,.84));K=[pic(1.05,.42,sign('ck%d'%i,(('0:%02d'%s,230),),900,360,(18,20,24),(255,150,40)),(0,2.4,2.45)) for i,s in enumerate((56,57,58))];par([box(1.15,.10,.52,plain((.03,.03,.035),.4),(0,2.46,2.45),bev=.02)]+[cyl(.03,.03,2.2,plain((.05,.05,.055),.4),(x,2.48,1.1)) for x in(-.45,.45)],empty());c=cam((0,-1,1.4),(0,.3,1.1),40,1.2,3.4);D=1.85
    def up(t):
        for i,k in enumerate(K): k.hide_render=min(2,int((t+.35)/.72))!=i
        p,z=jump((t+ph)%.98,.34,.28,.26);C(p,z)
        for i,h in enumerate(H): q=(t+.30+.22*i)%.92;pose_jump(h,q,.38,.24,.24);h.expr({'grin':1.1},mouth_open=.35);h.apply()
        u=t/D;shotcam(c,(lr(.35,-.2,u),lr(-3.4,-3.1,u),lr(.75,.95,u)),(0,.4,lr(1.22,1.28,u)),t,50,(0,0,1.0),1.4,lr(2,-1,u),154)
    return up,D
class Seis:  # drum recorder with a pen; amp(t) in metres
    def __init__(s,label=None):
        world((.40,.46,.55),.16);box(3,2,.05,wood((.20,.09,.045),(.10,.04,.018),1,.28),(0,0,-.025),bev=0);wl=paint((.17,.21,.24));wall(5,2.6,wl,(0,1.4,-.8),0);m=plain((.10,.11,.12),.35,.3);br=plain((.60,.40,.16),.25,1);box(.52,.34,.035,m,(0,.02,.018),bev=.008,seg=3);[box(.020,.10,.19,m,(x,.07,.12),bev=.005) for x in(-.20,.20)]
        n=96;w=.36;R=.085;v=[];F=[];uv=[];s.R=R;s.w=w
        for i in range(n+1): a=2*math.pi*i/n;v+=[(-w/2,R*math.cos(a),R*math.sin(a)),(w/2,R*math.cos(a),R*math.sin(a))]
        me=bpy.data.meshes.new('drum');me.from_pydata(v,[],[(2*i,2*i+1,2*i+3,2*i+2) for i in range(n)]);u=me.uv_layers.new()
        for l in me.loops: i,k=divmod(l.vertex_index,2);u.data[l.index].uv=(k,i/n)
        s.f=MY+'seis_%d.png'%os.getpid();s.im=bpy.data.images.new('seis',1024,1536);s.im.pack() if False else None;mt,t,b=newmat('drum');q=t.nodes.new('ShaderNodeTexImage');s.nd=q;q.image=s.im;t.links.new(q.outputs[0],b.inputs['Base Color']);b.inputs['Roughness'].default_value=.75;s.d=obj(me,mt,(0,.07,.16),smooth=True);[cyl(.088,.088,.006,br,(x,.07,.16),(0,90,0),64) for x in(-w/2-.003,w/2+.003)];cyl(.010,.010,.46,br,(0,.07,.16),(0,90,0));s.pen=par([tube([(0,-.13,0),(0,-.05,.004),(0,0,0)],.0022,br),ball(.004,plain((.65,.03,.02),.4),(0,.0,0))],empty());s.st=par([cyl(.012,.014,.16,br,(0,0,.08)),ball(.016,br,(0,0,.165))],empty((0,-.155,.035)))
        area((-.5,-.6,.75),(0,0,.12),.25,7.5,(1,.90,.74));area((.6,-.1,.5),(0,0,.12),.2,5,(.6,.78,1))
    def draw(s,t,amp,spd=.10,x0=0):  # the trace wraps round the drum; the pen writes at the front
        W,H=1024,1536;A=np.ones((H,W,4),np.float32);A[...,:3]=(.80,.77,.68);yy=np.arange(H);A[(yy%48)<2,:,:3]=(.62,.68,.66);A[:,(np.arange(W)%64)<2,:3]=(.66,.71,.68);off=(t*spd)/(2*math.pi*s.R)
        a0=.5+.5/2;  # angle of the pen: front (-y) of the drum
        for x_,fn in((-.30,lambda q:.004*np.sin(q*31)*np.sin(q*3)+0*q),(x0,amp),(.30,lambda q:.004*np.sin(q*27+2)*np.sin(q*2.3)+0*q)):
            q=np.linspace(t-2.9,t,4200);ph=(.5-(t-q)*spd/(2*math.pi*s.R)-off+off)%1;v=((.5-(t-q)*spd/(2*math.pi*s.R)+off)%1)*H;X=(x_+.5+fn(q)/s.w)*W
            for d_ in(-2,-1,0,1,2):
                for e_ in(-1,0,1): A[(v.astype(int)+e_)%H,np.clip(X.astype(int)+d_,0,W-1),:3]=(.05,.06,.16) if x_!=x0 else (.55,.03,.02)
        o_=s.im;s.im=bpy.data.images.new('seis',W,H);s.im.pixels.foreach_set(A.ravel());s.im.update();s.nd.image=s.im;bpy.data.images.remove(o_);s.d.rotation_euler=(-off*2*math.pi,0,0);px=x0*s.w+float(amp(np.array([t]))[0]);s.pen.location=(px,.07-s.R-.003,.16);s.pen.rotation_euler=(0,0,0);s.st.location.x=px*.15+x0*s.w
def L():  # barely wiggled
    s=Seis();amp=lambda q:.0035*np.sin(q*38)*np.sin(q*5.1)*np.exp(-((q-1.1)/.5)**2)+.0006*np.sin(q*60);h=make('doc');h.rig.location=(.05,.62,-.92);h.rig.rotation_euler=(0,0,0);c=cam((0,-1,1.4),(0,.3,1.1),40,.5,2.8);D=2.4
    def up(t):
        s.draw(t,amp);h.reset();h.stand();k=sm((t-1.35)/.3);h.spine(22,0,0);h.head(6-3*k,0,-6);h.look(lr(16,0,k),0);h.expr({'confused':.9},eyebrows_up=.5*k,eye_closure=blink(t,.6,1.3));h.apply();u=t/D;f=face_at(h);shotcam(c,(lr(-.16,-.02,u),lr(-.60,-.74,u),lr(.36,.42,u)),(.0,.05,lr(.20,.34,sm((t-.7)/.9))),t,48,V((0,-.02,.16)).lerp(f,sm((t-1.2)/.35)),.4,lr(-2,1,u),155)
    return up,D
# ---- pack them together
def M1():
    field(46,-150);P=packed(-7,7,-7,9,.54,2);n=len(P);r=np.random.default_rng(3);dl=r.normal(0,.035,n);C=Crowd(P,r.normal(0,.25,n),7);c=cam((0,-1,1.4),(0,.3,1.1),40,3,6);D=2.0
    def up(t): p,z=jump((t+.12)%.86,.34+dl,.24,.24);C(p,z);u=t/D;b=abs(math.sin((t+.12-.30)/.86*math.pi));shotcam(c,(lr(-2.2,-.6,u),lr(-9.5,-8.4,u),lr(5.6,4.6,u)),(0,-1.0,.9),t,46,(0,-4,1.4),1.0+2.2*math.exp(-abs((t+.12)%.86-.80)*18),lr(-3,1,u),156)
    return up,D
def M2():  # the ground shakes
    field(36,-140);r=np.random.default_rng(3);st=[LD.rock(1,(0,0,0),i,plain(c,.85)) for i,c in enumerate(((.20,.18,.155),(.26,.245,.22),(.15,.14,.13)))];[stash(o) for o in st];n=260;X=np.stack([r.uniform(-.55,.55,n),r.uniform(-.55,.35,n)],-1);sz=r.uniform(.004,.013,n);ax=r.normal(0,1,(n,3));I=[instances(np.zeros((n//3+(i<n%3),3)),np.tile([1.,0,0,0],(n//3+(i<n%3),1)),st[i],sz[i::3]) for i in range(3)]
    gl=N_.thinglass() if hasattr(N_,'thinglass') else plain((.8,.85,.85),.05);cup=lathe([(0,.002),(.030,.002),(.034,.008),(.039,.105),(.0375,.105),(.0325,.010),(0,.006)],gl,(0,0,0),96);wm=plain((.55,.75,.80),.03);wm.node_tree.nodes['Principled BSDF'].inputs['Transmission Weight'].default_value=.95;wm.node_tree.nodes['Principled BSDF'].inputs['IOR'].default_value=1.33;N=40;v=[];F=[]
    for i in range(N+1):
        for k in range(72): v.append((.0365*i/N*math.cos(k*rad(5)),.0365*i/N*math.sin(k*rad(5)),.080))
    F=[(i*72+k,i*72+(k+1)%72,(i+1)*72+(k+1)%72,(i+1)*72+k) for i in range(N) for k in range(72)];me=bpy.data.meshes.new('ws');me.from_pydata(v,[],F);ws=obj(me,wm,smooth=True);wb=lathe([(0,.0066),(.0322,.0106),(.0366,.080)],wm,n=96);G=par([cup,ws,wb],empty((-.03,-.12,0)));base=np.array(v);rr=np.hypot(base[:,0],base[:,1]);P=packed(-3.4,3.4,.55,6,.60,2);C=Crowd(P,0,5);c=cam((0,-1,1.4),(0,.3,1.1),40,.4,4.0);c.data.clip_start=.01;area((-.8,-1.0,.8),(0,0,.05),.4,9,(1,.93,.84));D=2.05;T0=[.42,1.24]
    def up(t):
        p,z=jump((t+.44)%.82,.34,.22,.24);C(p,z);h=0;a=0
        for q in T0+[-.40]:
            d=t-q
            if d>=0: h=np.maximum(h,0) if False else h+np.maximum(0,(.55*d*1-4.9*d*d)*(.6+.8*r_));a=max(a,math.exp(-d*4.5))
        for i in range(3): k=slice(i,None,3);y=h[k] if np.ndim(h) else np.zeros(len(sz[k]));setpts(I[i],np.concatenate([X[k],(sz[k]*.45+y)[:,None]],1),spinq(ax[k],y*60+np.arange(len(y))))
        w=base.copy();w[:,2]+=.0032*a*np.sin(rr*620-t*70)*np.cos(rr*20);ws.data.vertices.foreach_set('co',w.astype(np.float32).ravel());ws.data.update();G.location.z=.0022*a*abs(math.sin(t*60));u=t/D;shotcam(c,(lr(.12,-.06,u),lr(-.62,-.53,u),lr(.225,.245,u)),(lr(-.01,-.02,u),0,lr(.095,.10,u)),t,44,(-.03,-.12,.07),.25+2.2*a,lr(3,-1,u),157)
    r_=r.random(n);return up,D
def arena(front=1):  # night show, only lights and the crowd
    world((.010,.014,.035),1);box(300,300,.1,plain((.02,.02,.024),.6),(0,0,-.05),bev=0);dk=plain((.012,.012,.016),.5);box(46,14,2.0,dk,(0,58,1.0),bev=0);H=[]
    for x in(-22,22): box(1.4,1.4,17,dk,(x,54,8.5),bev=0)
    box(46,1.4,1.4,dk,(0,54,17),bev=0);[box(9,.5,11,glow(c,s),(x,60,7.4),bev=0) for x,c,s in((-15,(.95,.16,.55),2.4),(0,(.45,.25,1),3.0),(15,(.95,.16,.55),2.4))]
    for i in range(15):
        x=-19.6+i*2.8;c=((1,.25,.60),(.35,.45,1),(1,.72,.35))[i%3];b=ball(.32,glow(c,40),(x,53.4,16.8));L=lathe([(.22,0),(3.4,-46)],None,(x,53.4,16.8),40);m=bpy.data.materials.new('beam');m.use_nodes=True;T=SP_.NT(m.node_tree);T.N.remove(T.N['Principled BSDF']);tc=T.n('TexCoord');sx=T.n('SeparateXYZ');T.L.new(tc.outputs['Object'],sx.inputs[0]);lw=T.n('LayerWeight');lw.inputs[0].default_value=.5;f=T.m('MULTIPLY',T.m('POWER',T.m('SUBTRACT',1.,lw.outputs['Facing']),2.4),T.ss(sx.outputs[2],-46,0,.0,1.0));e=T.n('Emission');e.inputs[0].default_value=(*c,1);T.L.new(T.m('MULTIPLY',f,.24),e.inputs[1]);a=T.n('AddShader');T.L.new(T.n('BsdfTransparent').outputs[0],a.inputs[0]);T.L.new(e.outputs[0],a.inputs[1]);T.L.new(a.outputs[0],T.N['Material Output'].inputs[0]);L.data.materials.clear();L.data.materials.append(m);L.visible_shadow=L.visible_diffuse=L.visible_glossy=False;H.append((L,i))
    for x,c in((-16,(1,.30,.62)),(0,(.45,.42,1)),(16,(1,.55,.35))): area((x,52,15),(x*.3,10,0),7,26000,c)
    area((-14,-12,12),(0,8,1),5,2600,(.35,.45,1));r=np.random.default_rng(3);n=900;a=r.uniform(-1.25,1.25,n);R=r.uniform(74,96,n);z=(R-70)*.62;X=np.stack([R*np.sin(a),R*np.cos(a)-2,z],-1);instances(X,np.tile([1.,0,0,0],(n,1)),stash(ball(.10,glow((1,.93,.85),9),n=8)),r.uniform(.5,1.4,n));[tube([(q*math.sin(k),q*math.cos(k)-2,(q-70)*.62-.4) for k in np.linspace(-1.35,1.35,40)],.5,dk) for q in range(74,98,4)]
    def beams(t): 
        for L,i in H: L.rotation_euler=(rad(-42+16*math.sin(t*1.9+i*.8)),rad(22*math.sin(t*1.4+i*1.3)),0)
    return beams
def N1():  # a concert, seen from the back row
    B=arena();P=packed(-15,15,-4.5,44,.74,2);n=len(P);r=np.random.default_rng(3);C=Crowd(P,math.pi+r.normal(0,.12,n),6,(p_cheer,p_stand,p_wait),hair=4000);w=np.where(r.random(n)<.6,0,np.where(r.random(n)<.5,1,2));ph=r.random(n);c=cam((0,-1,1.4),(0,.3,1.1),40,4,6);D=2.6
    def up(t): B(t);C(w,.035*np.abs(np.sin((t*2.2+ph*.3)*math.pi)));u=t/D;shotcam(c,(lr(-1.4,.9,u),lr(-9.5,-7.6,u),lr(3.0,4.0,u)),(0,30,lr(5.6,5.0,u)),t,54,(0,0,1.6),1.2,lr(-2,1,u),158)
    return up,D
def N2():  # everybody jumps
    B=arena();P=packed(-12,12,-3.2,40,.68,2);n=len(P);r=np.random.default_rng(3);C=Crowd(P,math.pi+r.normal(0,.10,n),6,(p_stand,p_half,p_low,p_air,p_cheer),hair=4000);dl=r.normal(0,.03,n);c=cam((0,-1,1.4),(0,.3,1.1),40,3,5);D=2.1
    def up(t): B(t+3);p,z=jump((t+.1)%.80,.32+dl,.24,.22);C(np.where((p==0)|(p==4),4,p),z);u=t/D;b=math.exp(-abs((t+.1)%.80-.76)*18);shotcam(c,(lr(.9,-.4,u),lr(-6.6,-6.0,u),lr(1.35,1.7,u)),(0,20,lr(4.4,4.0,u)),t,56,(0,-2.5,1.4),1.3+3*b,lr(3,-2,u),159)
    return up,D
def N3():  # two point three
    s=Seis();amp=lambda q:np.where(q>.02,.052,.004)*np.minimum(1,.35+np.abs(q)*1.2)*np.sin(q*47)*(.55+.45*np.sin(q*7.3));e=empty((.215,-.10,.0),(0,0,-14));f=sign('m23',(('2.3',330),),700,420,(238,234,224),(176,28,22));q=par([box(.150,.008,.094,plain((.05,.055,.06),.5),(0,.004,.050),bev=.002),pic(.142,.085,f,(0,-.0006,.050))],e);c=cam((0,-1,1.4),(0,.3,1.1),40,.4,3.2);D=2.2;e.location=(.17,-.215,0)
    def up(t): s.draw(t,amp);k=1-(1-cl((t-.02)/.2))**2;e.scale=(k+1e-3,)*3;u=t/D;shotcam(c,(lr(-.20,-.02,u),lr(-.68,-.60,u),lr(.34,.29,u)),(.015,-.02,lr(.135,.125,u)),t,42,(0,-.08,.12),1.4,lr(-3,2,u),160)
    return up,D
def O():  # the planet does not mind
    s=V((-.85,-.25,.22)).normalized();SP_.stars(1.5,SP_.galaxy(25,28,55));e=SP_.earth(1,(0,0,0),s);SP_.sunlight(s,4.8);SP_.starballs(400,3,60,.026);m=SP_.moon(.27,(1.9,5.4,1.5));c=cam((0,-1,1.4),(0,.3,1.1),40,3,22);D=3.3
    def up(t): e.rotation_euler=SP_.face(-20-9*t,18);u=t/D;shotcam(c,(lr(-.9,.7,u),lr(-4.6,-5.4,u),lr(.8,.5,u)),(0,0,lr(.0,.12,u)),t,41,None,0,lr(-5,3,u),161)
    return up,D
# ---- the way home
def jam(nx=6,ny=46,seed=2,close=None):  # rows of standing cars; close = the hero car
    sky(26,-128,sun=3.6,clouds=.55,col=(1,.86,.66));box(3000,3000,.1,LD.ground((.10,.115,.045),(.15,.14,.07),.8,.02,.95),(0,0,-.08),bev=0);W=3.5;box(nx*W+3,1600,.1,asphalt(),(0,380,-.045),bev=0);ln=plain((.72,.71,.66),.7);X=[(i-(nx-1)/2)*W for i in range(nx)]
    cu=instances(np.array([((i-nx/2)*W,-30+j*12,.008) for i in range(1,nx) for j in range(120)]),np.tile([1.,0,0,0],(120*(nx-1),1)),stash(box(.13,3.2,.006,ln,bev=0)));[box(.14,1600,.012,ln,(s*nx*W/2,380,.004),bev=0) for s in(-1,1)];CL=[(.50,.022,.012),(.70,.70,.68),(.03,.035,.04),(.04,.10,.28),(.30,.31,.33),(.62,.42,.05),(.05,.20,.13)];K=[];r=np.random.default_rng(seed)
    for i,c in enumerate(CL):
        e,D_=N_.autocar(c,'JAM %02d'%(i+1),0,0,(0,0,0),1);bpy.context.view_layer.update();co=bpy.data.collections.new('car%d'%i)  # the wheels hang below their own empties
        for o in [e]+list(e.children_recursive):
            for k in o.users_collection: k.objects.unlink(o)
            co.objects.link(o)
        K.append(co)
    P=np.array([(x+r.normal(0,.12),j*6.1+r.uniform(-.7,.7)+(i%2)*2.4,0) for j in range(ny) for i,x in enumerate(X)]);k=r.integers(len(CL),size=len(P))
    if close is not None: k[close[0]]=close[1]
    for i,co in enumerate(K): ix=np.nonzero(k==i)[0];o=cinst(len(ix),co);setpts(o,P[ix],yaw(r.normal(0,.018,len(ix))),np.ones(len(ix)))
    [tube([(s*(nx*W/2+1.0),y,.72) for y in(-60,1100)],.09,plain((.5,.5,.52),.35,1)) for s in(-1,1)];treeline(330,-300,300,14,2);return P
def P1():
    P=jam();c=cam((0,-1,1.4),(0,.3,1.1),40,6,9);c.data.clip_end=4000;D=1.95
    def up(t): u=sm(t/D);shotcam(c,(lr(-3.6,-1.0,u),lr(-9.5,-13,u),lr(1.5,6.6,u)),(lr(-.5,0,u),14,lr(1.0,1.4,u)),t,50,(0,-2,1),1.0,lr(-2,0,u),162)
    return up,D
def P2():  # stuck
    P=jam(6,30,2,(3,0));h=make('guy');g=make('friend');x=P[3][0];y=P[3][1];h.rig.location=(x-1.32,y-.55,0);h.rig.rotation_euler=(0,0,rad(8));g.rig.location=(P[2][0]+.2,y+7.6,0) if False else (P[2][0]-1.35,P[2][1]+1.0,0);area((x-3.4,y-5.2,2.6),(x-1.2,y-.5,1.4),1.2,120,(1,.90,.76));c=cam((0,-1,1.4),(0,.3,1.1),40,1.5,3.0);D=2.1;K=V(h.rig.location)
    def up(t):
        k=sm((t-.55)/.45);h.reset();h.stand();h.spine(3+3*k,0,0);h.head(4+16*k,6*k,14*math.sin(t*2.2)*(1-k));h.look(0,0);hold(h,'L',K+V((.10,-.30,1.24)).lerp(V((.07,-.135,1.60)),k),pole=(1,-.1,-.6),fingers=(-.25,.15,1),palm=(-.2,1,-.05));h.curl('L',12,8);hold(h,'R',K+V((-.24,-.10,.98)),pole=(-1,.7,0),fingers=(.7,-.4,-.4),palm=(1,.3,0));h.curl('R',30,18);h.expr({'sad':.6,'tired':.5},eye_closure=max(.85*k,blink(t,.3)),mouth_open=.10*sm((t-.9)/.3));h.apply();g.reset();g.stand();g.head(-6,0,20);[ (hold(g,sd,V(g.rig.location)+V((s*.42,-.18,1.22)),pole=(s,.4,-.7),fingers=(s*.6,-.5,.4),palm=(0,-.2,1)),g.curl(sd,14,8)) for sd,s in(('L',1),('R',-1))];g.apply()
        u=t/D;f=face_at(h);shotcam(c,(K.x-lr(.55,.40,u),K.y-lr(2.5,2.2,u),1.62),(K.x+.18,K.y+.2,1.38),t,44,f,.9,lr(-1,1,u),163)
    return up,D
def P3():  # all the way to the horizon
    P=jam(8,150,3);c=cam((0,-1,1.4),(0,.3,1.1),40,8,16);c.data.clip_end=6000;D=2.6
    def up(t): u=sm(t/D);shotcam(c,(lr(-6,-1.0,u),lr(-14,-22,u),lr(7.5,30,u)),(0,lr(28,72,u),lr(.5,0,u)),t,lr(50,54,u),None,.8,lr(-2,1,u),164)
    return up,D
FN=dict(A1=A1,A2=A2,B1=B1,C1=C1,C2=C2,C3=C3,D1=D1,D2=D2,D3=D3,E1=E1,E2=E2,E3=E3,E4=E4,E5=E5,F1=F1,F2=F2,G=G,H1=H1,H2=H2,I1=I1,I2=I2,J=J,K1=K1,K2=K2,L=L,M1=M1,M2=M2,N1=N1,N2=N2,N3=N3,O=O,P1=P1,P2=P2,P3=P3)
SPEED=1
CUTS=[('A1',0.0,0),('A2',2.083,0),('B1',4.042,0),('C1',6.583,0),('C2',8.25,0),('C3',10.0,0),('D1',11.292,0),('D2',13.167,0),('D3',15.083,0),('E1',17.125,0),('E2',17.833,0),('E3',18.5,0),('E4',19.167,0),('E5',19.833,0),('F1',20.458,0),('F2',21.875,0),('G',24.042,0),('H1',26.5,0),('H2',30.167,0),('I1',32.0,0),('I2',34.5,0),('J',36.083,0),('K1',38.125,0),('K2',41.333,0),('L',43.083,0),('M1',45.458,0),('M2',47.417,0),('N1',49.417,0),('N2',51.958,0),('N3',54.0,0),('O',56.125,0),('P1',59.375,0),('P2',61.25,0),('P3',63.292,0)]
