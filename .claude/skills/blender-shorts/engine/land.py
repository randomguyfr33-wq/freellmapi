"""Outdoor places and small animals: `from land import *` (brings kit and space too). Metres, z up, camera usually looks along +y."""
from space import *
from space import NT
def pnoise(x,y,seed=0):  # smooth random field, arrays in, about -1..1
    r=np.random.default_rng(seed);G=r.uniform(0,2*np.pi,(256,256));xi=np.floor(x).astype(int);yi=np.floor(y).astype(int);xf=x-xi;yf=y-yi;u=xf**3*(xf*(xf*6-15)+10);v=yf**3*(yf*(yf*6-15)+10)
    def g(a,b): q=G[(xi+a)&255,(yi+b)&255];return np.cos(q)*(xf-a)+np.sin(q)*(yf-b)
    return ((g(0,0)*(1-u)+g(1,0)*u)*(1-v)+(g(0,1)*(1-u)+g(1,1)*u)*v)*1.6
def fbm(x,y,o=5,seed=0,ridge=0):
    s=0;a=1;t=0
    for i in range(o): q=pnoise(x*2**i+i*17.3,y*2**i+i*9.1,seed+i);s=s+a*((1-np.abs(q)*2) if ridge else q);t+=a;a*=.5
    return s/t
def grid(x0,x1,y0,y1,nx,ny,fn,mat,smooth=True):  # height field z=fn(X,Y)
    x=np.linspace(x0,x1,nx);y=np.linspace(y0,y1,ny);X,Y=np.meshgrid(x,y);Z=fn(X,Y);v=np.stack([X,Y,Z],-1).reshape(-1,3);i=np.arange((ny-1)*nx).reshape(ny-1,nx)[:,:-1].ravel();f=np.stack([i,i+1,i+nx+1,i+nx],1);me=bpy.data.meshes.new('gr');me.vertices.add(len(v));me.vertices.foreach_set('co',v.astype(np.float32).ravel());me.loops.add(f.size);me.loops.foreach_set('vertex_index',f.ravel().astype(np.int32));me.polygons.add(len(f));me.polygons.foreach_set('loop_start',np.arange(0,f.size,4,dtype=np.int32));me.update(calc_edges=True);o=obj(me,mat,smooth=smooth);o['n']=(nx,ny);return o
def ground(a,b,sc=3,bump=.03,r=.95,snow=0,fine=60,wet=0,snowc=(.80,.84,.90)):  # two-colour earth, sand or rock; mat.node_tree.nodes['snow'] turns it white
    m,t,p=newmat('ground');T=NT(t);tc=T.n('TexCoord');n=T.n('TexNoise');T.L.new(tc.outputs['Object'],n.inputs[0]);n.inputs['Scale'].default_value=sc;n.inputs['Detail'].default_value=9;n.inputs['Roughness'].default_value=.65;f=T.n('TexNoise');T.L.new(tc.outputs['Object'],f.inputs[0]);f.inputs['Scale'].default_value=fine;f.inputs['Detail'].default_value=5;c=T.mix(T.ss(n.outputs[0],.35,.65),(*a,1),(*b,1));c=T.mix(.5,c,T.mix(f.outputs[0],(.25,.25,.25,1),(1.75,1.75,1.75,1)),'MULTIPLY')
    s=T.n('Value');s.name='snow';s.outputs[0].default_value=snow;g=T.n('NewGeometry');z=T.n('SeparateXYZ');T.L.new(g.outputs['Normal'],z.inputs[0]);k=T.ss(T.m('ADD',T.m('MULTIPLY',s.outputs[0],1.9),T.m('ADD',T.m('MULTIPLY',n.outputs[0],.9),T.m('MULTIPLY',z.outputs[2],.35))),1.45,1.65);T.L.new(T.mix(k,c,(*snowc,1)),p.inputs['Base Color']);p.inputs['Roughness'].default_value=r;p.inputs['Specular IOR Level'].default_value=.2 if not wet else .5
    h=T.m('ADD',T.m('MULTIPLY',n.outputs[0],1.),T.m('MULTIPLY',f.outputs[0],.25));bp=T.n('Bump');bp.inputs['Strength'].default_value=.8;bp.inputs['Distance'].default_value=bump;T.L.new(h,bp.inputs['Height']);T.L.new(bp.outputs[0],p.inputs['Normal']);return m
def setval(m,n,v): m.node_tree.nodes[n].outputs[0].default_value=v
def blades(P,h,mat,w=.004,lean=.35,seed=0,seg=5,var=.35,comb=(0,0)):  # P = roots (n,3); grass, reeds, fur
    P=np.asarray(P,float);n=len(P);r=np.random.default_rng(seed);a=r.uniform(0,2*np.pi,n);L=h*(1+r.uniform(-var,var,n));le=lean*r.uniform(.2,1.3,n);t=np.linspace(0,1,seg)[None,:,None];d=np.stack([np.cos(a)*le+comb[0],np.sin(a)*le+comb[1],np.zeros(n)],1)[:,None];u=np.array([0,0,1.])[None,None];q=P[:,None]+L[:,None,None]*(u*(t-.18*t**3*le[:,None,None])+d*t**2);cu=bpy.data.hair_curves.new('gr');cu.add_curves([seg]*n);cu.attributes['position'].data.foreach_set('vector',q.reshape(-1,3).astype(np.float32).ravel());ra=cu.attributes.get('radius') or cu.attributes.new('radius','FLOAT','POINT');ra.data.foreach_set('value',np.tile(np.linspace(1,.12,seg)*w,n).astype(np.float32));cu.materials.append(mat);return link(bpy.data.objects.new('gr',cu))
def grassmat(a=(.05,.12,.02),b=(.16,.22,.05),r=.6): 
    m,t,p=newmat('grass');T=NT(t);i=T.n('HairInfo');T.L.new(T.mix(T.m('MULTIPLY',i.outputs['Random'],1.),(*a,1),(*b,1)),p.inputs['Base Color']);p.inputs['Roughness'].default_value=r;p.inputs['Specular IOR Level'].default_value=.2;return m
