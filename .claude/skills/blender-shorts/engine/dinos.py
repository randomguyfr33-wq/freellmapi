"""Things for the dinosaur film.  from dinos import *   steg, elephant, whale, hen, nugget, ferns, conifers, skyrock, burn (turn to dust)."""
from city import *
from city import _nm
from beasts import *
from beasts import _co
def trexhead(e): return [c for c in e.children if c.name.startswith('trexhead')][0]
def plate(w,h,mat,parent,loc,lean=0,t=.05):  # bony back plate, broad side to the side
    pr=[(-.32,0),(-.50,.28),(-.40,.55),(-.12,.86),(.05,1),(.14,.86),(.40,.50),(.46,.26),(.30,0)];me=bpy.data.meshes.new('pl');bm=bmesh.new();c=[bm.verts.new((0,.02,.40))];r=[bm.verts.new((0,a,b)) for a,b in pr];n=len(r)
    for i in range(n): bm.faces.new((c[0],r[i],r[(i+1)%n]))
    bm.to_mesh(me);bm.free();at=me.attributes.new('rest','FLOAT_VECTOR','POINT');o=obj(me,mat,loc,(0,lean,0),True);o.parent=parent;o.scale=(1,w,h);s=o.modifiers.new('b','SUBSURF');s.subdivision_type='SIMPLE';s.levels=s.render_levels=3;q=o.modifiers.new('s','SOLIDIFY');q.thickness=t;q.offset=0;b=o.modifiers.new('m','BEVEL');b.width=t*.45;b.segments=3;b.limit_method='ANGLE';return o
def steg(H=1.0):  # Stegosaurus, 9 m nose to tail, 4 m with plates; faces -y
    sk=hide_((.050,.052,.026),(.125,.115,.052),1.6,14,.9,.03,.66,(1.25,(.25,.21,.13)),(.42,(.045,.045,.022)));e=empty();pm=land.ground((.34,.13,.05),(.16,.075,.035),5,.03);iv=ivory();dk=plain((.05,.042,.035),.6)
    rows=[(-4.02,1.02,.05,.045),(-3.93,1.04,.115,.10),(-3.62,1.12,.16,.17,2.3),(-3.35,1.18,.185,.21),(-3.0,1.28,.19,.23),(-2.4,1.50,.36,.44),(-1.6,1.84,.66,.82,2.2),(-.5,2.22,.88,1.12,2.2),(.6,2.42,.84,1.10,2.2),(1.5,2.32,.52,.72),(2.5,2.18,.30,.42),(3.7,2.06,.17,.22),(4.9,2.0,.06,.07),(5.1,2.0,.01,.01)]
    B=Sweep(rows,sk,e,40,130);LG=[Limb([.30,.29,.19,.19,.22] if i<2 else [.46,.44,.23,.20,.24],sk,e,18,6) for i in range(4)];T=[];st0=B.P[:,0];G=empty();G.parent=e
    ys=np.linspace(-2.75,3.7,17);pk=PC([-3,-1.6,.3,1.6,3.8],[.24,.55,1.02,.72,.26]);PL=[]
    for i,y in enumerate(ys): c,j=B.at(y);h=float(pk(y));PL.append((plate(h*.95,h,pm,G,(0,0,0),(9 if i%2 else -9)),j,i,h))
    SP=[(spike((0,0,0),(s*.8,.45,.42),.78,.065,iv,G,(0,.15,.25)),y) for y in(4.15,4.6) for s in(-1,1)]
    for i in range(4):
        f=empty();f.parent=e;[setattr(ball(.075,dk,(q*.12,-.24+.04*abs(q),.06),(.8,1.1,.8)),'parent',f) for q in(-1,0,1)];T.append(f)
    EY=[ball(.030,plain((.012,.007,.004),.05,0,1),(0,0,0)) for _ in(0,1)];[setattr(o,'parent',e) for o in EY]
    def pose(t,u=0.,w=1.,side=0,nod=0):
        k=np.clip((st0-1.2)/3.8,0,1);nk=np.clip((-2.0-st0)/1.8,0,1);B.bend(.55*k**1.4*np.sin(t*1.1-k*2)+nk*side*.7,.03*math.cos(4*math.pi*u)*w+nk*nod*.6+.03*nk*np.sin(t*1.3))
        for o,j,i,h in PL: c=V(B.C[j]);o.location=c+V(((.09 if i%2 else -.09)*(1 if i<15 else .6),0,float(B.P[j,3])-.10*h));o.rotation_euler.x=rad(-6+3*(i-8)*.4)
        for q,(o,y) in enumerate(SP): c,j=B.at(y);o.location=c+V((0,0,.05))
        c,i=B.at(-3.62)
        for j,s in enumerate((-1,1)): EY[j].location=c+V((s*.150,-.02,.075))
        for i,(s,y0,ph) in enumerate(((-1,-1.45,0),(1,-1.45,.5),(-1,1.0,.72),(1,1.0,.22))): hz=1.62 if i<2 else 2.2;y,z,lf=gait(u+ph,.42*w,.22*w,.70);hip=V((s*(.30 if i<2 else .30),y0,hz+.15));f=V((s*(.60 if i<2 else .55),y0+y,.20+z));l=(hz-.2)*.52;kn,an=ik(hip,f,l,l,(s*.4 if i<2 else 0,1 if i<2 else -1,0));LG[i].set([hip,kn,an.lerp(kn,.15),an,V((an.x,an.y,an.z-.20))]);T[i].location=(an.x,an.y,an.z-.20)
    e.scale=[H]*3;return e,pose
