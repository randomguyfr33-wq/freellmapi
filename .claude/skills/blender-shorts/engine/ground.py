"""Outdoor sets shared by the Earth films: sky, terrain, grass, trees, houses, cars, sea, puffs of smoke, streaks. Import after kit."""
from kit import *
import numpy as np, importlib.util
from mathutils import noise
def _sleep():
    s=importlib.util.spec_from_file_location('sleepsets',os.path.join(os.path.dirname(os.path.abspath(__file__)),'../films/sleep/shots.py'));m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m
SL=_sleep();sit,hold,rest,shotcam=SL.sit,SL.hold,SL.rest,SL.shotcam
DL=os.environ.get('SHORTS',os.path.expanduser('~/shorts'))+'/tex/'
# ---- node helpers
def nd(t,k,**v):
    n=t.nodes.new('ShaderNode'+k)
    for a,b in v.items():
        if a.startswith('i_'): n.inputs[a[2:].replace('_',' ')].default_value=b
        else: setattr(n,a,b)
    return n
def ramp(t,fac,stops,mode='LINEAR'):
    r=nd(t,'ValToRGB');e=r.color_ramp.elements;r.color_ramp.interpolation=mode
    while len(e)<len(stops): e.new(.5)
    for x,(p,c) in zip(e,stops): x.position=p;x.color=(*c,1) if len(c)==3 else c
    t.links.new(fac,r.inputs[0]);return r.outputs[0]
def mth(t,op,a,b=None,c=None):
    n=nd(t,'Math',operation=op)
    for i,x in enumerate((a,b,c)):
        if x is None: continue
        if hasattr(x,'links'): t.links.new(x,n.inputs[i])
        else: n.inputs[i].default_value=x
    return n.outputs[0]
def fbm(t,vec,scale,detail=6,rough=.55,dist=0,w=None):
    n=nd(t,'TexNoise');n.inputs['Scale'].default_value=scale;n.inputs['Detail'].default_value=detail;n.inputs['Roughness'].default_value=rough;n.inputs['Distortion'].default_value=dist
    if vec is not None: t.links.new(vec,n.inputs['Vector'])
    return n.outputs[0]
def mixc(t,f,a,b,mode='MIX'):
    x=nd(t,'Mix',data_type='RGBA',blend_type=mode)
    for s,v in((x.inputs[0],f),(x.inputs[6],a),(x.inputs[7],b)):
        if hasattr(v,'links'): t.links.new(v,s)
        else: s.default_value=v if not isinstance(v,tuple) else (*v,1)[:4]
    return x.outputs[2]
def bump(t,b,h,st=.4,d=.02): p=nd(t,'Bump');p.inputs['Strength'].default_value=st;p.inputs['Distance'].default_value=d;t.links.new(h,p.inputs['Height']);t.links.new(p.outputs[0],b.inputs['Normal'])
# ---- sky with clouds, plus a sun lamp
def sky(elev=35,az=140,s=.09,cloud=.45,cover=.52,sun=3.2,dust=1.0,cs=1.1,tint=None,cloudc=(1,1,1),seed=0,scol=None,soft=.6):
    """az: compass direction the light comes FROM, degrees from +x"""
    w=bpy.data.worlds.new('w');bpy.context.scene.world=w;w.use_nodes=True;t=w.node_tree;bg=t.nodes['Background'];k=nd(t,'TexSky');k.sky_type='MULTIPLE_SCATTERING' if 'MULTIPLE_SCATTERING' in k.bl_rna.properties['sky_type'].enum_items else k.sky_type;k.sun_disc=False;k.sun_elevation=rad(elev);k.sun_rotation=rad(90-az)
    for a,v in(('aerosol_density',dust),('dust_density',dust)):
        if hasattr(k,a): setattr(k,a,v)
    c=k.outputs[0]
    if tint: c=mixc(t,1,c,tint,'MULTIPLY')
    if cloud:
        g=nd(t,'NewGeometry');x=nd(t,'SeparateXYZ');t.links.new(g.outputs['Incoming'],x.inputs[0]);z=mth(t,'MAXIMUM',mth(t,'MULTIPLY',x.outputs[2],-1),.0);zz=mth(t,'ADD',z,.12);m=nd(t,'CombineXYZ');t.links.new(mth(t,'DIVIDE',x.outputs[0],zz),m.inputs[0]);t.links.new(mth(t,'DIVIDE',x.outputs[1],zz),m.inputs[1]);m.inputs[2].default_value=seed
        f=fbm(t,m.outputs[0],cs,9,.58,.25);a=ramp(t,f,((cover,(0,0,0)),(min(.99,cover+.2),(1,1,1))));fade=ramp(t,z,((.0,(0,0,0)),(.10,(1,1,1))));a=mth(t,'MULTIPLY',mth(t,'MULTIPLY',a,fade),cloud*2 if cloud<.5 else 1)
        lum=6*(.35+math.sin(rad(max(elev,2)))*1.1);sh=ramp(t,f,((cover,tuple(q*1.0 for q in cloudc)),(min(1,cover+.38),tuple(q*.42 for q in cloudc))));c=mixc(t,a,c,mixc(t,1,sh,(lum,lum,lum),'MULTIPLY'))
    t.links.new(c,bg.inputs[0]);bg.inputs[1].default_value=s
    o=None
    if sun:
        l=bpy.data.lights.new('sun','SUN');l.energy=sun;l.angle=rad(soft);w_=max(0,min(1,(elev-2)/28));l.color=scol or (1,.55+.40*w_,.28+.60*w_);o=link(bpy.data.objects.new('sun',l));d=V((math.cos(rad(az))*math.cos(rad(elev)),math.sin(rad(az))*math.cos(rad(elev)),math.sin(rad(elev))));o.rotation_euler=(-d).to_track_quat('-Z','Y').to_euler()
    return o,bg
# ---- meshes
def grid(xs,ys,h,mat,loc=(0,0,0),smooth=True,uv=False):
    X,Y=np.meshgrid(xs,ys);Z=h(X,Y) if callable(h) else np.zeros_like(X);n,m=len(xs),len(ys);v=np.stack([X,Y,Z],-1).reshape(-1,3);i=np.arange(n*m).reshape(m,n);f=np.stack([i[:-1,:-1],i[:-1,1:],i[1:,1:],i[1:,:-1]],-1).reshape(-1,4);return mesh(v,f,mat,loc,smooth)
def mesh(v,f,mat,loc=(0,0,0),smooth=True,rot=(0,0,0)):
    me=bpy.data.meshes.new('m');v=np.asarray(v,np.float32);f=np.asarray(f,np.int32);me.vertices.add(len(v));me.vertices.foreach_set('co',v.ravel());k=f.shape[1];me.loops.add(f.size);me.loops.foreach_set('vertex_index',f.ravel());me.polygons.add(len(f));me.polygons.foreach_set('loop_start',np.arange(0,f.size,k,dtype=np.int32));me.update(calc_edges=True);return obj(me,mat,loc,rot,smooth)
_P=np.random.default_rng(5).permutation(256);_P=np.concatenate([_P,_P]);_G=np.random.default_rng(6).uniform(-1,1,(256,2))
def pn(x,y):
    xi=np.floor(x).astype(int);yi=np.floor(y).astype(int);xf=x-xi;yf=y-yi;u=xf**3*(xf*(xf*6-15)+10);v=yf**3*(yf*(yf*6-15)+10);r=0
    for a in(0,1):
        for b in(0,1): g=_G[_P[_P[(xi+a)&255]+((yi+b)&255)]];r=r+(g[...,0]*(xf-a)+g[...,1]*(yf-b))*(u if a else 1-u)*(v if b else 1-v)
    return r
def fb(x,y,o=5,g=.5): return sum(pn(x*2**i+i*17.3,y*2**i+i*9.1)*g**i for i in range(o))
def ridge(x,y,o=6): return sum((1-2*np.abs(pn(x*2**i+i*17.3,y*2**i+i*9.1)))**2*.5**i for i in range(o))
# ---- ground materials
@once
def dirt(c=(.17,.105,.062),d=(.075,.045,.027),sc=1.0,r=.95):
    m,t,b=newmat('dirt');v=nd(t,'TexCoord').outputs['Object'];f=fbm(t,v,2.2*sc,10,.62);t.links.new(ramp(t,f,((.32,d),(.68,c))),b.inputs['Base Color']);b.inputs['Roughness'].default_value=r;b.inputs['Specular IOR Level'].default_value=.2;q=nd(t,'TexVoronoi');q.inputs['Scale'].default_value=22*sc;t.links.new(v,q.inputs['Vector']);bump(t,b,mth(t,'ADD',mth(t,'MULTIPLY',f,1.5),mth(t,'MULTIPLY',q.outputs[0],-.35)),.9,.05/sc);return m
@once
def lawn(c=(.075,.125,.03),d=(.035,.06,.016),sc=1.0):
    m,t,b=newmat('lawn');v=nd(t,'TexCoord').outputs['Object'];f=fbm(t,v,.5*sc,8,.7);t.links.new(ramp(t,f,((.3,d),(.7,c))),b.inputs['Base Color']);b.inputs['Roughness'].default_value=.95;b.inputs['Specular IOR Level'].default_value=.15;bump(t,b,fbm(t,v,60*sc,4,.7),.8,.03);return m
@once
def rock(c=(.25,.22,.19),d=(.085,.075,.066),sc=1.0,layers=0,r=.9):
    m,t,b=newmat('rock');tc=nd(t,'TexCoord').outputs['Object'];mp=nd(t,'Mapping');mp.inputs['Scale'].default_value=(1,1,1+5*layers);t.links.new(tc,mp.inputs[0]);f=fbm(t,mp.outputs[0],1.6*sc,12,.65,.4);t.links.new(ramp(t,f,((.3,d),(.7,c))),b.inputs['Base Color']);b.inputs['Roughness'].default_value=r;bump(t,b,f,1,.12/sc);return m
def snowm():
    m,t,b=newmat('snow');v=nd(t,'TexCoord').outputs['Object'];b.inputs['Base Color'].default_value=(.80,.83,.88,1);b.inputs['Roughness'].default_value=.7;b.inputs['Subsurface Weight'].default_value=.15;b.inputs['Subsurface Radius'].default_value=(.3,.5,1);b.inputs['Subsurface Scale'].default_value=.05;bump(t,b,fbm(t,v,9,8,.6),.35,.03);return m
def asphalt():
    m,t,b=newmat('asph');v=nd(t,'TexCoord').outputs['Object'];f=fbm(t,v,.7,8,.7);t.links.new(ramp(t,f,((.3,(.035,.036,.038)),(.75,(.075,.075,.076)))),b.inputs['Base Color']);b.inputs['Roughness'].default_value=.85;bump(t,b,fbm(t,v,140,3,.7),.5,.006);return m
