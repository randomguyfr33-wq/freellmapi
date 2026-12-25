"""Big animals with skin, scales, fur and moving legs, for dino and no-humans films. Metres, nose to -y, feet on z=0.  from beasts import *
Each maker returns (empty, pose) ; pose(t,...) moves it. Bodies are smooth shapes swept along a bent spine."""
from plants import *
from plants import _nm
import land
def hide_(c1,c2,sc=9,scale=60,bump=.5,dist=.006,r=.62,belly=None,stripe=None,sheen=0,H=1.0,wet=.15):
    """skin: two-colour patches, pebbly scales, optional pale belly (z limit, colour) and dark cross stripes (per metre, colour)"""
    m,t,b=newmat('hide');N=t.nodes;L=t.links;tc=N.new('ShaderNodeTexCoord');n=N.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=sc/H;n.inputs['Detail'].default_value=8;L.new(tc.outputs['Object'],n.inputs[0]);q=N.new('ShaderNodeValToRGB');q.color_ramp.elements[0].position=.36;q.color_ramp.elements[1].position=.66;q.color_ramp.elements[0].color=(*c1,1);q.color_ramp.elements[1].color=(*c2,1);L.new(n.outputs[0],q.inputs[0]);c=q.outputs[0];at=N.new('ShaderNodeAttribute');at.attribute_name='rest'
    sx=N.new('ShaderNodeSeparateXYZ');L.new(at.outputs['Vector'],sx.inputs[0])
    def mix(f,a,col): x=N.new('ShaderNodeMix');x.data_type='RGBA';L.new(f,x.inputs['Factor']);L.new(a,x.inputs[6]);x.inputs[7].default_value=(*col,1);return x.outputs[2]
    def mth(op,a,b_,cl_=False):
        x=N.new('ShaderNodeMath');x.operation=op;x.use_clamp=cl_
        for i,v in enumerate((a,b_)): L.new(v,x.inputs[i]) if hasattr(v,'links') else setattr(x.inputs[i],'default_value',v)
        return x.outputs[0]
    if stripe: w=mth('ADD',mth('MULTIPLY',sx.outputs[1],stripe[0]*6.283),mth('MULTIPLY',n.outputs[0],5.0));s=N.new('ShaderNodeMath');s.operation='SINE';L.new(w,s.inputs[0]);f=mth('MULTIPLY',mth('SUBTRACT',s.outputs[0],.25),2.2,True);c=mix(mth('MULTIPLY',f,mth('MULTIPLY',mth('ADD',sx.outputs[2],.35),1.4,True),True),c,stripe[1])
    if belly: c=mix(mth('MULTIPLY',mth('SUBTRACT',belly[0],mth('ADD',sx.outputs[2],mth('MULTIPLY',n.outputs[0],.25))),3.0,True),c,belly[1])
    ge=N.new('ShaderNodeNewGeometry');pt=N.new('ShaderNodeMapRange');pt.inputs[1].default_value=.42;pt.inputs[2].default_value=.52;pt.inputs[3].default_value=.45;L.new(ge.outputs['Pointiness'],pt.inputs[0]);x=N.new('ShaderNodeMix');x.data_type='RGBA';x.blend_type='MULTIPLY';x.inputs['Factor'].default_value=1;L.new(c,x.inputs[6]);cb=N.new('ShaderNodeCombineColor');[L.new(pt.outputs[0],cb.inputs[i]) for i in range(3)];L.new(cb.outputs[0],x.inputs[7]);L.new(x.outputs[2],b.inputs['Base Color'])
    v=N.new('ShaderNodeTexVoronoi');v.feature='SMOOTH_F1';v.inputs['Scale'].default_value=scale/H;L.new(at.outputs['Vector'],v.inputs['Vector']);v2=N.new('ShaderNodeTexNoise');v2.inputs['Scale'].default_value=scale*.18/H;v2.inputs['Detail'].default_value=6;L.new(at.outputs['Vector'],v2.inputs[0]);h=mth('ADD',mth('MULTIPLY',v.outputs[0],-1.0),mth('MULTIPLY',v2.outputs[0],1.3));_nm(b,L,h,bump,dist*H);b.inputs['Roughness'].default_value=r;b.inputs['Specular IOR Level'].default_value=.4;b.inputs['Coat Weight'].default_value=wet;b.inputs['Coat Roughness'].default_value=.35;b.inputs['Sheen Weight'].default_value=sheen;return m
