"""Insects in fine detail: mosquito, bee, flowers' visitors.  1 unit = 1 mm at scale 1; heads look to -y.  from bugs import *"""
from nature import *
from nature import _nm
def limb(pts,rad_,mat,parent=None,res=6):  # tapered tube through points
    c=bpy.data.curves.new('l','CURVE');c.dimensions='3D';c.bevel_depth=1;c.bevel_resolution=3;c.resolution_u=res;s=c.splines.new('NURBS');s.points.add(len(pts)-1)
    for p,q,r in zip(s.points,pts,rad_): p.co=(*q,1);p.radius=r
    s.use_endpoint_u=True;s.order_u=3;c.use_fill_caps=True;c.materials.append(mat);o=link(bpy.data.objects.new('l',c));o.parent=parent;return o
def surf(o):
    bpy.context.view_layer.update();dg=bpy.context.evaluated_depsgraph_get();e=o.evaluated_get(dg);me=e.to_mesh();me.calc_loop_triangles();v=np.empty(len(me.vertices)*3,np.float32);me.vertices.foreach_get('co',v);t=np.empty(len(me.loop_triangles)*3,np.int32);me.loop_triangles.foreach_get('vertices',t);M=np.array(o.matrix_local);v=v.reshape(-1,3)@M[:3,:3].T+M[:3,3];e.to_mesh_clear();return v,t.reshape(-1,3)
def fur(o,n,L,r,mat,comb=(0,1,0),lie=.55,seed=0,mask=None,curl=.12,parent=None,k=5):
    """hair on object o (in its parent's space). lie 0 = stands up, 1 = lies along comb. mask(points)->0..1"""
    rn=np.random.default_rng(seed);v,t=surf(o);P=v[t];nn=np.cross(P[:,1]-P[:,0],P[:,2]-P[:,0]);ar=np.linalg.norm(nn,axis=1);nn/=np.maximum(ar,1e-12)[:,None];c=P.mean(1);w=ar.copy()
    if mask is not None: w*=np.clip(mask(c),0,1)
    if w.sum()<=0: return None
    f=rn.choice(len(t),n,p=w/w.sum());a=rn.random((n,2));fl=a.sum(1)>1;a[fl]=1-a[fl];root=P[f,0]+(P[f,1]-P[f,0])*a[:,:1]+(P[f,2]-P[f,0])*a[:,1:];N=nn[f];cen=v.mean(0);N[((root-cen)*N).sum(1)<0]*=-1;cb=np.array(comb,float);cb=cb/np.linalg.norm(cb);d=cb-N*(N@cb)[:,None];d/=np.maximum(np.linalg.norm(d,axis=1),1e-6)[:,None];d+=rn.normal(0,.28,d.shape);ln=L*rn.uniform(.6,1.25,n)[:,None];pts=np.zeros((n,k,3),np.float32)
    for j in range(k): s=j/(k-1);pts[:,j]=root+ln*(N*(1-lie)*s+d*lie*s**1.5+rn.normal(0,curl,d.shape)*s**2)
    cu=bpy.data.hair_curves.new('fur');cu.add_curves([k]*n);cu.attributes['position'].data.foreach_set('vector',pts.ravel());ra=cu.attributes.get('radius') or cu.attributes.new('radius','FLOAT','POINT');ra.data.foreach_set('value',np.tile(np.linspace(1,.12,k)*r,n).astype(np.float32));cu.materials.append(mat);q=link(bpy.data.objects.new('fur',cu));q.parent=parent or o.parent;return q
@once
def furmat(c,rough=.45,var=.5):
    m,t,b=newmat('fur');N=t.nodes;L=t.links;i=N.new('ShaderNodeHairInfo');r=N.new('ShaderNodeValToRGB');e=r.color_ramp.elements;e[0].color=(*[x*(1-var) for x in c],1);e[1].color=(*[min(1,x*(1+var)) for x in c],1);L.new(i.outputs['Random'],r.inputs[0]);L.new(r.outputs[0],b.inputs['Base Color']);b.inputs['Roughness'].default_value=rough;b.inputs['Specular IOR Level'].default_value=.35;b.inputs['Transmission Weight'].default_value=0;return m