def elephant(H=1.0):  # African elephant, 3.2 m at the shoulder, faces -y; pose(t,ears 0..1)
    sk=land.ground((.185,.165,.145),(.105,.092,.080),3.2,.045,.85,fine=22);e=empty();iv=ivory();rows=[(-1.62,2.35,.34,.42),(-1.25,2.30,.60,.82),(-.5,2.12,.80,1.03,2.2),(.3,2.12,.84,1.05,2.2),(1.05,2.22,.72,.92,2.2),(1.55,2.18,.44,.62),(1.74,2.12,.08,.12)]
    B=Sweep(rows,sk,e,40,80);B.bend(np.zeros(80),np.zeros(80));HD=empty((0,-1.62,2.62));HD.parent=e;hd=land.meta([(0,.05,.02,.50,.92,1,1.05),(0,-.28,.16,.44,.92,1,1.05),(0,-.52,-.10,.33,.88,1,1.1),(0,-.62,-.36,.25,.95,1,1),(.20,-.22,.34,.24),(-.20,-.22,.34,.24),(0,-.30,-.40,.24,1,1.2,.7)],sk,.045);hd.parent=HD;TR=Limb([.255,.215,.175,.135,.105,.080,.070],sk,HD,20,6);E_=[]
    for s in(-1,1):
        me=bpy.data.meshes.new('ear');n=16;v=[];F=[]
        for i in range(n+1):
            for j in range(n+1): a=i/n;b=j/n;top=.52-.10*a;bot=-.55-.45*math.sin(math.pi*min(1,a*1.05))*(1-.3*a);x=.95*a*(math.sin(math.pi*(.18+.72*b))**.5);v.append((s*x,.12*math.sin(a*5+b*3)*a+.10*a*a,lr(top,bot,b)))
        for i in range(n):
            for j in range(n): q=i*(n+1)+j;F.append((q,q+1,q+n+2,q+n+1))
        me.from_pydata(v,[],F);o=obj(me,sk,(s*.36,.02,.18),(0,0,0),True);o.parent=HD;q=o.modifiers.new('s','SOLIDIFY');q.thickness=.035;q=o.modifiers.new('u','SUBSURF');q.levels=q.render_levels=1;E_.append((o,s))
        k=ball(.036,plain((.020,.010,.005),.05,0,1),(s*.375,-.50,.10));k.parent=HD;limb([(s*.20,-.62,-.42),(s*.27,-.88,-.72),(s*.29,-1.22,-.80),(s*.24,-1.52,-.66)],[.060,.058,.045,.012],iv,HD)
    for s,y,hz in((-1,-1.05,1.9),(1,-1.05,1.9),(-1,1.02,1.9),(1,1.02,1.9)):
        L_=Limb([.34,.33,.225,.205,.225],sk,e,20,6);L_.set([(s*.22,y,hz+.1),(s*.47,y+(.04 if y<0 else -.12),1.12),(s*.46,y+(0 if y<0 else .06),.62),(s*.46,y,.22),(s*.46,y,.0)]);[setattr(ball(.05,plain((.30,.27,.23),.6),(s*.46+q*.10,y-.205+.02*abs(q),.05),(1,.6,.9)),'parent',e) for q in(-1,0,1)]
    limb([(0,1.70,2.35),(0,1.95,1.9),(0,1.95,1.25)],[.05,.035,.02],sk,e)
    def pose(t,flap=.5):
        HD.rotation_euler=(rad(2*math.sin(t*1.1)),0,rad(4*math.sin(t*.7)));w=.10*math.sin(t*1.6);TR.set([(0,-.55,-.18),(0,-.80,-.52),(w*.3,-.92,-.98),(w*.7,-.95,-1.45),(w*1.2,-.93,-1.85),(w*1.6,-1.02,-2.15),(w*1.8,-1.22,-2.20)])
        for o,s in E_: o.rotation_euler=(0,0,s*rad(28-22*flap+13*math.sin(t*3.2)))
    e.scale=[H]*3;return e,pose
