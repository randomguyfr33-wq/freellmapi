"""Big crowds that can jump, cheer or wait. Each kind of person is built once, frozen in a few poses, and shown thousands of times.
  C=Crowd(P, rz, kinds=8, poses=JUMP)   P = (n,3) feet positions, rz = facing in radians (0 = toward -y)
  C(pose, dz)                          every frame: pose number per person (0..len-1), height above the ground per person
  jump(t, t0)                          pose and height of one good jump that starts at t0 (arrays welcome)"""
from sets import *
from money import instances,setpts,yaw
G_AIR=9.81
LOOKS=[('guy',dict(tex={'male_casualsuit06':'tee_navy.jpg'})),('woman',{}),('friend',{}),('randy',{}),('woman',dict(age=52,skin='middleage_caucasian_female',tex={'female_casualsuit01':'wtee_white.jpg'},hair=('short04',(.42,.38,.34)))),
 ('guy',dict(tex={'male_casualsuit06':'tee_green.jpg'},height=.45,age=33,skin='middleage_caucasian_male',st=dict(style='crop',color=(.02,.012,.008),seed=5,scale=.8))),
 ('woman',dict(age=24,race={'african':1},skin='young_african_female',tex={'female_casualsuit01':'wtee_teal.jpg'},eyes='darkbrown',hair=('toigo_curled_under_bob',(.035,.022,.016)))),
 ('friend',dict(race={'asian':1},skin='young_asian_male',tex={'male_casualsuit04':'tee_white.jpg'},height=.5,muscle=.45,st=dict(style='side',color=(.010,.008,.007),seed=8)))]
def arms(h,a,f,out=.2):  # both arms toward a direction: a = up(1)..down(-1), f = forward
    for sd,s in(('L',1),('R',-1)): sh=h.fk('upperarm01.'+sd)[1];l=(h.H['wrist.'+sd]-h.H['upperarm01.'+sd]).length*.97;d=V((s*out,-f,a)).normalized();h.arm(sd,sh+d*l,pole=(s,.5,-.3),fingers=tuple(d),palm=(-s*.6,-.6,0));h.curl(sd,20,10)
def legs(h,k,z=0,back=0):  # bend the knees by k (0..1); feet stay unless z lifts them
    h.loc=V((0,.10*k,-.24*k))
    for sd,s in(('L',1),('R',-1)): a=h.H['foot.'+sd];h.leg(sd,(s*.10,a.y+back,a.z+z),foot=(35*bool(z),0,s*9))
def p_stand(h): h.stand();h.expr({'smile':.5})
def p_half(h): h.stand();legs(h,.5);h.spine(14,0,0);h.head(-8,0,0);arms(h,-1,-.45);h.expr({'smile':.6})
def p_low(h): h.stand();legs(h,1.0);h.spine(28,0,0);h.head(-18,0,0);arms(h,-.8,-.8);h.expr({'smile':.6})
def p_air(h): h.stand();legs(h,-.02,.03,.05);h.spine(-6,0,0);h.head(-8,0,0);arms(h,1,.12,.32);h.expr({'grin':1},mouth_open=.4)
def p_tuck(h): h.stand();legs(h,.0,.20,.16);h.spine(-2,0,0);h.head(-6,0,0);arms(h,.85,.25,.55);h.expr({'grin':1},mouth_open=.4)
def p_cheer(h): h.stand();h.spine(-4,3,0);h.head(-6,0,5);arms(h,1,.18,.28);h.expr({'grin':1},mouth_open=.35)
def p_wait(h): h.stand();h.spine(2,2,4);h.head(4,0,18);h.expr({'calm':1})
KID=dict(age=10,height=.5,muscle=.45,weight=.45)
KIDS=[('randy',dict(KID,outfit='male_casualsuit06',tex={'male_casualsuit06':'tee_navy.jpg'})),('woman',dict(KID,tex={'female_casualsuit01':'wtee_white.jpg'},hair=('ponytail01',(.20,.11,.06)))),('friend',dict(KID,tex={'male_casualsuit04':'tee_grey.jpg'})),('guy',dict(KID,tex={'male_casualsuit06':'tee_white.jpg'})),('woman',dict(KID,race={'african':1},skin='young_african_female',eyes='darkbrown',tex={'female_casualsuit01':'wtee_blue.jpg'},hair=('bob01',(.03,.02,.015))))]
def walkpose(i,n=6): return lambda h:(walk(h,i/n,step=.32),h.expr({'smile':.5}))
WALK=tuple(walkpose(i) for i in range(6))
JUMP=(p_stand,p_half,p_low,p_air,p_tuck)
def freeze(h,name):
    """copy the person as they are now into a collection of plain meshes"""
    h.apply();bpy.context.view_layer.update();dg=bpy.context.evaluated_depsgraph_get();c=bpy.data.collections.new(name);R=h.rig.matrix_world.inverted()
    for o in [q for q in bpy.data.objects if q.parent==h.rig]:
        if o.name.endswith(('_lash','_teeth')): continue
        e=o.evaluated_get(dg)
        if o.type=='MESH':
            me=bpy.data.meshes.new_from_object(e,depsgraph=dg)
            for p in me.polygons: p.use_smooth=True
        else: me=o.data
        n=bpy.data.objects.new(name+o.name,me);n.matrix_world=R@e.matrix_world;c.objects.link(n)
    return c
