"""Outdoor kit: skies from CC0 light maps, Earth and Moon, a real-looking car, wheels, roads.  from nature import *"""
from kit import *
from kit import _nm
from PIL import Image,ImageDraw,ImageFont,ImageFilter
from scipy.interpolate import PchipInterpolator as PC
_area=area
def area(*a,**k): o=_area(*a,**k);o.visible_camera=False;return o
HD=os.environ.get('SHORTS',os.path.expanduser('~/shorts'))+'/hdri/'
DV='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def im_(f,col='sRGB',a=None):  # load a texture, or save a numpy picture first and load it
    if a is not None: Image.fromarray((np.clip(a,0,1)*255).astype('uint8')).save(MY+f)
    i=bpy.data.images.load(MY+f,check_existing=True);i.colorspace_settings.name=col;return i
def hdri(n,s=1,rz=0,tint=None,cam=None):  # light map; cam=(r,g,b) gives the camera a plain or graded background instead
    w=bpy.data.worlds.new('w');bpy.context.scene.world=w;w.use_nodes=True;t=w.node_tree;N=t.nodes;L=t.links;b=N['Background'];e=N.new('ShaderNodeTexEnvironment');e.image=bpy.data.images.load(HD+n+'.exr',check_existing=True);tc=N.new('ShaderNodeTexCoord');m=N.new('ShaderNodeMapping');m.inputs['Rotation'].default_value=(0,0,rad(rz));L.new(tc.outputs['Generated'],m.inputs[0]);L.new(m.outputs[0],e.inputs[0]);c=e.outputs[0]
    if tint: x=N.new('ShaderNodeMix');x.data_type='RGBA';x.blend_type='MULTIPLY';x.inputs['Factor'].default_value=1;L.new(c,x.inputs[6]);x.inputs[7].default_value=(*tint,1);c=x.outputs[2]
    L.new(c,b.inputs[0]);b.inputs[1].default_value=s
    if cam: sky_cam(t,b,cam)
    return w
def sky_cam(t,b,cam):  # cam: list of (height -1..1, colour) for what the camera sees
    N=t.nodes;L=t.links;lp=N.new('ShaderNodeLightPath');g=N.new('ShaderNodeTexCoord');s=N.new('ShaderNodeSeparateXYZ');L.new(g.outputs['Generated'],s.inputs[0]);r=N.new('ShaderNodeValToRGB');q=N.new('ShaderNodeMapRange');q.inputs[1].default_value=-1;L.new(s.outputs[2],q.inputs[0]);L.new(q.outputs[0],r.inputs[0]);E=r.color_ramp.elements
    while len(E)<len(cam): E.new(.5)
    for e,(h,c) in zip(E,cam): e.position=(h+1)/2;e.color=(*c,1)
    b2=N.new('ShaderNodeBackground');L.new(r.outputs[0],b2.inputs[0]);mx=N.new('ShaderNodeMixShader');L.new(lp.outputs['Is Camera Ray'],mx.inputs[0]);L.new(b.outputs[0],mx.inputs[1]);L.new(b2.outputs[0],mx.inputs[2]);L.new(mx.outputs[0],N['World Output'].inputs[0])
def sun(dirn,e=3,c=(1,.95,.88),ang=.6):
    l=bpy.data.lights.new('s','SUN');l.energy=e;l.color=c;l.angle=rad(ang);o=link(bpy.data.objects.new('s',l));o.rotation_euler=(-V(dirn)).to_track_quat('-Z','Y').to_euler();return o
def fbm(h,w,seed,oct_=8,beta=1.7,wrap=True):  # tiling cloud noise 0..1
    r=np.random.default_rng(seed);fy=np.fft.fftfreq(h)[:,None]*h;fx=np.fft.rfftfreq(w)[None]*w;k=np.sqrt(fy**2+fx**2);k[0,0]=1;a=np.fft.irfft2((r.normal(size=k.shape)+1j*r.normal(size=k.shape))*k**(-beta),s=(h,w));a-=a.mean();return np.clip(a/a.std()*.22+.5,0,1)