def fin(pts,mat,parent,loc,th=.10,sub=2):  # flat blade from an outline (x,y); thick in the middle
    me=bpy.data.meshes.new('fin');bm=bmesh.new();v=[bm.verts.new((*p,0)) for p in pts];bm.faces.new(v);bmesh.ops.triangulate(bm,faces=bm.faces[:]);bm.to_mesh(me);bm.free();me.attributes.new('rest','FLOAT_VECTOR','POINT').data.foreach_set('vector',np.array([(*p,.4) for p in pts],np.float32).ravel());o=obj(me,mat,loc,smooth=True);o.parent=parent;q=o.modifiers.new('s','SOLIDIFY');q.thickness=th;q.offset=0;q=o.modifiers.new('r','REMESH');q.mode='VOXEL';q.voxel_size=th*.33;q.use_smooth_shade=True;q=o.modifiers.new('m','SMOOTH');q.iterations=6;q.factor=.6;return o
def whale(H=1.0):  # humpback, 14 m, faces -y; pose(t) swims
    sk=hide_((.020,.026,.034),(.050,.060,.072),.6,9,.25,.02,.42,(-.62,(.50,.54,.56)),wet=.4);e=empty();rows=[(-7.0,.05,.10,.08),(-6.8,.05,.55,.36,2.4),(-6.0,.06,.95,.72,2.4),(-4.6,-.02,1.30,1.20,2.2),(-3.0,-.08,1.52,1.52),(-1.0,-.05,1.45,1.50),(1.2,.06,1.05,1.18),(3.2,.20,.62,.80),(5.0,.28,.30,.44),(6.3,.30,.16,.22),(6.7,.30,.05,.08)]
    def dents(v,s):  # throat grooves and jaw line
        y=s.P[:,0][:,None];g=np.clip(-np.sin(s.a)-.12,0,1)[None]**.4*np.clip((-.6-y)/1.2,0,1)*np.clip((y+6.9)/.6,0,1);v[:,:,2]+=.055*np.sin(s.a*46)[None]*g;v[:,:,0]*=1+.012*np.sin(s.a*46)[None]*g;return v
    B=Sweep(rows,sk,e,150,120,dents);st0=B.P[:,0];P1=[(0,0),(.5,-.30),(1.8,-.42),(3.2,-.05),(4.0,.62),(4.05,.85),(3.0,.75),(1.6,.62),(.4,.62),(0,.5)];FN_=[]
    for s in(-1,1): f=empty();f.parent=e;fin([(s*x,y) for x,y in P1],sk,f,(0,0,0),.20);FN_.append((f,s));k=ball(.065,plain((.01,.01,.012),.06,0,1),(s*1.12,-4.75,-.38));k.parent=e
    TF=empty();TF.parent=e;fin([(0,-.35),(.6,-.15),(1.6,.25),(2.35,.95),(2.3,1.08),(1.3,.90),(.4,.82),(0,.62),(-.4,.82),(-1.3,.90),(-2.3,1.08),(-2.35,.95),(-1.6,.25),(-.6,-.15)],sk,TF,(0,0,0),.17);D_=empty();D_.parent=e;d=fin([(0,-.7),(.45,.2),(.55,.55),(.25,.42),(0,.5)],sk,D_,(0,0,0),.12);d.rotation_euler=(0,rad(-90),0);rn=np.random.default_rng(1);[setattr(ball(.045,sk,(rn.uniform(-.55,.55),rn.uniform(-6.7,-5.4),.42+.10*rn.random()),(1,1,.7)),'parent',e) for _ in range(22)]
    def pose(t):
        k=np.clip((st0+1)/7.7,0,1);B.bend(0*k,.95*k**1.8*np.sin(t*1.5-k*1.6));c,i=B.at(6.45);TF.location=c;TF.rotation_euler=(rad(24*math.cos(t*1.5-1.9)),0,0);c,i=B.at(2.3);D_.location=c+V((0,0,.90))
        for f,s in FN_: f.location=(s*1.28,-3.0,-.62);f.rotation_euler=(rad(8),s*rad(24+9*math.sin(t*1.1)),s*rad(22+6*math.sin(t*.9)))
    e.scale=[H]*3;return e,pose
