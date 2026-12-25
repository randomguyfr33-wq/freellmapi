from people import *
from mathutils import Quaternion,Vector,Matrix,Euler
from mathutils.bvhtree import BVHTree
from mathutils.kdtree import KDTree
V=lambda *a:Vector(a[0] if len(a)==1 else a)
def basis(d,p):
    d=V(d).normalized();p=V(p);p=(p-d*p.dot(d));p=p.normalized() if p.length>1e-5 else d.orthogonal().normalized();return Matrix((d,p,d.cross(p))).transposed()
class Rig(Human):
    # rotations are degrees about the person's own axes: x = nod forward(+), y = lean to their left(+), z = turn to their left(+)
    def __init__(s,n,c):
        super().__init__(n,c);s.par={b['name']:b['parent'] for b in pack('base.pack')[0]['bones']};bs=s.rig.data.bones;s.B={b.name:b.matrix_local.to_quaternion() for b in bs};s.H={b.name:b.head_local.copy() for b in bs};s.T={b.name:b.tail_local.copy() for b in bs}
        o=[];
        def add(x):
            if x in o: return
            if s.par[x]: add(s.par[x])
            o.append(x)
        for x in s.par: add(x)
        s.order=o
        for b in s.rig.pose.bones: b.rotation_mode='QUATERNION'
        s.reset();s.eyeh=(s.H['eye.L']+s.H['eye.R'])/2;s.hgt=float(yz(s.p[:13380])[:,2].max())
    def reset(s): s.R={};s.G={};s.loc=V(0,0,0)
    def fk(s,b):  # global rotation and head of bone
        p=s.par[b]
        if not p: return s.R.get(b,Quaternion()),s.H[b]+s.loc
        q,h=s.fk(p);return q@s.R.get(b,Quaternion()),h+q@(s.H[b]-s.H[p])
    def rot(s,b,x=0,y=0,z=0): s.R[b]=Euler((math.radians(x),math.radians(y),math.radians(z)),'XYZ').to_quaternion()
    def setg(s,b,g): s.R[b]=s.fk(s.par[b])[0].inverted()@g
    def aim(s,b,end,d,pole,rpole):
        s.setg(b,(basis(d,pole)@basis(s.H[end]-s.H[b],rpole).inverted()).to_quaternion())
    def limb(s,a,m,e,tgt,pole,rp):
        h=s.fk(a)[1];l1=(s.H[m]-s.H[a]).length;l2=(s.H[e]-s.H[m]).length;d=V(tgt)-h;L=max(abs(l1-l2)+.01,min(d.length,(l1+l2)*.9985));d.normalize();p=V(pole);p=(p-d*p.dot(d)).normalized();c=(l1*l1+L*L-l2*l2)/(2*l1*L);k=h+d*(c*l1)+p*(l1*math.sqrt(max(0,1-c*c)));t=h+d*L
        s.aim(a,m,k-h,p,rp);s.aim(m,e,t-k,p,rp);return t-k,p
    def arm(s,sd,tgt,pole=None,fingers=None,palm=None):
        x=1 if sd=='L' else -1;pole=V(pole or (x*.5,.8,-.4));fd,p=s.limb(f'upperarm01.{sd}',f'lowerarm01.{sd}',f'wrist.{sd}',tgt,pole,(0,1,0))
        if fingers or palm:
            f=V(fingers) if fingers else fd;n=V(palm or (0,0,-1));r0=s.H[f'finger3-1.{sd}']-s.H[f'wrist.{sd}'];g=(basis(f,n)@basis(r0,(0,-.25,-1)).inverted()).to_quaternion();G=s.fk(f'lowerarm01.{sd}')[0]
            # share the wrist twist with the forearm
            dq=G.inverted()@g;ax=(s.H[f'wrist.{sd}']-s.H[f'lowerarm01.{sd}']).normalized();pr=V((dq.x,dq.y,dq.z)).dot(ax);tw=Quaternion((dq.w,*(ax*pr)));tw.normalize();s.R[f'lowerarm02.{sd}']=Quaternion().slerp(tw,.6);s.setg(f'wrist.{sd}',g)
    def leg(s,sd,ank,pole=(0,-1,0),foot=None):
        s.limb(f'upperleg01.{sd}',f'lowerleg01.{sd}',f'foot.{sd}',ank,pole,(0,-1,0));
        if foot is not None: s.setg(f'foot.{sd}',Euler([math.radians(q) for q in foot]).to_quaternion())
    def curl(s,sd,a=20,th=15,spread=0,each=None):
        x=1 if sd=='L' else -1
        for f in range(2,6):
            w=(each[f-2] if each else a)
            for j in range(1,4):
                b=f'finger{f}-{j}.{sd}';d=(s.T[b]-s.H[b]).normalized();ax=d.cross(V(0,-.15,-1)).normalized();q=Quaternion(ax,math.radians(w*(1,1.15,.8)[j-1]));
                if j==1: q=Quaternion((0,0,1),math.radians(spread*x*(f-3.4)))@q
                s.R[b]=q
        for j in(2,3): b=f'finger1-{j}.{sd}';d=(s.T[b]-s.H[b]).normalized();s.R[b]=Quaternion(d.cross(V(x*.2,-.5,-.7)).normalized(),math.radians(-th if 0 else th))
    def look(s,x=0,z=0):
        for q in 'LR': s.rot('eye.'+q,x,0,z)
        s._lx=x
    def spine(s,x=0,y=0,z=0):
        for b in('spine05','spine04','spine03','spine02','spine01'): s.rot(b,x/5,y/5,z/5)
    def head(s,x=0,y=0,z=0):
        s.rot('neck01',x*.2,y*.2,z*.2);s.rot('neck02',x*.15,y*.15,z*.2);s.rot('neck03',x*.15,y*.15,z*.1);s.rot('head',x*.5,y*.5,z*.5)
    def apply(s,frame=None):
        for b in s.order:
            q=s.R.get(b);pb=s.rig.pose.bones[b];B=s.B[b];pb.rotation_quaternion=(B.inverted()@q@B) if q else Quaternion()
            if frame is not None: pb.keyframe_insert('rotation_quaternion',frame=frame)
        pb=s.rig.pose.bones['root'];pb.location=s.B['root'].inverted()@s.loc
        if frame is not None: pb.keyframe_insert('location',frame=frame)
    def stand(s,out=.075,bend=0,fwd=-.03):
        for sd,x in(('L',1),('R',-1)):
            q,h=s.fk('upperarm01.'+sd);l=(s.H['wrist.'+sd]-s.H['upperarm01.'+sd]).length;s.arm(sd,h+V(x*out,fwd,-l*.985),fingers=(x*.03,-.12,-1),palm=(-x,.15,0));s.curl(sd,17,10)
            h=s.H['foot.'+sd];s.leg(sd,(x*.095,h.y,h.z),foot=(0,0,x*9))
    # expressions: mixes of MakeHuman face units
    EX=dict(body={},calm={'mouth-corner-puller':.12},smile={'mouth-corner-puller':.75,'mouth-parling':.25,'eye-slit':.35,'eyebrows-up':.15},grin={'mouth-corner-puller':1,'mouth-parling':.75,'mouth-upward-retraction':.3,'eye-slit':.5,'eyebrows-up':.2},shock={'mouth-open':.55,'eye-opened-up':.9,'eyebrows-up':.9,'eyebrows-inner-up':.4},worry={'mouth-depression':.5,'eyebrows-inner-up':.95,'eye-opened-up':.2,'mouth-compression':.25},sad={'mouth-depression':.9,'eyebrows-inner-up':1,'eye-slit':.35},angry={'eyebrows-down':1,'eye-slit':.35,'mouth-compression':.6,'nose-compression':.4},tired={'eye-closure':.42,'eyebrows-inner-up':.35,'eyebrows-down':.15,'mouth-parling':.15,'mouth-depression':.25},yawn={'mouth-open':1.05,'eye-closure':.85,'eyebrows-inner-up':.5,'eyebrows-up':.3,'nose-compression':.3},sleep={'eye-closure':1,'mouth-parling':.12},talk={'mouth-open':.28,'mouth-parling':.3,'mouth-corner-puller':.2},confused={'eyebrows-left-up':.8,'eyebrows-right-down':.6,'mouth-retraction':.4,'eye-slit':.2})
    def expr(s,mix,frame=None,**x):
        o={}
        for k,w in mix.items():
            for u,v in s.EX[k].items(): o[u]=o.get(u,0)+v*w
        for k,v in x.items(): k=k.replace('_','-');o[k]=o.get(k,0)+v
        f={}
        for u in UN:
            b=u.replace('left-','').replace('right-','');f[u]=o.get(u,0)+(o.get(b,0) if b!=u else 0)
            if 'closure' in u: f[u]=max(0,min(1,f[u]+max(0,getattr(s,'_lx',0))*.012))
        for K in s.keys:
            for u in UN:
                if u in K.key_blocks:
                    K.key_blocks[u].value=f[u]
                    if frame is not None: K.key_blocks[u].keyframe_insert('value',frame=frame)
