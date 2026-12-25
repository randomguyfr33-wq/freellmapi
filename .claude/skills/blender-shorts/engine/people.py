# MakeHuman CC0 people for Blender: macro shape + detail shapes, skeleton, skin weights, expressions, clothes, hair
import bpy,gzip,json,struct,numpy as np,os,math
from mathutils import Matrix,Vector
A0=os.environ.get('SHORTS',os.path.expanduser('~/shorts'))+'/data/package/assets/';TX=A0+'textures/'
_c={}
def pack(f):
    if f in _c: return _c[f]
    b=gzip.decompress(open(A0+f,'rb').read());n=struct.unpack('<I',b[4:8])[0];j=json.loads(b[8:8+n]);o=8+n;A={}
    for a in j['arrays']: A[a['name']]=np.frombuffer(b[o+a['offset']:],getattr(np,a['type'].replace('Array','').lower()),a['length'])
    _c[f]=(j['meta'],A);return _c[f]
CAT=json.load(open(A0+'catalog.json'))
def target(k):
    m,T=pack('targets.pack');s,n,q=m['targets'][k];ix=np.cumsum(T['idx'][s:s+n].astype(np.int64))
    d=np.stack([np.cumsum((T[a+'lo'][s:s+n].astype(np.int64)|(T[a+'hi'][s:s+n].astype(np.int64)<<8))).astype(np.uint16).astype(np.int16) for a in 'xyz'],1)*q
    return ix,d
def tri(v,a,b,c): return [(n,w) for n,w in((a,max(0,1-2*v)),(b,1-abs(2*v-1)),(c,max(0,2*v-1))) if w>1e-5]
def shape(c):
    p=pack('base.pack')[1]['positions'].reshape(-1,3).astype(float).copy()
    def ad(k,w):
        if abs(w)>1e-5 and k in pack('targets.pack')[0]['targets']: i,d=target(k);p[i]+=d*w
    g=c.get('male',1);age=c.get('age',30);ag=[('young',1)] if age==25 else ([('young',1-(age-25)/65),('old',(age-25)/65)] if age>25 else ([('child',1-(age-10)/15),('young',(age-10)/15)] if age>10 else [('baby',1-(age-1)/9),('child',(age-1)/9)]))
    r=c.get('race',{'caucasian':1});ms=tri(c.get('muscle',.5),'minmuscle','averagemuscle','maxmuscle');wt=tri(c.get('weight',.5),'minweight','averageweight','maxweight');h=c.get('height',.5)*2-1;pr=c.get('prop',.75)*2-1
    for s,sw in(('male',g),('female',1-g)):
        if sw<1e-5: continue
        for a,aw in ag:
            for q,qw in r.items(): ad(f'macrodetails/{q}-{s}-{a}',qw*sw*aw)
            for m,mw in ms:
                for w,ww in wt:
                    k=sw*aw*mw*ww;ad(f'macrodetails/universal-{s}-{a}-{m}-{w}',k);ad(f"macrodetails/height/{s}-{a}-{m}-{w}-{'min' if h<0 else 'max'}height",k*abs(h));ad(f"macrodetails/proportions/{s}-{a}-{m}-{w}-{'uncommon' if pr<0 else 'ideal'}proportions",k*abs(pr))
                    if s=='female':
                        for cu,cw in tri(c.get('bust',.45),'mincup','averagecup','maxcup'):
                            for fi,fw in tri(.6,'minfirmness','averagefirmness','maxfirmness'): ad(f'breast/{s}-{a}-{m}-{w}-{cu}-{fi}',k*cw*fw)
    for k,w in c.get('d',{}).items():
        for q in ([k.replace('*','l'),k.replace('*','r')] if '*' in k else [k]): ad(q,w)
    return p
def fit(m,A,p):
    r=A['refs'].reshape(-1,3);w=A['weights'].reshape(-1,3);o=A['offsets'].reshape(-1,3);s=[abs(p[q[0]][i]-p[q[1]][i])/q[2] if q else .1 for i,q in enumerate(m["scale"])]
    return (p[r]*w[...,None]).sum(1)+o*np.array(s)
yz=lambda p:np.stack([p[:,0],-p[:,2],p[:,1]],1)*.1
MY=os.environ.get('SHORTS',os.path.expanduser('~/shorts'))+'/tex/'
def img(f,col='sRGB'):
    im=bpy.data.images.load((MY if os.path.exists(MY+f) else TX)+f,check_existing=True);im.colorspace_settings.name=col;return im
def newmat(n):
    m=bpy.data.materials.new(n);m.use_nodes=True;t=m.node_tree;return m,t,t.nodes['Principled BSDF']