class Sweep:
    """tube along named stations: rows (y,z,half width,half height,squash) from nose to tail. Bend it by giving moved centre points."""
    def __init__(s,rows,mat,parent,m=40,n=110,dents=None):
        R=np.array([q[:4] for q in rows],float);k=np.linspace(0,1,len(R));u=np.linspace(0,1,n);d=np.concatenate([[0],np.cumsum(np.hypot(np.diff(R[:,0]),np.diff(R[:,1])))]);d/=d[-1];s.P=np.stack([PC(d,R[:,i])(u) for i in range(4)],1);sq=[q[4] if len(q)>4 else 2.0 for q in rows];s.sq=PC(d,sq)(u);s.n=n;s.m=m;a=np.linspace(0,2*np.pi,m,endpoint=False);s.a=a;F=[]
        for i in range(n-1):
            for j in range(m): F.append((i*m+j,(i+1)*m+j,(i+1)*m+(j+1)%m,i*m+(j+1)%m))
        F+=[tuple(range(m)),tuple((n-1)*m+j for j in range(m-1,-1,-1))];s.dents=dents;v=s.verts(np.zeros(n),np.zeros(n));me=bpy.data.meshes.new('body');me.from_pydata(v.tolist(),[],F);at=me.attributes.new('rest','FLOAT_VECTOR','POINT');at.data.foreach_set('vector',v.astype(np.float32).ravel());s.o=obj(me,mat,smooth=True);s.o.parent=parent;s.u=u;s.rest=v
    def verts(s,sx,sz):  # sx, sz = sideways and upward shift of every station
        c=np.stack([sx,s.P[:,0],s.P[:,1]+sz],1);t=np.gradient(c,axis=0);t/=np.linalg.norm(t,axis=1)[:,None]+1e-9;x=np.cross(t,np.array([0,0,1.]));x/=np.linalg.norm(x,axis=1)[:,None]+1e-9;z=np.cross(x,t);ca,sa=np.cos(s.a),np.sin(s.a);e=2/s.sq[:,None];X=np.sign(ca)*np.abs(ca)**e;Z=np.sign(sa)*np.abs(sa)**e;v=c[:,None]+x[:,None]*(X*s.P[:,2:3])[...,None]*-1+z[:,None]*(Z*s.P[:,3:4])[...,None]
        if s.dents: v=s.dents(v,s)
        s.C=c;return v.reshape(-1,3)
    def bend(s,sx,sz): v=s.verts(sx,sz);s.o.data.vertices.foreach_set('co',v.astype(np.float32).ravel());s.o.data.update()
    def at(s,y):  # centre at a rest-length place y
        i=int(np.argmin(np.abs(s.P[:,0]-y)));return V(s.C[i]),i
class Limb:  # leg of bones with soft muscle, joints given as points in body space each frame
    def __init__(s,radii,mat,parent,m=18,k=7,flat=1.0):
        s.k=k;s.m=m;s.r=radii;s.fl=flat;nb=len(radii)-1;s.N=nb*k+1;F=[]
        for i in range(s.N-1):
            for j in range(m): F.append((i*m+j,(i+1)*m+j,(i+1)*m+(j+1)%m,i*m+(j+1)%m))
        F+=[tuple(range(m)),tuple((s.N-1)*m+j for j in range(m-1,-1,-1))];me=bpy.data.meshes.new('leg');me.from_pydata([(0,0,0)]*(s.N*m),[],F);me.attributes.new('rest','FLOAT_VECTOR','POINT');s.o=obj(me,mat,smooth=True);s.o.parent=parent;s.first=True;q=s.o.modifiers.new('s','SUBSURF');q.levels=0;q.render_levels=1
    def set(s,J):
        J=[np.array(j,float) for j in J];P=[];nb=len(J)-1
        for i in range(nb):  # rounded joints
            for q in range(s.k): u=q/s.k;P.append(J[i]*(1-u)+J[i+1]*u)
        P.append(J[-1]);P=np.array(P);Q=P.copy()
        for _ in range(2): Q[1:-1]=(Q[:-2]+Q[1:-1]*2+Q[2:])/4
        t=np.gradient(Q,axis=0);t/=np.linalg.norm(t,axis=1)[:,None]+1e-9;x=np.cross(t,np.array([0,1.,.05]));x/=np.linalg.norm(x,axis=1)[:,None]+1e-9;y=np.cross(t,x);r=PC(np.arange(nb+1),s.r)(np.linspace(0,nb,s.N));a=np.linspace(0,2*np.pi,s.m,endpoint=False);v=(Q[:,None]+x[:,None]*(np.cos(a)*r[:,None]*s.fl)[...,None]+y[:,None]*(np.sin(a)*r[:,None])[...,None]).reshape(-1,3).astype(np.float32)
        if s.first: s.o.data.attributes['rest'].data.foreach_set('vector',v.ravel());s.first=False
        s.o.data.vertices.foreach_set('co',v.ravel());s.o.data.update()
def ik(h,f,l1,l2,fwd):  # knee point; fwd = direction the joint pokes
    h,f=V(h),V(f);d=f-h;L_=min(d.length,(l1+l2)*.998);d.normalize();p=V(fwd);p=(p-d*p.dot(d)).normalized();c=(l1*l1+L_*L_-l2*l2)/(2*l1*L_);return h+d*(l1*c)+p*(l1*math.sqrt(max(0,1-c*c))),h+d*L_
def gait(u,step,lift,duty=.62):  # foot place under a walking animal: (forward offset, height, lifted 0..1); forward = -y
    u%=1
    if u<duty: return -step+2*step*u/duty,0,0
    q=(u-duty)/(1-duty);return step-2*step*sm(q),lift*math.sin(math.pi*q),math.sin(math.pi*q)