@once
def shell(c,c2=None,sc=6,r=.32,bump=.25,bs=40,coat=.4):  # insect skin: patchy colour, fine pits, shine
    m,t,b=newmat('sh');N=t.nodes;L=t.links;tc=N.new('ShaderNodeTexCoord');n=N.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=sc;n.inputs['Detail'].default_value=7;L.new(tc.outputs['Object'],n.inputs[0]);q=N.new('ShaderNodeValToRGB');q.color_ramp.elements[0].position=.35;q.color_ramp.elements[1].position=.68;q.color_ramp.elements[0].color=(*c,1);q.color_ramp.elements[1].color=(*(c2 or [x*1.7 for x in c]),1);L.new(n.outputs[0],q.inputs[0]);L.new(q.outputs[0],b.inputs['Base Color']);b.inputs['Roughness'].default_value=r;b.inputs['Coat Weight'].default_value=coat;v=N.new('ShaderNodeTexVoronoi');v.inputs['Scale'].default_value=bs;L.new(tc.outputs['Object'],v.inputs['Vector']);_nm(b,L,v.outputs[0],bump,.03);b.inputs['Subsurface Weight'].default_value=.05;return m
@once
def eyemat(c=(.02,.012,.01),c2=(.10,.25,.16),facets=26):  # compound eye
    m,t,b=newmat('ey');N=t.nodes;L=t.links;tc=N.new('ShaderNodeTexCoord');v=N.new('ShaderNodeTexVoronoi');v.inputs['Scale'].default_value=facets;L.new(tc.outputs['Object'],v.inputs['Vector']);_nm(b,L,v.outputs[0],-.6,.03);lw=N.new('ShaderNodeLayerWeight');lw.inputs[0].default_value=.4;q=N.new('ShaderNodeValToRGB');q.color_ramp.elements[0].color=(*c,1);q.color_ramp.elements[1].color=(*c2,1);L.new(lw.outputs['Facing'],q.inputs[0]);L.new(q.outputs[0],b.inputs['Base Color']);b.inputs['Roughness'].default_value=.18;b.inputs['Coat Weight'].default_value=1;b.inputs['Coat Roughness'].default_value=.05;return m
def wingtex(name,out,veins,cells=True,scale_fringe=False,W=1600,H=640,tint=(150,110,70)):
    f='wing_'+name+'.png'
    if os.path.exists(MY+f): return f
    im=Image.new('L',(W,H),0);d=ImageDraw.Draw(im);X=lambda p:(p[0]*W,(1-p[1])*H)
    d.line([X(p) for p in out]+[X(out[0])],fill=255,width=9,joint='curve')
    for v,w in veins: d.line([X(p) for p in v],fill=255,width=w,joint='curve')
    rn=np.random.default_rng(3)
    if scale_fringe:
        for v,w in veins:
            for a,b in zip(v,v[1:]):
                for k in np.linspace(0,1,26): x,y=X((a[0]+(b[0]-a[0])*k,a[1]+(b[1]-a[1])*k));q=rn.uniform(-10,10);d.line([(x,y),(x+rn.uniform(6,18),y+q)],fill=200,width=3)
    im.filter(ImageFilter.GaussianBlur(.8)).save(MY+f);return f
