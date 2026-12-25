# outdoors by day or dusk: sky, houses, street, lawns, trees. Metres; streets run along x, houses face -y.
from money import *
from kit import _nm
import numpy as np
def sky(el=38,az=-140,s=.12,sun=3.4,clouds=.45,col=(1,.95,.86),size=1.2):
    """el = height of the sun, az = where the sun stands (0 = behind the houses, 180 = behind the camera). Returns the sun lamp."""
    w=bpy.data.worlds.new('sky');S=bpy.context.scene;S.world=w;w.use_nodes=True;N=w.node_tree.nodes;L=w.node_tree.links;b=N['Background'];t=N.new('ShaderNodeTexSky')
    for k in('MULTIPLE_SCATTERING','SINGLE_SCATTERING','NISHITA'):
        try: t.sky_type=k;break
        except TypeError: pass
    t.sun_disc=False;t.sun_elevation=rad(el);t.sun_rotation=rad(az);c=t.outputs[0]
    if clouds:
        tc=N.new('ShaderNodeTexCoord');sp=N.new('ShaderNodeSeparateXYZ');L.new(tc.outputs['Generated'],sp.inputs[0]);mz=N.new('ShaderNodeMath');mz.operation='MAXIMUM';mz.inputs[1].default_value=.04;L.new(sp.outputs[2],mz.inputs[0]);cb=N.new('ShaderNodeCombineXYZ')
        for i in(0,1): d=N.new('ShaderNodeMath');d.operation='DIVIDE';L.new(sp.outputs[i],d.inputs[0]);L.new(mz.outputs[0],d.inputs[1]);L.new(d.outputs[0],cb.inputs[i])
        n=N.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=1.05;n.inputs['Detail'].default_value=9;n.inputs['Roughness'].default_value=.56;L.new(cb.outputs[0],n.inputs['Vector']);r=N.new('ShaderNodeValToRGB');r.color_ramp.elements[0].position=.68-.32*clouds;r.color_ramp.elements[1].position=.90-.25*clouds;L.new(n.outputs[0],r.inputs[0])
        f=N.new('ShaderNodeMapRange');f.inputs[1].default_value=.02;f.inputs[2].default_value=.22;L.new(sp.outputs[2],f.inputs[0]);mu=N.new('ShaderNodeMath');mu.operation='MULTIPLY';L.new(r.outputs[0],mu.inputs[0]);L.new(f.outputs[0],mu.inputs[1]);x=N.new('ShaderNodeMix');x.data_type='RGBA';L.new(mu.outputs[0],x.inputs[0]);L.new(c,x.inputs[6]);k=8.5*max(.25,math.sin(rad(max(6,el))));x.inputs[7].default_value=(k*col[0],k*.97*col[1]/.95,k*.96*col[2]/.86,1);c=x.outputs[2]
    L.new(c,b.inputs[0]);b.inputs[1].default_value=s;l=bpy.data.lights.new('sun','SUN');l.energy=sun;l.color=col;l.angle=rad(size);o=link(bpy.data.objects.new('sun',l));a=rad(az);d=V((math.sin(a)*math.cos(rad(el)),math.cos(a)*math.cos(rad(el)),math.sin(rad(el))));o.rotation_euler=d.to_track_quat('Z','Y').to_euler();return o