class Sea:  # rolling water; call .set(t, amp) every frame, amp 0 = flat calm, 1 = heavy sea
    def __init__(s,x0,x1,y0,y1,nx=240,ny=320,z=0,col=(.004,.030,.045),wind=(0,-1),seed=1,big=9,near=None,foam=1):
        s.z=z;y=np.linspace(0,1,ny)**(near or 1)*(y1-y0)+y0;s.X,s.Y=np.meshgrid(np.linspace(x0,x1,nx),y);s.fo=foam
        m,t,p=newmat('sea');T=NT(t);p.inputs['Roughness'].default_value=.09;p.inputs['IOR'].default_value=1.33;p.inputs['Specular IOR Level'].default_value=.5;tc=T.n('TexCoord');H=0
        for i,(sc,k) in enumerate(((.9,1.),(3.2,.45),(11,.16))): n=T.n('TexNoise',noise_dimensions='4D');n.name=f'rip{i}';T.L.new(tc.outputs['Object'],n.inputs['Vector']);n.inputs['Scale'].default_value=sc;n.inputs['Detail'].default_value=4;H=T.m('ADD',H,T.m('MULTIPLY',n.outputs[0],k)) if i else n.outputs[0]
        bp=T.n('Bump');bp.name='rip';bp.inputs['Strength'].default_value=1;bp.inputs['Distance'].default_value=.05;T.L.new(H,bp.inputs['Height']);T.L.new(bp.outputs[0],p.inputs['Normal']);at=T.n('Attribute');at.attribute_name='foam';fn=T.n('TexNoise');T.L.new(tc.outputs['Object'],fn.inputs[0]);fn.inputs['Scale'].default_value=5;fn.inputs['Detail'].default_value=8;f=T.ss(T.m('ADD',at.outputs['Fac'],T.m('MULTIPLY',fn.outputs[0],.55)),.62,.88);T.L.new(T.mix(f,(*col,1),(.55,.60,.64,1)),p.inputs['Base Color']);T.L.new(T.m('ADD',.09,T.m('MULTIPLY',f,.6)),p.inputs['Roughness'])
        s.mat=m;s.o=grid(x0,x1,y0,y1,nx,ny,lambda X,Y:X*0,m);s.o.data.attributes.new('foam','FLOAT','POINT');r=np.random.default_rng(seed);W=V((*wind,0)).normalized();a0=math.atan2(W.y,W.x);s.w=[]
        for i in range(26): L=big*.80**i;a=a0+r.normal(0,.45+.02*i);k=2*math.pi/L;s.w.append((k*math.cos(a),k*math.sin(a),math.sqrt(9.81*k),.042*L**.92*r.uniform(.6,1),r.uniform(0,6.28),k)) if L>.35 else None
        s.set(0,1)
    def h(s,X,Y,t,amp): return sum(A*amp*np.cos(kx*X+ky*Y-w*t+p) for kx,ky,w,A,p,k in s.w)
    def set(s,t,amp=1,z=None):
        X=s.X.copy();Y=s.Y.copy();Z=np.zeros_like(X);J=np.zeros_like(X)
        for kx,ky,w,A,p,k in s.w: q=kx*s.X+ky*s.Y-w*t+p;c,sn=np.cos(q)*A*amp,np.sin(q)*A*amp;Z+=c;X-=kx/k*sn*.85;Y-=ky/k*sn*.85;J+=c*k
        me=s.o.data;me.vertices.foreach_set('co',np.stack([X,Y,Z+(s.z if z is None else z)],-1).astype(np.float32).ravel());me.attributes['foam'].data.foreach_set('value',np.clip((J-.75)*1.3*s.fo,0,1).astype(np.float32).ravel());me.update()
        for n in s.mat.node_tree.nodes:
            if n.name.startswith('rip') and n.type=='TEX_NOISE': n.inputs['W'].default_value=t*(.25+.15*int(n.name[3:4]))
        s.mat.node_tree.nodes['rip'].inputs['Distance'].default_value=.015+.05*min(1,amp)
def daysky(el=35,az=40,s=.12,power=4.2,cloud=.5,hz=0,dust=1.0,seed=0,col=None):  # blue sky with soft clouds + a sun lamp; el/az in degrees, az 0 = straight ahead (+y), 90 = right
    w=bpy.data.worlds.new('w');bpy.context.scene.world=w;w.use_nodes=True;T=NT(w.node_tree);b=T.N['Background'];k=T.n('TexSky');k.sky_type='MULTIPLE_SCATTERING';k.sun_disc=False;k.sun_elevation=rad(max(el,1));k.sun_rotation=rad(az);k.aerosol_density=dust;c=k.outputs[0]
    if cloud: tc=T.n('TexCoord');x=T.n('SeparateXYZ');T.L.new(tc.outputs['Generated'],x.inputs[0]);z=T.m('ADD',T.m('MAXIMUM',x.outputs[2],0.),.12);cx=T.n('CombineXYZ');T.L.new(T.m('DIVIDE',x.outputs[0],z),cx.inputs[0]);T.L.new(T.m('DIVIDE',x.outputs[1],z),cx.inputs[1]);cx.inputs[2].default_value=seed*3.7;n=T.n('TexNoise');T.L.new(cx.outputs[0],n.inputs[0]);n.inputs['Scale'].default_value=.75;n.inputs['Detail'].default_value=9;n.inputs['Roughness'].default_value=.58;f=T.m('MULTIPLY',T.ss(n.outputs[0],.62-.2*cloud,.80-.1*cloud),T.ss(x.outputs[2],.0,.12));g=T.m('MULTIPLY',7.*min(1,max(.12,math.sin(rad(max(el,2)))*1.6)),1.);cc=T.n('CombineColor');T.L.new(g,cc.inputs[0]);T.L.new(T.m('MULTIPLY',g,.97),cc.inputs[1]);T.L.new(T.m('MULTIPLY',g,.98),cc.inputs[2]);c=T.mix(f,c,cc.outputs[0])
    T.L.new(c,b.inputs[0]);b.inputs[1].default_value=s;w.cycles.sampling_method='NONE' if s<.02 else 'AUTOMATIC';d=V((math.sin(rad(az))*math.cos(rad(el)),math.cos(rad(az))*math.cos(rad(el)),math.sin(rad(el))));warm=cl(1-el/28);return sunlight(d,power,col or (1,.95-.33*warm,.86-.55*warm),1.2),b
def leafmesh(P,D,size,mat,seed=0,asp=.45):  # many small leaves: points P, directions D
    n=len(P);r=np.random.default_rng(seed);D=np.asarray(D,float);D/=np.linalg.norm(D,axis=1)[:,None]+1e-9;u=np.cross(D,r.normal(size=(n,3)));u/=np.linalg.norm(u,axis=1)[:,None]+1e-9;L=size*r.uniform(.6,1.3,n)[:,None];P=np.asarray(P,float);v=np.stack([P,P+D*L*.5+u*L*asp*.5,P+D*L,P+D*L*.5-u*L*asp*.5],1).reshape(-1,3);me=bpy.data.meshes.new('lf');me.from_pydata(v.tolist(),[],[(4*i,4*i+1,4*i+2,4*i+3) for i in range(n)]);return obj(me,mat)