# ---- grass / fur: straight curved blades as hair
def grass(n,where,h=(.05,.11),r=.0016,c=(.10,.20,.035),d=(.035,.085,.015),seed=0,bend=.5,z=None):
    """where(rng,n)->x,y arrays ; z(x,y)->height"""
    g=np.random.default_rng(seed);x,y=where(g,n);n=len(x);zz=z(x,y) if z else np.zeros(n);H=g.uniform(*h,n);a=g.uniform(0,6.283,n);b=g.uniform(.1,bend,n)*H;u=np.linspace(0,1,4);P=np.zeros((n,4,3),np.float32)
    for i,k in enumerate(u): P[:,i,0]=x+np.cos(a)*b*k*k;P[:,i,1]=y+np.sin(a)*b*k*k;P[:,i,2]=zz+H*k*(1-.12*k)
    cu=bpy.data.hair_curves.new('grass');cu.add_curves([4]*n);cu.attributes['position'].data.foreach_set('vector',P.ravel());ra=cu.attributes.get('radius') or cu.attributes.new('radius','FLOAT','POINT');ra.data.foreach_set('value',np.tile(np.array([1,.9,.6,.1])*r,n).astype(np.float32))
    m,t,s=newmat('blade');i=nd(t,'HairInfo');q=ramp(t,i.outputs['Random'],((0,d),(.6,c),(1,tuple(min(1,v*1.5) for v in(c[0]*1.5,c[1],c[2])))));e=ramp(t,i.outputs['Intercept'],((0,(.35,.35,.35)),(.6,(1,1,1))));t.links.new(mixc(t,1,q,e,'MULTIPLY'),s.inputs['Base Color']);s.inputs['Roughness'].default_value=.6;s.inputs['Specular IOR Level'].default_value=.25;cu.materials.append(m);return link(bpy.data.objects.new('grass',cu))
# ---- trees
def tree(loc=(0,0,0),h=6,seed=0,leaf=(.06,.13,.025),n=7000,bare=False,spread=1.0,size=.085,parent=None):
    g=np.random.default_rng(seed);bk=dirt((.13,.09,.06),(.05,.035,.025),3);tips=[];S=[]
    def br(p,d,L,r,k):
        q=[p]
        for i in range(4): d=(d+V(g.normal(0,.13,3))+V((0,0,.05))).normalized();p=p+d*L/4;q.append(p)
        S.append((q,r))
        if k==0 or L<.35: tips.append(p);return
        for i in range(3 if k>1 else 4): a=g.uniform(0,6.28);e=(d+V((math.cos(a),math.sin(a),.25))*g.uniform(.6,1.0)*spread).normalized();br(p if i else q[3],e,L*g.uniform(.62,.8),r*.6,k-1);tips.append(q[2])
    br(V((0,0,0)),V((0,0,1)),h*.34,h*.022,4);c=bpy.data.curves.new('tr','CURVE');c.dimensions='3D';c.bevel_depth=1;c.bevel_resolution=2
    for q,r in S:
        s=c.splines.new('POLY');s.points.add(len(q)-1)
        for i,(a,b) in enumerate(zip(s.points,q)): a.co=(*b,1);a.radius=r*(1-.42*i/4)
    c.materials.append(bk);o=link(bpy.data.objects.new('tr',c));o.location=loc;P=[o]
    if not bare:
        T=np.array([tuple(p) for p in tips]);p=T[g.integers(len(T),size=n)]+g.normal(0,h*.055,(n,3));a=g.normal(0,1,(n,3));a/=np.linalg.norm(a,axis=1)[:,None];b=np.cross(a,g.normal(0,1,(n,3)));b/=np.linalg.norm(b,axis=1)[:,None];s=g.uniform(.6,1.2,n)[:,None]*size
        v=np.stack([p-a*s,p+b*s*.45,p+a*s,p-b*s*.45],1).reshape(-1,3);f=np.arange(4*n).reshape(-1,4);m,t,sh=newmat('leaf');q=nd(t,'NewGeometry');t.links.new(ramp(t,q.outputs['Random Per Island'],((0,tuple(x*.5 for x in leaf)),(.7,leaf),(1,(leaf[0]*2,leaf[1]*1.4,leaf[2]*1.3)))),sh.inputs['Base Color']);sh.inputs['Roughness'].default_value=.55;sh.inputs['Specular IOR Level'].default_value=.3;l=mesh(v,f,m,loc,False);P.append(l)
    return P
def pine(loc=(0,0,0),h=9,seed=0,c=(.022,.055,.022),snow=0,n=2600,burnt=False):
    g=np.random.default_rng(seed);tr=cyl(h*.018,h*.003,h,dirt((.10,.065,.045),(.04,.027,.02),3),(loc[0],loc[1],loc[2]+h/2),n=8);u=g.uniform(.0,1,n)**.8;z=h*(.14+.86*u);R=h*.19*(1-u)**.8+.03;L=np.round(u*h*2.2)/(h*2.2);z=h*(.14+.86*np.clip(L+g.normal(0,.008,n),0,1));a=g.uniform(0,6.283,n);r=R*np.sqrt(g.random(n))*(.75+.35*np.sin(a*5+L*40));p=np.stack([r*np.cos(a),r*np.sin(a),z-r*.38],1);d=np.stack([np.cos(a),np.sin(a),np.full(n,-.45)],1);s=np.stack([-np.sin(a),np.cos(a),g.normal(0,.3,n)],1);l=(h*.045*g.uniform(.6,1.3,n))[:,None];w=l*.30
    v=np.stack([p-d*l*.5,p+s*w,p+d*l,p-s*w],1).reshape(-1,3);m,t,b=newmat('pine');q=nd(t,'NewGeometry');cc=ramp(t,q.outputs['Random Per Island'],((0,tuple(x*.5 for x in c)),(1,tuple(x*1.5 for x in c))))
    if snow: x=nd(t,'SeparateXYZ');t.links.new(q.outputs['Normal'],x.inputs[0]);cc=mixc(t,mth(t,'MULTIPLY',ramp(t,q.outputs['Random Per Island'],((1-snow,(0,0,0)),(1-snow+.02,(1,1,1)))),1),cc,(.75,.79,.86))
    t.links.new(cc,b.inputs['Base Color']);b.inputs['Roughness'].default_value=.7;return [tr,mesh(v,np.arange(4*n).reshape(-1,4),m,loc,False)]
# ---- house (front faces -y, centre of the front wall at loc)
def siding(c,row=.16):
    m,t,b=newmat('sid');v=nd(t,'TexCoord').outputs['Object'];x=nd(t,'SeparateXYZ');t.links.new(v,x.inputs[0]);f=mth(t,'FRACT',mth(t,'DIVIDE',x.outputs[2],row));dk=ramp(t,f,((.0,(.45,.45,.45)),(.07,(1,1,1))));t.links.new(mixc(t,1,mixc(t,1,ramp(t,fbm(t,v,3,6,.6),((.2,(.86,.86,.86)),(.8,(1,1,1)))),dk,'MULTIPLY'),c,'MULTIPLY'),b.inputs['Base Color']);b.inputs['Roughness'].default_value=.7;bump(t,b,f,.7,.02);return m
def shingle(c=(.085,.08,.08)):
    m,t,b=newmat('shi');v=nd(t,'TexCoord').outputs['Object'];k=nd(t,'TexBrick');t.links.new(v,k.inputs['Vector'])
    for a,q in(('Scale',1),('Brick Width',.32),('Row Height',.16),('Mortar Size',.008),('Bias',0)): k.inputs[a].default_value=q
    k.inputs['Color1'].default_value=(*[x*.7 for x in c],1);k.inputs['Color2'].default_value=(*[x*1.35 for x in c],1);k.inputs['Mortar'].default_value=(*[x*.25 for x in c],1);t.links.new(k.outputs[0],b.inputs['Base Color']);b.inputs['Roughness'].default_value=.9;bump(t,b,k.outputs[1],-.5,.01);return m
def window(w,h,lit=0,tr=None,cur=(.5,.47,.42)):
    tr=tr or plain((.62,.61,.58),.5)
    if lit: g,t,b=newmat('winlit');v=nd(t,'TexCoord').outputs['Object'];b.inputs['Base Color'].default_value=(.1,.07,.04,1);t.links.new(ramp(t,fbm(t,v,1.7,3),((.3,(1,.50,.20)),(.7,(1,.72,.42)))),b.inputs['Emission Color']);b.inputs['Emission Strength'].default_value=lit;b.inputs['Roughness'].default_value=.1
    else: g=plain((.012,.016,.02),.04,0,1)
    return [box(w,.02,h,g,(0,0,0),bev=0),box(w+.16,.06,.09,tr,(0,-.03,h/2+.045)),box(w+.22,.09,.06,tr,(0,-.04,-h/2-.03)),box(.09,.06,h,tr,(-w/2-.045,-.03,0)),box(.09,.06,h,tr,(w/2+.045,-.03,0)),box(.035,.04,h,tr,(0,-.02,0)),box(w,.04,.035,tr,(0,-.02,.05*h))]
def house(loc=(0,0,0),rz=0,c=(.45,.47,.46),w=9,d=7,h=2.9,floors=1,roof=(.085,.08,.08),lit=0,doorc=(.20,.045,.035),seed=0):
    g=np.random.default_rng(seed);sd=siding(c);sh=shingle(roof);tr=plain((.62,.61,.58),.5);H=h*floors;P=[box(w,d,H,sd,(0,d/2,H/2),bev=0),box(w+.1,d+.1,.35,rock(sc=2),(0,d/2,.12),bev=0)];pk=d*.36
    for s in(-1,1):  # gable walls and roof slabs, ridge along x
        P.append(mesh([(s*w/2,0,H),(s*w/2,d,H),(s*w/2,d/2,H+pk),(s*w/2,d/2,H)],[(0,1,2,2)],sd,(0,0,0),False));L=math.hypot(d/2+.45,pk*(d/2+.45)/(d/2));a=math.degrees(math.atan2(pk,d/2));r=box(w+.8,L,.10,sh,(0,d/2-s*(d/4+.225),H+pk/2-.225*pk/(d/2)+.05),(s*a,0,0),bev=0);P.append(r);P.append(box(w+.85,.04,.20,tr,(0,d/2-s*(d/2+.45),H-.45*pk/(d/2)+.0)))
    for f in range(floors):
        for i,x in enumerate((-w*.32,0,w*.32)):
            if f==0 and i==1: continue
            on=lit if g.random()<.75 else 0;P.append(par(window(1.3,1.25,on),empty((x,-.02,h*f+1.55))))
    P+=[box(.98,.05,2.1,plain(doorc,.4),(0,-.03,1.25),bev=.01),box(.10,.08,2.2,tr,(-.55,-.04,1.25)),box(.10,.08,2.2,tr,(.55,-.04,1.25)),box(1.2,.08,.10,tr,(0,-.04,2.38)),box(1.9,1.1,.18,rock(sc=2),(0,-.55,.09),bev=.01),ball(.03,plain((.5,.36,.12),.25,1),(.36,-.08,1.2))]
    if lit: P.append(ball(.07,glow((1,.7,.4),lit*2),(.75,-.12,2.05)));l=bpy.data.lights.new('l','POINT');l.energy=lit*14;l.color=(1,.72,.42);l.shadow_soft_size=.08;o=link(bpy.data.objects.new('porch',l));o.location=(.75,-.32,2.0);P.append(o)
    return par(P,empty(loc,(0,0,rz)))