@once
def siding(c=(.62,.64,.62),h=.17):  # overlapping boards
    m,t,b=newmat('sid');N=t.nodes;L=t.links;tc=N.new('ShaderNodeTexCoord');sp=N.new('ShaderNodeSeparateXYZ');L.new(tc.outputs['Object'],sp.inputs[0]);d=N.new('ShaderNodeMath');d.operation='DIVIDE';d.inputs[1].default_value=h;L.new(sp.outputs[2],d.inputs[0]);f=N.new('ShaderNodeMath');f.operation='FRACT';L.new(d.outputs[0],f.inputs[0]);r=N.new('ShaderNodeValToRGB');e=r.color_ramp.elements;e[0].position=0;e[0].color=(0,0,0,1);e[1].position=.10;e[1].color=(1,1,1,1);q=e.new(1);q.color=(.55,.55,.55,1);L.new(f.outputs[0],r.inputs[0])
    n=N.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=2.2;n.inputs['Detail'].default_value=6;L.new(tc.outputs['Object'],n.inputs['Vector']);x=N.new('ShaderNodeMix');x.data_type='RGBA';x.inputs[6].default_value=(*[v*.86 for v in c],1);x.inputs[7].default_value=(*[min(1,v*1.08) for v in c],1);L.new(n.outputs[0],x.inputs[0]);s=N.new('ShaderNodeValToRGB');s.color_ramp.elements[0].color=(.35,.35,.36,1);s.color_ramp.elements[1].position=.09;L.new(f.outputs[0],s.inputs[0]);y=N.new('ShaderNodeMix');y.data_type='RGBA';y.blend_type='MULTIPLY';y.inputs[0].default_value=1;L.new(x.outputs[2],y.inputs[6]);L.new(s.outputs[0],y.inputs[7]);L.new(y.outputs[2],b.inputs['Base Color']);b.inputs['Roughness'].default_value=.6;_nm(b,L,r.outputs[0],.8,.02);return m
def bricks(nm,c1,c2,mortar,w,h,ms=.012,r=.85,bump=.6,dist=.01,coord='UV'):
    m,t,b=newmat(nm);N=t.nodes;L=t.links;tc=N.new('ShaderNodeTexCoord');k=N.new('ShaderNodeTexBrick');L.new(tc.outputs[coord],k.inputs['Vector']);n=N.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=5;n.inputs['Detail'].default_value=6;L.new(tc.outputs['Object'],n.inputs['Vector'])
    for q,v in(('Scale',1),('Mortar Size',ms),('Brick Width',w),('Row Height',h),('Mortar Smooth',.2)): k.inputs[q].default_value=v
    k.inputs['Color1'].default_value=(*c1,1);k.inputs['Color2'].default_value=(*c2,1);k.inputs['Mortar'].default_value=(*mortar,1);x=N.new('ShaderNodeMix');x.data_type='RGBA';x.blend_type='OVERLAY';x.inputs[0].default_value=.55;L.new(k.outputs[0],x.inputs[6]);L.new(n.outputs[0],x.inputs[7]);L.new(x.outputs[2],b.inputs['Base Color']);b.inputs['Roughness'].default_value=r;iv=N.new('ShaderNodeMath');iv.operation='SUBTRACT';iv.inputs[0].default_value=1;L.new(k.outputs[1],iv.inputs[1]);_nm(b,L,iv.outputs[0],bump,dist);return m
def quad(P,mat,uv=None):  # one flat piece with its uv in metres
    P=[V(p) for p in P];me=bpy.data.meshes.new('qd');me.from_pydata([tuple(p) for p in P],[],[tuple(range(len(P)))]);u=me.uv_layers.new();ex=(P[1]-P[0]).normalized();n=(P[1]-P[0]).cross(P[-1]-P[0]).normalized();ey=n.cross(ex)
    for i,p in enumerate(P): u.data[i].uv=((p-P[0]).dot(ex),(p-P[0]).dot(ey))
    return obj(me,mat)
@once
def glasspane(tint=(.10,.13,.16)):
    m,t,b=newmat('gls');b.inputs['Base Color'].default_value=(*tint,1);b.inputs['Roughness'].default_value=.06;b.inputs['Specular IOR Level'].default_value=.9;b.inputs['Coat Weight'].default_value=1;b.inputs['Coat Roughness'].default_value=.02;return m