def cinst(n,col):  # like instances(), but shows a whole collection
    o=instances(np.zeros((n,3)),np.tile([1.,0,0,0],(n,1)),None);g=o.modifiers[0].node_group;N=g.nodes;L=g.links;a=[q for q in N if q.bl_idname=='GeometryNodeObjectInfo'][0];p=[q for q in N if q.bl_idname=='GeometryNodeInstanceOnPoints'][0];N.remove(a);k=N.new('GeometryNodeCollectionInfo');k.inputs['Collection'].default_value=col;L.new(k.outputs[0],p.inputs['Instance']);return o
def unlike(P,m,rn):  # a kind for everyone so that near neighbours are different people
    from scipy.spatial import cKDTree
    n=len(P);k=np.full(n,-1);_,I=cKDTree(P[:,:2]).query(P[:,:2],k=min(n,m+5));I=np.atleast_2d(I.T).T
    for i in rn.permutation(n):
        w=np.zeros(m)
        for r,j in enumerate(I[i][1:]):
            if k[j]>=0: w[k[j]]+=1/(1+r)
        k[i]=int(np.argmin(w+rn.random(m)*.05))
    return k
class Crowd:
    def __init__(s,P,rz=0,kinds=8,poses=JUMP,seed=0,looks=None,hair=6000):
        P=np.asarray(P,float);n=len(P);s.P=P;s.n=n;rn=np.random.default_rng(seed);s.Q=yaw(np.broadcast_to(np.asarray(rz,float),(n,)).copy());s.sc=rn.normal(1,.025,n).clip(.93,1.07);L=(looks or LOOKS)[:kinds];s.k=unlike(P,len(L),rn);s.I=[]
        for i,(who,kw) in enumerate(L):
            kw=dict(kw);st=dict(kw.get('st') or CAST[who].get('st') or {})
            if st: kw['st']={**st,'n':hair,'rad':.000165*(27000/hair)**.6}
            h=make(who,**kw);ix=np.nonzero(s.k==i)[0];row=[]
            for j,f in enumerate(poses): h.reset();f(h);row.append(cinst(len(ix),freeze(h,f'cr{i}_{j}_')))
            for o in [q for q in bpy.data.objects if q.parent==h.rig]+[h.rig]: o.hide_render=o.hide_viewport=True
            s.I.append((ix,row))
    def __call__(s,pose=0,dz=0,P=None):
        P=s.P if P is None else np.asarray(P,float);pose=np.broadcast_to(np.asarray(pose,int),(s.n,));dz=np.broadcast_to(np.asarray(dz,float),(s.n,))
        for ix,row in s.I:
            for j,o in enumerate(row): p=P[ix].copy();p[:,2]+=dz[ix];on=pose[ix]==j;p[~on]=(0,0,-900);setpts(o,p,s.Q[ix],np.where(on,s.sc[ix],1e-4));o.hide_render=bool(not on.any())
def jump(t,t0=0,up=.32,ready=.30):  # -> pose, height
    t=np.asarray(t,float)-t0;v=np.sqrt(2*G_AIR*np.asarray(up,float));T=2*v/G_AIR;a=t;z=np.where((a>0)&(a<T),v*a-G_AIR*a*a/2,0);p=np.zeros(np.shape(t),int);p=np.where((t>-ready)&(t<=-.05),1,p);p=np.where((t>-ready*.72)&(t<=-.07),2,p);p=np.where((a>-.0)&(a<T),3,p);p=np.where((a>T*.28)&(a<T*.72),4,p);p=np.where((a>=T)&(a<T+.20),2,p);p=np.where((a>=T+.12)&(a<T+.30),1,p);return p,z
def packed(x0,x1,y0,y1,gap=.52,seed=0,keep=None):  # people shoulder to shoulder on the ground
    rn=np.random.default_rng(seed);X=[]
    for j,y in enumerate(np.arange(y0,y1,gap*.92)):
        for x in np.arange(x0+(j%2)*gap/2,x1,gap): X.append((x+rn.normal(0,gap*.09),y+rn.normal(0,gap*.09),0))
    X=np.array(X);return X if keep is None else X[keep(X[:,0],X[:,1])]