def leafmat(a=(.035,.10,.018),b=(.10,.19,.04)):
    m,t,p=newmat('leaf');T=NT(t);g=T.n('NewGeometry');T.L.new(T.mix(g.outputs['Random Per Island'],(*a,1),(*b,1)),p.inputs['Base Color']);p.inputs['Roughness'].default_value=.55;p.inputs['Specular IOR Level'].default_value=.3;return m
def tree(loc=(0,0,0),h=6,seed=0,mat=None,leaves=5000,bark=None,crown=.36):
    r=np.random.default_rng(seed);bark=bark or ground((.09,.055,.03),(.05,.03,.018),8,.02);P=[];tips=[]
    def br(p,d,l,rr,k):
        q=[p]
        for i in range(3): d=(d+V(r.normal(0,.13,3))+V((0,0,.05))).normalized();p=p+d*l/3;q.append(p)
        P.append(tube(q,rr,bark))
        if k==0 or k==1: tips.extend([(q[1],l),(q[2],l),(p,l)])
        if k:
            for i in range(3+(k>1)): a=r.uniform(0,6.28);e=(d*.75+V((math.cos(a),math.sin(a),r.uniform(.0,.5)))*.8).normalized();br(q[2] if i%2 else p,e,l*.66,rr*.52,k-1)
    br(V((0,0,0)),V((0,0,1)),h*.42,h*.026,3)
    if leaves: c=np.array([t[0] for t in tips]);ix=r.integers(0,len(c),leaves);p=c[ix]+r.normal(0,h*.045,(leaves,3));P.append(leafmesh(p,r.normal(size=(leaves,3))+[0,0,-.3],h*.028,mat or leafmat(),seed))
    return par(P,empty(loc))
def palm(loc=(0,0,0),h=6,lean=.9,seed=0,az=0,mat=None):
    r=np.random.default_rng(seed);bark=ground((.22,.15,.09),(.12,.08,.05),14,.03);a=rad(az);top=V((math.cos(a)*lean,math.sin(a)*lean,h));P=[tube([V((0,0,0)),V((math.cos(a)*lean*.25,math.sin(a)*lean*.25,h*.45)),V((math.cos(a)*lean*.65,math.sin(a)*lean*.65,h*.8)),top],.115,bark)];p=[];d=[];rib=plain((.16,.20,.06),.6)
    for i in range(17):
        b=i*2.399+r.uniform(-.2,.2);el=rad(62-i*6.2);L=2.5*r.uniform(.85,1.1);o=V((math.cos(b),math.sin(b),0));pts=[]
        for k in range(9): u=k/8;pts.append(top+o*(L*u*math.cos(el)*(1-.18*u))+V((0,0,L*(u*math.sin(el)-1.05*u*u))))
        P.append(tube(pts,.012,rib))
        for k in range(110):
            u=.12+.88*k/110;j=min(7,int(u*8));q=pts[j].lerp(pts[j+1],u*8-j);tg=(pts[j+1]-pts[j]).normalized();s=tg.cross(V((0,0,1))).normalized()*(1 if k%2 else -1);p.append(q);d.append((s*.9+tg*.55+V((0,0,-.45-.4*u)))*(math.sin(math.pi*(.12+.85*u))**.6))
    n=len(p);D=np.array([list(x) for x in d]);l=np.linalg.norm(D,axis=1);me=leafmesh(np.array([list(x) for x in p]),D,.62,mat or leafmat((.05,.13,.02),(.13,.24,.05)),seed,.085);P.append(me);P+=[ball(.10,plain((.10,.055,.025),.6),top+V((.13*math.cos(q),.13*math.sin(q),-.16))) for q in(.3,2.2,4.4)];return par(P,empty(loc))
def rock(r=.4,loc=(0,0,0),seed=0,mat=None,sc=(1,.8,.6)):
    me=bpy.data.meshes.new('rk');bm=bmesh.new();bmesh.ops.create_icosphere(bm,subdivisions=5,radius=1);o=V((seed*3.1,seed*1.7,0))
    for v in bm.verts: n=v.co.normalized();q=n*1.2+o;v.co=n*(1+.42*noise.fractal(q,1,2,3)+.10*noise.fractal(q*5,1,2,3)-.18*abs(noise.noise(q*2.3)))
    bm.to_mesh(me);bm.free();k=obj(me,mat or ground((.20,.18,.16),(.10,.095,.09),4,.03),loc,smooth=True);k.scale=[r*x for x in sc];k.rotation_euler=(0,0,seed*1.3);return k
def meta(L,mat,res=.02,loc=(0,0,0),k=1.0):  # smooth body from balls: (x,y,z,radius[,sx,sy,sz])  merged by voxels
    B=[]
    for q in L: x,y,z,r=q[:4];s=q[4:] or (1,1,1);me=bpy.data.meshes.new('q');bm=bmesh.new();bmesh.ops.create_icosphere(bm,subdivisions=4,radius=r);bmesh.ops.scale(bm,vec=s,verts=bm.verts);bmesh.ops.translate(bm,vec=(x,y,z),verts=bm.verts);bm.to_mesh(me);bm.free();B.append(me)
    bm=bmesh.new();[bm.from_mesh(m) for m in B];me=bpy.data.meshes.new('meta');bm.to_mesh(me);bm.free();o=obj(me,mat,loc,smooth=True);r=o.modifiers.new('r','REMESH');r.mode='VOXEL';r.voxel_size=res;r.use_smooth_shade=True;s=o.modifiers.new('s','SMOOTH');s.iterations=int(7*k);s.factor=.6;return bake(o)
def bake(o):
    bpy.context.view_layer.update();me=bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get()));o.modifiers.clear();o.data=me;me.polygons.foreach_set('use_smooth',[True]*len(me.polygons));return o