def window(w=1.1,h=1.35,lit=0,trim=(.80,.80,.77)):
    k=plain(trim,.5);P=[box(w,.02,h,glow((1,.72,.40),lit) if lit else glasspane(),(0,.02,0),bev=0)]+[box(W,.09,H,k,(X,-.01,Z),bev=.004) for W,H,X,Z in((w+.2,.10,0,h/2+.04),(w+.26,.07,0,-h/2-.03),(.10,h,-w/2-.04,0),(.10,h,w/2+.04,0))]+[box(w,.05,.05,k,(0,0,0),bev=.004),box(.03,.05,h,k,(0,0,0),bev=.004)];return par(P,empty())
def house(loc=(0,0,0),rz=0,c=(.62,.64,.62),roof=(.10,.10,.11),dr=(.30,.05,.04),w=9.6,d=8,h=5.5,lit=0,doorway=True,flip=1,garage=True):
    """two floors, front on -y at y=0. The front door is at x=-1.6*flip; with doorway=False the door is left out (an open dark hole)."""
    e=empty(loc,(0,0,rz));sd=siding(c);k=plain((.80,.80,.77),.5);ro=bricks('shin%.2f'%roof[0],roof,tuple(v*1.45 for v in roof),tuple(v*.35 for v in roof),.33,.14,.012,.9,.9,.012);st=bricks('stone',(.30,.27,.24),(.42,.38,.34),(.18,.17,.16),.42,.16,.014);P=[];dx=-1.6*flip
    if doorway: P.append(box(w,d,h,sd,(0,d/2,h/2),bev=0))
    else: P+=[box((w/2+dx)-.5,.2,h,sd,((-w/2+dx-.5)/2,.1,h/2),bev=0),box(w/2-dx-.5,.2,h,sd,((w/2+dx+.5)/2,.1,h/2),bev=0),box(1.0,.2,h-2.3,sd,(dx,.1,2.3+(h-2.3)/2),bev=0),box(w,.2,h,sd,(0,d-.1,h/2),bev=0),box(.2,d,h,sd,(-w/2+.1,d/2,h/2),bev=0),box(.2,d,h,sd,(w/2-.1,d/2,h/2),bev=0),box(w-.4,d-.4,.05,plain((.02,.02,.02),1),(0,d/2,2.75),bev=0)]
    P.append(box(w+.06,d+.06,.45,st,(0,d/2,.22),bev=.01));o,rh=.45,2.7
    for s in(-1,1):   # ridge along x
        y0=d/2+s*(d/2+o);z0=h-rh*o/(d/2);a=(-w/2-o,y0,z0+.10);b_=(w/2+o,y0,z0+.10);c1=(w/2+o,d/2,h+rh+.10);d1=(-w/2-o,d/2,h+rh+.10);P.append(quad([a,b_,c1,d1] if s<0 else [b_,a,d1,c1],ro));P.append(quad([V(q)-V((0,0,.10)) for q in([d1,c1,b_,a] if s<0 else [c1,d1,a,b_])],k));P.append(box(w+2*o,.04,.20,k,(0,y0,z0+.02),bev=.005));P.append(box(w+2*o,.11,.10,k,(0,y0-s*-.05,z0+.08),bev=.03))
        x=s*w/2;P.append(quad([(x,0,h),(x,d,h),(x,d/2,h+rh)] if s>0 else [(x,d,h),(x,0,h),(x,d/2,h+rh)],sd))
        L_=math.hypot(d/2+o,rh*(1+2*o/d))
        for q in(-1,1): P.append(box(.05,L_,.20,k,(s*(w/2+o),d/2+q*(d/2+o)/2,h+rh/2-rh*o/d+.02),(-q*math.degrees(math.atan2(rh,d/2)),0,0),bev=.004))
    for x,z in((-3.3,4.05),(0,4.05),(3.3,4.05),(1.4*flip,1.65),(3.4*flip,1.65)): 
        q=window(lit=lit if (x*7+z*3)%3<1.6 else 0);q.location=(x,-.03,z);P.append(q)
    for s in(-1,1): P.append(box(.14,.03,h,k,(s*(w/2-.05),-.02,h/2),bev=.004))
    if doorway: P.append(door((dx,-.02,.45),0,dr))
    P+=[box(2.5,1.5,.42,st,(dx,-.75,.21),bev=.02),box(1.6,.35,.21,st,(dx,-1.67,.105),bev=.02),box(2.9,1.8,.14,k,(dx,-.8,2.95),bev=.01),box(3.0,1.9,.05,plain(roof,.9),(dx,-.8,3.05),bev=.01)]+[box(.16,.16,2.45,k,(dx+s*1.1,-1.4,1.65),bev=.01) for s in(-1,1)]
    P.append(box(.8,.8,1.9,bricks('chim',(.26,.09,.06),(.36,.14,.09),(.30,.28,.26),.22,.075,.010),(2.6*flip,d*.68,h+rh+.1),bev=.01))
    if garage:
        gx=(w/2+2.1)*flip;P+=[box(4.2,d-1.6,2.9,sd,(gx,d/2+.9,1.45),bev=0),box(4.6,d-1.1,.22,plain(roof,.9),(gx,d/2+.9,3.0),bev=.02),box(3.3,.05,2.25,k,(gx,.78,1.13),bev=.01)]+[box(3.2,.02,.50,plain((.72,.72,.69),.5),(gx,.745,.30+i*.55),bev=.006) for i in range(4)]
    return par(P,e)