def wingmat(f,vein=(.10,.055,.025),mem=.10,film=(.85,.9,1.0)):
    m=bpy.data.materials.new('wg');m.use_nodes=True;t=m.node_tree;N=t.nodes;L=t.links;b=N['Principled BSDF'];b.inputs['Base Color'].default_value=(*vein,1);b.inputs['Roughness'].default_value=.45;i=N.new('ShaderNodeTexImage');i.image=im_(f,'Non-Color');tr=N.new('ShaderNodeBsdfTransparent');tr.inputs[0].default_value=(.94,.93,.90,1);g=N.new('ShaderNodeBsdfGlossy');g.inputs['Roughness'].default_value=.16;tc=N.new('ShaderNodeTexCoord');n=N.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=.7;L.new(tc.outputs['Object'],n.inputs[0]);bp=N.new('ShaderNodeBump');bp.inputs['Strength'].default_value=.5;bp.inputs['Distance'].default_value=.25;L.new(n.outputs[0],bp.inputs['Height']);L.new(bp.outputs[0],g.inputs['Normal']);hu=N.new('ShaderNodeHueSaturation');hu.inputs['Color'].default_value=(.55,.75,1,1);hu.inputs['Saturation'].default_value=.55;L.new(n.outputs[0],hu.inputs['Hue']);L.new(hu.outputs[0],g.inputs['Color']);fr=N.new('ShaderNodeFresnel');fr.inputs[0].default_value=1.5;ad=N.new('ShaderNodeMath');ad.operation='ADD';ad.inputs[1].default_value=mem;L.new(fr.outputs[0],ad.inputs[0]);x=N.new('ShaderNodeMixShader');L.new(ad.outputs[0],x.inputs[0]);L.new(tr.outputs[0],x.inputs[1]);L.new(g.outputs[0],x.inputs[2]);y=N.new('ShaderNodeMixShader');L.new(i.outputs[0],y.inputs[0]);L.new(x.outputs[0],y.inputs[1]);L.new(b.outputs[0],y.inputs[2])
    op=N.new('ShaderNodeValue');op.outputs[0].default_value=1;t2=N.new('ShaderNodeBsdfTransparent');z=N.new('ShaderNodeMixShader');L.new(op.outputs[0],z.inputs[0]);L.new(t2.outputs[0],z.inputs[1]);L.new(y.outputs[0],z.inputs[2]);L.new(z.outputs[0],N['Material Output'].inputs[0]);return m,op
def smooth_loop(P,n=8):  # closed Catmull-Rom
    R=[];k=len(P)
    for i in range(k):
        a,b,c,d=[np.array(P[(i+j)%k],float) for j in(-1,0,1,2)]
        for u in np.linspace(0,1,n,endpoint=False): R.append(tuple(.5*((2*b)+(c-a)*u+(2*a-5*b+4*c-d)*u*u+(3*b-a-3*c+d)*u**3)))
    return R
def wingmesh(out,l,h,mat,side=1,camber=.10):  # root at origin, span along +x*side, chord along y (front edge = -y)
    y0=out[0][1];nx,ny=40,14;xs=np.linspace(0,1,nx);up_=[];lo=[];S=np.array(smooth_loop(out,10))
    for x in xs:
        ys=[]
        for (ax,ay),(bx,by) in zip(S,np.roll(S,-1,0)):
            if (ax-x)*(bx-x)<=0 and ax!=bx: ys.append(ay+(by-ay)*(x-ax)/(bx-ax))
        up_.append(max(ys) if ys else y0);lo.append(min(ys) if ys else y0)
    v=[];uv=[];F=[]
    for i,x in enumerate(xs):
        for j in range(ny): k=j/(ny-1);y=lo[i]+(up_[i]-lo[i])*k;v.append((side*x*l,-(y-y0)*h,camber*l*.12*math.sin(math.pi*k)*math.sin(math.pi*min(1,x*1.1))+.02*l*math.sin(x*3)));uv.append((x,y))
    for i in range(nx-1):
        for j in range(ny-1): F.append((i*ny+j,(i+1)*ny+j,(i+1)*ny+j+1,i*ny+j+1))
    me=bpy.data.meshes.new('wing');me.from_pydata(v,[],F);u=me.uv_layers.new()
    for p in me.polygons:
        for li in p.loop_indices: u.data[li].uv=uv[me.loops[li].vertex_index]
    return obj(me,mat,smooth=True)