def fence(a,b,h=1.7,c=(.26,.17,.10),seed=0):
    g=np.random.default_rng(seed);a,b=V(a),V(b);L=(b-a).length;n=int(L/.155);w=wood(c,tuple(x*.55 for x in c),1,.75,'Z');P=[box(.145,.02,h*g.uniform(.985,1.01),w,((i+.5)*.155,g.normal(0,.003),h/2),(0,g.normal(0,.25),0),bev=.003) for i in range(n)]+[box(L,.05,.09,w,(L/2,.035,z),bev=.004) for z in(.35,h-.35)];d=b-a;return par(P,empty(a,(0,0,math.degrees(math.atan2(d.y,d.x)))))
# ---- a plain family car, about 4.4 m long, nose towards -y
ARCH=(.12,.72)   # width and place of the black strip above each wheel
def carbody(loc=(0,0,0),rz=0,c=(.25,.03,.03),lights=0):
    pt=plain(c,.28,.25,1);gl=plain((.01,.013,.016),.03,0,1);bk=plain((.015,.015,.016),.6);ch=plain((.7,.71,.73),.15,1);P=[]
    def loft(sec,mat):  # sec: list of (y, half width, z0, z1, top narrowing)
        n=28;v=[];f=[]
        for y,w,z0,z1,k in sec:
            for i in range(n):
                a=2*math.pi*i/n;q=lambda s:math.copysign(abs(s)**.42,s);X=q(math.cos(a));Z=q(math.sin(a));u=(Z+1)/2;v.append((X*w*(1-k*u**2),y,z0+(z1-z0)*u))
        for j in range(len(sec)-1): f+=[(j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i) for i in range(n)]
        o=mesh(v,f,mat);bm=bmesh.new();bm.from_mesh(o.data);bm.verts.ensure_lookup_table();bm.faces.new([bm.verts[i] for i in range(n)][::-1]);bm.faces.new([bm.verts[(len(sec)-1)*n+i] for i in range(n)]);bmesh.ops.recalc_face_normals(bm,faces=bm.faces);bm.to_mesh(o.data);bm.free();s=o.modifiers.new('s','SUBSURF');s.render_levels=1;s.levels=0;return o
    P.append(loft([(-2.2,.62,.38,.60,.04),(-2.12,.78,.28,.70,.05),(-1.7,.87,.24,.78,.08),(-1.0,.90,.22,.88,.08),(-.4,.91,.22,.93,.06),(.8,.91,.22,.95,.06),(1.5,.89,.24,.96,.08),(2.05,.82,.30,.93,.10),(2.2,.70,.42,.84,.08)],pt))
    P.append(loft([(-1.12,.70,.84,.90,.05),(-.35,.76,.84,1.36,.20),(.1,.77,.84,1.44,.22),(.8,.77,.84,1.42,.22),(1.35,.74,.84,1.20,.16),(1.78,.70,.84,.95,.05)],gl));P.append(loft([(-.42,.585,1.33,1.385,.05),(.1,.615,1.38,1.462,.08),(.8,.61,1.37,1.442,.08),(1.12,.585,1.27,1.335,.05)],pt))
    for x in(-1,1):
        for y in(-1.38,1.32):
            w=lathe([(0,-.10),(.20,-.10),(.21,-.07),(.30,-.105),(.325,-.08),(.33,0),(.325,.08),(.30,.105),(0,.10)],bk,(0,0,0),36);w.rotation_euler=(0,rad(90),0);r=lathe([(0,.105),(.05,.112),(.06,.09),(.19,.095),(.205,.108),(.21,.10)],ch,n=30);r.rotation_euler=(0,rad(90*x),0);P.append(par([w,r],empty((x*.80,y,.33))));P.append(box(.02,.80,.36,bk,(x*.885,y,.42),bev=0) if 0 else box(ARCH[0],.76,.05,bk,(x*ARCH[1],y,.70),bev=.02))
        P.append(box(.34,.07,.13,glow((1,.93,.8),lights) if lights else plain((.75,.76,.78),.08,0,1),(x*.55,-2.13,.60),(0,0,x*12),bev=.03,seg=4));P.append(box(.30,.06,.13,glow((1,.05,.02),max(lights*.3,.25)),(x*.60,2.12,.76),(0,0,-x*10),bev=.03,seg=4));P.append(box(.17,.09,.12,pt,(x*.97,-.55,.98),bev=.03,seg=4));P.append(box(.004,.12,.02,ch,(x*.918,.25,.80),bev=0))
    P+=[box(.95,.05,.10,bk,(0,-2.19,.42),bev=.02),box(.36,.02,.10,plain((.6,.6,.58),.5),(0,2.20,.62),bev=.004)];return par(P,empty(loc,(0,0,rz)))
# ---- the sea
def sea(size=60,res=16,wave=.7,choppy=1.1,wind=9,c=(.006,.028,.035),foam=.35,seed=1,rep=1,loc=(0,0,0),rough=.06,mud=0):
    me=bpy.data.meshes.new('sea');me.from_pydata([(0,0,0),(1,0,0),(0,1,0)],[],[(0,1,2)]);o=link(bpy.data.objects.new('sea',me));o.location=loc;m=o.modifiers.new('o','OCEAN');m.geometry_mode='GENERATE';m.spatial_size=int(size);m.resolution=m.viewport_resolution=res;m.wave_scale=wave;m.choppiness=choppy;m.wind_velocity=wind;m.random_seed=seed;m.repeat_x=m.repeat_y=rep;m.use_foam=True;m.foam_layer_name='foam';m.foam_coverage=foam;m.use_normals=False
    k,t,b=newmat('water');a=nd(t,'Attribute');a.attribute_name='foam';v=nd(t,'NewGeometry').outputs['Position'];f=ramp(t,mth(t,'MULTIPLY',a.outputs['Fac'],ramp(t,fbm(t,v,3.5,8,.7),((.3,(.25,.25,.25)),(.62,(1.5,1.5,1.5))))),((.42,(0,0,0)),(1.0,(1,1,1))));t.links.new(mixc(t,f,c,(.70,.74,.76)),b.inputs['Base Color']);t.links.new(mth(t,'ADD',mth(t,'MULTIPLY',f,.6),rough),b.inputs['Roughness']);b.inputs['IOR'].default_value=1.33;b.inputs['Specular IOR Level'].default_value=.5;bump(t,b,fbm(t,v,5,6,.6),.12,.05);me.materials.append(k);o.data.polygons[0].use_smooth=True;return o,m
# ---- billowing ash or dust: displaced balls, solid but fluffy; col gives the shade
def puffmat(c=(.16,.145,.135),d=(.05,.045,.042),em=None,sc=1.0,edge=0):
    m,t,b=newmat('puff');v=nd(t,'TexCoord').outputs['Object'];f=fbm(t,v,2.4*sc,10,.62);t.links.new(ramp(t,f,((.3,d),(.7,c))),b.inputs['Base Color']);b.inputs['Roughness'].default_value=1;b.inputs['Specular IOR Level'].default_value=0;b.inputs['Subsurface Weight'].default_value=0;bump(t,b,f,1,.5/sc)
    if em: t.links.new(ramp(t,f,((.42,(0,0,0)),(.62,em))),b.inputs['Emission Color']);b.inputs['Emission Strength'].default_value=1
    if edge:  # soft rims: fade where the surface turns away from the camera
        lw=nd(t,'LayerWeight');lw.inputs[0].default_value=.5;a=mth(t,'SUBTRACT',1,ramp(t,mth(t,'ADD',lw.outputs['Facing'],mth(t,'MULTIPLY',mth(t,'SUBTRACT',f,.5),.9)),((1-edge,(0,0,0)),(1,(1,1,1)))));t.links.new(a,b.inputs['Alpha'])
    return m
_pm={}
def puff(mat,seed=0,sub=5,amp=.32):
    """unit cauliflower; meshes are shared"""
    k=(seed%6,sub,amp);me=_pm.get(k)
    try: ok=me is not None and me.name in bpy.data.meshes
    except ReferenceError: ok=False
    if not ok:
        me=bpy.data.meshes.new('pf');bm=bmesh.new();bmesh.ops.create_icosphere(bm,subdivisions=sub,radius=1)
        for v in bm.verts:
            n=v.co.normalized();q=n*1.5+V((seed%6*7.7,0,0));b1=1-min(1,noise.voronoi(q)[0][0]*1.1);b2=1-min(1,noise.voronoi(q*2.3)[0][0]*1.1);b3=1-min(1,noise.voronoi(q*5.1)[0][0]*1.1);v.co=n*(.72+amp*(b1+.45*b2+.2*b3))
        bm.to_mesh(me);bm.free();me.polygons.foreach_set('use_smooth',[True]*len(me.polygons));me.materials.append(None);_pm[k]=me
    o=link(bpy.data.objects.new('pf',me));o.material_slots[0].link='OBJECT';o.material_slots[0].material=mat;return o
def haze(size,loc,dens=.01,c=(.8,.85,.9),an=.3):  # a box of thin fog
    m=bpy.data.materials.new('fog');m.use_nodes=True;t=m.node_tree;t.nodes.remove(t.nodes['Principled BSDF']);v=nd(t,'VolumePrincipled');v.inputs['Color'].default_value=(*c,1);v.inputs['Density'].default_value=dens;v.inputs['Anisotropy'].default_value=an;t.links.new(v.outputs[0],t.nodes['Material Output'].inputs['Volume']);return box(*size,m,loc,bev=0)
def streaks(n,R,L,col=(1,.55,.25),s=3,seed=0,r=(.004,.012),ln=(1.5,5)):  # light streaks on the inside of a shaft, moved by up()
    g=np.random.default_rng(seed);S=[]
    for i in range(n): a=g.uniform(0,6.283);q=g.uniform(*R);o=box(g.uniform(*r),g.uniform(*r),g.uniform(*ln),glow(tuple(min(1,c*g.choice((.6,1,1))) for c in col),s*float(g.choice((.4,1,2)))),(q*math.cos(a),q*math.sin(a),0),bev=0);S.append((o,g.uniform(0,L)))
    return S
# ---- people helpers
_make=make
def make(n,**k):  # skin pores fade out unless it is a close-up (hi=1): in hard sun they turn into speckles
    h=_make(n,**k)
    for m in bpy.data.materials:
        if m.name.startswith(n+'_skin'):
            for q in m.node_tree.nodes:
                if q.type=='BUMP': q.inputs['Strength'].default_value=.12 if k.get('hi') else .04
    e0=h.expr
    def expr(mix,frame=None,**x):  # a wider mouth than this pushes the gums through the cheek
        o=sum(h.EX[a].get('mouth-open',0)*w for a,w in mix.items());x['mouth_open']=min(.62,o+x.get('mouth_open',0))-o
        r_=sum(h.EX[a].get('mouth-retraction',0)*w for a,w in mix.items());x['mouth_retraction']=min(.35,r_+x.get('mouth_retraction',0))-r_;e0(mix,frame,**x)
    h.expr=expr;return h