@once
def asphalt(): 
    m,t,b=newmat('asp');N=t.nodes;L=t.links;tc=N.new('ShaderNodeTexCoord');n=N.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=90;n.inputs['Detail'].default_value=5;g=N.new('ShaderNodeTexNoise');g.inputs['Scale'].default_value=.7;g.inputs['Detail'].default_value=7;[L.new(tc.outputs['Object'],q.inputs['Vector']) for q in(n,g)];r=N.new('ShaderNodeValToRGB');r.color_ramp.elements[0].position=.3;r.color_ramp.elements[0].color=(.045,.046,.05,1);r.color_ramp.elements[1].position=.72;r.color_ramp.elements[1].color=(.105,.105,.108,1);L.new(g.outputs[0],r.inputs[0]);L.new(r.outputs[0],b.inputs['Base Color']);b.inputs['Roughness'].default_value=.86;_nm(b,L,n.outputs[0],.5,.006);return m
@once
def soil(c=(.055,.095,.022),c2=(.10,.13,.035)):
    m,t,b=newmat('soil');N=t.nodes;L=t.links;tc=N.new('ShaderNodeTexCoord');n=N.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=1.1;n.inputs['Detail'].default_value=8;L.new(tc.outputs['Object'],n.inputs['Vector']);x=N.new('ShaderNodeMix');x.data_type='RGBA';x.inputs[6].default_value=(*c,1);x.inputs[7].default_value=(*c2,1);L.new(n.outputs[0],x.inputs[0]);L.new(x.outputs[2],b.inputs['Base Color']);b.inputs['Roughness'].default_value=1;return m
@once
def leafmat(c=(.075,.15,.03),v=.5,tr=.35):  # thin leaves that let light through
    m,t,b=newmat('leaf');N=t.nodes;L=t.links;oi=N.new('ShaderNodeObjectInfo');r=N.new('ShaderNodeValToRGB');r.color_ramp.elements[0].color=(*[q*(1-v) for q in c],1);r.color_ramp.elements[1].color=(c[0]*(1+1.6*v),c[1]*(1+v),c[2]*(1+v),1);L.new(oi.outputs['Random'],r.inputs[0]);L.new(r.outputs[0],b.inputs['Base Color']);b.inputs['Roughness'].default_value=.55;tl=N.new('ShaderNodeBsdfTranslucent');L.new(r.outputs[0],tl.inputs[0]);a=N.new('ShaderNodeMixShader');a.inputs[0].default_value=tr;o=[q for q in N if q.type=='OUTPUT_MATERIAL'][0];L.new(b.outputs[0],a.inputs[1]);L.new(tl.outputs[0],a.inputs[2]);L.new(a.outputs[0],o.inputs[0]);return m