def crab(s=1,col=(.50,.10,.03)):  # about 14 cm wide at s=1; returns (empty, pose(t, walk 0..1, claws 0..1))
    m,t,p=newmat('crab');T=NT(t);tc=T.n('TexCoord');n=T.n('TexNoise');T.L.new(tc.outputs['Object'],n.inputs[0]);n.inputs['Scale'].default_value=55;n.inputs['Detail'].default_value=6;T.L.new(T.mix(T.ss(n.outputs[0],.35,.68),(*col,1),(col[0]*1.5,col[1]*3.2,col[2]*3,1)),p.inputs['Base Color']);p.inputs['Roughness'].default_value=.34;p.inputs['Coat Weight'].default_value=.35;bp=T.n('Bump');bp.inputs['Strength'].default_value=.5;bp.inputs['Distance'].default_value=.0015;T.L.new(n.outputs[0],bp.inputs['Height']);T.L.new(bp.outputs[0],p.inputs['Normal']);pale=plain((.62,.42,.28),.4)
    e=empty();b=meta([(0,0,.040,.050,1.15,.80,.42),(.026,-.012,.043,.036,1,.85,.5),(-.026,-.012,.043,.036,1,.85,.5),(0,.022,.036,.034,1.2,.8,.45)],m,.0045);b.parent=e;J=[];blk=plain((.004,.004,.005),.06,0,1)
    for x in(-1,1): k=tube([(x*.017,-.036,.048),(x*.019,-.043,.058),(x*.020,-.046,.068)],.0032,m);k.parent=e;k=ball(.0062,blk,(x*.020,-.047,.071));k.parent=e
    for x in(-1,1):
        for i in range(4):
            a=empty((x*.045,-.018+i*.016,.036));a.parent=e;y=(-.35+i*.30);k=par([tube([(0,0,0),(x*.022,y*.02,.016),(x*.044,y*.045,.020)],.0052,m),tube([(x*.043,y*.045,.020),(x*.060,y*.066,.004)],.0038,m),tube([(x*.060,y*.066,.004),(x*.070,y*.078,-.034)],.0024,pale)],a);J.append((a,x,i))
    C=[]
    for x in(-1,1):
        a=empty((x*.044,-.030,.040));a.parent=e;par([tube([(0,0,0),(x*.026,-.012,.010),(x*.036,-.032,.010)],.0085,m)],a);h=empty((x*.036,-.034,.011),(0,0,x*28));h.parent=a;par([meta([(0,-.016,0,.017,.85,1.25,.75),(-x*.007,-.040,0,.009,.8,1.5,.8),(-x*.008,-.055,0,.0055,.7,1.6,.8)],m,.0032)],h);f=empty((x*.009,-.026,.001));f.parent=h;par([meta([(0,-.006,0,.0075,.8,1.4,.8),(-x*.003,-.021,0,.0052,.75,1.8,.8)],pale,.0026)],f);C.append((a,f,x))
    e.scale=[s]*3
    def pose(t,walk_=0,open_=.5):
        for a,x,i in J: q=t*11+i*1.6+(0 if x>0 else 2.6);a.rotation_euler=(0,-x*walk_*.22*max(0,math.sin(q)),walk_*.22*math.cos(q))
        for a,f,x in C: a.rotation_euler=(rad(6*math.sin(t*2.3+x)),-x*rad(10+16*open_),0);f.rotation_euler=(0,0,x*rad(8+30*open_*(.5+.5*math.sin(t*5+x))))
        b.location.z=.0015*math.sin(t*22)*walk_
    return e,pose
def shorebird(s=1):  # small wader, 22 cm long, faces -x; pose(t, peck 0..1, walk 0..1)
    m,t,p=newmat('bird');T=NT(t);tc=T.n('TexCoord');v=T.n('TexVoronoi');mp=T.n('Mapping');mp.inputs['Scale'].default_value=(48,105,105);T.L.new(tc.outputs['Object'],mp.inputs[0]);T.L.new(mp.outputs[0],v.inputs['Vector']);x=T.n('SeparateXYZ');T.L.new(tc.outputs['Object'],x.inputs[0]);br=T.mix(T.ss(v.outputs['Distance'],.15,.75),(.11,.065,.035,1),(.40,.29,.18,1));T.L.new(T.mix(T.ss(x.outputs[2],-.012,.008),(.66,.64,.60,1),br),p.inputs['Base Color']);p.inputs['Roughness'].default_value=.85;bp=T.n('Bump');bp.inputs['Strength'].default_value=.5;bp.inputs['Distance'].default_value=.002;T.L.new(v.outputs['Distance'],bp.inputs['Height']);T.L.new(bp.outputs[0],p.inputs['Normal']);bl=plain((.02,.018,.016),.35);lg=plain((.30,.24,.08),.5);e=empty();B=empty((0,0,.115));B.parent=e
    meta([(0,0,0,.040,1.35,.86,.90),(.040,0,.004,.030,1.5,.75,.7),(.085,0,.004,.015,2.3,.8,.4),(-.035,0,.008,.031,1,.85,.95)],m,.004).parent=B;H=empty((-.045,0,.020));H.parent=B;meta([(-.004,0,.008,.022,1,.8,1),(-.018,0,.028,.018,.9,.8,1.1),(-.028,0,.046,.0185,1.12,.88,.95)],m,.0035).parent=H;k=cyl(.0042,.0014,.046,bl,(-.068,0,.042),(0,-94,0),n=12);k.parent=H
    for y in(-1,1): ball(.0036,plain((.003,.003,.003),.05,0,1),(-.034,y*.0148,.051)).parent=H
    G=[]
    for y in(-1,1): a=empty((.004,y*.014,.095));a.parent=e;par([tube([(0,0,0),(.010,0,-.045),(-.002,0,-.093)],.0022,lg)]+[tube([(-.002,0,-.093),(-.022,q*.012,-.094)],.0014,lg) for q in(-1,0,1)],a);G.append((a,y))
    e.scale=[s]*3
    def pose(t,peck=0,walk_=0):
        B.rotation_euler=(0,-rad(8+30*peck),0);H.rotation_euler=(0,-rad(52*peck),0);B.location.z=.115+.003*math.sin(t*18)*walk_
        for a,y in G: a.rotation_euler=(0,rad(26*walk_*math.sin(t*13+(0 if y>0 else math.pi))),0)
    return e,pose