def onhead(h,o,off=(0,0,0),rot=(0,0,0)):  # fix a prop to the head; off is measured from the point between the eyes
    b=h.rig.data.bones['head'];o.parent=h.rig;o.parent_type='BONE';o.parent_bone='head';o.matrix_parent_inverse=(b.matrix_local@Matrix.Translation((0,b.length,0))).inverted();o.location=h.eyeh+V(off);o.rotation_euler=[rad(q) for q in rot];return o
def hardhat(h,c=(.75,.42,.03)):
    m=plain(c,.35,0,.5);pr=[(.0,.114),(.045,.109),(.085,.089),(.108,.056),(.115,.02),(.116,0),(.150,-.008),(.150,-.012),(.114,-.006)];s=lathe(pr,m,n=40);s.scale=(.90,1.10,1);Z=lambda x,y:float(np.interp(math.hypot(x/.90,y/1.10),[q[0] for q in pr[:5]],[q[1] for q in pr[:5]]));r=[tube([(x,y,Z(x,y)-.001-.016*abs(y/.095)**5) for y in np.linspace(-.095,.095,25)],.0065,m) for x in(-.033,0,.033)];return onhead(h,par([s]+r,empty()),(0,.075,.058),(-6,0,0))
def fall(h,t,amp=1,seed=0):  # skydiver on his back or belly: limbs spread and flailing
    h.reset();h.spine(-14+5*math.sin(t*5+seed),4*math.sin(t*4.1),0);h.head(-6+6*math.sin(t*4.7),5*math.sin(t*3.9),0)
    for sd,s in(('L',1),('R',-1)):
        a=math.sin(t*9+s*1.3+seed)*amp;b=math.cos(t*8+s+seed)*amp;q,p=h.fk('upperarm01.'+sd);h.arm(sd,p+V((s*(.42+.05*a),-.22+.10*b,.16+.14*a)),pole=(s*.4,.7,-.6),fingers=(s*.8,-.35,.45),palm=(0,-1,.1));h.curl(sd,14+8*b,6,6);f=h.H['foot.'+sd];h.leg(sd,(s*(.26+.05*b),-.30+.16*a,f.z+.24+.06*b),pole=(s*.4,-1,0),foot=(32,0,s*10))
def tex(f): return TEX+f
def disc(r,f,loc,rot=(90,0,0),em=0,ro=.4):  # round picture
    o=pic(2*r,2*r,f,loc,rot,em,ro);me=o.data;bm=bmesh.new();bmesh.ops.create_circle(bm,cap_ends=True,radius=r,segments=64);uv=bm.loops.layers.uv.new()
    for q in bm.faces:
        for l in q.loops: l[uv].uv=(l.vert.co.x/(2*r)+.5,l.vert.co.y/(2*r)+.5)
    bm.to_mesh(me);bm.free();return o
# ---- the planet: public domain NASA Blue Marble, city lights and clouds (see earthtex in setup)
def pmat(day='earth_day.jpg',sea=True,night=0,rot=0,warm=0,relief=.6):
    m,t,b=newmat('earth');a=nd(t,'TexImage');a.image=bpy.data.images.load(TEX+day,check_existing=True);t.links.new(mixc(t,1,a.outputs[0],(.92,.95,1.0),'MULTIPLY') if not warm else mixc(t,warm,a.outputs[0],(.35,.22,.12)),b.inputs['Base Color']);b.inputs['Roughness'].default_value=.75
    if sea: w=nd(t,'TexImage');w.image=bpy.data.images.load(TEX+'earth_water.png',check_existing=True);w.image.colorspace_settings.name='Non-Color';t.links.new(ramp(t,w.outputs[0],((.2,(.85,.85,.85)),(.8,(.32,.32,.32)))),b.inputs['Roughness'])
    if relief: h=nd(t,'TexImage');h.image=bpy.data.images.load(TEX+'earth_topo.png',check_existing=True);h.image.colorspace_settings.name='Non-Color';bump(t,b,h.outputs[0],relief,.012)
    if night: g=nd(t,'TexImage');g.image=bpy.data.images.load(TEX+'earth_night.jpg',check_existing=True);t.links.new(ramp(t,g.outputs[0],((.12,(0,0,0)),(.75,(1,.62,.28)))),b.inputs['Emission Color']);b.inputs['Emission Strength'].default_value=night
    return m
def sph(R,mat,nu=192,nv=96,lon=(-180,180),lat=(-90,90)):
    U=np.radians(np.linspace(*lon,nu+1));W=np.radians(np.linspace(*lat,nv+1));u,w=np.meshgrid(U,W);v=np.stack([np.cos(w)*np.cos(u),np.cos(w)*np.sin(u),np.sin(w)],-1).reshape(-1,3)*R;i=np.arange((nu+1)*(nv+1)).reshape(nv+1,nu+1);f=np.stack([i[:-1,:-1],i[:-1,1:],i[1:,1:],i[1:,:-1]],-1).reshape(-1,4);o=mesh(v,f,mat);uv=o.data.uv_layers.new();q=np.stack([(np.degrees(u)+180)/360,(np.degrees(w)+90)/180],-1).reshape(-1,2)[f.ravel()];uv.data.foreach_set('uv',q.astype(np.float32).ravel());return o
def air(R,c=(.25,.52,1),s=2.2,k=1.022,sun=None,rg=(-180,180)):  # blue glow at the rim, brighter towards the sun
    m=bpy.data.materials.new('air');m.use_nodes=True;t=m.node_tree;t.nodes.remove(t.nodes['Principled BSDF']);g=nd(t,'NewGeometry');d=nd(t,'VectorMath',operation='DOT_PRODUCT');t.links.new(g.outputs['Normal'],d.inputs[0]);t.links.new(g.outputs['Incoming'],d.inputs[1]);e=mth(t,'ABSOLUTE',d.outputs['Value']);f=ramp(t,e,((0,(0,0,0)),(.10,(.30,.30,.30)),(.215,(1,1,1)),(.27,(.36,.36,.36)),(.42,(.10,.10,.10)),(.7,(.03,.03,.03)),(1,(.015,.015,.015))))
    if sun is not None: q=nd(t,'VectorMath',operation='DOT_PRODUCT');t.links.new(g.outputs['Normal'],q.inputs[0]);q.inputs[1].default_value=V(sun).normalized();f=mth(t,'MULTIPLY',f,ramp(t,mth(t,'ADD',mth(t,'MULTIPLY',q.outputs['Value'],.5),.5),((.34,(.0,.0,.0)),(.66,(1,1,1)))))
    em=nd(t,'Emission');em.inputs[0].default_value=(*c,1);t.links.new(mth(t,'MULTIPLY',f,s),em.inputs[1]);tr=nd(t,'BsdfTransparent');ad=nd(t,'AddShader');t.links.new(em.outputs[0],ad.inputs[0]);t.links.new(tr.outputs[0],ad.inputs[1]);bf=nd(t,'MixShader');t.links.new(g.outputs['Backfacing'],bf.inputs[0]);t.links.new(ad.outputs[0],bf.inputs[1]);tr2=nd(t,'BsdfTransparent');t.links.new(tr2.outputs[0],bf.inputs[2]);t.links.new(bf.outputs[0],t.nodes['Material Output'].inputs[0]);o=sph(R*k,m,128,64,rg);o.visible_shadow=False;return o
def cloudm(op=1.0):
    m,t,b=newmat('cl');a=nd(t,'TexImage');a.image=bpy.data.images.load(TEX+'earth_clouds.png',check_existing=True);b.inputs['Base Color'].default_value=(.9,.92,.95,1);b.inputs['Roughness'].default_value=1;t.links.new(mth(t,'MULTIPLY',a.outputs['Alpha'],op),b.inputs['Alpha']);return m
def stars(n=1500,R=400,seed=0,s=1):
    g=np.random.default_rng(seed);d=g.normal(0,1,(n,3));d/=np.linalg.norm(d,axis=1)[:,None];r=R*.0011*g.uniform(.35,1.25,n)**2*s;v=[];u=np.array([[1,0,0],[-1,0,0],[0,1,0],[0,-1,0],[0,0,1],[0,0,-1]]);F=np.array([[0,2,4],[2,1,4],[1,3,4],[3,0,4],[2,0,5],[1,2,5],[3,1,5],[0,3,5]]);v=(d[:,None]*R+u[None]*r[:,None,None]).reshape(-1,3);f=(F[None]+np.arange(n)[:,None,None]*6).reshape(-1,3);return mesh(v,f,glow((.92,.95,1),2.5),smooth=False)
def earth(loc=(0,0,0),R=1,lon=0,tilt=0,sun=(1,-.6,.35),clouds=1,night=0,cut=None,glowk=1,hole=0,**k):
    """lon faces -y. cut=(a,b): wedge of longitude (relative to the camera side) removed to show the layers inside"""
    e=empty(loc,(tilt,0,-90-lon));P=[]
    if cut: a,b=lon+cut[0],lon+cut[1];rg=(b,a+360)
    else: rg=(-180,180)
    def uvw(o): o.data.uv_layers.active  # longitudes beyond 180 wrap by texture repeat
    P.append(sph(R,pmat(night=night,**k),256,128,rg))
    if clouds: P.append(sph(R*1.006,cloudm(clouds),192,96,rg))
    if cut:
        m,t,q=newmat('inside');tc=nd(t,'TexCoord').outputs['Object'];ln=nd(t,'VectorMath',operation='LENGTH');t.links.new(tc,ln.inputs[0]);r=mth(t,'DIVIDE',ln.outputs['Value'],R);nz=fbm(t,tc,5/R,9,.6,.6);rr=mth(t,'ADD',r,mth(t,'MULTIPLY',mth(t,'SUBTRACT',nz,.5),.03))
        col=ramp(t,rr,((0,(1,.86,.55)),(.185,(1,.80,.42)),(.20,(1,.45,.10)),(.53,(.90,.24,.04)),(.555,(.42,.075,.025)),(.80,(.23,.055,.025)),(.965,(.12,.045,.03)),(.985,(.20,.13,.09))));em=ramp(t,rr,((0,(1,.78,.42)),(.185,(1,.66,.28)),(.20,(1,.33,.05)),(.53,(.75,.13,.012)),(.56,(.18,.018,.003)),(.80,(.03,.003,.001)),(.9,(0,0,0))));sh=ramp(t,nz,((.3,(.45,.45,.45)),(.7,(1.25,1.25,1.25))));t.links.new(mixc(t,1,col,sh,'MULTIPLY'),q.inputs['Base Color']);t.links.new(mixc(t,1,em,sh,'MULTIPLY'),q.inputs['Emission Color']);q.inputs['Emission Strength'].default_value=1.7*glowk;q.inputs['Roughness'].default_value=.8;bump(t,q,nz,.6,.010*R)
        for L in(a,b):
            n=64;rs=np.linspace(0,R,24);w=np.linspace(-np.pi/2,np.pi/2,n+1);W,Q=np.meshgrid(w,rs);v=np.stack([Q*np.cos(W)*math.cos(rad(L)),Q*np.cos(W)*math.sin(rad(L)),Q*np.sin(W)],-1).reshape(-1,3);i=np.arange(24*(n+1)).reshape(24,n+1);f=np.stack([i[:-1,:-1],i[:-1,1:],i[1:,1:],i[1:,:-1]],-1).reshape(-1,4);P.append(mesh(v,f,m))
    P.append(air(R,sun=sun,rg=rg));par(P,e);return e,P