class Wings:  # one or more wing pairs with fake motion blur: ghosts share the light when beating
    def __init__(s,parent,parts,mat,op,ghosts=5):
        s.G=[];s.op=op
        for g in range(ghosts):
            for (root,mk) in parts:
                for sd in(-1,1): e=empty();e.parent=parent;e.location=(root[0]*sd,root[1],root[2]);o=mk(sd);o.parent=e;s.G.append((g,sd,e,o))
        s.n=ghosts
    def still(s,sweep=0,lift=0,twist=0):  # folded or held: only one copy is shown
        s.op.outputs[0].default_value=1
        for g,sd,e,o in s.G: o.hide_render=g>0;e.rotation_euler=Euler((rad(twist),rad(-lift*sd),rad(sweep*sd)),'ZYX').to_quaternion().to_euler() if 0 else (rad(twist),rad(-lift*sd),rad(sweep*sd))
    def beat(s,ph,mid=15,amp=55,sweep=0,op=.42):
        s.op.outputs[0].default_value=op
        for g,sd,e,o in s.G: a=mid+amp*math.sin(ph+(g/(s.n-1)-.5)*2.4);o.hide_render=False;e.rotation_euler=(rad(18*math.cos(ph+g)),rad(-a*sd),rad((sweep+12*math.cos(ph+g*.5))*sd))