def tuft(seed=0,h=.075,n=22,r=.045,mat=None):
    rn=np.random.default_rng(seed);v=[];f=[]
    for i in range(n):
        a=rn.random()*6.28;q=r*math.sqrt(rn.random());x,y=q*math.cos(a),q*math.sin(a);b=rn.random()*6.28;l=h*rn.uniform(.55,1.15);w=.0026;ln=l*rn.uniform(.15,.7);dx,dy=math.cos(b),math.sin(b);k=len(v)
        v+=[(x-dy*w,y+dx*w,-.01),(x+dy*w,y-dx*w,-.01),(x+dx*ln*.35+dy*w*.7,y+dy*ln*.35-dx*w*.7,l*.6),(x+dx*ln*.35-dy*w*.7,y+dy*ln*.35+dx*w*.7,l*.6),(x+dx*ln,y+dy*ln,l)];f+=[(k,k+1,k+2,k+3),(k+3,k+2,k+4)]
    me=bpy.data.meshes.new('tuft');me.from_pydata(v,[],f);me.materials.append(mat or leafmat((.060,.13,.022),.45,.3));return stash(link_(me))
def lawn(x0,x1,y0,y1,z=0,dens=420,near=None,seed=0,h=.075,skip=None):
    """ground plus blades; near=(x,y,r) keeps blades within r metres of a point so far-away lawns stay light"""
    box(x1-x0,y1-y0,.06,soil(),((x0+x1)/2,(y0+y1)/2,z-.03),bev=0);rn=np.random.default_rng(seed);n=int((x1-x0)*(y1-y0)*dens);p=np.stack([rn.uniform(x0,x1,n),rn.uniform(y0,y1,n)],-1)
    if near: d=np.hypot(p[:,0]-near[0],p[:,1]-near[1]);p=p[rn.random(n)<np.clip(1.6-d/near[2],0,1)]
    if skip: p=p[~((p[:,0]>skip[0])&(p[:,0]<skip[1])&(p[:,1]>skip[2])&(p[:,1]<skip[3]))]  # a path stays free of grass
    for i in range(2): q=p[i::2];s=rn.random(len(q))*np.pi;instances(np.c_[q,np.full(len(q),z)],np.stack([np.cos(s),0*s,0*s,np.sin(s)],-1),tuft(i,h),rn.uniform(.7,1.35,len(q)))
def street(x=60,z=0,w=7.5,walk=1.6,verge=1.2):  # the road is centred on y=0; returns y of the far edge of the pavement
    box(x,w,.1,asphalt(),(0,0,z-.05),bev=0);cn=bricks('slab',(.42,.41,.39),(.50,.49,.47),(.20,.20,.19),1.5,50,.012,.9,.5,.012,'Object')
    for i in range(int(x/6)): box(2.4,.13,.004,plain((.62,.60,.50),.8),(-x/2+3+i*6,0,z+.002),bev=0)
    box(5000,5000,.04,soil(),(0,0,z-.13),bev=0)
    for s in(-1,1): box(x,verge+.02,.10,soil(),(0,s*(w/2+.16+verge/2),z+.055),bev=0);box(x,.16,.16,plain((.45,.45,.43),.9),(0,s*(w/2+.08),z+.06),bev=.015);box(x,walk,.10,cn,(0,s*(w/2+.16+verge+walk/2),z+.09),bev=.01)
    return w/2+.16+verge+walk