def sunball(R=1,s=6,flare=0,seed=0):  # boiling surface, darker rim, glow around it
    m=bpy.data.materials.new('sun');m.use_nodes=True;t=m.node_tree;t.nodes.remove(t.nodes['Principled BSDF']);tc=nd(t,'TexCoord').outputs['Object'];mp=nd(t,'Mapping');t.links.new(tc,mp.inputs[0]);mp.name='mv';f=fbm(t,mp.outputs[0],7/R,12,.68,1.2);g=fbm(t,mp.outputs[0],1.6/R,5,.6,.8);vo=nd(t,'TexVoronoi');vo.inputs['Scale'].default_value=26/R;t.links.new(mp.outputs[0],vo.inputs['Vector']);x=mth(t,'ADD',mth(t,'MULTIPLY',f,.62),mth(t,'ADD',mth(t,'MULTIPLY',g,.42),mth(t,'MULTIPLY',vo.outputs[0],-.08)));c=ramp(t,x,((.34,(.10,.008,.0)),(.44,(.75,.11,.008)),(.53,(1,.34,.03)),(.64,(1,.72,.22)),(.78,(1,.95,.7))));lw=nd(t,'LayerWeight');lw.inputs[0].default_value=.35;l=ramp(t,lw.outputs['Facing'],((0,(1,1,1)),(.7,(.75,.6,.5)),(1,(.55,.16,.04))));e=nd(t,'Emission');t.links.new(mixc(t,1,c,l,'MULTIPLY'),e.inputs[0]);e.inputs[1].default_value=s;t.links.new(e.outputs[0],t.nodes['Material Output'].inputs[0]);o=sph(R,m,128,64);return o,mp
def halo(R,c=(1,.42,.10),s=1.6,k=1.9,face=None):  # soft glow disc behind a bright ball; point it at the camera
    m=bpy.data.materials.new('halo');m.use_nodes=True;t=m.node_tree;t.nodes.remove(t.nodes['Principled BSDF']);tc=nd(t,'TexCoord').outputs['Object'];ln=nd(t,'VectorMath',operation='LENGTH');t.links.new(tc,ln.inputs[0]);a=ramp(t,mth(t,'DIVIDE',ln.outputs['Value'],R*k),((.0,(1,1,1)),(1/k*.98,(1,1,1)),(1/k*1.12,(.32,.32,.32)),(1/k*1.45,(.08,.08,.08)),(1,(0,0,0))),'EASE');e=nd(t,'Emission');e.inputs[0].default_value=(*c,1);t.links.new(mth(t,'MULTIPLY',a,s),e.inputs[1]);tr=nd(t,'BsdfTransparent');ad=nd(t,'AddShader');t.links.new(e.outputs[0],ad.inputs[0]);t.links.new(tr.outputs[0],ad.inputs[1]);t.links.new(ad.outputs[0],t.nodes['Material Output'].inputs[0]);n=96;v=[(0,0,0)]+[(R*k*math.cos(6.28319*i/n),0,R*k*math.sin(6.28319*i/n)) for i in range(n)];o=mesh(v,[(0,1+i,1+(i+1)%n) for i in range(n)],m,smooth=False)
    if face is not None: o.rotation_euler=(V(face)).to_track_quat('-Y','Z').to_euler()
    o.visible_shadow=False;return o
def plane_(c=(.80,.81,.82),stripe=(.05,.16,.30)):  # airliner, nose to -y, about 38 m
    w=plain(c,.3,.05,.6);st=plain(stripe,.35,0,.5);dk=plain((.012,.014,.018),.1,0,1);mt=plain((.5,.51,.53),.3,.9);pr=[(0,-19),(.55,-18.7),(1.1,-17.9),(1.6,-16.6),(1.92,-14.6),(2,-12),(2,8),(1.85,11),(1.4,14.5),(.8,17.6),(.35,19)];f=lathe([(r,z) for r,z in pr],w,n=56);f.rotation_euler=(rad(-90),0,0);f.scale=(1,1,1);P=[f]
    v=[];q=[]
    for s in(-1,1):
        for i in range(44): y=-13+i*.52;k=len(v);x=s*1.985;v+=[(x,y,.42),(x,y+.24,.42),(x*.985,y+.24,.78),(x*.985,y,.78)];q.append((k,k+1,k+2,k+3))
    P.append(mesh(np.array(v)*np.array([1.012,1,1]),q,dk,smooth=False))
    for s in(-1,1): P.append(mesh([(s*.12,-18.15,.95),(s*1.0,-17.45,.80),(s*1.18,-17.1,1.15),(s*.12,-17.6,1.42)],[(0,1,2,3)],dk,smooth=False))
    def wing(a,b,ya,yb,ca,cb,za,zb,th,mat):  # from x=a to x=b
        v=[];n=14
        for x,y,c_,z,k in((a,ya,ca,za,th),(b,yb,cb,zb,th*.5)):
            for i in range(n): u=2*math.pi*i/n;X=(1-math.cos(u))/2;v.append((x,y+X*c_,z+math.copysign(1,math.sin(u))*k*c_*2.2*(.2969*math.sqrt(X)-.126*X-.3516*X*X+.2843*X**3-.1036*X**4)*(1 if abs(math.sin(u))>1e-6 else 0)))
        return mesh(v,[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)],mat,smooth=True)
    for s in(-1,1):
        P+=[wing(s*1.4,s*17,-3.6,5.2,7,1.8,-1.1,.55,.12,mt),wing(s*.4,s*6.3,13.6,16.8,3.6,1.5,.7,1.1,.1,w)];e=lathe([(.85,-2.0),(1.02,-1.7),(1.05,-.4),(.9,1.2),(.55,2.2),(0,2.3)],w,(s*5.6,-2.7,-2.1),40);e.rotation_euler=(rad(-90),0,0);i_=lathe([(0,-1.55),(.84,-1.5),(.87,-1.95)],dk,(s*5.6,-2.7,-2.1),40);i_.rotation_euler=(rad(-90),0,0);P+=[e,i_,box(.25,3,1.0,w,(s*5.6,-1.6,-1.2),bev=.1)]
    fn=wing(0,5.8,0,4.2,5.2,2.2,0,0,.09,st);fn.rotation_euler=(0,rad(-90),0);fn.location=(0,12.3,1.2);P.append(fn);return par(P,empty())
def cabin(night=0):  # window seats of an airliner; passenger sits at x=0 facing -y, window wall at x=.62
    wl=plain((.52,.52,.50) ,.55);bl=fabric((.045,.075,.13),420);gr=plain((.30,.31,.33),.5);P=[]
    for y in(.0,.86):
        for x in(0,-.52,-1.04): P+=[box(.46,.46,.14,bl,(x,y+.02,.42),bev=.05,seg=4),box(.46,.12,.78,bl,(x,y+.30,.82),(-9,0,0),bev=.05,seg=4),box(.32,.09,.17,fabric((.40,.41,.42),300),(x,y+.33,1.13),(-9,0,0),bev=.03,seg=4)]
        for x in(-.26,-.78,.26): P.append(box(.05,.42,.05,gr,(x,y+.02,.62),bev=.018))
        P.append(box(1.5,.30,.02,gr,(-.52,y+.42,.78),(80,0,0),bev=.01))
    n=40;a=[2*math.pi*i/n for i in range(n)]
    def ov(rx,rz,x): return [(x,math.copysign(abs(math.cos(u))**.55,math.cos(u))*rx,math.copysign(abs(math.sin(u))**.55,math.sin(u))*rz) for u in a]
    for y in(-1.29,-.43,.43):   # wall panel with a rounded window
        Z=1.02;o1=ov(.125,.18,.60);o2=ov(.165,.225,.555);v=[(X,Y+y,W+Z) for X,Y,W in o1+o2];L=[]
        for u in a: k=max(abs(math.cos(u)),abs(math.sin(u))/1.0);X=.56+0;L.append((X,y+max(-.43,min(.43,math.cos(u)/k*.43)),Z+(math.sin(u)/k)*(.75)))
        v+=L;f=[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)]+[(n+i,n+(i+1)%n,2*n+(i+1)%n,2*n+i) for i in range(n)];P.append(mesh(v,f,wl,smooth=False))
    P+=[box(.35,3.4,.30,wl,(.36,-.2,1.86),(0,28,0),bev=.05,seg=4),box(2.6,3.4,.05,wl,(-.9,-.2,2.05)),box(2.6,3.4,.02,fabric((.09,.10,.13),300),(-.6,-.2,0))];return P
def pool(rx,ry,loc,c=(1,.55,.22),s=.35):  # soft patch of lamp light on the ground
    m=bpy.data.materials.new('pool');m.use_nodes=True;t=m.node_tree;t.nodes.remove(t.nodes['Principled BSDF']);ln=nd(t,'VectorMath',operation='LENGTH');t.links.new(nd(t,'TexCoord').outputs['Object'],ln.inputs[0]);e=nd(t,'Emission');e.inputs[0].default_value=(*c,1);t.links.new(mth(t,'MULTIPLY',ramp(t,ln.outputs['Value'],((0,(1,1,1)),(.35,(.42,.42,.42)),(1,(0,0,0))),'EASE'),s),e.inputs[1]);tr=nd(t,'BsdfTransparent');ad=nd(t,'AddShader');t.links.new(e.outputs[0],ad.inputs[0]);t.links.new(tr.outputs[0],ad.inputs[1]);t.links.new(ad.outputs[0],t.nodes['Material Output'].inputs[0]);n=32;o=mesh([(0,0,0)]+[(math.cos(6.28319*i/n),math.sin(6.28319*i/n),0) for i in range(n)],[(0,1+i,1+(i+1)%n) for i in range(n)],m,loc,False);o.scale=(rx,ry,1);o.visible_shadow=False;return o