def penguin(s=1):  # 1 m tall at s=1, faces -y; pose(t, look -1..1, flap 0..1)
    m,t,p=newmat('pen');T=NT(t);tc=T.n('TexCoord');x=T.n('SeparateXYZ');T.L.new(tc.outputs['Object'],x.inputs[0]);n=T.n('TexNoise');T.L.new(tc.outputs['Object'],n.inputs[0]);n.inputs['Scale'].default_value=90;f=T.m('ADD',T.m('MULTIPLY',x.outputs[1],-1.),T.m('SUBTRACT',T.m('MULTIPLY',n.outputs[0],.02),T.m('ABSOLUTE',T.m('MULTIPLY',x.outputs[0],.55))));T.L.new(T.mix(T.ss(f,.000,.022),(.012,.013,.017,1),(.70,.70,.68,1)),p.inputs['Base Color']);p.inputs['Roughness'].default_value=.6;p.inputs['Sheen Weight'].default_value=.3;dk=plain((.012,.013,.017),.55);or_=plain((.85,.28,.03),.45);e=empty();B=empty();B.parent=e
    meta([(0,0,.20,.17,1,.95,.9),(0,-.01,.38,.185,1,.92,1.2),(0,0,.58,.145,1,.92,1.1),(0,.01,.70,.10,1,1,1.1),(0,.13,.10,.06,1,1.2,.7),(0,-.005,.29,.182,1,.94,1.2),(0,0,.48,.170,1,.92,1.2),(0,.005,.65,.120,1,.96,1.2)],m,.016,k=5).parent=B;H=empty((0,.005,.76));H.parent=B;meta([(0,0,.02,.088,1,1,1),(0,-.005,.10,.092,.96,1.08,.95)],dk,.010).parent=H
    for q in(-1,1): ball(.034,plain((.95,.50,.06),.6),(q*.071,.006,.075),(.55,1,1.5)).parent=H;ball(.011,plain((.004,.004,.004),.05,0,1),(q*.071,-.060,.118)).parent=H
    k=cyl(.024,.004,.13,dk,(0,-.150,.090),(96,0,0),n=16);k.parent=H;k=cyl(.014,.003,.10,or_,(0,-.138,.076),(96,0,0),n=16);k.parent=H;F=[]
    for q in(-1,1): a=empty((q*.150,0,.62));a.parent=B;o=meta([(q*.012,0,-.05,.05,.5,1,1.2),(q*.022,0,-.13,.055,.45,1,1.6),(q*.030,0,-.22,.052,.42,1,1.7),(q*.040,0,-.33,.036,.42,1,1.8)],dk,.009,k=3);o.parent=a;F.append((a,q));ft=meta([(q*.075,-.07,.018,.045,1,1.6,.4),(q*.105,-.13,.012,.022,.8,1.6,.5),(q*.075,-.145,.012,.022,.8,1.6,.5),(q*.045,-.13,.012,.022,.8,1.6,.5)],or_,.008);ft.parent=e
    e.scale=[s]*3
    def pose(t,look=0,flap=0):
        B.rotation_euler=(0,rad(3*math.sin(t*3)),0);H.rotation_euler=(rad(4*math.sin(t*2.1)),0,rad(look*48))
        for a,q in F: a.rotation_euler=(0,-q*rad(10+flap*(30+22*math.sin(t*16))),0)
    return e,pose

def house(loc=(0,0,0),rz=0,w=8,d=7,h=2.9,wall_=(.34,.33,.30),roof=(.07,.06,.06),lit=(1,0,1),power=3.2,floors=1,seed=0):  # family house, front faces -y
    H=h*floors;sd=paint(wall_,.8,.4,40);P=[box(w,d,H,sd,(0,0,H/2),bev=0)];tr=plain((.62,.61,.58),.5);R=1.9;dk=plain((.015,.02,.03),.08,0,.6);wm=glow((1,.60,.26),power);rf=ground(roof,(roof[0]*1.7,roof[1]*1.6,roof[2]*1.5),9,.03);a=math.degrees(math.atan2(R,d/2));L=math.hypot(R,d/2)+.5
    for s_ in(-1,1): P.append(box(w+.8,L,.12,rf,(0,s_*(d/4+.12),H+R/2-.02),(s_*a*-1,0,0),bev=.01))
    me=bpy.data.meshes.new('gb');me.from_pydata([(x,y,z) for x in(-w/2,w/2) for y,z in((-d/2,H),(d/2,H),(0,H+R))],[],[(0,1,2),(3,5,4)]);P.append(obj(me,sd));k=0;P.append(box(.95,.06,2.05,plain((.22,.05,.04),.4),(.0,-d/2-.02,1.03)));P.append(box(1.15,.05,2.2,tr,(0,-d/2-.005,1.1)));P.append(box(1.6,1.0,.14,plain((.3,.3,.3),.8),(0,-d/2-.5,.07)))
    for f in range(floors):
        for x in(-w*.32,w*.32)+((0,) if f else ()):
            on=lit[k%len(lit)];k+=1;z=f*h+1.55;P+=[box(1.35,.05,1.25,tr,(x,-d/2-.01,z)),box(1.15,.03,1.05,wm if on else dk,(x,-d/2-.035,z),bev=0),box(.05,.04,1.05,tr,(x,-d/2-.055,z),bev=0),box(1.15,.04,.05,tr,(x,-d/2-.055,z),bev=0)]
    P.append(box(.7,.7,1.5,paint((.20,.09,.06),.9,.6,30),(w*.28,d*.15,H+R*.75)));return par(P,empty(loc,(0,0,rz)))