# ---- strand hair: grown on the scalp, follows a comb direction, hugs the skull ----
def hairmat(n,c,rough=.38):
    m,t,b=newmat(n);N=t.nodes;L=t.links;i=N.new('ShaderNodeHairInfo');r=N.new('ShaderNodeValToRGB');e=r.color_ramp.elements;e[0].color=(*[x*.55 for x in c],1);e[1].color=(*[min(1,x*1.35) for x in c],1);L.new(i.outputs['Random'],r.inputs[0]);L.new(r.outputs[0],b.inputs['Base Color']);b.inputs['Roughness'].default_value=.42;b.inputs['Specular IOR Level'].default_value=.45;b.inputs['Anisotropic'].default_value=.5;return m
LINE=[(0,.066),(25,.069),(42,.064),(55,.045),(66,.018),(76,-.004),(84,.012),(92,.040),(108,.028),(120,-.012),(140,-.045),(180,-.058)]
def strands(h,style='side',color=(.09,.04,.018),n=27000,line=LINE,seed=1,scale=1.0,rad=.000165,lift=1.0,stub=0):
    rn=np.random.default_rng(seed);v=yz(h.p)[:13380];A=pack('base.pack')[1];F=A['faceVerts'].reshape(-1,4).astype(int);F=F[(F<13380).all(1)];E=np.array(h.eyeh);C=np.array([0,E[1]+.098,E[2]+.03]);k=(h.hgt-E[2])/.125
    hw=h.W[:13380,h.bn.index('head')];F=F[(v[F].mean(1)[:,2]>E[2]-.11)];bv=BVHTree.FromPolygons(v.tolist(),F.tolist());P=v[F];ce=P.mean(1);nn=np.cross(P[:,2]-P[:,0],P[:,3]-P[:,1]);ar=np.linalg.norm(nn,axis=1)/2;nn/=np.maximum(ar[:,None]*2,1e-9);r=ce-C;az=np.degrees(np.arctan2(np.abs(r[:,0]),-r[:,1]));lim=np.interp(az,*zip(*line))*k
    ell=np.sqrt((r[:,0]/.077)**2+(r[:,1]/.10)**2+(r[:,2]/.10)**2);ear=(az>70)&(az<125)&(ce[:,2]<E[2]+.045)&(np.abs(ce[:,0])>.0755*k);dl=(ce[:,2]-E[2]-lim);ok=(dl>-.004)&~ear&((nn*r).sum(1)>0);ix=np.nonzero(ok)[0];ar=ar*np.clip((dl+.004)/.014,.12,1)
    f=rn.choice(ix,n,p=ar[ix]/ar[ix].sum());a,b=rn.random(n),rn.random(n);q=P[f];root=(q[:,0]*(1-a)[:,None]+q[:,1]*a[:,None])*(1-b)[:,None]+(q[:,3]*(1-a)[:,None]+q[:,2]*a[:,None])*b[:,None]
    N=9;pts=np.zeros((n,N,3));part=.034
    # clumps
    nc=n//26;cr=root[:nc];kd=KDTree(nc);[kd.insert(c,i) for i,c in enumerate(cr)];kd.balance();cl=np.array([kd.find(p)[1] for p in root]);cs=rn.normal(0,1,(nc,4))
    pj=.030+rn.normal(0,.011,n)
    def comb(p,j):
        part=pj[j];x,y,z=p[0],p[1]-C[1],p[2]-E[2];az=abs(math.degrees(math.atan2(abs(x),-y)));fq=min(1,max(0,(66-az)/22));up=max(fq,min(1,max(0,(z-.045)/.045)));fr=min(1,max(0,-y/.09));pd=min(1,abs(x-part)/.035)
        if style=='side': s=-1 if x<part else 1;d=(np.array([-.85 if x<part else .8,.75-.1*fr,.25*fr])*up+np.array([0,.45,-.9])*(1-up));L=(.030+.045*up+.012*fr*up)*(1 if x<part else .72);H=.004+(.016*(1.05 if x<part else .8)+.006*fr)*up*(.80+.20*pd)
        elif style=='crop': d=np.array([.25*np.sign(-x),-.7,-.1])*up+np.array([0,.1,-1])*(1-up);L=.012+.020*up;H=.003+.011*up
        elif style=='back': d=np.array([x*2.5,1.0,.02])*up+np.array([0,.65,-.75])*(1-up);L=.032+.05*up;H=.005+.013*up+.005*fr*up
        elif style=='fringe': d=np.array([.35*(1 if x>part else -1),-.75 if y<.02 else .5,-.25])*up+np.array([0,.12,-1])*(1-up);L=.040+.035*up;H=.007+.013*up
        elif style=='bun': g=np.array([0,.115+C[1],E[2]+.085])-p;d=g;L=max(.02,np.linalg.norm(g)-.012);H=.004+.007*up
        elif style=='bob': d=np.array([.9*np.sign(x-.012),.25-.5*fr,-.3])*up+np.array([0,-.05,-1])*(1-up);L=.15+.09*up;H=.012+.010*up
        return d,L*scale,H*lift
    for i in range(n):
        p=root[i];c=cs[cl[i]];d0,L,H=comb(p,i);L*=max(.3,1+.16*c[0]+.10*rn.normal());ly=rn.random();H=H*(.35+.75*ly)*(1+.16*c[1]);st=L/(N-1);tw=c[2]*.16+rn.normal()*.05;cur=p.copy();s0=0;pts[i,0]=p-0;last=None
        for j in range(1,N):
            loc,no,_,_=bv.find_nearest(cur);loc=np.array(loc);no=np.array(no);d,_,_=comb(loc,i);d=d-no*d.dot(no);d/=max(np.linalg.norm(d),1e-6);d=d*math.cos(tw)+np.cross(no,d)*math.sin(tw);
            if last is not None: d=last*.45+d*.55;d/=max(np.linalg.norm(d),1e-6)
            last=d;hh=H*(1-math.exp(-(j*st)/.009))*(1-.30*(j/(N-1))**2)
            if style=='bob' and loc[2]<E[2]+.02: 
                cur=pts[i,j-1]+np.array([np.sign(p[0])*(.02 if cur[2]>E[2]-.04 else -.10),-.02,-1])*st*(1+.0*ly);pts[i,j]=cur;continue
            cur=loc+d*st+no*hh;pts[i,j]=cur
        # wisps
        w=np.linspace(0,1,N)[:,None]**1.5;pts[i]+=w*(rn.normal(0,.0022,3)+np.array([c[2],c[3],c[0]])*.0016)
    for i in range(n):  # pull tips toward their clump
        q=pts[cl[i]]+(root[i]-root[cl[i]]);w=(np.linspace(0,1,N)[:,None]**1.3)*.55;pts[i]=pts[i]*(1-w)+(pts[cl[i]]+(root[i]-root[cl[i]])*(1-w*.7))*w
    cu=bpy.data.hair_curves.new(h.name+'_strands');cu.add_curves([N]*n);cu.attributes['position'].data.foreach_set('vector',pts.reshape(-1,3).astype(np.float32).ravel())
    ra=cu.attributes.get('radius') or cu.attributes.new('radius','FLOAT','POINT');ra.data.foreach_set('value',np.tile(np.linspace(1,.25,N)**.8*rad,n).astype(np.float32));cu.materials.append(hairmat(h.name+'_hairm',color))
    o=bpy.data.objects.new(h.name+'_strands',cu);bpy.context.scene.collection.objects.link(o);o.parent=h.rig;o.parent_type='BONE';o.parent_bone='head';b=h.rig.data.bones['head'];o.matrix_parent_inverse=(b.matrix_local@Matrix.Translation((0,b.length,0))).inverted();h.strands=o
    if style=='bun':
        pass
    return o