@once
def ivory(): m,t,b=newmat('ivory');b.inputs['Base Color'].default_value=(.62,.52,.36,1);b.inputs['Roughness'].default_value=.3;b.inputs['Subsurface Weight'].default_value=.2;b.inputs['Subsurface Scale'].default_value=.01;b.inputs['Coat Weight'].default_value=.4;return m
def spike(p,d,L_,r,mat,parent,bend=(0,.35,0),n=9):  # tooth, claw or horn
    p=V(p);d=V(d).normalized();b=V(bend);P=[p+d*L_*u+b*L_*u*u*.5 for u in np.linspace(0,1,5)];return limb(P,[r,r*.88,r*.66,r*.38,r*.06],mat,parent,3)
def eyeball(r,c,p,parent,slit=1,side=1):
    m,t,b=newmat('eyeb');N=t.nodes;L=t.links;tc=N.new('ShaderNodeTexCoord');sx=N.new('ShaderNodeSeparateXYZ');L.new(tc.outputs['Object'],sx.inputs[0]);cb=N.new('ShaderNodeCombineXYZ');my=N.new('ShaderNodeMath');my.operation='MULTIPLY';my.inputs[1].default_value=2.6 if slit else 1;L.new(sx.outputs[1],my.inputs[0]);L.new(my.outputs[0],cb.inputs[1]);L.new(sx.outputs[2],cb.inputs[2]);ln=N.new('ShaderNodeVectorMath');ln.operation='LENGTH';L.new(cb.outputs[0],ln.inputs[0]);q=N.new('ShaderNodeValToRGB');E=q.color_ramp.elements;E[0].position=.30;E[0].color=(.002,.002,.002,1);E[1].position=.36;E[1].color=(*c,1);e=E.new(.85);e.color=(*[x*.35 for x in c],1);dv=N.new('ShaderNodeMath');dv.operation='DIVIDE';dv.inputs[1].default_value=r;L.new(ln.outputs['Value'],dv.inputs[0]);L.new(dv.outputs[0],q.inputs[0]);L.new(q.outputs[0],b.inputs['Base Color']);b.inputs['Roughness'].default_value=.05;b.inputs['Coat Weight'].default_value=1;o=ball(r,m,p);o.parent=parent;return o