def fence(x0,x1,y,mat=None,h=1.5,z=0): m=mat or wood((.17,.12,.08),(.09,.06,.04),1,.8,'Z');n=int((x1-x0)/.17);return par([box(.15,.025,h*(1+.02*math.sin(i*5.1)),m,(x0+i*.17,y,z+h/2),bev=.004) for i in range(n)]+[box(x1-x0,.04,.07,m,((x0+x1)/2,y+.03,z+q),bev=0) for q in(.35,h-.3)],empty())
def lion(s=1):  # lioness head and shoulders, for dark shots; faces -y, eyes at about z .95; returns (empty, eye materials, pose(t))
    m,t,p=newmat('lion');T=NT(t);tc=T.n('TexCoord');x=T.n('SeparateXYZ');T.L.new(tc.outputs['Object'],x.inputs[0]);n=T.n('TexNoise');T.L.new(tc.outputs['Object'],n.inputs[0]);n.inputs['Scale'].default_value=60;T.L.new(T.mix(n.outputs[0],(.22,.12,.05,1),(.42,.27,.13,1)),p.inputs['Base Color']);p.inputs['Roughness'].default_value=.9
    e=empty();H=empty((0,-.32,.93));H.parent=e;b=meta([(0,.0,.72,.20,1,1.3,1),(0,.35,.70,.26,1,1.4,1.05),(0,.9,.70,.24,1,1.6,1),(0,-.14,.82,.165,1,1.1,1),(.13,.15,.55,.12,1,1,2),(-.13,.15,.55,.12,1,1,2),(.13,.08,.25,.07,1,1,3),(-.13,.08,.25,.07,1,1,3),(.13,.02,.05,.08,1,1.4,.6),(-.13,.02,.05,.08,1,1.4,.6),(.13,1.2,.5,.15,1,1.2,2),(-.13,1.2,.5,.15,1,1.2,2)],m,.02);b.parent=e
    h=meta([(0,.03,.01,.112,1,1.2,.86),(.066,-.005,-.035,.060),(-.066,-.005,-.035,.060),(0,-.10,.012,.040,1.05,2.2,.72),(0,-.115,-.040,.064,1.05,1.55,.80),(.030,-.182,-.042,.034,1,.95,.9),(-.030,-.182,-.042,.034,1,.95,.9),(0,-.155,-.088,.036,1.1,1.25,.62),(.092,.050,.078,.036,1,.42,.95),(-.092,.050,.078,.036,1,.42,.95)],m,.0055);h.parent=H;dk=plain((.012,.008,.007),.45);meta([(0,-.218,-.018,.017,1.6,.6,.62),(0,-.220,-.030,.009,1.2,.6,1)],dk,.004).parent=H;E=[]
    for q in(-1,1): g=newmat('leye');g[2].inputs['Base Color'].default_value=(.35,.20,.03,1);g[2].inputs['Roughness'].default_value=.05;g[2].inputs['Emission Color'].default_value=(1,.80,.28,1);g[2].inputs['Emission Strength'].default_value=3;o=ball(.0145,g[0],(q*.050,-.082,.026),(1.25,.7,.72));o.rotation_euler=(0,rad(-q*14),0);o.parent=H;E.append(g[2]);ball(.0070,dk,(q*.050,-.0905,.025),(1,.4,1)).parent=H;k=meta([(q*.047,-.079,.034,.0175,1.35,.85,.55),(q*.060,-.074,.030,.013,1.2,.9,.6)],m,.0022);k.parent=H;ball(.022,dk,(q*.093,.036,.080),(1,.22,.95)).parent=H;k=tube([(q*.044,-.092,.018),(q*.036,-.118,-.005),(q*.033,-.150,-.020)],.0035,dk);k.parent=H
    rn=np.random.default_rng(5)
    for n_,L_,c1,c2,lo,hi,w in((9000,.17,(.10,.045,.015),(.24,.12,.045),.0,.9,.0016),(9000,.20,(.030,.014,.007),(.10,.045,.018),.6,1.6,.0018)):  # mane: a ruff of hair round the face, back over the neck
        a=rn.uniform(0,2*np.pi,n_);u=rn.uniform(lo,hi,n_);rx=.112+.060*u;P=np.stack([np.cos(a)*rx,.035+.135*u,np.sin(a)*(rx*1.05)-.012-.03*u],1);D=np.stack([np.cos(a)*.85,.10+.55*u*.6+0*a,np.sin(a)*.85-.38],1)+rn.normal(0,.13,(n_,3));D/=np.linalg.norm(D,axis=1)[:,None];T_=np.linspace(0,1,7)[None,:,None];l=L_*rn.uniform(.55,1.15,(n_,1,1));Q=P[:,None]+D[:,None]*l*T_+np.array([0,.02,-.075])[None,None]*T_**2*(l/L_);cu=bpy.data.hair_curves.new('mane');cu.add_curves([7]*n_);cu.attributes['position'].data.foreach_set('vector',Q.reshape(-1,3).astype(np.float32).ravel());ra=cu.attributes.get('radius') or cu.attributes.new('radius','FLOAT','POINT');ra.data.foreach_set('value',np.tile(np.linspace(1,.2,7)*w,n_).astype(np.float32));cu.materials.append(grassmat(c1,c2,.7));o=link(bpy.data.objects.new('mane',cu));o.parent=H
    e.scale=[s]*3
    def pose(t,x_=0,z=0): H.rotation_euler=(rad(z),0,rad(x_));
    return e,E,pose

def far(col=(.06,.085,.035),z=-.4,r=3000): return grid(-r,r,-r,r,9,9,lambda X,Y:0*X+z,plain(col,.95))
def puffer(h,col=(.30,.05,.04),amt=.030,z0=.95,rib=.075,quilt=1,r=.55,all_=False,sheen=.2):  # turns the top of an outfit into a padded jacket (all_=True: the whole suit)
    for o in h.parts:
        if 'shoes' in o.name: continue
        me=o.data;co=np.zeros(len(me.vertices)*3,np.float32);me.vertices.foreach_get('co',co);co=co.reshape(-1,3);w=np.clip((co[:,2]-z0)/.03,0,1) if not all_ else np.ones(len(co));g=o.vertex_groups.new(name='puff');[g.add([int(i)],float(w[i]),'REPLACE') for i in np.nonzero(w>0)[0]]
        a=me.attributes.new('rest','FLOAT_VECTOR','POINT');a.data.foreach_set('vector',co.ravel());b=me.attributes.new('puff','FLOAT','POINT');b.data.foreach_set('value',w.astype(np.float32));d=o.modifiers.new('puff','DISPLACE');d.strength=amt;d.mid_level=0;d.vertex_group='puff';d.direction='NORMAL';k=o.modifiers.new('sm','SMOOTH');k.factor=.5;k.iterations=6;k.vertex_group='puff'
        for i in(0,1): bpy.context.view_layer.objects.active=o;o.modifiers.move(len(o.modifiers)-1,0)
        T=NT(me.materials[0].node_tree);p=T.N['Principled BSDF'];q=T.n('Attribute');q.attribute_name='puff';x=T.n('Attribute');x.attribute_name='rest';s_=T.n('SeparateXYZ');T.L.new(x.outputs['Vector'],s_.inputs[0]);c0=p.inputs['Base Color'].links[0].from_socket;T.L.new(T.mix(T.ss(q.outputs['Fac'],.4,.6),c0,(*col,1)),p.inputs['Base Color']);p.inputs['Roughness'].default_value=r;p.inputs['Sheen Weight'].default_value=sheen
        for l in list(p.inputs['Alpha'].links): T.L.remove(l)
        ph=T.m('MULTIPLY',s_.outputs[2],math.pi/rib);wv=T.m('POWER',T.m('ABSOLUTE',T.m('SINE',ph)),.45);n=T.n('TexNoise');T.L.new(x.outputs['Vector'],n.inputs[0]);n.inputs['Scale'].default_value=26;n.inputs['Detail'].default_value=5;hh=T.m('ADD',T.m('MULTIPLY',wv,float(quilt)),T.m('MULTIPLY',n.outputs[0],.55));bp=T.n('Bump');bp.inputs['Strength'].default_value=.9;bp.inputs['Distance'].default_value=.012;T.L.new(T.m('MULTIPLY',hh,q.outputs['Fac']),bp.inputs['Height']);T.L.new(bp.outputs[0],p.inputs['Normal'])