def feathers(o,n,size,mat,comb=(0,1,-.2),lift=.18,seed=0,mask=None,parent=None,asp=.5):
    from bugs import surf
    rn=np.random.default_rng(seed);v,t=surf(o);P=v[t];nn=np.cross(P[:,1]-P[:,0],P[:,2]-P[:,0]);ar=np.linalg.norm(nn,axis=1);nn/=np.maximum(ar,1e-12)[:,None];c=P.mean(1);w=ar*(np.clip(mask(c),0,1) if mask else 1);f=rn.choice(len(t),n,p=w/w.sum());N=nn[f];cen=v.mean(0);N[((c[f]-cen)*N).sum(1)<0]*=-1;cb=np.array(comb,float);d=cb-N*(N@cb)[:,None];d/=np.maximum(np.linalg.norm(d,axis=1),1e-6)[:,None];d+=rn.normal(0,.10,d.shape)+N*lift
    d/=np.linalg.norm(d,axis=1)[:,None];u=np.cross(N,d);u/=np.linalg.norm(u,axis=1)[:,None];L=size*rn.uniform(.75,1.25,n)[:,None];p=c[f]+N*size*.02;S_=[(0,.12),(.30,.42),(.62,.50),(.88,.30),(1,0)];V_=[p+d*L*a+u*L*asp*b-N*L*.10*a*a for a,b in S_]+[p+d*L*a-u*L*asp*b-N*L*.10*a*a for a,b in S_[-2::-1]];k=len(V_);v=np.stack(V_,1).reshape(-1,3);me=bpy.data.meshes.new('fe');me.from_pydata(v.tolist(),[],[tuple(range(i*k,i*k+k)) for i in range(n)]);q=obj(me,mat);q.parent=parent or o.parent;return q