def trex(H=1.0,c1=(.075,.055,.030),c2=(.19,.135,.07),st=(.028,.020,.013),be=(.34,.27,.17),fine=1,hero=0):
    """about 12 m long, 4 m tall at the hips when H=1. pose(t,walk 0..1 phase u,jaw 0..1,head turn deg,nod deg,sway)"""
    sk=hide_(c1,c2,2.2,16 if not hero else 26,.75,.020,.58,(2.05,be),(.62,st));hs=hide_(tuple(q*1.15 for q in c1),c2,3.2,30,.8,.012,.55,(-.02,be),(1.3,st));ls=hide_(c1,c2,2.2,20,.75,.018,.6);e=empty();iv=ivory();dk=plain((.030,.024,.02),.4,0,.4)
    rows=[(-2.25,3.62,.20,.24),(-1.95,3.55,.42,.52),(-1.45,3.28,.62,.86,2.2),(-.80,3.02,.80,1.12,2.2),(0,2.96,.90,1.20,2.2),(.75,3.02,.82,1.08,2.2),(1.35,3.10,.56,.80),(2.2,3.12,.40,.56),(3.4,3.10,.27,.38),(4.8,3.10,.155,.22),(6.1,3.16,.07,.10),(6.9,3.22,.018,.025)]
    def dents(v,s):  # backbone ridge and ribs
        n,m=v.shape[:2];up_=np.clip(np.sin(s.a),0,1)**14;v[:,:,2]+=.055*up_[None]*np.abs(np.sin(s.P[:,0]*15))[:,None]*(s.P[:,2:3]>.1);rb=np.sin(s.P[:,0]*13)[:,None]*np.clip(np.abs(np.cos(s.a))[None]-.45,0,1)*.030*((s.P[:,0]>-1.6)&(s.P[:,0]<.2))[:,None];v[:,:,0]+=np.sign(np.cos(s.a))[None]*-rb;return v
    B=Sweep(rows,sk,e,44,150,dents);HD=empty();HD.parent=e;HD.name="trexhead"
    # head in its own space: neck joint at the origin, nose to -y
    def loft(R,mat,p,m=36,n=70,fx=None): s=Sweep(R,mat,p,m,n,fx);return s
    def headfx(v,s):
        y=s.P[:,0][:,None];X=v[:,:,0];Z=v[:,:,2];brow=np.exp(-((y+.62)/.16)**2)*np.exp(-((np.abs(X)-.26)/.10)**2)*np.clip(np.sin(s.a),0,1)[None];v[:,:,2]+=.13*brow;v[:,:,0]+=np.sign(X)*.05*brow;ck=np.exp(-((y+.95)/.20)**2)*np.clip(1-np.abs(np.sin(s.a)-.15)*1.6,0,1)[None];v[:,:,0]-=np.sign(X)*.055*ck;v[:,:,2]+=.022*np.sin(y*46)*np.clip(np.sin(s.a),0,1)[None]**6*(y<-.75);return v
    up_=loft([(.12,.0,.26,.34),(-.15,.05,.36,.42),(-.45,.10,.385,.44,2.3),(-.80,.08,.31,.36,2.5),(-1.15,.03,.245,.285,2.6),(-1.45,-.02,.205,.225,2.6),(-1.66,-.06,.15,.16,2.4),(-1.74,-.09,.05,.06)],hs,HD,fx=headfx);JW=empty((0,-.10,-.20));JW.parent=HD;lo=loft([(.10,-.02,.27,.18),(-.35,-.12,.28,.185,2.5),(-.80,-.15,.225,.145,2.6),(-1.20,-.15,.185,.125,2.6),(-1.45,-.13,.13,.095,2.4),(-1.54,-.11,.04,.04)],hide_(c1,c2,3.2,30,.8,.012,.55,(.30,be)),JW)
    mo=plain((.32,.060,.050),.35,0,.7);pal=box(.40,1.15,.05,mo,(0,-.95,-.215),bev=.02);pal.parent=HD;fl=box(.36,1.05,.05,mo,(0,-.78,-.035),bev=.02);fl.parent=JW;tg=land.meta([(0,-.35,.02,.12,1,1.2,.5),(0,-.65,.035,.11,1,1.5,.5),(0,-1.0,.045,.095,1,1.4,.5),(0,-1.2,.05,.06,1,1.2,.5)],mo,.02);tg.parent=JW
    rn=np.random.default_rng(2)
    for s in(-1,1):
        for i in range(13): u=i/12;y=-.62-1.02*u;w=PC([0,.5,.85,1],[.27,.215,.155,.055])(u);L_=(.135 if i%3 else .185)*(1-.45*abs(u-.45))*rn.uniform(.75,1.15);spike((s*float(w)*.97,y,-.16-.03*u),(s*.10,.05,-1),L_,.030,iv,HD,(0,.55,0))
        for i in range(12): u=i/11;y=-.42-1.0*u;w=PC([0,.5,.85,1],[.215,.165,.115,.04])(u);spike((s*float(w),y,.015-.01*u),(s*.06,0,1),.10*rn.uniform(.75,1.15),.024,iv,JW,(0,.45,0))
        o=eyeball(.060,(.85,.42,.03),(s*.315,-.665,.235),HD);ln=land.meta([(s*.325,-.665,.300,.045,.7,1.9,.55),(s*.325,-.665,.175,.035,.7,1.7,.5)],hs,.012);ln.parent=HD;n=ball(.030,plain((.012,.008,.006),.6),(s*.105,-1.63,.035),(.6,1.4,.8));n.parent=HD
    LG=[Limb([.60,.47,.24,.17,.15],ls,e,22,8,.86) for _ in(0,1)];AR=[Limb([.14,.085,.055,.04],ls,e,12,5) for _ in(0,1)];FT=[];CL=[]
    for s in(-1,1):
        f=empty();f.parent=e;pad=land.meta([(0,-.04,.10,.17,1,1.1,.75)],ls,.02);pad.parent=f
        for a,L_ in((-26,.60),(0,.72),(26,.58)): d=V((math.sin(rad(a)),-math.cos(rad(a)),0));limb([V((0,0,.12)),d*L_*.45+V((0,0,.14)),d*L_*.85+V((0,0,.07))],[.12,.105,.075],ls,f);spike(d*L_*.80+V((0,0,.085)),d+V((0,0,-.10)),.24,.052,dk,f,(0,0,-.35))
        FT.append(f)
        for q in(-.5,.5): CL.append((s,q,spike((0,0,0),(q*.5,-.6,-1),.11,.018,dk,None,(0,.4,0))))
    st0=B.P[:,0]
    def pose(t,u=0.,w=1.,jaw=0,turn=0,nod=0,low=0,tail=1):
        bob=.055*math.cos(4*math.pi*u)*w-low;k=np.clip((st0-1.0)/5.9,0,1);nk=np.clip((-1.2-st0)/1.05,0,1);sx=tail*(.75*k**1.5*np.sin(2*math.pi*u-k*2.6+t*.6))+nk*math.sin(rad(turn))*.35;sz=bob+.10*np.sin(4*math.pi*u-k*3)*k*w+.12*np.sin(t*1.7)*k-nk*math.sin(rad(nod))*.7;B.bend(sx,sz);c,i=B.at(-2.12);HD.location=c+V((0,-.05,.02));HD.rotation_euler=(rad(nod+4),rad(2*math.sin(2*math.pi*u)),rad(turn));JW.rotation_euler=(rad(36*jaw-1),0,0)
        for i,s in enumerate((-1,1)):
            y,z,lf=gait(u+(.5 if i else 0),1.15*w,.55*w);hip=V((s*.62,.10,2.95+bob));an=V((s*.50,y+.42,.62+z+.22*lf));toe=V((s*.50,y,.10+z));kn,an2=ik(hip,an,1.35,1.42,(s*.12,-1,.1));LG[i].set([hip,kn,an2,toe+V((0,.05,.06)),toe]);FT[i].location=toe-V((0,0,.10));FT[i].rotation_euler=(rad(34*lf),0,rad(s*-6));sh=V((s*.52,-1.42,2.72+bob));el=sh+V((s*.10,.22,-.42));wr=el+V((-s*.05,-.36,-.10+.03*math.sin(t*3+i)));AR[i].set([sh,el,wr,wr+V((0,-.12,-.05))])
            for s2,q,o in CL:
                if s2==s: o.parent=e;o.location=wr+V((q*.05,-.12,-.05))
    e.scale=[H]*3;return e,pose