MW_OUT=[(0,.50),(.18,.60),(.45,.70),(.72,.74),(.92,.66),(1.0,.52),(.92,.36),(.70,.26),(.45,.28),(.20,.40)]
MW_V=[([(0,.5),(.3,.60),(.6,.665),(.9,.63)],11),([(.05,.5),(.35,.56),(.62,.60),(.97,.56)],8),([(.62,.60),(.98,.51)],7),([(.05,.49),(.4,.50),(.7,.52),(.99,.48)],8),([(.4,.50),(.62,.44),(.93,.38)],7),([(.62,.44),(.84,.31)],6),([(.05,.48),(.3,.44),(.55,.37),(.70,.27)],8),([(.3,.44),(.48,.29)],6),([(.05,.47),(.22,.41),(.30,.35)],6),([(.38,.565),(.40,.50)],6)]
def mosquito(sc=1,pose='bite',belly=0,loc=(0,0,0),fine=1):
    """striped tiger-style mosquito. pose: bite (stands on z=0, back legs up), fly (legs hang). belly 0..1 = how much blood.
    returns (parent, dict(wings, head, belly))"""
    R=empty(loc);B=empty();B.parent=R;blk=shell((.012,.010,.010),(.045,.034,.028),5,.38,.35,30,.25);wh=plain((.70,.70,.66),.6);dk=shell((.018,.014,.012),(.05,.036,.028),8,.4,.2,40,.2);D={}
    z0=2.15 if pose=='bite' else 0;B.location=(0,0,z0)
    # thorax: hump, with silver scale lines
    th=ball(1,blk,(0,0,0),(.62,.88,.70));th.parent=B;sc_=furmat((.62,.62,.58),.5,.25);bf=furmat((.035,.028,.024),.5,.4)
    fur(th,int(2600*fine),.16,.016,bf,(0,1,-.1),.85,1,parent=B)
    line=lambda P:np.maximum(np.exp(-((np.abs(P[:,0])-.13)/.035)**2)*(P[:,2]>.35),np.exp(-((np.abs(P[:,0])-.40+.10*np.cos(P[:,1]*2.6))/.05)**2)*(P[:,2]>.18))
    fur(th,int(1700*fine),.13,.022,sc_,(0,1,0),.92,2,line,.05,B);fur(th,int(260*fine),.62,.010,furmat((.03,.022,.018),.4),(0,1,.6),.35,3,lambda P:P[:,2]>.25,.05,B)
    fur(th,int(500*fine),.13,.024,sc_,(0,.3,-1),.9,4,lambda P:np.exp(-((P[:,1]*1.0+.1)/.10)**2)*(P[:,2]<.1)+np.exp(-((P[:,1]-.42)/.09)**2)*(P[:,2]<.15),.05,B)
    # head: two big eyes nearly meeting, proboscis, feelers
    H=empty((0,-1.02,-.22));H.parent=B;D['head']=H;hd=ball(.40,blk);hd.parent=H;ey=eyemat((.010,.008,.010),(.05,.12,.13),17)
    for s in(-1,1): e=ball(.335,ey,(s*.175,-.09,.0),(1,1.0,1.18));e.parent=H
    fur(hd,int(420*fine),.14,.022,sc_,(0,1,0),.8,5,lambda P:(P[:,2]>.18)&(np.abs(P[:,0])<.22),.05,H)
    pr=limb([(0,-.36,-.14),(0,-.9,-.62),(0,-1.5,-1.20),(0,-1.98,-1.70)],[.060,.050,.046,.050],dk,H);D['prob']=pr;fur(pr,int(420*fine),.09,.010,bf,(0,-1,-1),.8,6,parent=H)
    st=limb([(0,-1.92,-1.64),(0,-2.10,-1.90)],[.018,.010],plain((.30,.08,.04),.25),H);D['stylet']=st
    for s in(-1,1):
        limb([(s*.08,-.36,-.10),(s*.12,-.60,-.30),(s*.13,-.78,-.46)],[.045,.05,.03],dk,H);b=ball(.045,wh,(s*.13,-.79,-.47));b.parent=H
        A=[V((s*.13,-.38,.08)),V((s*.32,-.95,.36)),V((s*.52,-1.55,.42)),V((s*.66,-2.1,.30))];limb(A,[.055,.030,.024,.014],dk,H);b=ball(.10,dk,A[0],(1,1,.8));b.parent=H;hm=plain((.05,.038,.03),.5)
        for i in range(12):
            k=(i+1)/12.5;j=min(2,int(k*3));p=A[j].lerp(A[j+1],k*3-j)
            for q in range(6): a=q*math.pi/3+i;limb([p,p+V((math.cos(a)*.17,-.16,math.sin(a)*.17)),p+V((math.cos(a)*.26,-.34,math.sin(a)*.26))],[.007,.005,.002],hm,H,2)
    # belly: seven rings, white bands, fills red when it drinks
    m,t,b=newmat('belly');N=t.nodes;L=t.links;tc=N.new('ShaderNodeTexCoord');sx=N.new('ShaderNodeSeparateXYZ');L.new(tc.outputs['Object'],sx.inputs[0]);q=N.new('ShaderNodeValToRGB');q.color_ramp.interpolation='LINEAR';E=q.color_ramp.elements;E[0].color=(.016,.012,.012,1);E[1].color=(.62,.60,.55,1);E[0].position=.80;E[1].position=.86;fr=N.new('ShaderNodeMath');fr.operation='FRACT';mu=N.new('ShaderNodeMath');mu.operation='MULTIPLY_ADD';mu.inputs[1].default_value=1/.46;mu.inputs[2].default_value=.1;L.new(sx.outputs[2],mu.inputs[0]);L.new(mu.outputs[0],fr.inputs[0]);L.new(fr.outputs[0],q.inputs[0]);mx=N.new('ShaderNodeMix');mx.data_type='RGBA';mx.inputs[7].default_value=(.42,.012,.006,1);L.new(q.outputs[0],mx.inputs[6]);bl=N.new('ShaderNodeValue');bl.outputs[0].default_value=belly*.82;L.new(bl.outputs[0],mx.inputs['Factor']);L.new(mx.outputs[2],b.inputs['Base Color']);b.inputs['Roughness'].default_value=.32;b.inputs['Coat Weight'].default_value=.5;b.inputs['Subsurface Weight'].default_value=.25;b.inputs['Subsurface Scale'].default_value=.25;b.inputs['Subsurface Radius'].default_value=(1,.15,.08)
    pr_=[(0,0),(.16,.02),(.27,.15)]
    for i in range(7): z=.25+i*.46;r=(.34,.37,.37,.35,.31,.25,.17)[i];pr_+=[(r*.93,z),(r,z+.16),(r*.99,z+.36),(r*.90,z+.445)]
    pr_+=[(.09,3.56),(0,3.66)];ab=lathe(pr_,m,n=40);ab.parent=B;ab.location=(0,.62,-.02);ab.rotation_euler=(rad(-90-(8 if pose=='bite' else 14)),0,0);D['belly']=ab;D['blood']=bl
    def fill(k): ab.scale=(1+.85*k,1+.95*k,1+.12*k);bl.outputs[0].default_value=k*.85
    D['fill']=fill;fill(belly);fur(ab,int(1200*fine),.13,.009,bf,(0,1,-.2),.8,7,parent=B)
    # wings, halteres
    mt,op=wingmat(wingtex('mos',smooth_loop(MW_OUT),MW_V,scale_fringe=True),(.030,.022,.016),.05);D['wings']=Wings(B,[((.34,.12,.42),lambda s:wingmesh(MW_OUT,3.9,1.9,mt,s))],mt,op)
    for s in(-1,1): limb([(s*.42,.45,.15),(s*.72,.62,.18)],[.02,.015],wh,B);b=ball(.07,wh,(s*.74,.63,.18),(1,1,.8));b.parent=B
    # legs: banded black and white, long and thin
    def leg(root,knee,ank,toe):
        root,knee,ank,toe=map(V,(root,knee,ank,toe));P=[]
        def bone(a,b,r0,r1,bands,sag=.0):
            up_=V((0,0,1));mid=(a+b)/2+up_*sag;pt=lambda k:(a*(1-k)**2+mid*2*k*(1-k)+b*k*k)
            c=0
            for k0,k1,w in bands: limb([pt(lr(k0,k1,x)) for x in(0,.5,1)],[lr(r0,r1,k0),lr(r0,r1,(k0+k1)/2)*(1.12 if w else 1),lr(r0,r1,k1)],wh if w else dk,B,4)
        bone(root,knee,.085,.060,[(0,.22,1),(.22,.90,0),(.90,1,1)],.12);b=ball(.075,dk,knee);b.parent=B;bone(knee,ank,.060,.042,[(0,.08,1),(.08,1,0)],-.08);bone(ank,toe,.042,.022,[(0,.10,1),(.10,.24,0),(.24,.34,1),(.34,.50,0),(.50,.60,1),(.60,.74,0),(.74,.88,1),(.88,1,0)],-.15);
        for s in(-1,1): limb([toe,toe+V((s*.07,-.05,-.03))],[.016,.004],dk,B,2)
    for s in(-1,1):
        if pose=='bite':
            f=-z0+.03;leg((s*.30,-.45,-.45),(s*1.7,-1.5,.95),(s*2.7,-2.5,-1.35),(s*3.6,-3.6,f));leg((s*.34,-.02,-.55),(s*2.3,.25,1.25),(s*3.7,.75,-1.25),(s*5.0,1.5,f));leg((s*.30,.38,-.50),(s*1.5,1.9,1.35),(s*2.2,3.4,2.55),(s*2.5,4.9,4.0))
        else: leg((s*.30,-.45,-.45),(s*1.2,-1.6,-.55),(s*1.45,-1.9,-2.5),(s*1.2,-1.2,-4.4));leg((s*.34,-.02,-.55),(s*1.6,.4,-.55),(s*1.9,1.0,-2.8),(s*1.5,2.0,-4.9));leg((s*.30,.38,-.50),(s*1.3,2.0,-.35),(s*1.6,3.6,-1.9),(s*1.2,5.2,-3.6))
    R.scale=[sc]*3;return R,D