# ---- night cities, northern lights, power lines, spacecraft
import space as SPC, land as LD
def winmat(seed=0,lit=.45,s=4,wall=(.03,.033,.04),wx=2.1,wz=3.3,glass=0,day=0):  # office wall with random lit windows; node 'on' switches the power
    m,t,b=newmat('win');tc=nd(t,'TexCoord').outputs['Object'];x=nd(t,'SeparateXYZ');t.links.new(tc,x.inputs[0]);u=mth(t,'DIVIDE',mth(t,'ADD',x.outputs[0],x.outputs[1]),wx);w=mth(t,'DIVIDE',x.outputs[2],wz);fu,fw=mth(t,'FRACT',u),mth(t,'FRACT',w);inn=mth(t,'MULTIPLY',mth(t,'MULTIPLY',mth(t,'GREATER_THAN',fu,.16),mth(t,'LESS_THAN',fu,.84)),mth(t,'MULTIPLY',mth(t,'GREATER_THAN',fw,.24),mth(t,'LESS_THAN',fw,.80)));g=nd(t,'NewGeometry');n=nd(t,'SeparateXYZ');t.links.new(g.outputs['Normal'],n.inputs[0]);inn=mth(t,'MULTIPLY',inn,mth(t,'LESS_THAN',mth(t,'ABSOLUTE',n.outputs[2]),.5))
    c=nd(t,'CombineXYZ');t.links.new(mth(t,'FLOOR',u),c.inputs[0]);t.links.new(mth(t,'FLOOR',w),c.inputs[1]);oi=nd(t,'ObjectInfo');t.links.new(mth(t,'MULTIPLY',oi.outputs['Random'],97),c.inputs[2]);wn=nd(t,'TexWhiteNoise');t.links.new(c.outputs[0],wn.inputs[0]);on=nd(t,'Value');on.name='on';on.outputs[0].default_value=1
    t.links.new(mixc(t,inn,wall,(.012,.018,.026) if not glass else (.03,.05,.07)),b.inputs['Base Color']);t.links.new(mth(t,'SUBTRACT',.75,mth(t,'MULTIPLY',inn,.68)),b.inputs['Roughness'])
    e=mth(t,'MULTIPLY',mth(t,'MULTIPLY',inn,mth(t,'LESS_THAN',wn.outputs[0],lit)),mth(t,'MULTIPLY',on.outputs[0],s));t.links.new(ramp(t,wn.outputs[1],((0,(1,.55,.22)),(.55,(1,.74,.42)),(.8,(1,.92,.80)),(1,(.60,.80,1)))),b.inputs['Emission Color']);t.links.new(e,b.inputs['Emission Strength']);m['sw']=1;return m
def setpower(m,v): m.node_tree.nodes['on'].outputs[0].default_value=v
def aurora(pts,h=30,z=12,cols=((.10,1,.35),(.9,.10,.25)),s=2.2,seed=0,n=260,fold=2.0):
    """a waving curtain of light along the path pts [(x,y)...]; move it by setting o['mv'] node 'mv' location"""
    P=np.array(pts,float);d=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))];u=np.linspace(0,d[-1],n);X=np.interp(u,d,P[:,0]);Y=np.interp(u,d,P[:,1]);k=np.linspace(0,1,14);v=np.array([(X[i]+fold*(math.sin(u[i]*.31+seed)+.5*math.sin(u[i]*.83+seed*2)),Y[i]+fold*(math.cos(u[i]*.27+seed)+.5*math.sin(u[i]*.71)),z+h*q) for i in range(n) for q in k]);i=np.arange(n*14).reshape(n,14);f=np.stack([i[:-1,:-1],i[1:,:-1],i[1:,1:],i[:-1,1:]],-1).reshape(-1,4)
    m=bpy.data.materials.new('aur');m.use_nodes=True;t=m.node_tree;t.nodes.remove(t.nodes['Principled BSDF']);uv=nd(t,'UVMap');mp=nd(t,'Mapping');mp.name='mv';t.links.new(uv.outputs[0],mp.inputs[0]);mp.inputs['Scale'].default_value=(d[-1]*.16,.10,1);a=fbm(t,mp.outputs[0],3.2,4,.6);b_=fbm(t,mp.outputs[0],.55,3,.5);x=nd(t,'SeparateXYZ');t.links.new(uv.outputs[0],x.inputs[0]);ve=ramp(t,x.outputs[1],((0,(0,0,0)),(.05,(1,1,1)),(.20,(.55,.55,.55)),(.6,(.14,.14,.14)),(1,(0,0,0))));en=ramp(t,x.outputs[0],((0,(0,0,0)),(.12,(1,1,1)),(.88,(1,1,1)),(1,(0,0,0))))
    q=mth(t,'MULTIPLY',mth(t,'MULTIPLY',ramp(t,a,((.28,(.12,.12,.12)),(.72,(1,1,1)))),ramp(t,b_,((.30,(.05,.05,.05)),(.62,(1,1,1))))),mth(t,'MULTIPLY',ve,en));pw=nd(t,'Value');pw.name='on';pw.outputs[0].default_value=s;e=nd(t,'Emission');t.links.new(ramp(t,x.outputs[1],((0,cols[0]),(.18,cols[0]),(.55,cols[1]),(1,cols[1]))),e.inputs[0]);t.links.new(mth(t,'MULTIPLY',q,pw.outputs[0]),e.inputs[1]);tr=nd(t,'BsdfTransparent');ad=nd(t,'AddShader');t.links.new(e.outputs[0],ad.inputs[0]);t.links.new(tr.outputs[0],ad.inputs[1]);t.links.new(ad.outputs[0],t.nodes['Material Output'].inputs[0])
    o=mesh(v,f,m);l=o.data.uv_layers.new();U=np.stack(np.meshgrid(u/d[-1],k,indexing='ij'),-1).reshape(-1,2)[f.ravel()];l.data.foreach_set('uv',U.astype(np.float32).ravel());o.visible_shadow=False;return o,mp
def pylon(loc=(0,0,0),h=26,rz=0):
    st=plain((.33,.34,.35),.5,.6);P=[];w=lambda z:2.6*(1-z/h)**1.1+.35
    def seg(a,b,r=.07): P.append(tube([a,tuple((V(a)+V(b))/2),b],r,st))
    zs=[h*(1-(1-i/7)**1.25) for i in range(8)]
    for a,b in zip(zs,zs[1:]):
        for s,q in((-1,-1),(1,-1),(1,1),(-1,1)): seg((s*w(a),q*w(a),a),(s*w(b),q*w(b),b),.10);u,v=-q,s;seg((s*w(a),q*w(a),a),(u*w(b),v*w(b),b),.045);seg((u*w(a),v*w(a),a),(s*w(b),q*w(b),b),.045)
    for z,L in((h*.66,6.2),(h*.80,5.0),(h*.94,3.9)):
        for s in(-1,1): seg((s*.4,-.4,z),(s*L,0,z+.2));seg((s*.4,.4,z),(s*L,0,z+.2));seg((0,0,z+1.7),(s*L,0,z+.2),.055);P.append(cyl(.11,.11,1.4,plain((.10,.06,.05),.2,0,1),(s*L,0,z-.5),n=10))
    return par(P,empty(loc,(0,0,rz))),[(s*L,z-1.2) for z,L in((h*.66,6.2),(h*.80,5.0),(h*.94,3.9)) for s in(-1,1)]
def solarpanel(w,h,nx,ny):
    m,t,b=newmat('pv');v=nd(t,'TexCoord').outputs['Object'];k=nd(t,'TexBrick');k.offset=0;t.links.new(v,k.inputs['Vector'])
    for a,q in(('Scale',1),('Brick Width',w/nx),('Row Height',h/ny),('Mortar Size',.012),('Bias',0)): k.inputs[a].default_value=q
    k.inputs['Color1'].default_value=(.008,.018,.075,1);k.inputs['Color2'].default_value=(.014,.028,.11,1);k.inputs['Mortar'].default_value=(.35,.36,.38,1);t.links.new(k.outputs[0],b.inputs['Base Color']);b.inputs['Roughness'].default_value=.18;b.inputs['Coat Weight'].default_value=1;return box(w,h,.03,m,bev=0)
def satellite():  # body, two wings, dish; about 9 m across
    gd=plain((.75,.48,.14),.28,1);wh=plain((.75,.75,.74),.4);dk=plain((.05,.05,.055),.5);P=[box(1.2,1.1,1.7,gd,(0,0,0),bev=.03),box(1.0,.9,.12,wh,(0,0,.9)),cyl(.28,.20,.30,dk,(0,0,-.98))]
    for s in(-1,1):
        P.append(cyl(.04,.04,.7,wh,(s*.9,0,0),(0,90,0),12))
        for i in range(2): p=solarpanel(1.55,1.5,5,6);p.location=(s*(2.05+i*1.65),0,0);p.rotation_euler=(rad(62),0,0);P.append(p)
    d=lathe([(0,0),(.20,.03),(.42,.13),(.60,.27),(.62,.28),(.42,.15),(0,.02)],wh);d.location=(0,-.62,.25);d.rotation_euler=(rad(78),0,0);P+=[d,cyl(.012,.012,.5,wh,(0,-.86,.30),(78,0,0),8),box(.09,.09,.09,dk,(0,-1.1,.34))];return par(P,empty())
def sparks(n,seed=0,c=(1,.62,.25),s=22,r=(.0015,.004)):
    """burst(t0-relative seconds, origin, speed) places n hot sparks"""
    g=np.random.default_rng(seed);S=[]
    for i in range(n): d=g.normal(0,1,3);d/=np.linalg.norm(d);d[2]=abs(d[2])*.9+.15;S.append((box(float(g.uniform(*r)),float(g.uniform(*r)),float(g.uniform(.012,.035)),glow(c if g.random()<.7 else (1,.85,.6),s),bev=0),d,g.uniform(.4,1.3),g.uniform(.18,.55)))
    def burst(u,o,v=1.2,k=1.0):
        for b,d,w,life in S:
            ok=0<u<life
            b.hide_render=not ok
            if ok: q=V(d)*v*w;p=V(o)+q*u+V((0,0,-4.9*u*u));b.location=p;z=q+V((0,0,-9.8*u));b.rotation_euler=z.to_track_quat('Z','Y').to_euler();b.scale=(k,k,k*(1-u/life)+.05)
    return burst
def flame(loc=(0,0,0),h=.05,r=.012,s=6):  # candle or lamp flame; returns the object to flicker (scale z)
    m=bpy.data.materials.new('fl');m.use_nodes=True;t=m.node_tree;t.nodes.remove(t.nodes['Principled BSDF']);x=nd(t,'SeparateXYZ');t.links.new(nd(t,'TexCoord').outputs['Object'],x.inputs[0]);lw=nd(t,'LayerWeight');lw.inputs[0].default_value=.45;k=mth(t,'DIVIDE',x.outputs[2],h);e=nd(t,'Emission');t.links.new(ramp(t,k,((0,(.10,.25,1)),(.14,(1,.45,.10)),(.45,(1,.72,.28)),(1,(1,.50,.12)))),e.inputs[0]);e.inputs[1].default_value=s;tr=nd(t,'BsdfTransparent');mx=nd(t,'MixShader');t.links.new(ramp(t,lw.outputs['Facing'],((0,(0,0,0)),(.55,(.15,.15,.15)),(1,(1,1,1)))),mx.inputs[0]);t.links.new(e.outputs[0],mx.inputs[1]);t.links.new(tr.outputs[0],mx.inputs[2]);t.links.new(mx.outputs[0],t.nodes['Material Output'].inputs[0]);o=lathe([(0,0),(r*.7,h*.08),(r,h*.24),(r*.82,h*.45),(r*.42,h*.72),(r*.12,h*.93),(0,h)],m,loc,24);o.visible_shadow=False;return o