def nails(h,sd,col=(.56,.27,.20)):  # fingernails for hand close-ups; call the returned function after h.apply()
    m=plain(col,.22,0,.35);O=[(ball(1,m),f) for f in range(1,6)]
    def place():
        M=h.rig.rotation_euler.to_matrix();L=V(h.rig.location)
        for o,f in O:
            b=f'finger{f}-3.{sd}';q,p=h.fk(b);t=p+q@(h.T[b]-h.H[b]);ax=(h.T[b]-h.H[b]).normalized();x=1 if sd=='L' else -1;up_=V((0,.15,1)) if f>1 else V((x*-.15,-.35,1));up_=(up_-ax*up_.dot(ax)).normalized();R=q.to_matrix()@Matrix((ax.cross(up_),ax,up_)).transposed();w=.0066 if f>1 else .0082;w*=.82 if f==5 else 1;o.scale=(w*.92,w*1.2,.0022);o.rotation_euler=(M@R).to_euler();o.location=L+M@(t-q@ax*(.0135 if f>1 else .0150)+q@up_*(.0048 if f>1 else .0058))
    return place
class Plume:  # steam or smoke from soft flat puffs that face the camera; make the camera first; call .set(t) every frame
    def __init__(s,loc,n=14,h=2.5,r=(.12,.8),col=(.55,.60,.68),dens=.5,rate=.35,drift=(.3,0),seed=0,wob=.18,em=1.0):
        s.P=[];s.a=(V(loc),h,r,dens,rate,drift,wob);rn=np.random.default_rng(seed);s.n=n
        for i in range(n):
            m=bpy.data.materials.new('puff');m.use_nodes=True;T=NT(m.node_tree);T.N.remove(T.N['Principled BSDF']);tc=T.n('TexCoord');ln=T.n('VectorMath',operation='LENGTH');T.L.new(tc.outputs['Object'],ln.inputs[0]);nz=T.n('TexNoise',noise_dimensions='4D');nz.name='nz';T.L.new(tc.outputs['Object'],nz.inputs['Vector']);nz.inputs['Scale'].default_value=1.5;nz.inputs['Detail'].default_value=6;nz.inputs['Roughness'].default_value=.6;q=T.ss(T.m('ADD',T.m('SUBTRACT',1.,ln.outputs['Value']),T.m('MULTIPLY',T.m('SUBTRACT',nz.outputs[0],.5),1.5)),.12,.95);v=T.n('Value');v.name='a';e=T.n('Emission');e.inputs[0].default_value=(*col,1);e.inputs[1].default_value=em;x=T.n('MixShader');T.L.new(T.m('MULTIPLY',q,v.outputs[0]),x.inputs[0]);T.L.new(T.n('BsdfTransparent').outputs[0],x.inputs[1]);T.L.new(e.outputs[0],x.inputs[2]);T.L.new(x.outputs[0],T.N['Material Output'].inputs[0])
            me=bpy.data.meshes.new('pf');me.from_pydata([(-1,-1,0),(1,-1,0),(1,1,0),(-1,1,0)],[],[(0,1,2,3)]);o=obj(me,m);o.visible_shadow=False;o.visible_diffuse=False;c=o.constraints.new('TRACK_TO');c.target=bpy.context.scene.camera;c.track_axis='TRACK_Z';c.up_axis='UP_Y';s.P.append((o,m,rn.uniform(0,6.28),rn.uniform(.75,1.25),rn.normal(0,1,2)))
    def set(s,t,k=1.0):
        L,h,r,d,rate,dr,wob=s.a;bpy.context.scene.cycles.transparent_max_bounces=40
        for i,(o,m,p,w,j) in enumerate(s.P): u=(t*rate*w+i/s.n)%1;o.location=L+V((dr[0]*u*u*h+wob*u*(j[0]+math.sin(p+t)),dr[1]*u*u*h+wob*u*j[1],h*u**.85));o.scale=[lr(r[0],r[1],u**.8)]*3;m.node_tree.nodes['a'].outputs[0].default_value=d*k*min(1,u*7)*(1-u)**1.2;m.node_tree.nodes['nz'].inputs['W'].default_value=p*9+t*.35
def songbird(s=1,back=(.10,.075,.05),breast=(.62,.16,.03)):  # robin, 14 cm, faces -x; pose(t, sing 0..1)
    m,t,p=newmat('rob');T=NT(t);tc=T.n('TexCoord');x=T.n('SeparateXYZ');T.L.new(tc.outputs['Object'],x.inputs[0]);n=T.n('TexNoise');mp=T.n('Mapping');mp.inputs['Scale'].default_value=(40,160,160);T.L.new(tc.outputs['Object'],mp.inputs[0]);T.L.new(mp.outputs[0],n.inputs['Vector']);n.inputs['Detail'].default_value=4;f=T.m('ADD',T.m('ADD',x.outputs[2],T.m('MULTIPLY',x.outputs[0],.55)),T.m('MULTIPLY',T.m('SUBTRACT',n.outputs[0],.5),.016));low=T.mix(T.ss(x.outputs[0],-.004,.022),(*breast,1),(.55,.52,.46,1));T.L.new(T.mix(T.ss(f,-.004,.006),low,T.mix(n.outputs[0],tuple(q*.6 for q in back)+(1,),tuple(q*1.5 for q in back)+(1,))),p.inputs['Base Color']);p.inputs['Roughness'].default_value=.8;bp=T.n('Bump');bp.inputs['Strength'].default_value=.6;bp.inputs['Distance'].default_value=.0015;T.L.new(n.outputs[0],bp.inputs['Height']);T.L.new(bp.outputs[0],p.inputs['Normal'])
    bk=plain((.05,.04,.03),.35);e=empty();B=empty((0,0,.052),(0,28,0));B.parent=e;meta([(0,0,0,.030,1.15,.95,.98),(-.014,0,.004,.028,1,.95,1),(-.022,0,.013,.0235,1,.95,1),(-.026,0,.022,.0205,1,.95,1),(.028,0,.002,.018,1.6,.85,.75)],m,.003,k=2).parent=B;box(.055,.016,.004,plain(back,.8),(.066,0,.002),(0,6,0),bev=.0015).parent=B
    for y in(-1,1): o=ball(1,plain(tuple(q*.8 for q in back),.8),(.012,y*.0265,.006),(.034,.0055,.017));o.rotation_euler=(0,rad(8),rad(y*-4));o.parent=B
    H=empty((-.027,0,.021));H.parent=B;meta([(0,0,.008,.0212,1.05,.95,.98),(.004,0,-.006,.020,1,.95,1)],m,.0028).parent=H
    for y in(-1,1): ball(.0034,plain((.003,.003,.003),.05,0,1),(-.0125,y*.0165,.0125)).parent=H
    up_=cyl(.0040,.0005,.013,bk,(-.028,0,.0085),(0,-90,0),n=12);up_.parent=H;dn=empty((-.020,0,.0065));dn.parent=H;k=cyl(.0034,.0005,.012,bk,(-.007,0,0),(0,-90,0),n=12);k.parent=dn
    for y in(-1,1): tube([(.004,y*.010,.036),(.002,y*.010,.016),(-.002,y*.010,.002)],.0013,bk).parent=e
    e.scale=[s]*3
    def pose(t,sing=1): o=sing*max(0,math.sin(t*15))**.7;H.rotation_euler=(rad(8*math.sin(t*3)),rad(20*sing),rad(14*math.sin(t*2.2)));dn.rotation_euler=(0,-rad(30*o),0);B.scale=[1+.025*o]*3
    return e,pose