def hen(s=1.0,a=(.21,.062,.016),b=(.42,.155,.045)):  # 42 cm tall, faces -y; pose(t,turn,peck 0..1,nod)
    sk=plain(tuple(q*.6 for q in a),.8);e=empty();fm=land.leafmat(a,b);dk=land.leafmat((.045,.022,.014),(.16,.065,.025));rd=land.ground((.55,.020,.014),(.40,.012,.010),60,.002,.45);ye=land.ground((.55,.30,.06),(.42,.20,.04),120,.0015,.55)
    bd=land.meta([(0,.01,.215,.090,.90,1.15,1),(0,-.055,.225,.080,.92,1,1.05),(0,.08,.225,.070,.85,1.2,1),(0,.150,.265,.045,.6,1.1,1.2),(0,-.085,.270,.052,.9,.9,1.2)],sk,.009);bd.parent=e;feathers(bd,7500,.027,fm,(0,1,-.25),.16,1,asp=.42);feathers(bd,900,.034,fm,(0,.4,-1),.12,5,lambda P:(P[:,2]<.19)*1.0,asp=.6)
    for q in(-1,1): w=land.meta([(q*.082,-.01,.225,.050,.35,1.25,1),(q*.080,.055,.215,.040,.35,1.4,.9),(q*.070,.105,.210,.026,.35,1.5,.8)],sk,.007);w.parent=e;feathers(w,900,.036,dk,(0,1,-.18),.08,2+q,asp=.34)
    rn=np.random.default_rng(4)
    for i in range(16): u=i/15;x=(-1)**i*(.008+.020*u);d=V((x*3.0,.55+.35*u,.95-.75*u)).normalized();P=V((x,.150,.270));me=land.leafmesh(np.array([list(P+d*.02*j) for j in range(3)]),np.array([list(d)]*3),.125,dk,i,.34);me.parent=e
    HD=empty();HD.parent=e;hd=land.meta([(0,0,.012,.030,.92,1.05,1),(0,-.014,.010,.022),(0,.004,-.015,.026)],sk,.004);hd.parent=HD;feathers(hd,2200,.0095,fm,(0,1,-.3),.12,7,lambda P:(P[:,1]>-.022)*1.0)
    for q in(-1,1):
        f=ball(.017,rd,(q*.0195,-.016,.012),(.5,1,1));f.parent=HD;k=ball(.0062,plain((.80,.33,.05),.05,0,1),(q*.0275,-.018,.017),(.6,1,1));k.parent=HD;k=ball(.0034,plain((.004,.003,.003),.03,0,1),(q*.0310,-.019,.017),(.5,1,1));k.parent=HD;o=land.meta([(q*.008,-.030,-.022,.0085,.6,1,1.3),(q*.009,-.030,-.036,.0100,.55,1,1.3)],rd,.0022);o.parent=HD
    c=land.meta([(0,-.034+.0125*i,.043+.010*math.sin(math.pi*(i+.6)/5.2)+(.007 if i%2==0 else 0),.0085,.42,1,1.5 if i%2==0 else 1.1) for i in range(6)],rd,.0022);c.parent=HD;k=limb([(0,-.028,.010),(0,-.043,.007),(0,-.056,-.002)],[.0105,.0078,.0016],ye,HD);k=limb([(0,-.026,.000),(0,-.040,-.002),(0,-.049,-.004)],[.008,.0055,.0015],ye,HD)
    NK=Limb([.046,.038,.030,.026],sk,e,20,5);NF=[]
    for q in(-1,1):
        limb([(q*.036,.020,.150),(q*.038,.030,.095),(q*.038,.016,.012)],[.026,.0085,.0070],ye,e)
        for a in(-32,0,32): d=V((math.sin(rad(a)),-math.cos(rad(a)),0));limb([V((q*.038,.016,.010)),V((q*.038,.016,.009))+d*.030,V((q*.038,.016,.004))+d*.056],[.0065,.0052,.0020],ye,e)
        limb([(q*.038,.016,.010),(q*.038,.045,.004)],[.0055,.002],ye,e)
    st=[]
    def pose(t,turn=0,peck=0,nod=0):
        a0=V((0,-.080,.270));a1=V((.03*math.sin(rad(turn)),lr(-.115,-.210,peck),lr(.390,.075,peck)));NK.set([a0+V((0,.03,-.02)),a0.lerp(a1,.35)+V((0,-.012,.0)),a0.lerp(a1,.75),a1+V((0,.004,0))]);HD.location=a1;HD.rotation_euler=(rad(nod+55*peck),0,rad(turn))
        if not st:
            q=feathers(NK.o,4200,.026,fm,(0,.30,-1),.13,9,parent=e,asp=.24);st.append((q,_co(q).copy(),a0,a1.copy()))
        q,c,b0,b1=st[0];k=np.clip((c[:,2]-b0.z)/(b1.z-b0.z),0,1)[:,None];d=np.array(a1-b1)[None]*k**1.2;q.data.vertices.foreach_set('co',(c+d).astype(np.float32).ravel());q.data.update()
    e.scale=[s]*3;return e,pose
SHAPES=dict(trex=[(-.95,.62),(-.98,.80),(-.80,.95),(-.50,.97),(-.32,.86),(-.22,.66),(.05,.50),(.35,.34),(.70,.30),(1.05,.38),(1.08,.30),(.80,.10),(.48,-.02),(.36,-.18),(.40,-.42),(.44,-.72),(.22,-.74),(.16,-.45),(.02,-.24),(-.08,-.45),(-.06,-.74),(-.30,-.74),(-.30,-.40),(-.30,-.08),(-.38,.10),(-.56,.04),(-.60,.14),(-.44,.26),(-.46,.44),(-.62,.56)],
 sauro=[(-1.05,.78),(-1.02,.94),(-.82,.97),(-.70,.84),(-.62,.50),(-.40,.26),(0,.34),(.36,.26),(.70,.04),(1.10,-.10),(1.08,-.20),(.64,-.18),(.42,-.24),(.44,-.68),(.22,-.70),(.18,-.34),(-.16,-.36),(-.18,-.70),(-.40,-.70),(-.42,-.26),(-.66,-.02),(-.82,.40),(-.88,.70)],
 steg=[(-1.05,-.16),(-1.0,.02),(-.72,.06),(-.60,.30),(-.44,.26),(-.34,.56),(-.16,.42),(0,.76),(.18,.46),(.38,.58),(.46,.26),(.66,.28),(.72,.06),(1.08,.02),(1.08,-.08),(.60,-.22),(.44,-.34),(.42,-.66),(.20,-.66),(.16,-.38),(-.24,-.38),(-.28,-.66),(-.50,-.66),(-.52,-.32),(-.78,-.22)])