def texmat(n,d,kind,tint=None,rough=None):
    m,t,b=newmat(n);N=t.nodes;L=t.links;a=N.new('ShaderNodeTexImage');dy=tint and d.get('dye');a.image=img(dy or d.get('diffuse'));c=a.outputs['Color']
    if tint:
        x=N.new('ShaderNodeMix');x.data_type='RGBA';x.blend_type='MULTIPLY';x.inputs['Factor'].default_value=1;L.new(c,x.inputs[6]);x.inputs[7].default_value=(*tint,1);c=x.outputs[2]
    if kind=='skin':
        h=N.new('ShaderNodeHueSaturation');h.inputs['Saturation'].default_value=1.12;h.inputs['Value'].default_value=.78;L.new(c,h.inputs['Color']);c=h.outputs['Color']
        b.inputs['Subsurface Weight'].default_value=.12;b.inputs['Subsurface Radius'].default_value=(1,.35,.2);b.inputs['Subsurface Scale'].default_value=.012;b.inputs['Specular IOR Level'].default_value=.42
        # pores and uneven shine, fixed to the skin's own map so they move with the face
        tc=N.new('ShaderNodeTexCoord');vo=N.new('ShaderNodeTexVoronoi');vo.voronoi_dimensions='2D';vo.feature='SMOOTH_F1';vo.inputs['Scale'].default_value=620;vo.inputs['Smoothness'].default_value=.6;nz=N.new('ShaderNodeTexNoise');nz.noise_dimensions='2D';nz.inputs['Scale'].default_value=95;nz.inputs['Detail'].default_value=5;nz.inputs['Roughness'].default_value=.62
        for q in(vo,nz): L.new(tc.outputs['UV'],q.inputs['Vector'])
        ad=N.new('ShaderNodeMath');ad.operation='MULTIPLY_ADD';ad.inputs[1].default_value=.55;L.new(vo.outputs[0],ad.inputs[0]);L.new(nz.outputs[0],ad.inputs[2]);bp=N.new('ShaderNodeBump');bp.inputs['Strength'].default_value=.15;bp.inputs['Distance'].default_value=.0010;L.new(ad.outputs[0],bp.inputs['Height']);L.new(bp.outputs[0],b.inputs['Normal'])
        ro=N.new('ShaderNodeMath');ro.operation='MULTIPLY_ADD';ro.inputs[1].default_value=.34;ro.inputs[2].default_value=.31;L.new(nz.outputs[0],ro.inputs[0]);L.new(ro.outputs[0],b.inputs['Roughness'])
    else: b.inputs['Roughness'].default_value=rough or d.get('roughness',.8)
    L.new(c,b.inputs['Base Color'])
    if kind=='teeth':  # clean ivory enamel instead of the painted dark sides; the gums keep their colour
        h=N.new('ShaderNodeSeparateColor');h.mode='HSV';L.new(c,h.inputs[0]);f=N.new('ShaderNodeMapRange');f.inputs[1].default_value=.18;f.inputs[2].default_value=.42;L.new(h.outputs[1],f.inputs[0]);v=N.new('ShaderNodeMapRange');v.inputs[1].default_value=.15;v.inputs[2].default_value=.75;v.inputs[3].default_value=.66;v.inputs[4].default_value=.95;L.new(h.outputs[2],v.inputs[0])
        w=N.new('ShaderNodeVectorMath');w.operation='SCALE';w.inputs[0].default_value=(.80,.745,.65);L.new(v.outputs[0],w.inputs[3]);x=N.new('ShaderNodeMix');x.data_type='RGBA';L.new(f.outputs[0],x.inputs[0]);L.new(w.outputs[0],x.inputs[6]);L.new(c,x.inputs[7]);L.new(x.outputs[2],b.inputs['Base Color'])
    if d.get('alpha') in('mask','blend') or kind in('hair','eye'): L.new(a.outputs['Alpha'],b.inputs['Alpha'])
    if kind=='eye': b.inputs['Roughness'].default_value=.12;b.inputs['Coat Weight'].default_value=1;b.inputs['Coat Roughness'].default_value=.02
    if d.get('normal') and kind!='hair':
        q=N.new('ShaderNodeTexImage');q.image=img(d['normal'],'Non-Color');nm=N.new('ShaderNodeNormalMap');nm.inputs['Strength'].default_value=1;L.new(q.outputs[0],nm.inputs['Color']);L.new(nm.outputs[0],b.inputs['Normal'])
    if kind=='cloth': b.inputs['Sheen Weight'].default_value=.15;b.inputs['Roughness'].default_value=rough or .88;b.inputs['Specular IOR Level'].default_value=.25
    return m