def candle(loc=(0,0,0),h=.12,r=.022):
    m,t,b=newmat('wax');b.inputs['Base Color'].default_value=(.72,.62,.44,1);b.inputs['Roughness'].default_value=.45;b.inputs['Subsurface Weight'].default_value=.4;b.inputs['Subsurface Scale'].default_value=.02;b.inputs['Emission Color'].default_value=(1,.45,.12,1);b.inputs['Emission Strength'].default_value=.10
    P=[lathe([(0,0),(r,0),(r,h*.97),(r*.9,h),(r*.6,h*.985),(0,h*.98)],m,n=32),cyl(.0012,.0012,.012,plain((.02,.015,.01),.9),(0,0,h+.004),n=8),cyl(.05,.045,.008,plain((.45,.32,.12),.3,1),(0,0,.004))];f=flame((0,0,h+.006));P.append(f);l=bpy.data.lights.new('l','POINT');l.energy=2.2;l.color=(1,.58,.24);l.shadow_soft_size=.02;o=link(bpy.data.objects.new('cl',l));o.location=(0,0,h+.045);P.append(o);e=par(P,empty(loc));return e,f,o
# ---- a suburban street along y, wind, dust, waves
def lamppost(loc,h=5.5,lit=0,side=1):
    m=plain((.10,.11,.11),.5,.4);P=[cyl(.07,.05,h,m,(0,0,h/2),n=14),cyl(.12,.10,.5,m,(0,0,.25),n=14),tube([(0,0,h-.1),(side*.3,0,h+.25),(side*1.2,0,h+.3)],.035,m),box(.6,.22,.10,m,(side*1.35,0,h+.27),bev=.03),box(.46,.15,.03,glow((1,.75,.45),lit) if lit else plain((.7,.7,.66),.3),(side*1.35,0,h+.205),bev=0)];return par(P,empty(loc))
HC=[(.50,.52,.50),(.36,.42,.46),(.55,.47,.33),(.42,.24,.18),(.52,.50,.44),(.30,.36,.30)]
def street_(n=4,lit=0,seed=0,trees=True,gr=((.085,.135,.032),(.035,.062,.015)),cars=True,y0=6,blades=26000,x=(-9.4,9.4),gm=None,near=(-5.6,5.6,-4,7)):
    """road along +y through the origin, houses on both sides; returns dict(houses, trees, posts, cars)"""
    R=dict(houses=[],trees=[],posts=[],cars=[]);g=np.random.default_rng(seed);box(300,300,.1,gm or lawn(*gr),(0,120,-.13),bev=0);box(6.4,200,.1,asphalt(),(0,80,-.05),bev=0);cn=rock((.36,.35,.33),(.25,.245,.23),2)
    for s in(-1,1): box(.16,200,.16,cn,(s*3.28,80,.03),bev=.01);[box(1.4,1.44,.10,cn,(s*4.9,-18+i*1.5,-.0),bev=.012) for i in range(70)]
    for i in range(24): box(.12,2.0,.006,plain((.62,.58,.45),.8),(0,-14+i*5,.002),bev=0)
    for i in range(n):
        for s in(-1,1): R['houses'].append(house((s*10.2,y0+i*13.5+(2 if s>0 else 0),0),90*(-s),HC[int(g.integers(6))],10,7.5,2.8,1+int(g.random()<.45),((.085,.08,.08),(.11,.06,.045),(.06,.07,.08))[int(g.integers(3))],lit,((.20,.045,.035),(.05,.10,.16),(.16,.10,.05))[int(g.integers(3))],seed=seed+i*2+(s>0)))
    if trees: R['trees']=[tree((s*6.9,y0-3+i*13.5+(6 if s>0 else 0),0),6.5+g.random()*1.5,i*2+(s>0)+seed,n=5200) for i in range(n) for s in(-1,1)]
    R['posts']=[lamppost((s*3.9,y0+4+i*18,0),5.6,lit*2,-s) for i in range(3) for s in(-1,1)]
    if cars: R['cars']=[carbody((s*2.25,y,0),0 if s<0 else 180,c) for s,y,c in((-1,y0+3,(.30,.03,.025)),(1,y0+9,(.05,.10,.20)),(-1,y0+17,(.42,.42,.43)),(1,y0+27,(.04,.045,.05)))]
    if blades: grass(blades,lambda g,n:(lambda x,y:(x[abs(x)>5.75],y[abs(x)>5.75]))(np.where(g.random(n)<.5,g.uniform(near[0]-3.2,-5.75,n),g.uniform(5.75,near[1]+3.2,n)),g.uniform(near[2],near[3],n)),(.05,.11),.0024,z=lambda x,y:0*x-.08)
    return R
def windbits(n,box_,seed=0,leaf=(.10,.16,.04),dirt_=(.20,.14,.09)):  # leaves, grit and scraps racing towards +x
    g=np.random.default_rng(seed);M=[plain(leaf,.7),plain(tuple(q*.6 for q in leaf),.7),plain(dirt_,.9),plain((.45,.42,.36),.8)];S=[]
    for i in range(n): k=g.random();o=box(float(g.uniform(.02,.09)),float(g.uniform(.01,.05)),float(g.uniform(.003,.02)),M[int(g.integers(4))],bev=0);S.append((o,g.uniform(0,2*box_[0]),g.uniform(-box_[1],box_[1]),g.uniform(.05,box_[2]),g.uniform(.6,1.5),g.uniform(0,6.28,3)))
    def f(t,v,c=(0,0,0)):
        for o,x,y,z,w,r in S: o.location=(c[0]+(x+v*w*t)%(2*box_[0])-box_[0],c[1]+y+.3*math.sin(t*7+r[0]),c[2]+z+.25*math.sin(t*9+r[1]));o.rotation_euler=(r[0]+t*21*w,r[1]+t*17,r[2]+t*13)
    return f
# soft smoke: pictures from smoketex.py on cards that always face the camera
_sm={}
def smokemat(i,c,d,op=1.0,em=1.0):
    k=(i,c,d,op,em);m=_sm.get(k)
    try:
        if m and m.name in bpy.data.materials: return m
    except ReferenceError: pass
    m=bpy.data.materials.new('smk');m.use_nodes=True;t=m.node_tree;t.nodes.remove(t.nodes['Principled BSDF']);a=nd(t,'TexImage');a.image=bpy.data.images.load(TEX+f'smoke{i}.png',check_existing=True);a.image.alpha_mode='CHANNEL_PACKED';a.image.colorspace_settings.name='Non-Color';oi=nd(t,'ObjectInfo');sp=nd(t,'SeparateColor');t.links.new(oi.outputs['Color'],sp.inputs[0]);e=nd(t,'Emission');t.links.new(ramp(t,a.outputs[0],((0,d),(.85,c))),e.inputs[0]);t.links.new(mth(t,'MULTIPLY',sp.outputs[0],em),e.inputs[1]);tr=nd(t,'BsdfTransparent');mx=nd(t,'MixShader');t.links.new(mth(t,'MULTIPLY',mth(t,'MULTIPLY',a.outputs['Alpha'],op),oi.outputs['Alpha']),mx.inputs[0]);t.links.new(tr.outputs[0],mx.inputs[1]);t.links.new(e.outputs[0],mx.inputs[2]);t.links.new(mx.outputs[0],t.nodes['Material Output'].inputs[0]);_sm[k]=m;return m
TB=48   # how many smoke cards a ray may cross; a film full of smoke raises it (ground.TB=...)
TBMIN=24   # no random stopping before this many cards: smoke edges stay clean, same speed
def tbounce(): q=bpy.context.scene.cycles;q.transparent_max_bounces=TB;q.min_transparent_bounces=TBMIN
class Smoke:
    """n soft cards. set(i, place, radius, alpha=1, light=1, spin=0, stretch=1) each frame; c = lit colour, d = shaded colour (already as bright as they should look)"""
    def __init__(s,n,c=(.55,.45,.34),d=(.16,.125,.095),seed=0,kinds=range(8),op=1.0,cam_=None):
        tbounce();g=np.random.default_rng(seed);kinds=list(kinds);s.o=[];s.r=g.uniform(-.5,.5,n)
        s.T=cam_ or bpy.context.scene.camera
        if s.T is None: s.T=link(bpy.data.objects.new('smokecam',bpy.data.cameras.new('x')));s.lazy=True   # camera made later: aim is fixed in set()
        else: s.lazy=False
        for i in range(n):
            q=float(g.choice((-1,1)));me=bpy.data.meshes.new('sm');me.from_pydata([(-q,-1,0),(q,-1,0),(q,1,0),(-q,1,0)],[],[(0,1,2,3)]);l=me.uv_layers.new();[setattr(l.data[j],'uv',u) for j,u in enumerate([(0,0),(1,0),(1,1),(0,1)])];o=obj(me,smokemat(kinds[int(g.integers(len(kinds)))],c,d,op));o.visible_shadow=o.visible_diffuse=o.visible_glossy=False;e=empty();o.parent=e;k=e.constraints.new('COPY_ROTATION');k.target=s.T;s.o.append((o,e,k))
    def set(s,i,p,r,a=1.0,l=1.0,spin=0,st=1.0):
        o,e,k=s.o[i]
        if s.lazy and bpy.context.scene.camera is not s.T:
            for _,_,q in s.o: q.target=bpy.context.scene.camera
            s.lazy=False;tbounce()
        tbounce();e.location=p;o.scale=(r*st*1.5,r*1.5,1);o.rotation_euler=(0,0,s.r[i]+spin);o.color=(l,1,1,max(0,min(1,a)));o.hide_render=a<=.004
def dustwall(n,box_,seed=0,c=(.42,.33,.24),d=(.20,.15,.11),R=(1.2,2.6),edge=.9,sub=5):  # rolling clouds of dust racing towards +x
    g=np.random.default_rng(seed);n=int(n*2.2);S=Smoke(n,tuple(q*1.15 for q in c),tuple(q*.8 for q in d),seed);K=[(g.uniform(0,2*box_[0]),g.uniform(-box_[1],box_[1]),g.uniform(0,box_[2])*.8,g.uniform(*R),g.uniform(.75,1.25),g.uniform(.45,.85)) for i in range(n)]
    def f(t,v,c=(0,0,0),k=1.0):
        for i,(x,y,z,r,w,a) in enumerate(K): X=(x+v*w*t)%(2*box_[0]);fade=min(1,X/3,(2*box_[0]-X)/3);S.set(i,(c[0]+X-box_[0],c[1]+y,c[2]+z+r*.95),r*1.25,a*fade*k,1,-t*1.2*w,1.7)
    return f