@once
def crumb():
    m,t,b=newmat('crumb');N=t.nodes;L=t.links;tc=N.new('ShaderNodeTexCoord');n=N.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=90;n.inputs['Detail'].default_value=8;L.new(tc.outputs['Object'],n.inputs[0]);q=N.new('ShaderNodeValToRGB');E=q.color_ramp.elements;E[0].position=.34;E[1].position=.68;E[0].color=(.30,.105,.018,1);E[1].color=(.72,.38,.10,1);L.new(n.outputs[0],q.inputs[0]);L.new(q.outputs[0],b.inputs['Base Color']);v=N.new('ShaderNodeTexVoronoi');v.inputs['Scale'].default_value=420;L.new(tc.outputs['Object'],v.inputs['Vector']);_nm(b,L,v.outputs[0],-.8,.0012);b.inputs['Roughness'].default_value=.55;b.inputs['Coat Weight'].default_value=.12;return m
def nugget(kind='trex',s=.030,seed=0):  # crumbed dinosaur nugget, about 6 cm long, lies flat, centre at the origin
    cu=bpy.data.curves.new('n','CURVE');cu.dimensions='2D';cu.fill_mode='BOTH';cu.extrude=s*.24;p=cu.splines.new('POLY');P=SHAPES[kind];p.points.add(len(P)-1);[setattr(q,'co',(x*s,y*s,0,1)) for q,(x,y) in zip(p.points,P)];p.use_cyclic_u=True;o=link(bpy.data.objects.new('n',cu));bpy.context.view_layer.update();me=bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get()));bpy.data.objects.remove(o);o=obj(me,crumb(),smooth=True);r=o.modifiers.new('r','REMESH');r.mode='VOXEL';r.voxel_size=s*.045;q=o.modifiers.new('s','SMOOTH');q.iterations=14;q.factor=.6;land.bake(o)
    v=_co(o).copy();rn=V((seed*3.3,seed*1.7,0));k=np.array([noise.fractal(V(x)*260+rn,1,2,4) for x in v]);k2=np.array([noise.noise(V(x)*900+rn) for x in v]);nn=np.empty(len(v)*3,np.float32);o.data.vertex_normals.foreach_get('vector',nn);v+=nn.reshape(-1,3)*(k*.0011+np.maximum(0,k2)*.0011)[:,None];o.data.vertices.foreach_set('co',v.astype(np.float32).ravel());o.data.update();return o
def ferns(P,size=.9,seed=0,mat=None):  # ferns at points P (x,y,z): fronds as one leaf mesh
    rn=np.random.default_rng(seed);p=[];d=[];st=[]
    for q in P:
        n=int(rn.integers(9,14));s=size*rn.uniform(.7,1.25)
        for i in range(n):
            a=i/n*6.28+rn.normal(0,.2);o=np.array([math.cos(a),math.sin(a),0]);el=rn.uniform(.75,1.15);u=np.linspace(.10,1,34);L_=s*rn.uniform(.8,1.1);r=L_*u*math.cos(el)*(1+.5*u);z=L_*(u*math.sin(el)*1.15-.62*u**2.4);c=np.array(q)+o*r[:,None]+np.array([0,0,1.])*z[:,None];tg=np.gradient(c,axis=0);tg/=np.linalg.norm(tg,axis=1)[:,None];sd=np.cross(tg,[0,0,1.]);sd/=np.linalg.norm(sd,axis=1)[:,None]+1e-9;w=(np.sin(np.pi*np.clip(.10+.9*(1-u)**.75,0,1))**.7)[:,None]*L_*.24+.004
            for k in(-1,1): p.append(c);d.append((sd*k*.95+tg*.42+[0,0,-.10])*w)
    p=np.concatenate(p);d=np.concatenate(d);l=np.linalg.norm(d,axis=1)[:,None];dn=d/l;up_=np.cross(dn,np.cross([0,0,1.],dn));wd=np.cross(dn,up_);wd/=np.linalg.norm(wd,axis=1)[:,None]+1e-9;v=np.stack([p,p+d*.45+wd*l*.13,p+d,p+d*.45-wd*l*.13],1).reshape(-1,3);n=len(p);me=bpy.data.meshes.new('fern');me.from_pydata(v.tolist(),[],[(4*i,4*i+1,4*i+2,4*i+3) for i in range(n)]);return obj(me,mat or land.leafmat((.030,.095,.015),(.085,.19,.035)))