def mkmesh(n,v,A,mat,keepface=None,sizes=None):
    fs=(A['faceSizes'] if 'faceSizes' in A else np.full(len(A['faceVerts'])//4,4)).astype(int);st=np.concatenate([[0],np.cumsum(fs)]);fv=A['faceVerts'].astype(int);fu=A['faceUVs'].astype(int);uv=A['uvs'].reshape(-1,2)
    F=[];U=[]
    for i in range(len(fs)):
        a=fv[st[i]:st[i+1]]
        if keepface is not None and not keepface[a].all(): continue
        u=fu[st[i]:st[i+1]]
        if len(a)==4 and a[3]==a[2]: a=a[:3];u=u[:3]
        F.append(a.tolist());U.append(u)
    used=np.unique(np.concatenate(F));mp=np.full(len(v),-1);mp[used]=np.arange(len(used))
    me=bpy.data.meshes.new(n);me.from_pydata(v[used].tolist(),[],[mp[a].tolist() for a in F]);l=me.uv_layers.new();q=uv[np.concatenate(U)].copy();l.data.foreach_set('uv',q.astype(np.float32).ravel());me.polygons.foreach_set('use_smooth',[True]*len(me.polygons));me.materials.append(mat);me.update()
    o=bpy.data.objects.new(n,me);bpy.context.scene.collection.objects.link(o);return o,used
def weights_base():
    m,A=pack('base.pack');n=len(A['wOff'])-1;W=np.zeros((n,len(m['bones'])),np.float32)
    for i in range(n): W[i,A['wBone'][A['wOff'][i]:A['wOff'][i+1]]]=A['wVal'][A['wOff'][i]:A['wOff'][i+1]]
    return W
UN=['eye-left-closure','eye-left-opened-up','eye-left-slit','eye-right-closure','eye-right-opened-up','eye-right-slit','eyebrows-left-down','eyebrows-left-extern-up','eyebrows-left-inner-up','eyebrows-left-up','eyebrows-right-down','eyebrows-right-extern-up','eyebrows-right-inner-up','eyebrows-right-up','mouth-compression','mouth-corner-puller','mouth-depression','mouth-depression-retraction','mouth-elevation','mouth-eversion','mouth-open','mouth-parling','mouth-part-later','mouth-protusion','mouth-pursing','mouth-retraction','mouth-upward-retraction','neck-platysma','nose-compression','nose-depression','nose-left-dilatation','nose-left-elevation','nose-right-dilatation','nose-right-elevation']
find=lambda k,i:next(x for x in CAT[k] if x['id']==i)
class Human:
    def __init__(s,name,c):
        s.name=name;s.c=c;p=s.p=shape(c);gy=p[:13380,1].min();p[:,1]-=gy;m,B=pack('base.pack');J=m['joints'];s.W=weights_base();s.bn=[b['name'] for b in m['bones']];jp={k:yz(p[v].mean(0)[None])[0] for k,v in J.items()};s.jp=jp
        ar=bpy.data.armatures.new(name);s.rig=bpy.data.objects.new(name,ar);bpy.context.scene.collection.objects.link(s.rig);bpy.context.view_layer.objects.active=s.rig;bpy.ops.object.mode_set(mode='EDIT')
        for b in m['bones']:
            e=ar.edit_bones.new(b['name']);e.head=jp[b['head']];e.tail=jp[b['tail']]
            if (e.tail-e.head).length<1e-4: e.tail=e.head+Vector((0,0,.01))
        for b in m['bones']:
            if b['parent']: ar.edit_bones[b['name']].parent=ar.edit_bones[b['parent']]
        bpy.ops.object.mode_set(mode='OBJECT');s.parts=[];s.keys=[]
        prox=[];hide=np.ones(19158,bool);z=[]
        for kind,ids in(('outfits',c.get('outfit',[])),('shoes',c.get('shoes',[]))):
            for it in ([ids] if isinstance(ids,(str,tuple)) else ids):
                i,t=(it if isinstance(it,tuple) else (it,None));q=find(kind,i);M,A=pack(q['file']);d=A['deleteVerts'];hide[d[d<19158]]=False;q={**q,'material':{**q['material'],**({'diffuse':c['tex'][i]} if i in c.get('tex',{}) else {})}};prox.append((q,M,A,'cloth',t))
        H_=p[:13380,1].max();hem=9e9
        for q,M,A,k,t in prox:  # no leg under long trousers: it pokes through the cloth when the knee bends
            v=fit(M,A,p);b=v[:,1].min()
            if 'suit' in q['id'] and b<.12*H_: hide[:13380][(p[:13380,1]>b+.025*H_)&(p[:13380,1]<.40*H_)&(np.abs(p[:13380,0])<.16*H_)]=False;hem=min(hem,b)
        E=[(u,)+target('expression/units/caucasian/'+u) for u in UN]
        sk=c.get('skin','young_caucasian_male');mat=texmat(name+'_skin',find('skins',sk)['material'],'skin',c.get('tone'))
        if c.get('bare'): 
            for n in mat.node_tree.nodes:
                if n.type=='TEX_IMAGE': n.image=img(find('skins',sk)['material']['bare'])
        s.body,used=mkmesh(name+'_body',yz(p),B,mat,hide);s._bind(s.body,s.W[used],2 if c.get('hi') else 1);s._keys(s.body,[(u,i,d) for u,i,d in E],used,None)
        fac=[('eyes',CAT['eyeMesh'],dict(find('eyes',c.get('eyes','brown'))['material']),'eye',None),('brow',find('eyebrows',c.get('brow','eyebrow001'))['file'],find('eyebrows',c.get('brow','eyebrow001'))['material'],'hair',c.get('browc')),('lash',find('eyelashes',c.get('lash','eyelashes01'))['file'],find('eyelashes',c.get('lash','eyelashes01'))['material'],'hair',None),('teeth',find('teeth','teeth_base')['file'],find('teeth','teeth_base')['material'],'teeth',None),('tongue',CAT['tongue']['file'],CAT['tongue']['material'],'teeth',None)]
        for n,f,d,k,t in fac:
            M,A=pack(f);o,u=mkmesh(f'{name}_{n}',yz(fit(M,A,p)),A,texmat(f'{name}_{n}',d,k,t,.35 if k=='teeth' else None));s._bind(o,s._pw(A)[u],1);setattr(s,n,o);s._keys(o,E,u,(M,A))
            if n=='teeth': s._closegaps(o)
        for q,M,A,k,t in prox:
            v=fit(M,A,p);o,u=mkmesh(f"{name}_{q['id']}",yz(v),A,texmat(f"{name}_{q['id']}",q['material'],k,t),(v[:,1]<hem+.018*H_) if 'shoe' in q['id'] else None);s._bind(o,s._pw(A)[u],1);s.parts.append(o)
        if c.get('hair'):
            i,t=(c['hair'] if isinstance(c['hair'],tuple) else (c['hair'],None));q=find('hair',i);M,A=pack(q['file']);o,u=mkmesh(name+'_hair',yz(fit(M,A,p)),A,texmat(name+'_hair',q['material'],'hair',t,.5));s._bind(o,s._pw(A)[u],0);s.hair=o
    def _pw(s,A):
        r=A['refs'].reshape(-1,3);w=np.clip(A['weights'].reshape(-1,3),0,None);q=(s.W[r]*w[...,None]).sum(1);return q/np.maximum(q.sum(1,keepdims=True),1e-6)
    def _bind(s,o,W,sub):
        for j in np.nonzero(W.max(0)>1e-3)[0]:
            g=o.vertex_groups.new(name=s.bn[j]);ix=np.nonzero(W[:,j]>1e-3)[0]
            for i in ix: g.add([int(i)],float(W[i,j]),'REPLACE')
        o.parent=s.rig;a=o.modifiers.new('arm','ARMATURE');a.object=s.rig;a.use_deform_preserve_volume=False
        if sub: q=o.modifiers.new('sub','SUBSURF');q.levels=0;q.render_levels=sub
    def _closegaps(s,o,k=1.10):  # each tooth a little wider so no dark slits show between them
        me=o.data;n=len(me.vertices);v=np.zeros(n*3,np.float32);me.vertices.foreach_get('co',v);v=v.reshape(-1,3);g=list(range(n))
        def f(i):
            while g[i]!=i: g[i]=g[g[i]];i=g[i]
            return i
        for e in me.edges: a,b=f(e.vertices[0]),f(e.vertices[1]);g[a]=b
        l=np.array([f(i) for i in range(n)]);d=np.zeros_like(v)
        for i in np.unique(l):
            m=l==i;q=v[m]
            if np.ptp(q,0).max()<.016: d[m,:2]=(q[:,:2]-q[:,:2].mean(0))*(k-1)
        for b in me.shape_keys.key_blocks: w=np.zeros(n*3,np.float32);b.data.foreach_get('co',w);b.data.foreach_set('co',(w.reshape(-1,3)+d).ravel())
    def _keys(s,o,E,used,px):
        o.shape_key_add(name='Basis');b=yz(s.p) if px is None else yz(fit(*px,s.p))
        for u,i,d in E:
            q=s.p.copy();q[i]+=d;v=yz(q) if px is None else yz(fit(*px,q))
            if np.abs(v[used]-b[used]).max()<1e-5: continue
            k=o.shape_key_add(name=u);k.data.foreach_set('co',v[used].astype(np.float32).ravel());k.slider_max=2;k.slider_min=-1;k.value=0
        s.keys.append(o.data.shape_keys)
    def face(s,frame=None,**k):
        for K in s.keys:
            for u in UN:
                if u in K.key_blocks:
                    K.key_blocks[u].value=k.get(u,k.get(u.replace('left-','').replace('right-',''),0))
                    if frame is not None: K.key_blocks[u].keyframe_insert('value',frame=frame)