def tree(loc,h=6.5,r=2.3,seed=0,c=(.070,.145,.030),n=2600):
    rn=np.random.default_rng(seed);bk=wood((.12,.085,.06),(.05,.035,.025),3,.95,'Z');e=empty(loc);P=[tube([(0,0,-.1),(.05,.03,h*.25),(-.04,.05,h*.5),(0,0,h*.78)],.13*h/6.5,bk)]
    for i in range(7): a=i*2.4+seed;z=h*(.36+.055*i);P.append(tube([(0,0,z),(r*.35*math.cos(a),r*.35*math.sin(a),z+.45),(r*.72*math.cos(a),r*.72*math.sin(a),z+1.0)],.045*h/6.5,bk))
    B=[(rn.normal(0,r*.42,2),h*.68+rn.normal(0,h*.13),r*rn.uniform(.36,.62)) for _ in range(11)];X=[];Nn=[]
    for i in range(n): q,z,s=B[i%11];d=rn.normal(0,1,3);d/=np.linalg.norm(d);k=s*rn.uniform(.72,1.05);X.append((q[0]+d[0]*k,q[1]+d[1]*k,z+d[2]*k*.8));Nn.append(d*.5+(0,0,.5))
    v=[];f=[]
    for i in range(9): a=rn.random()*6.28;u=rn.normal(0,.10,3);t=V((math.cos(a),math.sin(a),rn.uniform(-.5,.3))).normalized();s=t.cross(V((0,0,1))).normalized();k=len(v);l=.115;w=.036;v+=[tuple(V(u)),tuple(V(u)+t*l*.5+s*w),tuple(V(u)+t*l),tuple(V(u)+t*l*.5-s*w)];f+=[(k,k+1,k+2,k+3)]
    me=bpy.data.meshes.new('lv');me.from_pydata(v,[],f);me.materials.append(leafmat(c));o=instances(np.array(X),quats(np.array(Nn),35,rn),stash(link_(me)),rn.uniform(.8,1.5,n));P.append(o);return par(P,e)
def hedge(loc,w=2,d=.7,h=.9,seed=0): 
    rn=np.random.default_rng(seed);n=int(900*w);p=rn.uniform(-1,1,(n,3));k=np.argmax(np.abs(p),1);p[np.arange(n),k]=np.sign(p[np.arange(n),k])*rn.uniform(.86,1.0,n);v=[];f=[]
    for i in range(8): a=rn.random()*6.28;u=rn.normal(0,.035,3);t=V((math.cos(a),math.sin(a),rn.uniform(-.3,.5))).normalized();s=t.cross(V((0,0,1))).normalized();j=len(v);v+=[tuple(V(u)),tuple(V(u)+t*.025+s*.011),tuple(V(u)+t*.05),tuple(V(u)+t*.025-s*.011)];f+=[(j,j+1,j+2,j+3)]
    me=bpy.data.meshes.new('hl');me.from_pydata(v,[],f);me.materials.append(leafmat((.035,.085,.022),.45,.25));o=instances(p*(w/2,d/2,h/2)+(0,0,h/2),quats(np.sign(p)*(np.abs(p)>.85)+(0,0,.2),40,rn),stash(link_(me)),rn.uniform(.8,1.5,n));return par([o,box(w*.86,d*.8,h*.9,plain((.012,.025,.008),1),(0,0,h*.45),bev=.08)],empty(loc))
def treeline(y,x0=-60,x1=60,h=8,seed=0,c=(.045,.095,.022)):  # a soft wall of far-off trees
    rn=np.random.default_rng(seed);K=[]
    for k in range(3):
        me=bpy.data.meshes.new('blob');bm=bmesh.new();bmesh.ops.create_icosphere(bm,subdivisions=5,radius=1)
        for v in bm.verts: n=v.co.normalized();v.co=n*(1+.28*noise.noise(n*1.6+V((k*9,0,0)))+.16*noise.noise(n*5+V((k*9,0,0)))+.10*noise.noise(n*15))
        bm.to_mesh(me);bm.free();me.materials.append(leafmat(c,.5,.1));K.append(stash(link_(me)))
    n=int((x1-x0)/2.2)
    for i,o in enumerate(K): q=n//3+1;x=rn.uniform(x0,x1,q);a=rn.random(q)*3.14;instances(np.stack([x,y+rn.uniform(0,6,q),h*rn.uniform(.30,.62,q)],-1),np.stack([np.cos(a),0*a,0*a,np.sin(a)],-1),o,h*rn.uniform(.32,.52,q))