def conifer(loc,h=16,seed=0,mat=None,n=2600):  # tall old pine or monkey-puzzle shape: bare trunk, layered top
    rn=np.random.default_rng(seed);bk=land.ground((.10,.062,.040),(.055,.036,.025),5,.05);P=[cyl(h*.024,h*.007,h,bk,(0,0,h/2),n=14)];p=[];d=[]
    for i in range(int(17)):
        z=h*(.38+.62*i/17);R=h*.23*(1-i/19)**.8;m=6
        for j in range(m):
            a=rn.uniform(0,6.28);e_=V((math.cos(a),math.sin(a),0))*R*rn.uniform(.75,1.1);P.append(tube([(0,0,z),V((0,0,z+R*.12))+e_*.5,V((0,0,z-R*.05))+e_],h*.0022,bk));k=n//(17*m);u=rn.uniform(.25,1.05,k);p.append(np.array([0,0,z])+np.outer(u,[e_.x,e_.y,0])+np.outer(np.sin(np.pi*u)*.12-.05*u,[0,0,R])+rn.normal(0,R*.055,(k,3)));d.append(rn.normal(0,.55,(k,3))+[e_.x/R,e_.y/R,.25])
    P.append(land.leafmesh(np.concatenate(p),np.concatenate(d),h*.036,mat or land.leafmat((.018,.055,.018),(.045,.10,.030)),seed,.22));return par(P,empty(loc))
def skyrock(r=1.0,loc=(0,0,0),seed=4):  # the asteroid: dark, pitted
    o=land.rock(r,loc,seed,land.ground((.150,.128,.108),(.070,.060,.052),2.2,.06,fine=30),(1,.86,.80));v=_co(o).copy();rn=np.random.default_rng(seed);C=rn.normal(size=(46,3));C/=np.linalg.norm(C,axis=1)[:,None];l=np.linalg.norm(v,axis=1)[:,None];n=v/l;v=n*l**.55*(1+.05*np.array([noise.noise(V(x)*2.1) for x in n]))[:,None];k=np.zeros(len(v))
    for c in C: a=rn.uniform(.05,.24)*rn.random()**.5;x=np.arccos(np.clip(n@c,-1,1))/a;k+=a*(np.where(x<1,-.34*(1-x*x),0)+.13*np.exp(-((x-1.05)/.20)**2))
    o.data.vertices.foreach_set('co',(v*(1+k)[:,None]).astype(np.float32).ravel());o.data.update();return o