def sunflower(h=.62,seed=0):  # returns (empty, wilt(k 0..1))
    e=empty();st=plain((.09,.17,.03),.6);sc=[];M=[]
    def two(a,b,r=.6): m,t,p=newmat('wl');T=NT(t);v=T.n('Value');v.name='snow';T.L.new(T.mix(v.outputs[0],(*a,1),(*b,1)),p.inputs['Base Color']);p.inputs['Roughness'].default_value=r;M.append(m);return m
    g=two((.10,.20,.03),(.13,.095,.04));y=two((.85,.42,.015),(.24,.13,.035));br=two((.075,.035,.012),(.05,.032,.02),.95);J=[];pr=e;n=6
    for i in range(n): a=empty((0,0,0 if i==0 else h/n));a.parent=pr;o=cyl(.0095-.0007*i,.0088-.0007*i,h/n*1.06,g,(0,0,h/n/2),n=14);o.parent=a;J.append(a);pr=a
    LV=[]
    for i,(k,az) in enumerate(((1,20),(2,190),(3,80),(3,280))):
        a=empty((0,0,.04),(0,0,az));a.parent=J[k];b=empty((.008,0,0));b.parent=a;me=bpy.data.meshes.new('lf');v=[];f=[]
        for u in range(9):
            q=u/8;w=.055*math.sin(math.pi*min(1,q*1.02)**.7)
            for s in(-1,0,1): v.append((q*.17,s*w,.03*math.sin(q*2.6)-.05*q*q-abs(s)*-.010))
        for u in range(8): f+=[(u*3,u*3+1,u*3+4,u*3+3),(u*3+1,u*3+2,u*3+5,u*3+4)]
        me.from_pydata(v,[],f);o=obj(me,g,smooth=True);o.parent=b;LV.append(b)
    H=empty((0,0,h/n),(72,0,0));H.parent=J[-1];k=ball(.045,br,(0,0,.006),(1,1,.32));k.parent=H;rn=np.random.default_rng(seed);sd=[]
    for i in range(330): r=.043*math.sqrt((i+.5)/330);a=i*2.39996;sd.append((r*math.cos(a),r*math.sin(a),.006+.0145*math.sqrt(max(0,1-(r/.046)**2))))
    q=leafmesh(np.array(sd),np.array([[0,0,1.]]*330)+rn.normal(0,.2,(330,3)),.008,br,1,.5);q.parent=H;PT=[]
    for i in range(34):
        a=i*2*math.pi/34;ly=i%2;b=empty((.038*math.cos(a),.038*math.sin(a),.002+.004*ly),(0,0,math.degrees(a)));b.parent=H;me=bpy.data.meshes.new('pt');v=[];f=[];L=.070*rn.uniform(.85,1.12)
        for u in range(6):
            q=u/5;w=.0125*math.sin(math.pi*(.12+.86*q))**.8
            for s in(-1,0,1): v.append((q*L,s*w,.012*q-.018*q*q-.003*(s==0)))
        for u in range(5): f+=[(u*3,u*3+1,u*3+4,u*3+3),(u*3+1,u*3+2,u*3+5,u*3+4)]
        me.from_pydata(v,[],f);o=obj(me,y,smooth=True);o.parent=b;PT.append((b,rn.uniform(.6,1.3)))
    def wilt(k,t=0):
        for i,a in enumerate(J): a.rotation_euler=(rad(k*(1.5+i*i*1.35)),rad(.8*math.sin(t*1.6+i*.4)),0)
        H.rotation_euler=(rad(72+34*k),0,0)
        for b in LV: b.rotation_euler=(0,rad(62*k),0)
        for b,w in PT: b.rotation_euler[1]=rad(-38*k*w)
        [setval(m,'snow',k) for m in M]
    return e,wilt
def thermo(tex,lo=-120,hi=110,H=.42,w=.13):  # wall thermometer, front face at -y; set(temp F)
    if not os.path.exists(MY+tex):
        from PIL import Image,ImageDraw,ImageFont
        W,h=520,1680;im=Image.new('RGB',(W,h),(236,232,222));d=ImageDraw.Draw(im);f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',58);d.text((W/2,60),'°F',font=f,fill=(40,40,44),anchor='mm')
        for v in range(lo,hi+1,10):
            y=1500-(v-lo)/(hi-lo)*1360;b=v%20==0;d.line((300,y,300+(62 if b else 34),y),fill=(40,40,44),width=7 if b else 4)
            if b: d.text((375,y),str(v),font=f,fill=(196,40,30) if v>32 else (34,70,150),anchor='lm')
        y=1500-(32-lo)/(hi-lo)*1360;d.line((40,y,215,y),fill=(34,70,150),width=6);d.text((30,y-34),'FREEZE',font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',42),fill=(34,70,150),anchor='lm');im.save(MY+tex)
    h=H/1680;P=[box(w*1.12,.014,H*1.05,wood((.22,.11,.05),(.12,.055,.02),3,.4,'Z'),(0,.0075,0),bev=.004),pic(w,H,MY+tex,(0,-.0005,0))];x=(258-260)*w/520;z0=(840-1500)*h;z1=(840-140)*h;gl=plain((.75,.80,.85),.05,0,1);rd=plain((.62,.02,.015),.25,0,.6);P+=[cyl(.0056,.0056,z1-z0+.012,gl,(x,-.003,(z0+z1)/2),n=20),ball(.0125,rd,(x,-.004,z0-.012))];c=cyl(.0050,.0050,1,rd,(x,-.0065,0),n=16);P.append(c);e=par(P,empty())
    def set_(T): z=z0+(T-lo)/(hi-lo)*(z1-z0);c.scale=(1,1,z-z0+.010);c.location.z=(z+z0-.010)/2
    return e,set_