def sauropod(H=1.0,c1=(.10,.095,.075),c2=(.22,.20,.155),be=(.36,.33,.27)):  # long neck, about 22 m, head at 9 m
    sk=hide_(c1,c2,1.0,10,.7,.03,.7,(2.0,be),(.28,(.06,.055,.045)));e=empty();rows=[(-7.35,8.75,.05,.05),(-7.25,8.80,.20,.17),(-6.9,8.92,.30,.25,2.3),(-6.45,8.86,.27,.27),(-6.0,8.35,.24,.30),(-5.2,7.2,.30,.38),(-4.2,5.75,.42,.55),(-3.1,4.6,.68,.90),(-1.8,3.95,1.15,1.45,2.2),(0,3.75,1.45,1.75,2.2),(1.7,3.75,1.20,1.42,2.2),(3.0,3.70,.72,.92),(5,3.2,.42,.52),(7.5,2.6,.24,.28),(10,2.2,.12,.13),(13,2.05,.02,.02)]
    B=Sweep(rows,sk,e,40,170);LG=[Limb([.62,.50,.36,.36,.40],sk,e,18,6) for _ in range(4)];dk=plain((.05,.045,.04),.6);EY=[ball(.045,plain((.006,.005,.004),.05,0,1),(0,0,0)) for _ in(0,1)];[setattr(o,'parent',e) for o in EY];st0=B.P[:,0];T=[]
    for i in range(4):
        f=empty();f.parent=e;[setattr(ball(.11,dk,(q*.18,-.34+.04*abs(q),.08),(.8,1.1,.8)),'parent',f) for q in(-1,0,1)];T.append(f)
    def pose(t,u=0.,w=1.,neck=0,side=0):
        k=np.clip((st0-2.5)/10,0,1);nk=np.clip((-2.2-st0)/5,0,1);B.bend(k**1.4*1.3*np.sin(t*.8-k*2.5)+nk**1.5*side*2.5+nk*.25*np.sin(t*.9),.05*math.cos(4*math.pi*u)*w+nk**1.4*neck*2.5+.12*nk*np.sin(t*1.1));c,i=B.at(-6.95)
        for j,s in enumerate((-1,1)): EY[j].location=c+V((s*.275,0,.06))
        for i,(s,y0,ph) in enumerate(((-1,-1.75,0),(1,-1.75,.5),(-1,1.65,.72),(1,1.65,.22))): y,z,lf=gait(u+ph,.75*w,.35*w,.70);hip=V((s*.85,y0,3.35));f=V((s*.80,y0+y,.30+z));kn,an=ik(hip,f,1.62,1.62,(0,1 if i<2 else -1,0));LG[i].set([hip,kn,an.lerp(kn,.15),an,V((an.x,an.y,an.z-.30))]);T[i].location=(an.x,an.y,an.z-.30)
    e.scale=[H]*3;return e,pose