class Burn:
    """turns objects to dust: b=Burn(objs, n, size); b.set(k) k 0 = whole, 1 = gone. The skin breaks up and specks drift off. Call set after posing."""
    def __init__(s,objs,n=5000,size=.02,drift=(.9,.1,.5),sc=2.2,col=(.40,.33,.26),seed=0,spread=1.0):
        from bugs import surf
        s.V=[];C={};bpy.context.scene.cycles.transparent_max_bounces=24;P=[]
        for o in objs:
            if o.type not in('MESH','CURVES','CURVE'): continue
            for sl in o.material_slots:
                m=sl.material
                if not m: continue
                if m.name not in C:
                    q=m.copy();C[m.name]=q;t=q.node_tree;N=t.nodes;L=t.links;out=[x for x in N if x.type=='OUTPUT_MATERIAL'][0];src=out.inputs[0].links[0].from_socket;ge=N.new('ShaderNodeNewGeometry');z=N.new('ShaderNodeTexNoise');z.inputs['Scale'].default_value=sc;z.inputs['Detail'].default_value=7;z.inputs['Roughness'].default_value=.7;L.new(ge.outputs['Position'],z.inputs[0]);k=N.new('ShaderNodeValue');g=N.new('ShaderNodeMath');g.operation='LESS_THAN';L.new(z.outputs[0],g.inputs[0]);L.new(k.outputs[0],g.inputs[1]);tr=N.new('ShaderNodeBsdfTransparent');x=N.new('ShaderNodeMixShader');L.new(g.outputs[0],x.inputs[0]);L.new(src,x.inputs[1]);L.new(tr.outputs[0],x.inputs[2]);L.new(x.outputs[0],out.inputs[0]);s.V.append(k.outputs[0])
                sl.link='OBJECT';sl.material=C[m.name]
            if o.type=='MESH' and not o.hide_render: P.append(o)
        s.o=[o for o in objs if hasattr(o,'hide_render')];s.src=P;n=int(n*2.2);s.n=n;s.size=size*1.25;s.dr=np.array(drift,float);s.sp=spread;s.p=None;s.seed=seed;me=bpy.data.meshes.new('dust');q=np.array([(1,0,0),(-1,0,0),(0,1,0),(0,-1,0),(0,0,1),(0,0,-1)],float);s.q=q;f=[(0,2,4),(2,1,4),(1,3,4),(3,0,4),(2,0,5),(1,2,5),(3,1,5),(0,3,5)];me.from_pydata([(0,0,0)]*(6*n),[],[tuple(6*i+a for a in b) for i in range(n) for b in f]);s.d=obj(me,plain(tuple(q*.55 for q in col),.9));s.sc=sc
    def sample(s):
        rn=np.random.default_rng(s.seed);dg=bpy.context.evaluated_depsgraph_get();A=[]
        for o in s.src:
            e=o.evaluated_get(dg);me=e.to_mesh();v=np.empty(len(me.vertices)*3,np.float32);me.vertices.foreach_get('co',v);M=np.array(o.matrix_world);v=v.reshape(-1,3)@M[:3,:3].T+M[:3,3];ex=np.linalg.norm(v.max(0)-v.min(0));k=max(12,int(1200*min(1,ex)));A.append((v[rn.integers(0,len(v),k)],ex));e.to_mesh_clear()
        w=np.concatenate([np.full(len(a),x*x/len(a)) for a,x in A]);a=np.concatenate([a for a,_ in A]);i=rn.choice(len(a),s.n,p=w/w.sum());s.p=a[i]+rn.normal(0,s.size,(s.n,3));s.v=rn.normal(0,.35,(s.n,3))*s.sp+s.dr;s.r=rn.uniform(.35,1.2,s.n)*s.size;s.t0=np.array([.5+.62*noise.fractal(V(x)*s.sc,1,2,3) for x in s.p]);s.t0=np.clip((s.t0-s.t0.min())/(np.ptp(s.t0)+1e-6),0,1)*.62
    def set(s,k):
        for v in s.V: v.default_value=lr(.12,.92,min(1,k/.72)) if k>0 else -1
        s.d.hide_render=k<=0 or k>=1
        for o in s.src: o.hide_render=k>.80
        for o in s.o:
            if o.type in('CURVES','CURVE'): o.hide_render=k>.74
        if 0<k<1:
            if s.p is None: bpy.context.view_layer.update();s.sample()
            u=np.clip((k-s.t0)/.38,0,1);sz=(s.r*np.where(u>0,np.sin(np.pi*np.minimum(1,.12+u*.88))**.6,0))[:,None];c=s.p+s.v*(u**1.35)[:,None]*s.sp;v=(c[:,None]+s.q[None]*sz[:,None]).reshape(-1,3);s.d.data.vertices.foreach_set('co',v.astype(np.float32).ravel());s.d.data.update()
def kids(e): return [o for o in e.children_recursive]
class Fall:  # snow or ash drifting down in a box around the view
    def __init__(s,n,x,y,z,r,col,v=.6,seed=0,wob=.12):
        rn=np.random.default_rng(seed);s.b=np.array([x,y,z],float);s.p=rn.random((n,3));s.r=r*rn.uniform(.5,1.5,n);s.v=v*rn.uniform(.6,1.4,n);s.a=rn.uniform(0,6.28,n);s.w=wob;me=bpy.data.meshes.new('fl');s.q=np.array([(1,0,0),(-1,0,0),(0,1,0),(0,-1,0),(0,0,.6),(0,0,-.6)],float);f=[(0,2,4),(2,1,4),(1,3,4),(3,0,4),(2,0,5),(1,2,5),(3,1,5),(0,3,5)];me.from_pydata([(0,0,0)]*(6*n),[],[tuple(6*i+a for a in b) for i in range(n) for b in f]);s.o=obj(me,plain(col,.9))
    def set(s,t):
        lo,hi=s.b[:,0],s.b[:,1];c=lo+s.p*(hi-lo);h=hi[2]-lo[2];c[:,2]=lo[2]+(c[:,2]-lo[2]-s.v*t)%h;c[:,0]+=s.w*np.sin(t*1.3+s.a);c[:,1]+=s.w*np.cos(t*1.1+s.a);v=(c[:,None]+s.q[None]*s.r[:,None,None]).reshape(-1,3);s.o.data.vertices.foreach_set('co',v.astype(np.float32).ravel());s.o.data.update()