def skin(size=40,seed=2,tone=((.50,.25,.17),(.72,.42,.31)),curve=26,hairs=70,red=None,n=420):  # close-up of human skin, mm; curve = radius of the arm
    A=fbm(1024,1024,seed,beta=1.9);B=fbm(1024,1024,seed+1,beta=1.1);m,t,b=newmat('skinm');N=t.nodes;L=t.links;tc=N.new('ShaderNodeTexCoord');v=N.new('ShaderNodeTexVoronoi');v.feature='DISTANCE_TO_EDGE';v.inputs['Scale'].default_value=1.25;L.new(tc.outputs['Object'],v.inputs['Vector']);v2=N.new('ShaderNodeTexVoronoi');v2.feature='DISTANCE_TO_EDGE';v2.inputs['Scale'].default_value=3.4;L.new(tc.outputs['Object'],v2.inputs['Vector']);cr=N.new('ShaderNodeValToRGB');cr.color_ramp.elements[1].position=.12;L.new(v.outputs[0],cr.inputs[0]);c2=N.new('ShaderNodeValToRGB');c2.color_ramp.elements[1].position=.10;L.new(v2.outputs[0],c2.inputs[0]);ad=N.new('ShaderNodeMath');ad.operation='MULTIPLY_ADD';ad.inputs[1].default_value=.4;L.new(c2.outputs[0],ad.inputs[0]);L.new(cr.outputs[0],ad.inputs[2]);_nm(b,L,ad.outputs[0],.38,.08);nz=N.new('ShaderNodeTexNoise');nz.inputs['Scale'].default_value=.35;nz.inputs['Detail'].default_value=8;L.new(tc.outputs['Object'],nz.inputs[0]);q=N.new('ShaderNodeValToRGB');q.color_ramp.elements[0].position=.32;q.color_ramp.elements[1].position=.7;q.color_ramp.elements[0].color=(*tone[0],1);q.color_ramp.elements[1].color=(*tone[1],1);L.new(nz.outputs[0],q.inputs[0]);co=q.outputs[0]
    if red:
        d=N.new('ShaderNodeVectorMath');d.operation='DISTANCE';d.inputs[1].default_value=red[0];L.new(tc.outputs['Object'],d.inputs[0]);r=N.new('ShaderNodeMapRange');r.inputs[1].default_value=red[1];r.inputs[2].default_value=0;r.interpolation_type='SMOOTHSTEP';L.new(d.outputs['Value'],r.inputs[0]);x=N.new('ShaderNodeMix');x.data_type='RGBA';x.inputs[7].default_value=(.62,.12,.08,1);k=N.new('ShaderNodeMath');k.operation='MULTIPLY';k.inputs[1].default_value=.75;L.new(r.outputs[0],k.inputs[0]);L.new(k.outputs[0],x.inputs['Factor']);L.new(co,x.inputs[6]);co=x.outputs[2]
    L.new(co,b.inputs['Base Color']);b.inputs['Subsurface Weight'].default_value=.35;b.inputs['Subsurface Radius'].default_value=(1,.35,.2);b.inputs['Subsurface Scale'].default_value=1.2;b.inputs['Roughness'].default_value=.46;b.inputs['Specular IOR Level'].default_value=.4
    hgt=lambda X,Y:-(curve-np.sqrt(np.maximum(curve**2-X**2,1)))+(samp(A,X/70+.5,Y/70+.5)-.5)*1.6+(samp(B,X/26+.5,Y/26+.5)-.5)*.22+(red[2]*np.exp(-((X-red[0][0])**2+(Y-red[0][1])**2)/(red[1]*.42)**2) if red else 0)
    z00=float(hgt(np.array(0.),np.array(0.)));o=sheet(lambda U,W_:((U-.5)*size,(W_-.5)*size,hgt((U-.5)*size,(W_-.5)*size)-z00),n,n,m);rn=np.random.default_rng(seed);hm=plain((.10,.055,.03),.45)
    for i in range(hairs):
        x,y=rn.uniform(-size*.45,size*.45,2)
        if abs(x)<4 and abs(y)<5: continue
        z=float(hgt(np.array(x),np.array(y)))-z00;l=rn.uniform(4,9);a=rn.normal(.6,.35);d=V((math.cos(a),math.sin(a),0));limb([V((x,y,z-.2)),V((x,y,z))+d*l*.35+V((0,0,l*.28)),V((x,y,z))+d*l+V((0,0,l*.30))],[.032,.024,.006],hm,None,4)
    return o,(lambda x,y:float(hgt(np.array(float(x)),np.array(float(y))))-z00)