def watermat(c=(.006,.030,.036),foam=1,deep=(.002,.010,.014),rough=.08,sc=1.0,mud=0):  # foam where the attribute 'fo' says so, broken up by noise
    k,t,b=newmat('wm');a=nd(t,'Attribute');a.attribute_name='fo';v=nd(t,'NewGeometry').outputs['Position'];n=fbm(t,v,1.7*sc,11,.68,.5);n2=fbm(t,v,9*sc,5,.6);f=ramp(t,mth(t,'ADD',mth(t,'MULTIPLY',a.outputs['Fac'],1.35),mth(t,'MULTIPLY',mth(t,'SUBTRACT',n,.62),1.5)),((.18,(0,0,0)),(.62,(1,1,1))));t.links.new(mixc(t,f,mixc(t,n,deep,c),(.72,.76,.77)),b.inputs['Base Color']);t.links.new(mth(t,'ADD',mth(t,'MULTIPLY',f,.6),rough),b.inputs['Roughness']);b.inputs['IOR'].default_value=1.33;bump(t,b,mth(t,'ADD',mth(t,'MULTIPLY',n,1.2),mth(t,'MULTIPLY',n2,.25)),.55,.10/sc);return k
class Surge:
    """a wall of water: front(t) sets where the crest line stands (y), its height and how far it leans over; the sea behind it stays high"""
    def __init__(s,x=(-40,40),nx=170,back=70,mat=None,seed=0,spray=70,H=6,sc=1.0,fm=None):
        s.x=np.linspace(*x,nx);s.u=np.concatenate([np.linspace(0,1,64)[:-1],np.linspace(1,2.0,60)]);s.X,s.U=np.meshgrid(s.x,s.u);s.back=back;s.seed=seed;s.H=H;s.sc=sc;i=np.arange(s.X.size).reshape(s.X.shape);f=np.stack([i[:-1,:-1],i[:-1,1:],i[1:,1:],i[1:,:-1]],-1).reshape(-1,4);s.o=mesh(np.zeros((s.X.size,3)),f,mat or watermat());s.at=s.o.data.attributes.new('fo','FLOAT','POINT');spray=int(spray*1.6);s.sp=1.0;g=np.random.default_rng(seed);s.K=Smoke(spray,*(fm or ((.78,.82,.84),(.38,.45,.49))),seed);s.S=[(j,g.uniform(*x),g.uniform(0,1),g.uniform(.5,1.3),g.uniform(0,6.28)) for j in range(spray)]
    def set(s,t,y,H,lean=.35,low=0.0,z0=0):
        """travels towards -y; y = foot of the front"""
        w=.9*fb(s.X*.06*s.sc+s.seed,0*s.X+t*.12,3);front=y+w*H*.9+.25*H*fb(s.X*.35*s.sc,0*s.X+t*.8+9,3);h=H*(1+.35*fb(s.X*.08*s.sc+5,0*s.X+t*.25,3));u=np.minimum(s.U,1);v=np.maximum(s.U-1,0);a=u*np.pi*.5
        Y=front+H*.75*(1-np.cos(a))-lean*H*np.sin(u*np.pi)**2*u*1.3+v**1.6*s.back;Z=z0+h*np.sin(a)**1.15+v*0;tu=.10*H*np.clip(fb(s.X*.5*s.sc,Y*.5*s.sc+t*1.6,4),-1,1)*(.4+u*.6);sw=.16*H*fb(s.X*.05,Y*.09+t*.7,4)*np.clip(v*6,0,1);Z=Z-low*h*np.clip(v*1.2,0,1)+tu+sw;Y=Y+tu*.6
        s.o.data.vertices.foreach_set('co',np.stack([s.X,Y,Z],-1).astype(np.float32).ravel());fo=np.clip(np.exp(-((u-.95)/.20)**2)*(v<=0)+.95*np.exp(-v*9)*(v>0)+.75*np.exp(-(u/.12)**2)+.30*(v<=0),0,1)*(.8+.5*fb(s.X*.2,Y*.2,3));s.at.data.foreach_set('value',fo.astype(np.float32).ravel());s.o.data.update();s.o.data.polygons.foreach_set('use_smooth',[True]*len(s.o.data.polygons))
        ix=np.searchsorted(s.x,[q[1] for q in s.S]).clip(0,len(s.x)-1);top=63
        for (j,x,ph,r,ro),i in zip(s.S,ix): k=(t*.9*r+ph)%1;foot=j%5<2;Yc,Zc=(Y[2,i],Z[2,i]) if foot else (Y[top-6,i],Z[top-6,i]);R=H*(.13+.24*k)*r*s.sp;s.K.set(j,(x,Yc-H*(.04+.34*k),Zc+(H*(.02+.20*k)+R*.95 if foot else H*(.02+.34*k-.62*k*k))),R*1.35,.95*min(1,k*4)*(1-k)**.7,1,ro*.3+t*.8*(j%2-.5),1.25)
def tornado(h=60,r0=1.6,r1=17,c=(.20,.195,.19),d=(.035,.034,.034),seed=0,loc=(0,0,0),n=330):
    """a funnel of spinning smoke; returns pose(t, sway, loc)"""
    g=np.random.default_rng(seed);S=Smoke(n,c,d,seed,range(5));K=[]
    for i in range(n): k=float(g.random())**.75;K.append((k,r0+(r1-r0)*k**2.1,g.uniform(0,6.283),g.uniform(.8,1.2)))
    B=Smoke(46,(.40,.32,.23),(.12,.09,.065),seed+1);Q=[(g.uniform(0,6.283),g.uniform(2,8.5),g.uniform(1.6,3.4)) for i in range(46)]
    def f(t,sw=1,loc=loc):
        for i,(k,R,a,q) in enumerate(K): b=a+t*(5.5/(.35+R*.10));sd=math.cos(b);S.set(i,(loc[0]+sw*(4*math.sin(k*2.6+t*.5)*k)+R*.78*sd,loc[1]+R*.78*math.sin(b),loc[2]+h*k),max(1.25,R*.62)*q,.92,.72+.40*max(-1,-sd)*.8,.35*math.sin(a*5),1.45)
        for i,(a,R,s_) in enumerate(Q): b=a+t*2.6;B.set(i,(loc[0]+R*math.cos(b),loc[1]+R*math.sin(b),loc[2]+s_*.5+.5*math.sin(a*3)),s_*1.2,.75,1,a+t,1.3)
    return f
def quake(t,t0,k=1.0,d=2.2): u=t-t0;return 0 if u<0 else k*math.exp(-u*d)
def film(n):  # borrow sets from another film's shots.py
    s=importlib.util.spec_from_file_location('film_'+n,os.path.join(os.path.dirname(os.path.abspath(__file__)),f'../films/{n}/shots.py'));m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m
def icemat(sc=1.0,c=(.80,.88,.92),d=(.16,.42,.56),dirt_=0):  # old blue ice with white crust
    m,t,b=newmat('ice');v=nd(t,'TexCoord').outputs['Object'];mp=nd(t,'Mapping');mp.inputs['Scale'].default_value=(1,1,.32);t.links.new(v,mp.inputs[0]);f=fbm(t,mp.outputs[0],.55*sc,11,.66,.6);g=nd(t,'NewGeometry');x=nd(t,'SeparateXYZ');t.links.new(g.outputs['Normal'],x.inputs[0]);up=ramp(t,x.outputs[2],((.35,(0,0,0)),(.75,(1,1,1))));q=ramp(t,f,((.28,tuple(k*.45 for k in d)),(.45,d),(.58,tuple((a+k)/2 for a,k in zip(c,d))),(.72,c)));t.links.new(mixc(t,up,q,(.86,.89,.92)),b.inputs['Base Color']);b.inputs['Roughness'].default_value=.45;b.inputs['Coat Weight'].default_value=.25;b.inputs['Coat Roughness'].default_value=.2;bump(t,b,f,.9,.9/sc);return m
def berg(R=1,seed=0,sub=6,flat=.6,mat=None):  # a chunk of ice with flat broken faces
    g=np.random.default_rng(seed);me=bpy.data.meshes.new('bg');bm=bmesh.new();bmesh.ops.create_icosphere(bm,subdivisions=sub,radius=1);C=[(V(g.normal(0,1,3)).normalized(),g.uniform(.55,.92)) for _ in range(26)]
    for v in bm.verts:
        p=v.co.normalized()
        for n,d in C:
            k=p.dot(n)
            if k>d: p=p-n*(k-d)
        q=noise.fractal(p*2.2+V((seed*3.1,0,0)),1,2,5)*.10+abs(noise.noise(p*5+V((0,seed,0))))*.05;v.co=p*(1+q)
    bm.to_mesh(me);bm.free();o=obj(me,mat or icemat(3/R),(0,0,0),(0,0,0),True);o.scale=(R,R,R*flat);return o
def drown(lvl=2.4,clouds=.45,S=(-.7,-1,.5),pw=4.8):  # the planet with a slider that floods the low land; uses the height map
    world((0,0,0),0);stars(700,300,2);SPC.sunlight(S,pw);e=SPC.earth(1,sun=S,lights=0,clouds=clouds,seg=384);m=next(q for q in bpy.data.materials if q.name.startswith('earth'));t=m.node_tree;b=t.nodes['Principled BSDF'];old=b.inputs['Base Color'].links[0].from_socket;H=nd(t,'TexImage',interpolation='Cubic');H.image=bpy.data.images.load(TEX+'earth_topo.png',check_existing=True);H.image.colorspace_settings.name='Non-Color';n=fbm(t,nd(t,'TexCoord').outputs['Object'],60,6,.6);on=nd(t,'Value');k=mth(t,'DIVIDE',mth(t,'ADD',mth(t,'SUBTRACT',mth(t,'MULTIPLY',on.outputs[0],lvl/255),H.outputs[0]),mth(t,'MULTIPLY',mth(t,'SUBTRACT',n,.5),1.2/255)),1.0/255);w=ramp(t,mth(t,'ADD',k,.5),((.30,(0,0,0)),(.70,(1,1,1))));t.links.new(mixc(t,mth(t,'MULTIPLY',w,ramp(t,on.outputs[0],((0,(0,0,0)),(.05,(1,1,1))))),old,(.006,.045,.095)),b.inputs['Base Color']);on.outputs[0].default_value=0;return e,on.outputs[0]
def wade(z=.55,size=40,wave=.10,c=(.05,.055,.045),seed=2,loc=(-40,-14,0),rough=.05):  # brown flood water
    s,m=sea(size,14,wave,.8,3,c,0,seed,2,(loc[0],loc[1],z),rough);m.use_foam=False;return s,m
def clear_(c=(.9,.97,1),body=.06,rim=.55,r=.04):  # clean glass or ice without deep light bounces: see-through in the middle, shiny at the edges
    m,t,b=newmat('clr');b.inputs['Base Color'].default_value=(*c,1);b.inputs['Roughness'].default_value=r;b.inputs['Coat Weight'].default_value=1;b.inputs['Specular IOR Level'].default_value=.8;tr=nd(t,'BsdfTransparent');tr.inputs[0].default_value=(*[min(1,.75+.25*x) for x in c],1);mx=nd(t,'MixShader');lw=nd(t,'LayerWeight');lw.inputs[0].default_value=.35;t.links.new(ramp(t,lw.outputs['Facing'],((0,(body,)*3),(.55,(body+.06,)*3),(1,(rim,)*3))),mx.inputs[0]);t.links.new(tr.outputs[0],mx.inputs[1]);t.links.new(b.outputs[0],mx.inputs[2]);t.links.new(mx.outputs[0],t.nodes['Material Output'].inputs[0]);return m