def make_tex():
    if os.path.exists(MY+'stars.png') and os.path.exists(MY+'clouds.png'): return
    # stars with a soft Milky Way band
    h,w=2048,4096;r=np.random.default_rng(3);A=np.zeros((h,w,3),np.float32);lat=np.linspace(np.pi/2,-np.pi/2,h)[:,None];lon=np.linspace(0,2*np.pi,w)[None];n=V((.45,-.35,.82)).normalized();P=np.stack([np.cos(lat)*np.cos(lon),np.cos(lat)*np.sin(lon),np.sin(lat)*np.ones_like(lon)],-1);d=P@np.array(n);f=fbm(h,w,5);g=fbm(h,w,9,beta=1.5);band=np.exp(-(d/.13)**2);dust=np.clip((g-.47)*5,0,1)*np.exp(-(d/.07)**2);m=band*(.35+1.1*f)*(1-.8*dust);A+=m[...,None]*np.array([.135,.115,.12]);A+=(np.exp(-(d/.05)**2)*f*(1-.9*dust))[...,None]*np.array([.12,.085,.055])
    for i in range(15000):
        z=r.uniform(-1,1);la=np.arcsin(z);x=int(r.integers(w));y=int((np.pi/2-la)/np.pi*(h-1));
        if i>7000 and band[y,x]<r.random(): continue
        b=min(1,.10+.10*r.pareto(1.5));c=np.array([(1,.8,.6),(1,1,1),(.75,.85,1)][int(r.integers(3))]);s=max(1,int(round(1/max(.15,np.cos(la)))));A[y,max(0,x-s//2):x+s//2+1]+=b*c
        if b>.55: A[max(0,y-1):y+2,max(0,x-s//2):x+s//2+1]+=b*c*.35
    Image.fromarray((np.clip(A,0,1)*255).astype('uint8')).save(MY+'stars.png')
    # weather: warped noise, swirls, latitude bands
    h,w=1536,3072;yy,xx=np.mgrid[0:h,0:w].astype(np.float32);U=(fbm(h,w,11,beta=2.3)-.5)*170;Vv=(fbm(h,w,12,beta=2.3)-.5)*170
    for i in range(16):
        cy=r.uniform(.14,.86)*h;cx=r.uniform(0,w);R=r.uniform(35,80);dx=(xx-cx+w/2)%w-w/2;dy=yy-cy;q=np.sqrt(dx**2+dy**2);a=2.6*np.exp(-q/R)*(1 if cy<h/2 else -1);U+=dx*np.cos(a)-dy*np.sin(a)-dx;Vv+=dx*np.sin(a)+dy*np.cos(a)-dy
    from scipy.ndimage import map_coordinates as mc
    q=lambda a: mc(a,[(yy+Vv),(xx+U)],order=1,mode='grid-wrap');c=.62*q(fbm(h,w,21,beta=1.5))+.38*q(fbm(h,w,22,beta=1.2));det=q(fbm(h,w,23,beta=1.05));la=np.linspace(90,-90,h)[:,None];bnd=.035*np.cos(np.radians(la*6))+.03*np.exp(-((la+52)/14)**2)+.02*np.exp(-((la-55)/14)**2)-.05*np.exp(-((np.abs(la)-22)/9)**2)-.02;c=np.clip(np.clip((c+bnd-.545)*5.0,0,1)**.9*(.25+1.5*det)+np.clip(det-.62,0,1)*.5,0,1);c[0]=c[0].mean();Image.fromarray((c*255).astype('uint8')).save(MY+'clouds.png')
def space_world(s=1.0,rz=0,rx=0,amb=.0):
    make_tex();w=bpy.data.worlds.new('w');bpy.context.scene.world=w;w.use_nodes=True;t=w.node_tree;N=t.nodes;L=t.links;b=N['Background'];e=N.new('ShaderNodeTexEnvironment');e.image=im_('stars.png');tc=N.new('ShaderNodeTexCoord');m=N.new('ShaderNodeMapping');m.inputs['Rotation'].default_value=(rad(rx),0,rad(rz));L.new(tc.outputs['Generated'],m.inputs[0]);L.new(m.outputs[0],e.inputs[0]);L.new(e.outputs[0],b.inputs[0]);b.inputs[1].default_value=s;w['m']=1;return m
def sph(r,mat,loc=(0,0,0),n=256):  # globe with a map projection
    me=bpy.data.meshes.new('g');bm=bmesh.new();bmesh.ops.create_uvsphere(bm,u_segments=n,v_segments=n//2,radius=r);uv=bm.loops.layers.uv.new()
    for f_ in bm.faces:
        c=f_.calc_center_median();a0=math.atan2(c.y,c.x)
        for l in f_.loops: p=l.vert.co;a=math.atan2(p.y,p.x) if abs(p.x)+abs(p.y)>1e-6*r else a0;a=a+2*math.pi*round((a0-a)/(2*math.pi));l[uv].uv=(a/(2*math.pi)+.5,math.asin(max(-1,min(1,p.z/r)))/math.pi+.5)
    bm.to_mesh(me);bm.free();return obj(me,mat,loc,smooth=True)
def earth(r=1,loc=(0,0,0),sund=(1,0,0),lat=20,lon=-90,n=256,air=1.0):
    """globe with clouds and a thin air glow; lat/lon turned to face -y. returns (parent, spin axis child)"""
    make_tex();m,t,b=newmat('earth');N=t.nodes;L=t.links;uv=N.new('ShaderNodeTexCoord');T=lambda f,c='sRGB':(lambda i:(setattr(i,'image',im_(f,c)),L.new(uv.outputs['UV'],i.inputs[0]),i)[2])(N.new('ShaderNodeTexImage'))
    d=T('earth-bmng-july-4k.jpg');wa=T('earth-water.png','Non-Color');to=T('earth-topology.png','Non-Color');h=N.new('ShaderNodeHueSaturation');h.inputs['Saturation'].default_value=1.1;h.inputs['Value'].default_value=1.25;L.new(d.outputs[0],h.inputs['Color']);L.new(h.outputs[0],b.inputs['Base Color']);mr=N.new('ShaderNodeMapRange');mr.inputs[3].default_value=.92;mr.inputs[4].default_value=.32;L.new(wa.outputs[0],mr.inputs[0]);L.new(mr.outputs[0],b.inputs['Roughness']);bp=N.new('ShaderNodeBump');bp.inputs['Strength'].default_value=.5;bp.inputs['Distance'].default_value=.006*r;L.new(to.outputs[0],bp.inputs['Height']);L.new(bp.outputs[0],b.inputs['Normal'])
    g=sph(r,m,n=n);m2,t,b=newmat('cl');N=t.nodes;L=t.links;uv=N.new('ShaderNodeTexCoord');c=T('clouds.png','Non-Color');L.new(c.outputs[0],b.inputs['Alpha']);b.inputs['Base Color'].default_value=(.92,.93,.95,1);b.inputs['Roughness'].default_value=1;b.inputs['Specular IOR Level'].default_value=0;bp=N.new('ShaderNodeBump');bp.inputs['Strength'].default_value=.6;bp.inputs['Distance'].default_value=.008*r;L.new(c.outputs[0],bp.inputs['Height']);L.new(bp.outputs[0],b.inputs['Normal']);k=sph(r*1.0035,m2,n=n);P=[g,k]
    # air: emission shell, brightest at the rim and only on the day side
    m3=bpy.data.materials.new('air');m3.use_nodes=True;t=m3.node_tree;N=t.nodes;L=t.links;N.remove(N['Principled BSDF']);
    def M(op,a,b_=None,cl_=False):
        q=N.new('ShaderNodeMath');q.operation=op;q.use_clamp=cl_
        for i,v in enumerate((a,b_)):
            if v is None: continue
            L.new(v,q.inputs[i]) if hasattr(v,'links') else setattr(q.inputs[i],'default_value',v)
        return q.outputs[0]
    ge=N.new('ShaderNodeNewGeometry');dt=N.new('ShaderNodeVectorMath');dt.operation='DOT_PRODUCT';L.new(ge.outputs['Normal'],dt.inputs[0]);sd=V(sund).normalized();dt.inputs[1].default_value=sd;day=M('ADD',M('MULTIPLY',dt.outputs['Value'],2.2),.45,True);dv=N.new('ShaderNodeVectorMath');dv.operation='DOT_PRODUCT';L.new(ge.outputs['Normal'],dv.inputs[0]);L.new(ge.outputs['Incoming'],dv.inputs[1]);mu=M('ABSOLUTE',dv.outputs['Value']);R=1.016
    # path length through a shell, drops to nothing at the outer edge
    inn=M('SQRT',M('MAXIMUM',M('SUBTRACT',M('MULTIPLY',mu,mu),1-(1/R)**2),0));hit=M('GREATER_THAN',inn,0);pl=M('SUBTRACT',mu,inn);edge=M('POWER',M('MULTIPLY',pl,5.2,True),1.5);k_=M('MULTIPLY',edge,day);em=N.new('ShaderNodeEmission');cr=N.new('ShaderNodeValToRGB');cr.color_ramp.elements[0].color=(.05,.22,1,1);cr.color_ramp.elements[1].color=(.42,.72,1,1);L.new(edge,cr.inputs[0]);L.new(cr.outputs[0],em.inputs[0]);L.new(M('MULTIPLY',k_,1.15*air),em.inputs[1]);tr=N.new('ShaderNodeBsdfTransparent');ad=N.new('ShaderNodeAddShader');L.new(em.outputs[0],ad.inputs[0]);L.new(tr.outputs[0],ad.inputs[1]);lp=N.new('ShaderNodeLightPath');mx=N.new('ShaderNodeMixShader');bf=N.new('ShaderNodeBsdfTransparent');L.new(M('MAXIMUM',ge.outputs['Backfacing'],M('SUBTRACT',1,lp.outputs['Is Camera Ray'])),mx.inputs[0]);L.new(ad.outputs[0],mx.inputs[1]);L.new(bf.outputs[0],mx.inputs[2]);L.new(mx.outputs[0],N['Material Output'].inputs[0])
    a=sph(r*R,m3,n=n);a.visible_shadow=False;par([a],e:=empty(loc));ax=empty();ax.parent=e;par(P,ax);ax.rotation_euler=(Euler((rad(lat),0,0))).to_quaternion().__matmul__(Euler((0,0,rad(90-lon-180+0))).to_quaternion()).to_euler();return e,ax,k
def moon(r=1,loc=(0,0,0),lat=0,lon=0,n=256,det=1):
    m,t,b=newmat('moon');N=t.nodes;L=t.links;uv=N.new('ShaderNodeTexCoord');i=N.new('ShaderNodeTexImage');i.image=im_('moon-lroc-2k.jpg');L.new(uv.outputs['UV'],i.inputs[0]);g=N.new('ShaderNodeHueSaturation');g.inputs['Value'].default_value=1.25;L.new(i.outputs[0],g.inputs['Color']);h=i.outputs[0];add=None
    for sc,am in((26,.25),(70,.14),(190,.07)):
        v=N.new('ShaderNodeTexVoronoi');v.inputs['Scale'].default_value=sc/r;L.new(uv.outputs['Object'],v.inputs['Vector']);q=N.new('ShaderNodeValToRGB');E=q.color_ramp.elements;E[0].position=0;E[0].color=(.35,.35,.35,1);E[1].position=.42;E[1].color=(.5,.5,.5,1);x=E.new(.17);x.color=(.38,.38,.38,1);x=E.new(.25);x.color=(.75,.75,.75,1);L.new(v.outputs[0],q.inputs[0]);w=N.new('ShaderNodeMath');w.operation='MULTIPLY';w.inputs[1].default_value=am*det;L.new(q.outputs[0],w.inputs[0]);s=N.new('ShaderNodeMath');s.operation='ADD';L.new(w.outputs[0],s.inputs[0]);L.new(add or h,s.inputs[1]);add=s.outputs[0]
    bp=N.new('ShaderNodeBump');bp.inputs['Strength'].default_value=.55;bp.inputs['Distance'].default_value=.014*r;L.new(add,bp.inputs['Height']);L.new(bp.outputs[0],b.inputs['Normal']);L.new(g.outputs[0],b.inputs['Base Color']);b.inputs['Roughness'].default_value=1;b.inputs['Specular IOR Level'].default_value=0;o=sph(r,m,loc,n);o.rotation_euler=(rad(lat),0,rad(-90-lon));return o
# ---------------- car: front looks to -y, wheels on z=0, driver at x=+.37 ----------------
def sm01(x,a,b): k=np.clip((x-a)/(b-a),0,1);return k*k*(3-2*k)
def rbox(x,y,cx,cy,a,b,r): q=np.abs(x-cx)-a+r,np.abs(y-cy)-b+r;return np.hypot(np.maximum(q[0],0),np.maximum(q[1],0))+np.minimum(np.maximum(q[0],q[1]),0)-r
def seg(x,y,ax,ay,bx,by): k=np.clip(((x-ax)*(bx-ax)+(y-ay)*(by-ay))/((bx-ax)**2+(by-ay)**2),0,1);return np.hypot(x-ax-k*(bx-ax),y-ay-k*(by-ay))
def poly(x,y,P):  # signed distance to a polygon, inside is negative
    d=np.full(x.shape,1e9);ins=np.zeros(x.shape,bool)
    for (ax,ay),(bx,by) in zip(P,P[1:]+P[:1]): d=np.minimum(d,seg(x,y,ax,ay,bx,by));c=((ay>y)!=(by>y));ins^=c&(x<(bx-ax)*(y-ay)/((by-ay) if by!=ay else 1e-9)+ax)
    return np.where(ins,-d,d)
YW=(-1.36,1.33);WR=.335
def _low(y,u):  # lower body: y along the car, u 0 underside centre .. 1 bonnet centre
    T=PC([-2.20,-2.17,-2.08,-1.7,-1.0,-.6,1.2,1.8,2.08,2.17,2.2],[.66,.73,.785,.885,.985,1.0,1.03,1.045,1.02,.95,.84])(y);B=PC([-2.2,-2.17,-2.05,-1.8,1.8,2.05,2.17,2.2],[.40,.28,.215,.19,.20,.24,.32,.42])(y);W=PC([-2.2,-2.17,-2.08,-1.85,-1.4,0,1.5,1.9,2.10,2.17,2.2],[.60,.70,.79,.865,.90,.905,.90,.875,.815,.74,.64])(y)
    ux=[0,.20,.27,.34,.50,.62,.70,.76,1.0];X=PC(ux,[0,.88,.955,.985,1.0,.985,.945,.86,0])(u);Z=PC(ux,[0,.0,.02,.10,.42,.72,.90,.965,1.02])(u);z=B+(T-B)*Z;x=W*X
    fl=sum(np.exp(-((y-q)/.36)**4)*np.exp(-((z-.42)/.33)**4) for q in YW)*.022*np.clip((X-.7)*4,0,1);x=x+fl-.012*np.exp(-((z-.50)/.10)**2)*np.exp(-(y/.75)**6)*(X>.9);return x,y,z
GY=(-1.02,2.03)
def _top(y,u):  # glasshouse: u 0 belt line .. .5 roof edge .. 1 roof centre
    R=PC([-1.02,-.62,-.28,0,.7,1.35,1.72,1.90,2.03],[.985,1.245,1.425,1.475,1.50,1.465,1.375,1.24,1.02])(y);wb=PC([-1.02,-.5,.5,1.5,2.03],[.72,.815,.835,.80,.70])(y);wr=PC([-1.02,-.28,.5,1.4,1.80,2.03],[.70,.585,.60,.57,.58,.66])(y);z0=.975+.03*(y+1)/3
    ux=[0,.42,.50,.58,1.0];X=wr+(wb-wr)*PC(ux,[1,.10,.0,-.07,-.62])(u);X=np.where(u>.58,(wr+(wb-wr)*-.07)*(1-(u-.58)/.42),X);Z=PC(ux,[0,.87,.965,.985,1.0])(u);return X,y,z0+(np.maximum(R,z0+.005)-z0)*Z+.02*(1-(np.clip((1-u)/.42,0,1))**2)*(R>z0+.05)
def _grid(f,y0,y1,ny,nu,name,mat):
    ey=(1-np.cos(np.linspace(0,np.pi,ny)))/2;ys=y0+(y1-y0)*(.45*ey+.55*np.linspace(0,1,ny));us=np.linspace(0,1,nu);Y,U=np.meshgrid(ys,us,indexing='ij');X,Y,Z=f(Y,U);X=np.concatenate([X,-X[:,-2:0 if name=='low' else None:-1]],1);k=X.shape[1];Z=np.concatenate([Z,Z[:,-2:0 if name=='low' else None:-1]],1);Yy=np.repeat(ys[:,None],k,1);v=np.stack([X,Yy,Z],-1).reshape(-1,3);uu=np.concatenate([us,2-us[-2:0 if name=='low' else None:-1]]);F=[];C=[];kk=k if name=='low' else k-1
    for i in range(ny-1):
        for j in range(kk): F.append((i*k+j,i*k+(j+1)%k,(i+1)*k+(j+1)%k,(i+1)*k+j)[::1 if name=='low' else -1]);a=(ys[i]-y0)/(y1-y0);b=(ys[i+1]-y0)/(y1-y0);u0=uu[j]/2;u1=(uu[j+1] if j+1<k else 2)/2;C+=[(a,u0),(a,u1),(b,u1),(b,u0)][::1 if name=='low' else -1]
    me=bpy.data.meshes.new(name)
    if name=='low': F+=[tuple(range(k-1,-1,-1)),tuple((ny-1)*k+j for j in range(k))];C+=[(0,.3)]*k+[(1,.3)]*k
    me.from_pydata(v.tolist(),[],F);l=me.uv_layers.new();l.data.foreach_set('uv',np.array(C,np.float32).ravel());o=obj(me,mat,smooth=True);
    if name=='low': me.polygons[-1].use_smooth=me.polygons[-2].use_smooth=False
    return o
def _cartex(plate):
    q=f'car_{plate}'
    if os.path.exists(MY+q+'_m.png'): return q
    w,h=2600,2600;y=np.linspace(-2.2,2.2,w)[None].repeat(h,0);u2=np.linspace(2,0,h)[:,None].repeat(w,1);u=np.where(u2>1,2-u2,u2);X,_,Z=_low(y,u);sgn=np.where(u2>1,-1,1);x=X*sgn;AX=np.abs(x)
    mk=lambda d,s=.0025: 1-sm01(d,-s,s)
    side=(u>.24)&(u<.80);C=np.ones((h,w,3),np.float32);g=np.zeros((h,w),np.float32);blk=np.zeros_like(g)          # C=paint factor, g=gaps, blk=black plastic
    ln=lambda d,t=.0035: np.clip(1-np.abs(d)/t,0,1)
    # doors, bonnet, fuel flap, bumpers
    for P in([(-.90,.33),(-.93,.70),(-.86,1.2),(.20,1.2),(.22,.33)],[(.23,.33),(.21,1.2),(1.25,1.2),(1.22,.95),(.98,.62),(.86,.33)]): g=np.maximum(g,ln(poly(y,Z,P))*side)
    g=np.maximum(g,ln(rbox(y,Z,1.47,.84,.075,.075,.03),.003)*side*(x<0));top=u>.70;g=np.maximum(g,ln(rbox(AX,y,0,-1.55,.69,.56,.10),.004)*top*(y<-.9));g=np.maximum(g,ln(np.abs(y)-1.93+.10*(Z>.62),.0035)*side*(Z>.40)*(Z<.66+.3*(y>0))*(np.abs(y)<2.05))
    blk=np.maximum(blk,mk(Z-.315-.0*y,.004)*(u<.45));
    for yw in YW: d=np.hypot(y-yw,Z-WR);blk=np.maximum(blk,mk(d-.425,.004)*side)
    under=(u>.775)&(y>-.97)&(y<1.99);blk=np.maximum(blk,under*1.0);Image.fromarray((under*255).astype('uint8')).save(MY+q+'_l.png')
    f=(y<-1.5);r=(y>1.5);lampw=np.zeros_like(g);lampr=np.zeros_like(g);lampo=np.zeros_like(g);chrome=np.zeros_like(g)
    # front: grille, lower intake, plate, headlights measured round the corner
    s=AX+np.where(f,(y+2.2)*.75,0);gr=mk(poly(s,Z,[(-.05,.655),(.44,.675),(.40,.575),(.33,.545),(-.05,.545)]))*f*(y<-2.02);blk=np.maximum(blk,gr);chrome=np.maximum(chrome,gr*(np.abs(((Z*42)%1)-.5)<.12));lo=mk(poly(s,Z,[(-.05,.43),(.62,.44),(.56,.335),(-.05,.32)]))*f*(y<-1.98);blk=np.maximum(blk,lo)
    HL=poly(s,Z,[(.50,.665),(.60,.735),(.98,.80),(1.12,.795),(.98,.70),(.62,.635)]);HL=np.maximum(HL,(u-.735)*.6);hl=mk(HL)*f;C[...]=np.where(hl[...,None]>.5,.32,C);chrome=np.maximum(chrome,hl*(HL<-.004));blk=np.maximum(blk,hl*(HL>=-.004)*.9)
    for cx,cz,rr in((.70,.695,.036),(.84,.722,.034)): d=np.hypot((s-cx),(Z-cz));lampw=np.maximum(lampw,mk(d-rr,.003)*f);blk=np.maximum(blk,(np.abs(d-rr-.006)<.005)*f*1.0)
    drl=np.abs(seg(s,Z,.60,.652,.97,.712))<.007;lampw=np.maximum(lampw,drl*f*.8)*(u<.735)
    # back: lights, plate, lower trim, tailgate line
    s=AX+np.where(r,(2.2-y)*.75,0);TL=poly(s,Z,[(.46,.90),(.50,.965),(1.05,.975),(1.12,.93),(1.02,.86),(.60,.845)]);tl=mk(TL)*r;lampr=np.maximum(lampr,tl*(TL<-.006));lampr*=1-.75*(np.abs(((s*13)%1)-.5)<.07);blk=np.maximum(blk,mk(rbox(s,Z,0,.34,.62,.085,.03))*r);g=np.maximum(g,ln(poly(s,Z,[(-.1,.62),(.66,.62),(.70,1.3),(-.1,1.3)]),.004)*r*(y>1.93))
    pl=np.zeros_like(g)
    for ff,zc in((f&(y<-2.0),.485),(r&(y>2.0),.74)): pl=np.maximum(pl,mk(rbox(AX,Z,0,zc,.235,.052,.008))*ff)
    for k in(chrome,): blk=np.where(k>.5,0,blk)
    H=Image.new('L',(600,140),0);d=ImageDraw.Draw(H);d.text((300,72),plate,font=ImageFont.truetype(DV,104),fill=255,anchor='mm');Hn=np.asarray(H)/255.;t=np.zeros_like(g)
    for ff,zc,sg in((f&(y<-2.0),.485,1),(r&(y>2.0),.74,-1)): a=np.clip(((x*sg)/.47+.5)*600,0,599).astype(int);b=np.clip((.5-(Z-zc)/.104)*140,0,139).astype(int);t=np.where((pl>.5)&ff,Hn[b,a],t)
    white=pl*(1-t)
    S=lambda a:Image.fromarray((np.clip(a,0,1)*255).astype('uint8'))
    Image.merge('RGB',[S(np.maximum(blk,pl)),S(chrome),S(1-g)]).save(MY+q+'_m.png');Image.merge('RGB',[S(lampw),S(lampr),S(white)]).save(MY+q+'_e.png')
    # glasshouse mask: white = glass, grey = black rubber, black = paint
    y=np.linspace(*GY,w)[None].repeat(h,0);X,_,Z=_top(y,u);AX=X;sd=u<.47
    F=poly(y,Z,[(-.80,1.045),(-.16,1.405),(.185,1.425),(.205,1.03)]);B=poly(y,Z,[(.275,1.03),(.255,1.425),(.98,1.405),(1.13,1.03)]);Q=poly(y,Z,[(1.20,1.035),(1.06,1.39),(1.38,1.34),(1.56,1.045)]);A=np.minimum(np.minimum(F,B),Q);G=mk(A)*sd;K=mk(A-.022)*sd;K=np.maximum(K,mk(rbox(y,Z,.235,1.23,.05,.20,.01))*sd)
    e=_top(y,np.full_like(u,.5))[0];ws=np.maximum(AX-(e-.055),np.maximum(-.945-y,y+.215));bk=np.maximum(AX-(e-.07),np.maximum(1.66-y,y-1.93));tp=u>=.47;G=np.maximum(G,np.maximum(mk(ws,.004),mk(bk,.004))*tp);K=np.maximum(K,np.maximum(mk(ws-.03,.004),mk(bk-.03,.004))*tp);fw=mk(F)*sd
    Image.merge('RGB',[S(G),S(np.maximum(K,G)),S(fw)]).save(MY+q+'_g.png');return q
def _ends(q,col,lw,lr_):  # nose and tail panels: slightly bowed, own drawing in x,z
    R=[]
    for sg in(-1,1):
        w,h=1400,700;x=np.linspace(-.7,.7,w)[None].repeat(h,0);z=np.linspace(1.0,.3,h)[:,None].repeat(w,1);S=lambda a:Image.fromarray((np.clip(a,0,1)*255).astype('uint8'));mk=lambda d,s=.0025: 1-sm01(d,-s,s);A=np.abs(x);blk=np.zeros_like(x);chrome=np.zeros_like(x);g=np.zeros_like(x);red=np.zeros_like(x)
        if sg<0:
            G=poly(A,z,[(-.05,.655),(.47,.668),(.43,.585),(.36,.555),(-.05,.555)]);blk=mk(G);chrome=blk*(np.abs(((z*46)%1)-.5)<.13)+(np.abs(G)<.004);zc=.482
        else: g=np.clip(1-np.abs(z-.655)/.004,0,1);zc=.735;blk=mk(rbox(x,z,0,.44,.55,.03,.02));red=mk(rbox(A,z,.50,.52,.07,.012,.01));chrome=(np.abs(z-.80)<.006)*(A<.27)*1.
        pl=mk(rbox(x,z,0,zc,.235,.052,.008));t=Image.new('L',(600,140),0);ImageDraw.Draw(t).text((300,72),q[4:],font=ImageFont.truetype(DV,104),fill=255,anchor='mm');Hn=np.asarray(t)/255.;a=np.clip(((-x*sg)/.47+.5)*600,0,599).astype(int);b=np.clip((.5-(z-zc)/.104)*140,0,139).astype(int);tx=np.where(pl>.5,Hn[b,a],0);C=np.ones((h,w,3))*np.array([c**(1/2.2) for c in col]);mixin=lambda C,m,c:C*(1-np.clip(m,0,1)[...,None])+np.clip(m,0,1)[...,None]*np.array(c)
        C=mixin(C,blk,(.10,.10,.11));C=mixin(C,chrome,(.88,.88,.9));C=mixin(C,red,(.6,.05,.05));C=mixin(C,pl,(.86,.86,.84));C=mixin(C,tx,(.05,.06,.12));C=mixin(C,g,(.03,.03,.03));n=q+('_f.png' if sg<0 else '_b.png');Image.fromarray((C*255).clip(0,255).astype('uint8')).save(MY+n);S(np.maximum(chrome,0)).save(MY+n[:-4]+'m.png')
        m,t,b=newmat('cap');N=t.nodes;L=t.links;i=N.new('ShaderNodeTexImage');i.image=im_(n);L.new(i.outputs[0],b.inputs['Base Color']);j=N.new('ShaderNodeTexImage');j.image=im_(n[:-4]+'m.png','Non-Color');L.new(j.outputs[0],b.inputs['Metallic']);b.inputs['Roughness'].default_value=.3;b.inputs['Coat Weight'].default_value=.8;us=np.linspace(0,1,96);X,_,Z=_low(np.full(96,2.2*sg),us);k=24;v=[];F=[];uv=[]
        for a in range(96):
            for c in range(k+1): f=c/k*2-1;xx=X[a]*f;e=max(0,1-(xx/.66)**2);zz=Z[a];hz=(zz-Z.min())/(Z.max()-Z.min());v.append((xx,sg*(2.2+.055*e**.7*max(0,math.sin(math.pi*min(1,max(0,hz))))**.45),zz));uv.append(((xx+.7)/1.4,(zz-.3)/.7))
        for a in range(95):
            for c in range(k): F.append((a*(k+1)+c,a*(k+1)+c+1,(a+1)*(k+1)+c+1,(a+1)*(k+1)+c)[::-sg])
        me=bpy.data.meshes.new('cap');me.from_pydata(v,[],F);l=me.uv_layers.new()
        for p in me.polygons:
            for li in p.loop_indices: l.data[li].uv=uv[me.loops[li].vertex_index]
        R.append(obj(me,m,smooth=True))
    return R
def autocar(col=(.50,.022,.012),plate='UP 62',lights=1,open_=0,loc=(0,0,0),seats=1):
    """returns (parent empty, dict(wheels, steer, lampw material node, window pane)); open_=1 cuts the driver-side front glass so the pane can slide"""
    q=_cartex(plate);D={};m,t,b=newmat('car');N=t.nodes;L=t.links
    def Tx(s): i=N.new('ShaderNodeTexImage');i.image=im_(q+s,'Non-Color');sp=N.new('ShaderNodeSeparateColor');L.new(i.outputs[0],sp.inputs[0]);return sp.outputs
    def mixc(f,a,b_):
        x=N.new('ShaderNodeMix');x.data_type='RGBA';L.new(f,x.inputs['Factor'])
        for k,v in((6,a),(7,b_)): L.new(v,x.inputs[k]) if hasattr(v,'links') else setattr(x.inputs[k],'default_value',(*v,1))
        return x.outputs[2]
    def mixf(f,a,b_):
        x=N.new('ShaderNodeMix');L.new(f,x.inputs['Factor'])
        for k,v in((2,a),(3,b_)): L.new(v,x.inputs[k]) if hasattr(v,'links') else setattr(x.inputs[k],'default_value',v)
        return x.outputs[0]
    def mth(op,a,b_): x=N.new('ShaderNodeMath');x.operation=op;[L.new(v,x.inputs[i]) if hasattr(v,'links') else setattr(x.inputs[i],'default_value',v) for i,v in enumerate((a,b_))];return x.outputs[0]
    M=Tx('_m.png');Em=Tx('_e.png');c=mixc(M[0],col,(.012,.012,.014));c=mixc(M[1],c,(.75,.76,.78));c=mixc(M[2],(.004,.004,.004),c);c=mixc(Em[1],c,(.35,.006,.006));c=mixc(Em[2],c,(.72,.72,.70));L.new(c,b.inputs['Base Color']);L.new(mixf(M[1],mixf(M[0],.35,.0),1),b.inputs['Metallic']);L.new(mixf(M[1],mixf(M[0],.30,.55),.12),b.inputs['Roughness']);L.new(mixf(M[0],1,0),b.inputs['Coat Weight']);b.inputs['Coat Roughness'].default_value=.03
    L.new(mixc(Em[0],(1,.02,.01),(1,.95,.86)),b.inputs['Emission Color']);lw=N.new('ShaderNodeValue');lw.outputs[0].default_value=22*lights;lr_=N.new('ShaderNodeValue');lr_.outputs[0].default_value=2.2*lights;L.new(mth('ADD',mth('MULTIPLY',Em[0],lw.outputs[0]),mth('MULTIPLY',Em[1],lr_.outputs[0])),b.inputs['Emission Strength']);bp=N.new('ShaderNodeBump');bp.inputs['Strength'].default_value=.8;bp.inputs['Distance'].default_value=.004;L.new(M[2],bp.inputs['Height']);L.new(bp.outputs[0],b.inputs['Normal']);D['lw']=lw;D['lr']=lr_;li=N.new('ShaderNodeTexImage');li.image=im_(q+'_l.png','Non-Color');ge=N.new('ShaderNodeNewGeometry');inn=N.new('ShaderNodeBsdfDiffuse');inn.inputs[0].default_value=(.03,.03,.032,1);x1=N.new('ShaderNodeMixShader');L.new(ge.outputs['Backfacing'],x1.inputs[0]);L.new(b.outputs[0],x1.inputs[1]);L.new(inn.outputs[0],x1.inputs[2]);x2=N.new('ShaderNodeMixShader');tz=N.new('ShaderNodeBsdfTransparent');L.new(li.outputs[0],x2.inputs[0]);L.new(x1.outputs[0],x2.inputs[1]);L.new(tz.outputs[0],x2.inputs[2]);L.new(x2.outputs[0],N['Material Output'].inputs[0])
    low=_grid(_low,-2.2,2.2,230,96,'low',m);dk=plain((.008,.008,.009),.9);low.data.materials.append(dk)
    for yw in YW:
        k=cyl(.405,.405,3,dk,(0,yw,WR+.005),(0,90,0),72);md=low.modifiers.new('b','BOOLEAN');md.object=k;md.solver='EXACT';md.operation='DIFFERENCE';md.material_mode='TRANSFER';k.hide_render=True;k.hide_viewport=True;D.setdefault('cut',[]).append(k)
    for k in D['cut']: k.hide_viewport=False
    dg=bpy.context.evaluated_depsgraph_get();me=bpy.data.meshes.new_from_object(low.evaluated_get(dg));low.modifiers.clear();low.data=me;ends=_ends(q,col,lw,lr_);[bpy.data.objects.remove(k) for k in D.pop('cut')]
    mid=box(1.05,4.0,.22,dk,(0,0,.33));P=[low,mid]+ends
    # glasshouse
    m2,t,b=newmat('carg');N=t.nodes;L=t.links;G=Tx('_g.png');c=mixc(G[1],col,(.008,.008,.009));L.new(c,b.inputs['Base Color']);L.new(mixf(G[1],.35,0),b.inputs['Metallic']);b.inputs['Roughness'].default_value=.3;b.inputs['Coat Weight'].default_value=1;ge=N.new('ShaderNodeNewGeometry');L2=mixc(ge.outputs['Backfacing'],c,(.03,.03,.032));L.new(L2,b.inputs['Base Color']);tr=N.new('ShaderNodeBsdfTransparent');tr.inputs[0].default_value=(.78,.84,.83,1);gl=N.new('ShaderNodeBsdfGlossy');gl.inputs['Roughness'].default_value=.02;fr=N.new('ShaderNodeFresnel');fr.inputs[0].default_value=1.45;x=N.new('ShaderNodeMixShader');L.new(mth('MULTIPLY',fr.outputs[0],mth('SUBTRACT',1,ge.outputs['Backfacing'])),x.inputs[0]);L.new(tr.outputs[0],x.inputs[1]);L.new(gl.outputs[0],x.inputs[2]);y=N.new('ShaderNodeMixShader');L.new(G[0],y.inputs[0]);L.new(b.outputs[0],y.inputs[1]);L.new(x.outputs[0],y.inputs[2]);o_=y.outputs[0]
    if open_: 
        z=N.new('ShaderNodeMixShader');t2=N.new('ShaderNodeBsdfTransparent');uvn=N.new('ShaderNodeTexCoord');sx=N.new('ShaderNodeSeparateXYZ');L.new(uvn.outputs['Object'],sx.inputs[0]);L.new(mth('MULTIPLY',G[2],mth('GREATER_THAN',sx.outputs[0],0)),z.inputs[0]);L.new(o_,z.inputs[1]);L.new(t2.outputs[0],z.inputs[2]);o_=z.outputs[0]
    L.new(o_,N['Material Output'].inputs[0]);P.append(_grid(_top,*GY,150,60,'top',m2))
    bk=plain((.012,.012,.014),.45);gr=plain((.05,.052,.056),.6);ch=plain((.7,.71,.73),.14,1);pt=plain(col,.3,.35,1)
    for s in(-1,1):
        P+=[box(.20,.10,.13,pt,(s*.985,-.70,1.065),(6,0,s*8),bev=.048,seg=6),box(.14,.035,.03,bk,(s*.87,-.69,1.02)),box(.155,.006,.092,ch,(s*.985,-.648,1.065),(6,0,s*8),bev=.003)]
        for y in(.08,1.02): P.append(box(.022,.17,.026,pt,(s*.915,y,.88),bev=.010,seg=3))
    P+=[tube([(.05,-.985,1.0),(.40,-.94,1.045),(.62,-.90,1.06)],.008,bk),tube([(-.50,-.985,1.0),(-.15,-.955,1.045),(.10,-.945,1.05)],.008,bk)]
    if seats:
        le=fabric((.045,.043,.042),350)
        for x in(-.37,.37):
            P+=[box(.48,.13,.56,le,(x,.36,.98),(-12,0,0),bev=.055,seg=4),box(.25,.09,.17,le,(x,.44,1.33),(-8,0,0),bev=.04,seg=4)]
        P+=[box(1.25,.14,.5,le,(0,1.22,.98),(-14,0,0),bev=.05,seg=4),box(1.42,.35,.12,bk,(0,-.68,.985),bev=.05,seg=4)]
        w=empty((.37,-.36,1.03),(-66,0,0));w1=tube([(.185*math.cos(a),.185*math.sin(a),0) for a in [i*2*math.pi/36 for i in range(37)]],.015,bk);par([w1,box(.36,.03,.02,bk),box(.12,.1,.03,bk)],w);P.append(w);D['steer']=w
    if open_:  # sliding pane follows the side of the car
        me=bpy.data.meshes.new('pane');v=[];n=24;F_=[]
        yz_=[(-.80,1.045),(-.16,1.405),(.185,1.425),(.205,1.03)]
        for i in range(n+1):
            yy=-.80+1.005*i/n;zt=np.interp(yy,[-.80,-.16,.185,.205],[1.05,1.405,1.425,1.42])
            for j in range(9): zz=.80+(zt-.80)*j/8;k=(zz-.99)/(1.45-.99);v.append((float(np.interp(k,[-.4,0,.9],[.86,.825,.615])),yy,zz))
        F_=[(i*9+j,(i+1)*9+j,(i+1)*9+j+1,i*9+j+1) for i in range(n) for j in range(8)];me.from_pydata(v,[],F_);D['pane']=obj(me,thinglass(),smooth=True);P.append(D['pane'])
    W=[]
    for s in(-1,1):
        for yw in YW: w=wheel();w.location=(s*.795,yw,WR);w.rotation_euler=(0,0,0 if s>0 else math.pi);a=empty((s*.795,yw,WR),(0,0,0 if s>0 else 180));w.location=(0,0,0);w.rotation_euler=(0,0,0);w.parent=a;W.append((w,s));P.append(a)
    D['wheels']=W;D['paint']=pt;return par(P,empty(loc)),D
def roll(D,ang):  # turn all wheels, radians, forward = -y
    for w,s in D['wheels']: w.rotation_euler=(ang*s,0,0)
@once
def thinglass(tint=(.80,.86,.85),ior=1.45):
    m=bpy.data.materials.new('tg');m.use_nodes=True;t=m.node_tree;N=t.nodes;L=t.links;N.remove(N['Principled BSDF']);tr=N.new('ShaderNodeBsdfTransparent');tr.inputs[0].default_value=(*tint,1);g=N.new('ShaderNodeBsdfGlossy');g.inputs['Roughness'].default_value=.02;f=N.new('ShaderNodeFresnel');f.inputs[0].default_value=ior;ge=N.new('ShaderNodeNewGeometry');k=N.new('ShaderNodeMath');k.operation='MULTIPLY';j=N.new('ShaderNodeMath');j.operation='SUBTRACT';j.inputs[0].default_value=1;L.new(ge.outputs['Backfacing'],j.inputs[1]);L.new(f.outputs[0],k.inputs[0]);L.new(j.outputs[0],k.inputs[1]);x=N.new('ShaderNodeMixShader');L.new(k.outputs[0],x.inputs[0]);L.new(tr.outputs[0],x.inputs[1]);L.new(g.outputs[0],x.inputs[2]);L.new(x.outputs[0],N['Material Output'].inputs[0]);return m
def wheel(R=WR,w=.215):  # axle along x, outside at +x
    ti,t,b=newmat('tyre');N=t.nodes;L=t.links;b.inputs['Base Color'].default_value=(.014,.014,.015,1);b.inputs['Roughness'].default_value=.82;al=plain((.62,.63,.66),.22,1,.3);dk=plain((.02,.02,.022),.5);P=[];h=w/2;pr=[(.215,-h*.9),(.24,-h),(.30,-h*1.03),(R-.012,-h*.86),(R,-h*.66),(R,h*.66),(R-.012,h*.86),(.30,h*1.03),(.24,h),(.215,h*.9)]
    x=lathe(pr,ti,n=72);y=lathe([(.222,h*.93),(.215,h*.80),(.20,h*.55),(.195,-h*.8),(.215,-h*.95)],al,n=72);z=lathe([(0,h*.05),(.195,h*.05)],dk);P=[x,y,z,cyl(.055,.045,.03,al,(0,0,h*.62)),cyl(.15,.15,.02,plain((.25,.25,.26),.35,1),(0,0,h*.1)),box(.06,.14,.05,plain((.35,.02,.02),.4),(-.125,.05,h*.14),bev=.012)]
    for i in range(5):
        a=i*2*math.pi/5
        for q in(-.17,.17): s=box(.165,.026,.028,al,(.128*math.cos(a+q*.55),.128*math.sin(a+q*.55),h*.56),(0,-7,math.degrees(a+q*.30)),bev=.009,seg=3);P.append(s)
        P.append(cyl(.007,.007,.012,dk,(.03*math.cos(a),.03*math.sin(a),h*.78)))
    for i in range(60):
        a=i*2*math.pi/60
        for s in(-1,1): P.append(box(.010,.008,h*.62,dk,((R-.002)*math.cos(a+s*.02),(R-.002)*math.sin(a+s*.02),s*h*.36),(0,0,math.degrees(a)),bev=0))
    e=empty();par(P,e);e2=empty();e.rotation_euler=(0,rad(90),0);e.parent=e2;return e2
def merge(e):  # join all meshes below an empty into one object per call, keeps materials (faster to render and move)
    bpy.context.view_layer.update();ob=[o for o in e.children_recursive if o.type in('MESH','CURVE')];return ob

def haze(m,c,d0,d1,mx=1.0):  # fade a material into colour c with distance from the camera
    t=m.node_tree;N=t.nodes;L=t.links;o=N['Material Output'];src=o.inputs[0].links[0].from_socket;cd=N.new('ShaderNodeCameraData');r=N.new('ShaderNodeMapRange');r.inputs[1].default_value=d0;r.inputs[2].default_value=d1;r.inputs[4].default_value=mx;L.new(cd.outputs['View Distance'],r.inputs[0]);p=N.new('ShaderNodeMath');p.operation='POWER';p.inputs[1].default_value=.7;L.new(r.outputs[0],p.inputs[0]);e=N.new('ShaderNodeEmission');e.inputs[0].default_value=(*c,1);x=N.new('ShaderNodeMixShader');L.new(p.outputs[0],x.inputs[0]);L.new(src,x.inputs[1]);L.new(e.outputs[0],x.inputs[2]);L.new(x.outputs[0],o.inputs[0]);return m
def sheet(f,nx,ny,mat,smooth=True):  # f(u,v) arrays 0..1 -> x,y,z
    U,W_=np.meshgrid(np.linspace(0,1,nx),np.linspace(0,1,ny));X,Y,Z=f(U,W_);v=np.stack([X,Y,Z],-1).reshape(-1,3);i=np.arange(nx*ny).reshape(ny,nx);F=np.stack([i[:-1,:-1],i[:-1,1:],i[1:,1:],i[1:,:-1]],-1).reshape(-1,4);me=bpy.data.meshes.new('sh');me.from_pydata(v.tolist(),[],F.tolist());return obj(me,mat,smooth=smooth)
def samp(a,x,y):
    from scipy.ndimage import map_coordinates as mc
    h,w=a.shape;x=np.asarray(x,float);y=np.asarray(y,float);r=mc(a,[np.atleast_1d(y*h),np.atleast_1d(x*w)],order=1,mode='grid-wrap');return r if x.ndim else r[0]
def cloudsea(z=-40,size=900,h=26,seed=4,hz=(.80,.88,1.0),d=(120,480),n=420,lin=.22,pw=1.9):  # lin keeps the middle cells wide: without it a crease runs through the centre
    A=fbm(1024,1024,seed,beta=2.1);B=1-np.abs(fbm(1024,1024,seed+1,beta=1.7)-.5)*3.2;C=1-np.abs(fbm(1024,1024,seed+2,beta=1.4)-.5)*2.4
    m,t,b=newmat('cl');b.inputs['Base Color'].default_value=(.93,.94,.96,1);b.inputs['Roughness'].default_value=1;b.inputs['Specular IOR Level'].default_value=0;b.inputs['Emission Color'].default_value=(.62,.74,.95,1);b.inputs['Emission Strength'].default_value=.22;haze(m,hz,*d)
    def f(U,W_): r=U*2-1;q=W_*2-1;g=lambda v:np.sign(v)*(lin*np.abs(v)+(1-lin)*np.abs(v)**pw)*size;X=g(r);Y=g(q);a=samp(A,X/700,Y/700);k=np.clip((a-.33)*3.2,0,1);return X,Y,z+h*(k*(.45+.75*samp(B,X/260,Y/260))+.32*k*samp(C,X/90,Y/90))
    return sheet(f,n,n,m)
@once
def asphalt():
    m,t,b=newmat('as');N=t.nodes;L=t.links;tc=N.new('ShaderNodeTexCoord');n=N.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=.9;n.inputs['Detail'].default_value=8;L.new(tc.outputs['Object'],n.inputs[0]);r=N.new('ShaderNodeValToRGB');r.color_ramp.elements[0].position=.3;r.color_ramp.elements[1].position=.75;r.color_ramp.elements[0].color=(.028,.028,.031,1);r.color_ramp.elements[1].color=(.07,.07,.074,1);L.new(n.outputs[0],r.inputs[0]);L.new(r.outputs[0],b.inputs['Base Color']);b.inputs['Roughness'].default_value=.72;v=N.new('ShaderNodeTexVoronoi');v.inputs['Scale'].default_value=70;L.new(tc.outputs['Object'],v.inputs['Vector']);_nm(b,L,v.outputs[0],.5,.004);return m
def strip(P,x0,x1,z,mat,th=0):  # ribbon along path P [(pos,normal)], from x0 to x1 across
    v=[];F=[]
    for p,n in P: v+=[tuple(p+V((x0,0,0))+n*z),tuple(p+V((x1,0,0))+n*z)]
    for i in range(len(P)-1): a=2*i;F.append((a,a+2,a+3,a+1))
    me=bpy.data.meshes.new('st');me.from_pydata(v,[],F);o=obj(me,mat);
    if th: s=o.modifiers.new('s','SOLIDIFY');s.thickness=th
    return o
def road(path=None,s0=-90,s1=90,ds=2,w=8.4,glowy=0,rail=0,dash=(3,9),cx=2.0):
    """path(s)->(pos,normal), default straight along -y. Two lanes; the car drives in the lane centred on x=0"""
    path=path or (lambda s:(V((0,-s,0)),V((0,0,1))));S_=[s0+i*ds for i in range(int((s1-s0)/ds)+1)];Q=[path(s) for s in S_]
    wm=glow((1,.97,.9),1.4) if glowy else plain((.72,.72,.70),.6);ym=glow((1,.62,.10),1.5) if glowy else plain((.70,.42,.05),.6);P=[strip(Q,cx-w/2,cx+w/2,0,asphalt(),.30),strip(Q,cx-w/2+.28,cx-w/2+.40,.006,wm),strip(Q,cx+w/2-.40,cx+w/2-.28,.006,wm)]
    v=[];F=[];s=s0-(s0%(dash[0]+dash[1]))
    while s<s1:
        k=5
        for j in range(k): 
            for q in(s+dash[0]*j/k,s+dash[0]*(j+1)/k): p,n=path(q);v+=[tuple(p+V((cx-.07,0,0))+n*.007),tuple(p+V((cx+.07,0,0))+n*.007)]
            i=len(v)-4;F.append((i,i+1,i+3,i+2))
        s+=dash[0]+dash[1]
    me=bpy.data.meshes.new('d');me.from_pydata(v,[],F);P.append(obj(me,ym))
    if rail:
        st=plain((.42,.44,.46),.38,.9)
        for x in(cx-w/2+.06,cx+w/2-.06):
            R=[(p+n*.0,n) for p,n in Q]
            for z,h_ in((.62,.10),(.76,.10)):
                vv=[];FF=[]
                for p,n in R: vv+=[tuple(p+V((x,0,0))+n*z),tuple(p+V((x+(.03 if x<cx else -.03),0,0))+n*(z+h_/2)),tuple(p+V((x,0,0))+n*(z+h_))]
                for i in range(len(R)-1):
                    for j in(0,1): a=3*i+j;FF.append((a,a+1,a+4,a+3))
                me=bpy.data.meshes.new('r');me.from_pydata(vv,[],FF);P.append(obj(me,st))
            vv=[];FF=[];ref=[];rf=[];s=s0-(s0%4)
            while s<s1:
                p,n=path(s);tg=(path(s+.05)[0]-p).normalized()
                for a,b in((-.04,-.04),(.04,-.04),(.04,.04),(-.04,.04)): vv+=[tuple(p+V((x+a,0,0))+tg*b),tuple(p+V((x+a,0,0))+tg*b+n*.86)]
                i=len(vv)-8;FF+=[(i,i+2,i+3,i+1),(i+2,i+4,i+5,i+3),(i+4,i+6,i+7,i+5),(i+6,i,i+1,i+7),(i+1,i+3,i+5,i+7)];xx=x+(.045 if x<cx else -.045)
                for a,b in((-.03,.70),(.03,.70),(.03,.80),(-.03,.80)): ref.append(tuple(p+V((xx,0,0))+tg*a+n*b))
                i=len(ref)-4;rf.append((i,i+1,i+2,i+3));s+=4
            me=bpy.data.meshes.new('po');me.from_pydata(vv,[],FF);P.append(obj(me,st));me=bpy.data.meshes.new('re');me.from_pydata(ref,[],rf);P.append(obj(me,glow((1,.35,.05),3 if glowy else .8)))
    return par(P,empty())
def climb(R=70,y0=-40):  # road that runs flat to y0, then curls straight up
    def f(s):
        a=max(0,(s+y0)/R) if s>-y0 else 0
        if s<=-y0: return V((0,-s,0)),V((0,0,1))
        if a<math.pi/2: return V((0,y0-R*math.sin(a),R*(1-math.cos(a)))),V((0,math.sin(a),math.cos(a)))
        return V((0,y0-R,R+(s+y0-R*math.pi/2))),V((0,1,0))
    return f
def on(e,path,s):  # put a car on the path
    p,n=path(s);tg=(path(s+.1)[0]-p).normalized();m=Matrix((tg.cross(n)*-1,-tg,n)).transposed();q=m.to_quaternion();e.location=p;e.rotation_mode='QUATERNION';e.rotation_quaternion=q
def jet(loc=(0,0,0),sc=1):  # airliner, nose to -y, 38 m
    wt=plain((.80,.81,.83),.28,0,1);bl=plain((.03,.10,.26),.3,0,1);gr=plain((.42,.44,.47),.35,.4);dk=plain((.01,.012,.016),.15,0,1);P=[]
    f=lathe([(0,-19),(.35,-18.8),(.95,-17.9),(1.5,-16.6),(1.85,-15),(1.98,-13),(1.98,8),(1.8,11),(1.35,14.5),(.8,17.5),(.3,19.3),(0,19.5)],wt,n=64);f.rotation_euler=(rad(-90),0,0);f.rotation_euler=(rad(-90),0,0);me=f.data
    for v in me.vertices: v.co.z=v.co.z;v.co.y-= -.0
    P.append(f);W_=[]
    def wing(pts,th,mat): 
        n=len(pts);v=[(x,y,z+th/2) for x,y,z in pts]+[(x,y,z-th/2) for x,y,z in pts];F=[tuple(range(n)),tuple(range(2*n-1,n-1,-1))]+[(i,i+n,(i+1)%n+n,(i+1)%n) for i in range(n)];me=bpy.data.meshes.new('w');me.from_pydata(v,[],F);o=obj(me,mat);b=o.modifiers.new('b','BEVEL');b.width=th*.45;b.segments=3;return o
    for s in(-1,1):
        P+=[wing([(s*1.4,-4.5,-.9),(s*17,6.0,.9),(s*17.2,7.8,.95),(s*6.2,3.4,-.4),(s*1.4,3.2,-.9)],.36,gr),wing([(s*17,6.0,.9),(s*17.5,7.3,3.0),(s*17.5,8.2,3.0),(s*17.2,7.8,.95)],.12,bl),wing([(s*.6,13.6,.6),(s*6.4,17.6,1.1),(s*6.4,18.8,1.1),(s*.6,17.4,.6)],.2,gr)]
        n=lathe([(.0,.2),(.9,.2),(1.08,0),(1.18,.25),(1.2,1.4),(1.05,3.2),(.75,4.2),(0,4.0)],wt,n=48);n.rotation_euler=(rad(-90),0,0);n.location=(s*5.8,-3.6,-1.75);P+=[n,box(.18,2.6,1.0,gr,(s*5.8,-1.2,-.8),bev=.06)];q=cyl(.92,.92,.05,dk,(s*5.8,-3.75,-1.75),(90,0,0));P.append(q)
        for i in range(34): P.append(box(.05,.24,.36,dk,(s*1.945,-12.2+i*.62,.42),(0,s*-10,0),bev=.02))
        P.append(box(.06,1.0,.42,dk,(s*1.02,-17.35,.72),(0,-s*42,s*24),bev=.03))
    v=[(0,11.5,1.6),(0,17.2,7.4),(0,19.2,7.4),(0,18.2,1.1)];t=wing(v,.01,bl);t.modifiers.clear();a=t.modifiers.new('s','SOLIDIFY');a.thickness=.24;a.offset=0;P.append(t);e=par(P,empty(loc));e.scale=[sc]*3;return e
def station(loc=(0,0,0),sc=1):  # truss, wings of solar panels, modules
    wt=plain((.72,.72,.70),.45,.1);si=plain((.55,.56,.58),.3,.9);go=plain((.55,.36,.12),.4,.6);m,t,b=newmat('sol');N=t.nodes;L=t.links;tc=N.new('ShaderNodeTexCoord');bk=N.new('ShaderNodeTexBrick');bk.offset=0;bk.inputs['Scale'].default_value=1;bk.inputs['Brick Width'].default_value=.55;bk.inputs['Row Height'].default_value=.55;bk.inputs['Mortar Size'].default_value=.03;bk.inputs['Color1'].default_value=(.030,.030,.09,1);bk.inputs['Color2'].default_value=(.045,.035,.085,1);bk.inputs['Mortar'].default_value=(.45,.30,.12,1);L.new(tc.outputs['Object'],bk.inputs[0]);L.new(bk.outputs[0],b.inputs['Base Color']);b.inputs['Roughness'].default_value=.25;b.inputs['Coat Weight'].default_value=.5;P=[]
    for i in range(27):
        x=-52+i*4;P+=[box(4,.12,.12,si,(x,a,c),bev=0) for a in(-1.3,1.3) for c in(-1.3,1.3)]+[box(.12,2.7,.12,si,(x-2,0,c),bev=0) for c in(-1.3,1.3)]+[box(.12,.12,2.7,si,(x-2,a,0),bev=0) for a in(-1.3,1.3)]+[box(.1,.1,4.6,si,(x,a,0),(0,54*(1 if i%2 else -1),0),bev=0) for a in(-1.3,1.3)]+([box(2.4,1.6,1.6,wt,(x,0,0),bev=.2)] if i%2 else [])
    for x in(-49,-38,38,49):
        for s in(-1,1): P+=[box(4.4,.06,33,m,(x-2.5,0,s*20),bev=0),box(4.4,.06,33,m,(x+2.5,0,s*20),bev=0),box(.35,.35,35,go,(x,0,s*19.5))]
    for x in(-14,14): P+=[box(3.0,.1,18,wt,(x+q*3.3,8,-7),(20,0,0),bev=0) for q in(-1,0,1)]
    def mod(r,l,at,ax='y',mt=wt): q=lathe([(0,-l/2),(r*.6,-l/2),(r,-l/2+r*.4),(r,-l*.17),(r*1.04,-l*.16),(r*1.04,-l*.13),(r,-l*.12),(r,l*.2),(r*1.04,l*.21),(r*1.04,l*.24),(r,l*.25),(r,l/2-r*.4),(r*.6,l/2),(0,l/2)],mt,n=40);q.location=at;q.rotation_euler={'y':(rad(90),0,0),'x':(0,rad(90),0),'z':(0,0,0)}[ax];return q
    P+=[mod(2.2,9,(0,-8,-3.5)),mod(2.2,8,(0,1.5,-3.5)),mod(2.2,11,(-7,-13,-3.5),'x'),mod(2.2,11,(7,-13,-3.5),'x'),mod(2.0,13,(0,13,-3.5)),mod(1.6,12,(0,26,-3.5),mt=go),mod(1.7,7,(0,-3,-8.5),'z'),mod(1.4,7,(0,20,-8.5),'z',si)]+[box(3.6,.06,11,m,(s*8,28,-3.5),(0,90,0),bev=0) for s in(-1,1)];e=par(P,empty(loc));e.scale=[sc]*3;return e
def suncore(r=1,loc=(0,0,0),c0=(1,.20,.02),c1=(1,.72,.28),s=9,sc=9):
    m=bpy.data.materials.new('sun');m.use_nodes=True;t=m.node_tree;N=t.nodes;L=t.links;N.remove(N['Principled BSDF']);tc=N.new('ShaderNodeTexCoord');n=N.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=sc/r;n.inputs['Detail'].default_value=9;n.inputs['Roughness'].default_value=.68;n.inputs['Distortion'].default_value=.8;n.noise_dimensions='4D';L.new(tc.outputs['Object'],n.inputs['Vector']);q=N.new('ShaderNodeValToRGB');E=q.color_ramp.elements;E[0].position=.36;E[1].position=.66;E[0].color=(*c0,1);E[1].color=(*c1,1);L.new(n.outputs[0],q.inputs[0]);e=N.new('ShaderNodeEmission');L.new(q.outputs[0],e.inputs[0]);lw=N.new('ShaderNodeLayerWeight');lw.inputs[0].default_value=.35;k=N.new('ShaderNodeMapRange');k.inputs[3].default_value=s;k.inputs[4].default_value=s*.25;L.new(lw.outputs['Facing'],k.inputs[0]);L.new(k.outputs[0],e.inputs[1]);L.new(e.outputs[0],N['Material Output'].inputs[0]);o=sph(r,m,loc,128);return o,n
def halo(r,loc,to,c=(1,.55,.2),s=1.5,p=2.2):  # glow card that faces the camera at 'to'
    m=bpy.data.materials.new('ha');m.use_nodes=True;t=m.node_tree;N=t.nodes;L=t.links;N.remove(N['Principled BSDF']);tc=N.new('ShaderNodeTexCoord');g=N.new('ShaderNodeTexGradient');g.gradient_type='SPHERICAL';mp=N.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=[1/r]*3;L.new(tc.outputs['Object'],mp.inputs[0]);L.new(mp.outputs[0],g.inputs[0]);w=N.new('ShaderNodeMath');w.operation='POWER';w.inputs[1].default_value=p;L.new(g.outputs[0],w.inputs[0]);k=N.new('ShaderNodeMath');k.operation='MULTIPLY';k.inputs[1].default_value=s;L.new(w.outputs[0],k.inputs[0]);e=N.new('ShaderNodeEmission');e.inputs[0].default_value=(*c,1);L.new(k.outputs[0],e.inputs[1]);a=N.new('ShaderNodeAddShader');tr=N.new('ShaderNodeBsdfTransparent');L.new(e.outputs[0],a.inputs[0]);L.new(tr.outputs[0],a.inputs[1]);L.new(a.outputs[0],N['Material Output'].inputs[0]);me=bpy.data.meshes.new('h');me.from_pydata([(-r,-r,0),(r,-r,0),(r,r,0),(-r,r,0)],[],[(0,1,2,3)]);o=obj(me,m,loc);o.rotation_euler=(V(to)-V(loc)).to_track_quat('Z','Y').to_euler();o.visible_diffuse=o.visible_glossy=o.visible_shadow=False;return o

def sit(h,x=.13,f=-.42,z=.42,p=4):
    h.rot('root',p,0,0)
    for sd,s in(('L',1),('R',-1)): a=h.H['foot.'+sd];h.leg(sd,(s*x,f,a.z+z),foot=(0,0,s*6))

def hold(h,sd,pw,**k):  # hand to a world point (rig may be moved and turned)
    M=h.rig.rotation_euler.to_matrix().inverted();h.arm(sd,M@(V(pw)-V(h.rig.location)),**k)
def rest(h,x=.24,f=-.30,z=.62):  # hands on thighs when sitting
    for sd,s in(('L',1),('R',-1)): h.arm(sd,V((s*x,f,z))+V((0,0,.42)),pole=(s,.6,-.5),fingers=(-s*.25,-1,-.12),palm=(0,0,-1));h.curl(sd,16,8)
def shotcam(c,p,l,t,fov,foc=None,amt=.8,roll=0,seed=0): hand_cam(c,p,l,t,amt,roll,seed);c.data.angle=rad(fov);c.data.dof.focus_distance=(V(p)-V(foc if foc is not None else l)).length

def aim(cam_,look,right,up_,dist):  # a point seen from the camera this many degrees right / up of the frame centre
    d=(V(look)-V(cam_)).normalized();x=d.cross(V((0,0,1))).normalized();u=x.cross(d);return V(cam_)+(d+x*math.tan(rad(right))+u*math.tan(rad(up_))).normalized()*dist