def quad(kind='wolf',fine=1):
    """furry four-legs: wolf, dog, fox, deer, boar, cat, shrew. returns (empty, pose(t,u,w,head turn,nod,sit?))"""
    K=dict(
     wolf=dict(L=1.25,h=.78,c=(.20,.165,.125),c2=(.44,.40,.34),dk=(.045,.038,.032),fl=.060,neck=(.20,.115),head=1.32,ear=.125,tail=(.44,.085),leg=.040,sn=1.0,eye=(.62,.38,.06)),
     dog=dict(L=.95,h=.58,c=(.50,.29,.11),c2=(.72,.56,.34),dk=(.10,.05,.02),fl=.050,neck=(.24,.16),head=.86,ear=.10,tail=(.36,.045),leg=.034,sn=.85,eye=(.10,.045,.015),flop=1),
     fox=dict(L=.72,h=.40,c=(.48,.17,.035),c2=(.74,.68,.58),dk=(.03,.022,.02),fl=.040,neck=(.115,.075),head=.80,ear=.100,tail=(.44,.095),leg=.019,sn=1.0,eye=(.55,.30,.05)),
     deer=dict(L=1.45,h=1.05,c=(.30,.165,.075),c2=(.62,.52,.40),dk=(.05,.03,.02),fl=.020,neck=(.40,.42),head=1.22,ear=.19,tail=(.14,.045),leg=.030,sn=1.15,eye=(.02,.012,.008),hoof=1),
     cat=dict(L=.50,h=.27,c=(.42,.23,.09),c2=(.70,.56,.40),dk=(.14,.065,.022),fl=.022,neck=(.055,.055),head=.52,ear=.055,tail=(.36,.026),leg=.018,sn=.05,eye=(.42,.55,.10),stripes=1),
     shrew=dict(L=.085,h=.035,c=(.13,.085,.055),c2=(.36,.30,.24),dk=(.05,.03,.02),fl=.008,neck=(.012,.002),head=.078,ear=.0085,tail=(.055,.0022),leg=.0036,sn=1.15,eye=(.004,.003,.003),bare=1))[kind]
    L_,h=K['L'],K['h'];S=L_/1.25;e=empty();sk=plain(tuple(q*.55 for q in K['c']),.7);r=.155*S*(1.0 if kind!='deer' else 1.12);rows=[(-.52*L_,h*1.00+K['neck'][1]*.42,.62*r,.80*r),(-.40*L_,h*.97,.86*r,1.18*r),(-.22*L_,h*.90,1.05*r,1.55*r),(0,h*.90,1.0*r,1.30*r),(.20*L_,h*.93,.88*r,1.05*r),(.38*L_,h*.95,.80*r,1.02*r),(.50*L_,h*.93,.50*r,.70*r),(.54*L_,h*.93,.10*r,.12*r)]
    if kind=='shrew': rows=[(a,b,c_*1.35,d*1.25) for a,b,c_,d in rows]
    B=Sweep(rows,sk,e,28,60);f1=furmat(K['c'],.6,.5);f2=furmat(K['c2'],.6,.3);fd=furmat(K['dk'],.6,.5);FL=K['fl'];hz=h*.90
    top=lambda P:np.clip((P[:,2]-hz)/(r*.5)+.9,0,1);bot=lambda P:1-top(P);N_=int(15000*fine)
    if K.get('stripes'): st=lambda P:np.clip(np.sin(P[:,1]/L_*42+np.sin(P[:,2]*60)*.6)*3-1.2,0,1)*top(P);fur(B.o,N_,FL,.0010*S+.0002,f1,(0,1,-.25),.82,1,lambda P:top(P)*(1-st(P)*.9),.05,e);fur(B.o,N_//2,FL,.0010*S+.0002,fd,(0,1,-.25),.82,3,st,.05,e)
    else: fur(B.o,N_,FL,.0010*S+.00025,f1,(0,1,-.25),.80,1,top,.06,e);fur(B.o,int(N_*.35),FL*1.15,.0010*S+.0002,fd,(0,1,-.2),.75,3,(lambda P:np.clip((P[:,2]-hz-.55*r)/(r*.4),0,1)*(kind in('wolf','boar'))+1e-6),.06,e) if kind=='wolf' else None
    fur(B.o,int(N_*.55),FL,.0010*S+.0002,f2,(0,1,-.4),.75,2,bot,.06,e)
    # neck and head
    k=K['head']*.155;sn=K['sn'];HD=empty();HD.parent=e;hb=[(0,.02,0,.62*k,1,1.05,.95),(0,-.55*k,-.10*k,.50*k,1,1,.88),(0,-.95*k-.15*k*sn,-.24*k,.30*k,1,1.3,.92),(0,-1.05*k-.60*k*sn,-.30*k,.215*k,1,1.5,.88),(.30*k,-.55*k,-.22*k,.26*k),(-.30*k,-.55*k,-.22*k,.26*k),(0,-.85*k-.35*k*sn,-.47*k,.17*k,1,2.2,.6)];hd=land.meta(hb,sk,.085*k);hd.parent=HD;tip=-1.05*k-.60*k*sn-.30*k
    if K.get('stripes'): sh=lambda P:np.clip(np.sin(np.abs(P[:,0])/k*17)*3-1,0,1)*(P[:,2]>.0)
    fur(hd,int(9000*fine),FL*.42,.0008*S+.0002,f1,(0,1,.12),.86,4,lambda P:np.clip((P[:,2]+.20*k)/(.12*k)+.5,0,1)*(P[:,1]>tip+.13*k),.05,HD);fur(hd,int(6000*fine),FL*.42,.0008*S+.0002,f2,(0,1,-.15),.84,5,lambda P:np.clip(.5-(P[:,2]+.20*k)/(.12*k),0,1)*(P[:,1]>tip+.12*k),.05,HD)
    if K.get('stripes'): fur(hd,int(3500*fine),FL*.42,.0010*S+.0002,fd,(0,1,.12),.86,6,sh,.04,HD)
    nz=ball((.125 if kind!='wolf' else .118)*k,plain((.012,.009,.009),.25,0,.7),(0,tip+.02*k,-.22*k),(1.05,.75,.80));nz.parent=HD
    for s in(-1,1):
        ew=1.0-1e-6 if kind=='wolf' else 1.22 if kind=='dog' else 1;o=ball(.105*k*ew if kind!='cat' else .122*k,plain(K['eye'],.05,0,1) if kind in('deer','shrew') else eyeball(.001,K['eye'],(0,0,0),HD).data.materials[0] if 0 else plain(K['eye'],.05,0,1),(s*(.300 if ew<1 else .33 if ew>1 else .315)*k,-.80*k,.075*k));o.parent=HD
        if kind not in('deer','shrew'): p=ball(.058*k*ew if kind!='cat' else .064*k,plain((.003,.003,.003),.03,0,1),(s*(.326 if ew<1 else .355 if ew>1 else .345)*k,-.80*k-.065*k*ew,.085*k),(1,1,1.0 if kind!='cat' else 1.5));p.parent=HD
        me=bpy.data.meshes.new('ear');n=8;v=[];F=[];E=K['ear']
        for i in range(n+1):
            for j in range(n+1): u=i/n;a=lr(-1.15,1.15,j/n);w=E*.36*math.sin(math.pi*min(1,.22+u*.78))**(.7 if kind in('shrew','deer') else .95);v.append((w*math.sin(a),-w*.55*math.cos(a),u*E))
        for i in range(n):
            for j in range(n): q=i*(n+1)+j;F.append((q,q+1,q+n+2,q+n+1))
        me.from_pydata(v,[],F);o=obj(me,plain(tuple(.5*(a+b) for a,b in zip(K['c'],(.30,.16,.12))),.7),(s*.36*k,-.05*k,.42*k),(150 if K.get('flop') else -12,s*(30 if K.get('flop') else 14 if kind!='deer' else 48),s*-24),True);o.parent=HD;q=o.modifiers.new('s','SOLIDIFY');q.thickness=.03*k;bpy.context.view_layer.update();fur(o,int(1100*fine),FL*.3,.0008*S+.0002,fd if kind in('fox','wolf') else f1,(0,.3,1),.85,7,lambda P:(P[:,1]>-.05*k)*1.0+.15,.04,HD)
        if K.get('flop'):  # hanging ears
            bpy.data.objects.remove(o);o=land.meta([(s*.44*k,.04*k,.22*k,.150*k,.55,1,.8),(s*.58*k,.00*k,.02*k,.165*k,.34,1.05,1.1),(s*.63*k,-.05*k,-.22*k,.165*k,.30,1.05,1.1),(s*.63*k,-.08*k,-.42*k,.115*k,.30,1,1)],sk,.030*k);o.parent=HD;fe=furmat((.27,.135,.05),.6,.4);fur(o,int(5200*fine),FL*.50,.0009*S+.0002,fe,(s*.1,.05,-1),.86,7,None,.05,HD)
        if kind in('cat','fox','shrew','wolf'):
            for i in range(6): z=-.26*k+.035*k*(i%3);limb([(s*.12*k,tip+.22*k,z),(s*(.55+.05*i)*k,tip+.10*k,z+.05*k*(i-2.5)),(s*(1.05+.06*i)*k,tip+.32*k,z+.12*k*(i-3))],[.012*k,.008*k,.002*k],plain((.55,.52,.48) if kind=='cat' else (.05,.04,.035),.4),HD,3)
    nr=K['neck'];ND=Limb([.72*r,.70*r,.52*k*1.05] if kind!='deer' else [.60*r,.44*r,.50*k],sk,e,20,6);nfur=[]
    TL=Limb([K['tail'][1]*.55,K['tail'][1]*.75,K['tail'][1]*.6,K['tail'][1]*.18] if not K.get('bare') else [K['tail'][1]]*3+[K['tail'][1]*.3],sk,e,12,6)
    R=K['leg'];LG=[Limb([2.5*R,1.7*R,.95*R,.80*R,.85*R] if i>1 else [2.1*R,1.35*R,.95*R,.80*R,.85*R],sk,e,14,6) for i in range(4)];dkm=plain((.035,.028,.024),.5);PW=[]
    for i in range(4): f=empty();f.parent=e;o=land.meta([(0,-.45*R,.55*R,.95*R,1,1.5,.75),(0,.1*R,.6*R,.8*R,1,1,.9)],dkm if K.get('hoof') else sk,.28*R);o.parent=f;PW.append(f);(fur(o,int(500*fine),FL*.25,.0008*S+.0002,f2 if kind!='fox' else fd,(0,-1,-.2),.85,8,None,.04,f) if not K.get('hoof') and kind!='shrew' else None)
    st0=B.P[:,0];hx=[];
    def pose(t,u=0.,w=1.,turn=0,nod=0,tail=0,low=0,first=[1]):
        bob=.012*L_*math.cos(4*math.pi*u)*w;a0=V((0,-.50*L_,h*1.02+bob+K['neck'][1]*.30));a1=V((math.sin(rad(turn))*.25*nr[0],-.50*L_-nr[0]*.95*math.cos(rad(nod*.5)),h*1.0+nr[1]*1.35+bob-low*h));ND.set([a0+V((0,.10*L_,-.06*S)),a0.lerp(a1,.5)+V((0,0,.01*S)),a1+V((0,.02,-.01))]);HD.location=a1;HD.rotation_euler=(rad(nod),0,rad(turn));tb=V((0,.52*L_,h*.97+bob));tl=K['tail'][0];ww=.35*math.sin(t*(9 if tail else 2.2));TL.set([tb,tb+V((ww*.12*tl,.30*tl,(-.10+.45*tail)*tl)),tb+V((ww*.35*tl,.58*tl,(-.38+1.15*tail)*tl)),tb+V((ww*.7*tl,.80*tl,(-.72+1.75*tail)*tl))])
        for i,(s,y0,ph) in enumerate(((-1,-.34,0),(1,-.34,.5),(-1,.36,.25+.5),(1,.36,.25))):
            y,z,lf=gait(u+ph,.17*L_*w,.09*L_*w,.62);b=i>1;hip=V((s*.60*r,y0*L_,h*.86+bob));f=V((s*.50*r,(y0+(.03 if b else .0))*L_+y,.02*L_+z));
            if b: hk=f+V((0,.115*L_+.03*L_*lf,h*.30+.02*L_*lf));kn,hk=ik(hip,hk,h*.36,h*.36,(0,-1,0));LG[i].set([hip,kn,hk,f+V((0,.01*L_,.05*h)),f+V((0,0,.02*h))])
            else: wr=f+V((0,.012*L_+.05*L_*lf,h*.22));el,wr=ik(hip,wr,h*.34,h*.36,(0,1,0));LG[i].set([hip,el,wr,f+V((0,.01*L_,.05*h)),f+V((0,0,.02*h))])
            PW[i].location=f-V((0,0,.02*L_*.6));PW[i].rotation_euler=(rad(-40*lf),0,0)
        if first[0]:  # grow the fur of the moving parts once, in the first pose
            first[0]=0;cb=dict(leg=(0,.15,-1))
            for i,g in enumerate(LG): hx.append((g,fur(g.o,int(2600*fine),FL*.42,.0009*S+.0002,f1 if kind not in('fox','deer') else (fd if kind=='fox' else f1),(0,.15,-1),.85,10+i,None,.04,e)))
            hx.append((ND,fur(ND.o,int(6000*fine),FL*1.05,.0010*S+.0002,f1,(0,1,-.5),.72,20,lambda P:np.clip((P[:,2]-(h*.98))/(.10*S)+.6,.0,1),.06,e)));hx.append((ND,fur(ND.o,int(3500*fine),FL*1.05,.0010*S+.0002,f2 if kind!='deer' else f1,(0,1,-.8),.70,21,lambda P:1-np.clip((P[:,2]-(h*.98))/(.10*S)+.6,0,1)+1e-6,.06,e)))
            if not K.get('bare'): hx.append((TL,fur(TL.o,int(5200*fine),FL*(1.5 if kind in('wolf','fox') else .9),.0010*S+.0002,f1,(0,.6,-.8),.60,22,None,.06,e)))
            bound.extend([(g,q,_bind(g.o,q)) for g,q in hx if q])
        else:
            for g,q,bd in bound: _follow(g.o,q,bd)
        bound0()
    bound=[]
    def bound0(): pass
    return e,pose
def _co(o): v=np.empty(len(o.data.vertices)*3,np.float32);o.data.vertices.foreach_get('co',v);return v.reshape(-1,3)
def _fr(o):  # a small frame at every vertex, from its normal and one neighbour ring direction
    v=_co(o);m=None;n=np.empty(len(v)*3,np.float32);o.data.update();o.data.vertices.foreach_get('normal',n);n=n.reshape(-1,3);k=getattr(_fr,'m',{}).get(o.name) or _fr.m.setdefault(o.name,_ring(o));t=v[(np.arange(len(v))+k)%len(v)]-v[(np.arange(len(v))-k)%len(v)];t[-k:]=v[-k:]-v[-2*k:-k];t[:k]=v[k:2*k]-v[:k];t-=n*(t*n).sum(1)[:,None];t/=np.linalg.norm(t,axis=1)[:,None]+1e-9;return v,np.stack([t,np.cross(n,t),n],2)
_fr.m={}
def _ring(o): return len(o.data.polygons[-1].vertices)
def _bind(o,q):  # hair roots remember the nearest skin vertex
    v,M=_fr(o);p=np.empty(len(q.data.attributes['position'].data)*3,np.float32);q.data.attributes['position'].data.foreach_get('vector',p);p=p.reshape(-1,3);n=len(q.data.curves);k=len(p)//n;r=p[::k];kd=KDTree(len(v));[kd.insert(c,i) for i,c in enumerate(v)];kd.balance();ix=np.repeat([kd.find(c)[1] for c in r],k);return ix,np.einsum('nji,nj->ni',M[ix],p-v[ix])
def _follow(o,q,bd): v,M=_fr(o);ix,l=bd;p=v[ix]+np.einsum('nij,nj->ni',M[ix],l);q.data.attributes['position'].data.foreach_set('vector',p.astype(np.float32).ravel());q.data.update_tag()
