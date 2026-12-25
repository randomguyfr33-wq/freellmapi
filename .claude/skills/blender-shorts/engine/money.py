# coins, heaps of coins, bank notes, a briefcase of cash, day cards. Own drawings, no real currency.
from kit import *
from kit import _nm
import numpy as np
CR,CH=.00953,.00152
def _art():
    if os.path.exists(MY+'coin_b.png'): return
    from PIL import Image,ImageDraw,ImageFont,ImageFilter
    F=lambda s,n='DejaVuSerif-Bold':ImageFont.truetype(f'/usr/share/fonts/truetype/dejavu/{n}.ttf',s);S=1024;c=S//2
    def base():
        im=Image.new('L',(S,S),70);d=ImageDraw.Draw(im);d.ellipse((6,6,S-6,S-6),fill=215);d.ellipse((44,44,S-44,S-44),fill=88)
        for i in range(90): a=i*math.pi/45;x,y=c+430*math.cos(a),c+430*math.sin(a);d.ellipse((x-6,y-6,x+6,y+6),fill=170)
        return im,d
    im,d=base();d.text((c,c-70),'1',font=F(430),fill=215,anchor='mm');d.text((c,c+215),'CENT',font=F(150),fill=215,anchor='mm')
    for s in(-1,1):
        for i in range(9):
            a=math.radians(100+i*16);x,y=c+s*330*math.sin(a),c-330*math.cos(a);l=Image.new('L',(S,S),0);ImageDraw.Draw(l).ellipse((c-14,c-46,c+14,c+46),fill=255);l=l.rotate(-s*(math.degrees(a)-60),center=(c,c),translate=(x-c,y-c));im.paste(205,(0,0),l)
    im.filter(ImageFilter.GaussianBlur(2.6)).save(MY+'coin_a.png')
    im,d=base()
    for i in range(24): a=i*math.pi/12;d.line((c+150*math.cos(a),c+150*math.sin(a),c+(390 if i%2 else 330)*math.cos(a),c+(390 if i%2 else 330)*math.sin(a)),fill=150,width=9)
    P=[(c+(250 if i%2==0 else 100)*math.sin(i*math.pi/5),c-(250 if i%2==0 else 100)*math.cos(i*math.pi/5)) for i in range(10)];d.polygon(P,fill=215);im.filter(ImageFilter.GaussianBlur(2.6)).save(MY+'coin_b.png')
    W,Hh=1560,660;rn=np.random.default_rng(3);y,x=np.mgrid[0:Hh,0:W];g=.5+.5*np.sin(x*.05+8*np.sin(y*.02))*np.sin(y*.06+6*np.sin(x*.013));a=np.stack([196-26*g,206-14*g,178-26*g],-1)+rn.normal(0,3,(Hh,W,1));im=Image.fromarray(a.clip(0,255).astype('uint8'));d=ImageDraw.Draw(im);G=(38,74,50)
    d.rectangle((24,24,W-24,Hh-24),outline=G,width=12);d.rectangle((44,44,W-44,Hh-44),outline=G,width=3);d.ellipse((W/2-210,90,W/2+210,Hh-90),outline=G,width=8);d.ellipse((W/2-190,110,W/2+190,Hh-110),fill=(150,170,140))
    for i in range(40): r=i*4.6;d.arc((W/2-r,Hh/2-r,W/2+r,Hh/2+r),i*31,i*31+230,fill=(70,104,78),width=2)
    d.polygon([(W/2+(130 if i%2==0 else 52)*math.sin(i*math.pi/5),Hh/2-(130 if i%2==0 else 52)*math.cos(i*math.pi/5)) for i in range(10)],fill=G)
    for X,Y,s in((210,130,130),(W-210,130,130),(210,Hh-130,130),(W-210,Hh-130,130)): d.text((X,Y),'100',font=F(s),fill=G,anchor='mm')
    d.text((W/2-430,Hh/2),'ONE HUNDRED',font=F(44),fill=G,anchor='mm');d.text((W/2+430,Hh/2),'BUCKS',font=F(62),fill=G,anchor='mm');im.save(MY+'bill.png')
    a=np.ones((128,1024,3))*np.array([186,194,170]);a*=(1+rn.normal(0,.10,(128,1))*1.0)[...,None];a*=(1+rn.normal(0,.025,(128,1024)))[...,None];Image.fromarray(a.clip(0,255).astype('uint8')).save(MY+'edges.png')
_art()
def daycard_tex(n,head='DAY',c=(168,34,28)):
    from PIL import Image,ImageDraw,ImageFont
    f=MY+f'day_{head}_{n}.png'
    if not os.path.exists(f):
        F=lambda s:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',s);rn=np.random.default_rng(1);im=Image.fromarray((np.ones((900,900,3))*(238,233,220)+rn.normal(0,3,(900,900,1))).clip(0,255).astype('uint8'));d=ImageDraw.Draw(im);d.rectangle((0,0,900,250),fill=c);d.text((450,128),head,font=F(170),fill=(246,240,226),anchor='mm');d.text((450,575),str(n),font=F(500 if len(str(n))<2 else 430),fill=(34,32,36),anchor='mm');im.save(f)
    return f
def daycard(n,loc,rz=0,s=.12,head='DAY'):  # a little easel card that says which day it is
    return par([box(s*1.06,.006,s*1.06,plain((.05,.045,.045),.4),(0,.006,s*.53),(-12,0,0),bev=.003),pic(s,s,daycard_tex(n,head),(0,.0017,s*.53),(78,0,0),r=.7),box(s*.7,s*.5,.006,plain((.05,.045,.045),.4),(0,s*.18,.003),bev=.002)],empty(loc,(0,0,rz)))
@once
def copper(side='a',shine=1):
    m,t,b=newmat('cop');N=t.nodes;L=t.links;tc=N.new('ShaderNodeTexCoord');im=N.new('ShaderNodeTexImage');im.image=bpy.data.images.load(MY+f'coin_{side}.png',check_existing=True);im.image.colorspace_settings.name='Non-Color';L.new(tc.outputs['UV'],im.inputs[0])
    oi=N.new('ShaderNodeObjectInfo');n=N.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=190;n.inputs['Detail'].default_value=4;L.new(tc.outputs['Object'],n.inputs['Vector']);ad=N.new('ShaderNodeMath');ad.operation='MULTIPLY_ADD';ad.inputs[1].default_value=.75;L.new(oi.outputs['Random'],ad.inputs[0])
    s2=N.new('ShaderNodeMath');s2.operation='MULTIPLY_ADD';s2.inputs[1].default_value=.55;s2.inputs[2].default_value=-.16;L.new(n.outputs[0],s2.inputs[0]);L.new(s2.outputs[0],ad.inputs[2]);r=N.new('ShaderNodeValToRGB');e=r.color_ramp.elements;e[0].position=.0;e[0].color=(.93,.46,.27,1);e[1].position=1;e[1].color=(.30,.115,.055,1);q=e.new(.55);q.color=(.74,.31,.165,1);L.new(ad.outputs[0],r.inputs[0])
    mx=N.new('ShaderNodeMix');mx.data_type='RGBA';mx.blend_type='MULTIPLY';mx.inputs['Factor'].default_value=1;L.new(r.outputs[0],mx.inputs[6]);cr=N.new('ShaderNodeValToRGB');cr.color_ramp.elements[0].position=.25;cr.color_ramp.elements[0].color=(.50,.44,.42,1);cr.color_ramp.elements[1].position=.75;L.new(im.outputs[0],cr.inputs[0]);L.new(cr.outputs[0],mx.inputs[7]);L.new(mx.outputs[2],b.inputs['Base Color'])
    b.inputs['Metallic'].default_value=1;ro=N.new('ShaderNodeMath');ro.operation='MULTIPLY_ADD';ro.inputs[1].default_value=.22;ro.inputs[2].default_value=.24/shine;L.new(ad.outputs[0],ro.inputs[0]);L.new(ro.outputs[0],b.inputs['Roughness']);_nm(b,L,im.outputs[0],.55,.0003);return m
def coinmesh(n=64):
    v=[];R=[(CR*.955,CH*.38),(CR*.985,CH*.5),(CR,CH*.38),(CR,-CH*.38),(CR*.985,-CH*.5),(CR*.955,-CH*.38)]
    for r,z in R: v+=[(r*math.cos(2*math.pi*i/n),r*math.sin(2*math.pi*i/n),z) for i in range(n)]
    k=len(R);f=[(j*n+i,(j+1)*n+i,(j+1)*n+(i+1)%n,j*n+(i+1)%n) for j in range(k-1) for i in range(n)]+[tuple(range(n)),tuple((k-1)*n+i for i in reversed(range(n)))];return v,f
def coin(loc=(0,0,0),rot=(0,0,0),n=96,shine=1.25,flip=0):
    v,f=coinmesh(n);me=bpy.data.meshes.new('coin');me.from_pydata(v,[],f);u=me.uv_layers.new();a=np.array(v)[[l.vertex_index for l in me.loops]];u.data.foreach_set('uv',np.stack([a[:,0]/CR/2+.5,a[:,1]/CR/2+.5],-1).astype(np.float32).ravel())
    me.materials.append(copper('a',shine));me.materials.append(copper('b',shine));me.polygons[-1].material_index=1
    for p in me.polygons[:-2]: p.use_smooth=True
    return link_(me,loc,rot)
def link_(me,loc=(0,0,0),rot=(0,0,0)): o=link(bpy.data.objects.new(me.name,me));o.location=loc;o.rotation_euler=[rad(q) for q in rot];return o
def _q(a,b): w,x,y,z=a.T;W,X,Y,Z=b.T;return np.stack([w*W-x*X-y*Y-z*Z,w*X+x*W+y*Z-z*Y,w*Y-x*Z+y*W+z*X,w*Z+x*Y-y*X+z*W],-1)
def quats(nr,tilt,rn):  # stand on the surface, lean a little at random, random spin and side
    n=len(nr);nr=nr/np.linalg.norm(nr,axis=1,keepdims=True);qn=np.stack([1+nr[:,2],-nr[:,1],nr[:,0],0*nr[:,0]],-1);qn/=np.linalg.norm(qn,axis=1,keepdims=True);a=np.abs(rn.normal(0,rad(tilt),n)).clip(0,1.35)/2;h=rn.random(n)*2*np.pi;qt=np.stack([np.cos(a),np.sin(a)*np.cos(h),np.sin(a)*np.sin(h),0*a],-1);s=rn.random(n)*np.pi;qs=np.stack([np.cos(s),0*s,0*s,np.sin(s)],-1);fl=np.where(rn.random(n)<.5,1.,0.);qf=np.stack([fl,1-fl,0*fl,0*fl],-1);return _q(_q(_q(qn,qt),qs),qf)
_ng={}
def instances(P,Q,ob,sc=None):  # one light object that shows `ob` at every point
    me=bpy.data.meshes.new('pts');me.vertices.add(len(P));me.vertices.foreach_set('co',np.asarray(P,np.float32).ravel());a=me.attributes.new('rot','QUATERNION','POINT');a.data.foreach_set('value',np.asarray(Q,np.float32).ravel());s=me.attributes.new('sc','FLOAT','POINT');s.data.foreach_set('value',np.asarray(sc if sc is not None else np.ones(len(P)),np.float32));me.update()
    g=bpy.data.node_groups.new('inst','GeometryNodeTree');g.interface.new_socket('Geometry',in_out='INPUT',socket_type='NodeSocketGeometry');g.interface.new_socket('Geometry',in_out='OUTPUT',socket_type='NodeSocketGeometry');N=g.nodes;L=g.links;i=N.new('NodeGroupInput');o=N.new('NodeGroupOutput');p=N.new('GeometryNodeInstanceOnPoints');oi=N.new('GeometryNodeObjectInfo');oi.inputs['Object'].default_value=ob;oi.inputs['As Instance'].default_value=True
    r=N.new('GeometryNodeInputNamedAttribute');r.data_type='QUATERNION';r.inputs['Name'].default_value='rot';c=N.new('GeometryNodeInputNamedAttribute');c.data_type='FLOAT';c.inputs['Name'].default_value='sc';L.new(i.outputs[0],p.inputs['Points']);L.new(oi.outputs['Geometry'],p.inputs['Instance']);L.new(r.outputs[0],p.inputs['Rotation']);L.new(c.outputs[0],p.inputs['Scale']);L.new(p.outputs[0],o.inputs[0]);x=link(bpy.data.objects.new('pts',me));m=x.modifiers.new('g','NODES');m.node_group=g;return x
def stash(o): o.location=(0,0,-500);return o   # the original of an instance: far out of sight
def lowcoin(): return stash(coin(n=28,shine=1))
def heap(hf,xy,ob=None,tilt=26,layers=2.6,seed=0,lift=.0012,base=True,ext=None,dens=1.0):
    """coins lying on the surface z=hf(x,y). xy(n,rn)->points inside the area, called with the number needed; ext=(x0,x1,y0,y1) area for the dark layer beneath"""
    rn=np.random.default_rng(seed);x0,x1,y0,y1=ext;n=int((x1-x0)*(y1-y0)/(math.pi*CR*CR)*layers*dens);p=xy(n,rn);e=.004;z=hf(p[:,0],p[:,1]);nr=np.stack([-(hf(p[:,0]+e,p[:,1])-hf(p[:,0]-e,p[:,1]))/(2*e),-(hf(p[:,0],p[:,1]+e)-hf(p[:,0],p[:,1]-e))/(2*e),np.ones(len(p))],-1)
    P=np.stack([p[:,0],p[:,1],z+lift-rn.random(len(p))*.006],-1);o=instances(P,quats(nr,tilt,rn),ob or lowcoin())
    if base:
        k=70;gx,gy=np.meshgrid(np.linspace(x0,x1,k),np.linspace(y0,y1,k));gz=hf(gx.ravel(),gy.ravel())-.010;me=bpy.data.meshes.new('under');me.from_pydata(np.stack([gx.ravel(),gy.ravel(),gz],-1).tolist(),[],[(j*k+i,j*k+i+1,(j+1)*k+i+1,(j+1)*k+i) for j in range(k-1) for i in range(k-1)]);obj(me,plain((.10,.042,.022),.5,.6),smooth=True)
    return o
def rough(x,y,s=1,seed=0):  # lumpy noise for heaps, cheap and repeatable
    r=np.random.default_rng(seed);t=0*x
    for i in range(7): a=r.random()*6.28;k=(3+i*4.2)/s;t=t+np.sin((x*np.cos(a)+y*np.sin(a))*k+r.random()*6.28)/(1+i*.8)
    return t/3
def disc(r,c=(0,0)): return lambda n,rn:(lambda q,a:np.stack([c[0]+q*np.cos(a),c[1]+q*np.sin(a)],-1))(r*np.sqrt(rn.random(int(n*.785))),rn.random(int(n*.785))*2*np.pi)
def rect(x0,x1,y0,y1): return lambda n,rn:np.stack([rn.uniform(x0,x1,n),rn.uniform(y0,y1,n)],-1)
def mound(c=(0,0,0),r=.1,h=.04,seed=0,**k):  # a round heap on a table or floor
    f=lambda x,y:c[2]+np.maximum(0,h*(1-np.sqrt((x-c[0])**2+(y-c[1])**2+(r*.12)**2)/r*.985))+h*.07*rough(x,y,r,seed)*(np.sqrt((x-c[0])**2+(y-c[1])**2)<r*.9);return heap(f,disc(r,c),seed=seed,ext=(c[0]-r,c[0]+r,c[1]-r,c[1]+r),base=False,**k)
def cluster(n=46,r=.042,seed=0):  # a handful of coins as one mesh, for very big heaps
    rn=np.random.default_rng(seed);v,f=coinmesh(16);v=np.array(v);V_=[];F_=[];U=[]
    q=quats(np.tile([0,0,1.],(n,1)),30,rn);a=rn.random(n)*6.28;d=r*np.sqrt(rn.random(n));P=np.stack([d*np.cos(a),d*np.sin(a),rn.random(n)*.010-.005],-1)
    for i in range(n):
        M=np.array(Quaternion(q[i]).to_matrix());V_+=(v@M.T+P[i]).tolist();F_+=[tuple(j+i*len(v) for j in g) for g in f]
    me=bpy.data.meshes.new('clu');me.from_pydata(V_,[],F_);u=me.uv_layers.new();b=np.tile(v,(n,1))[[l.vertex_index for l in me.loops]];u.data.foreach_set('uv',np.stack([b[:,0]/CR/2+.5,b[:,1]/CR/2+.5],-1).astype(np.float32).ravel());me.materials.append(copper('a',1));return stash(link_(me))
def bigheap(hf,xy,area,ext,seed=0,layers=1.9,kinds=3,base=True,s=1.0):
    rn=np.random.default_rng(seed);n=int(area/(math.pi*(.042*s)**2)*layers);K=[cluster(seed=i) for i in range(kinds)];O=[]
    for i,ob in enumerate(K):
        p=xy(n//kinds,rn);e=.03;z=hf(p[:,0],p[:,1]);nr=np.stack([-(hf(p[:,0]+e,p[:,1])-hf(p[:,0]-e,p[:,1]))/(2*e),-(hf(p[:,0],p[:,1]+e)-hf(p[:,0],p[:,1]-e))/(2*e),np.ones(len(p))],-1);O.append(instances(np.stack([p[:,0],p[:,1],z-rn.random(len(p))*.01],-1),quats(nr,9,rn),ob,np.full(len(p),s)))
    if base:
        k=160;x0,x1,y0,y1=ext;gx,gy=np.meshgrid(np.linspace(x0,x1,k),np.linspace(y0,y1,k));gz=hf(gx.ravel(),gy.ravel())-.016;me=bpy.data.meshes.new('under');me.from_pydata(np.stack([gx.ravel(),gy.ravel(),gz],-1).tolist(),[],[(j*k+i,j*k+i+1,(j+1)*k+i+1,(j+1)*k+i) for j in range(k-1) for i in range(k-1)]);O.append(obj(me,plain((.13,.055,.03),.45,.6),smooth=True))
    return O
def stack(n,loc,seed=0,ob=None):  # a neat tower of n coins
    rn=np.random.default_rng(seed);P=np.stack([loc[0]+rn.normal(0,.0004,n),loc[1]+rn.normal(0,.0004,n),loc[2]+CH*(np.arange(n)+.5)],-1);s=rn.random(n)*np.pi;return instances(P,np.stack([np.cos(s),0*s,0*s,np.sin(s)],-1),ob or lowcoin())
BW,BD,BH=.156,.066,.0112
@once
def paper_edges():
    m,t,b=newmat('ed');a=t.nodes.new('ShaderNodeTexImage');a.image=bpy.data.images.load(MY+'edges.png',check_existing=True);t.links.new(a.outputs[0],b.inputs['Base Color']);b.inputs['Roughness'].default_value=.8;return m
BILL='bill.png'   # which note a film shows; a shot may set money.BILL to another picture in MY
@once
def billmat():
    m,t,b=newmat('bill');a=t.nodes.new('ShaderNodeTexImage');a.image=bpy.data.images.load(MY+BILL,check_existing=True);t.links.new(a.outputs[0],b.inputs['Base Color']);b.inputs['Roughness'].default_value=.7;return m
def bundle(loc=(0,0,0),rot=(0,0,0),band=True):  # 100 notes with a paper band
    w,d,h=BW/2,BD/2,BH/2;v=[(x,y,z) for z in(-h,h) for x,y in((-w,-d),(w,-d),(w,d),(-w,d))];f=[(3,2,1,0),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)];me=bpy.data.meshes.new('bun');me.from_pydata(v,[],f);u=me.uv_layers.new()
    for p in me.polygons:
        p.material_index=0 if p.index<2 else 1
        for l,q in zip(p.loop_indices,((0,0),(1,0),(1,1),(0,1))): u.data[l].uv=q
    me.materials.append(billmat());me.materials.append(paper_edges())
    if band:
        bm=bmesh.new();bm.from_mesh(me);r=bmesh.ops.create_cube(bm,size=1);bmesh.ops.scale(bm,vec=(.032,BD+.0008,BH+.0008),verts=r['verts'])
        for q in {f for x in r['verts'] for f in x.link_faces}: q.material_index=2
        bm.to_mesh(me);bm.free();me.materials.append(plain((.72,.62,.30),.6))
    return link_(me,loc,rot)
def cash(P,Q=None,ob=None): P=np.asarray(P,float);return instances(P,Q if Q is not None else np.tile([1.,0,0,0],(len(P),1)),ob or stash(bundle()))
def yaw(a): a=np.asarray(a,float)/2;return np.stack([np.cos(a),0*a,0*a,np.sin(a)],-1)
def briefcase(loc=(0,0,0),rz=0,open=105,full=1):
    """.50 x .37 case, 12 cm deep, hinge at the back (+y). A million in hundreds really is 100 bundles, about this much."""
    le=paint((.022,.018,.017),.42,.6,260);li=fabric((.20,.045,.05),700);me_=plain((.62,.50,.26),.22,1);e=empty(loc,(0,0,rz));w,d,h=.50,.37,.115;P=[]
    def shell(h,p):
        q=[box(w,d,.008,le,(0,0,.004),bev=.003),box(w-.012,d-.012,.004,li,(0,0,.010),bev=0)]+[box(w,.009,h,le,(0,s*(d/2-.0045),h/2),bev=.003) for s in(-1,1)]+[box(.009,d,h,le,(s*(w/2-.0045),0,h/2),bev=.003) for s in(-1,1)]+[box(w-.018,.002,h-.014,li,(0,s*(d/2-.0105),h/2),bev=0) for s in(-1,1)]+[box(w+.002,.0105,.004,me_,(0,s*(d/2-.0045),h),bev=.001) for s in(-1,1)]+[box(.0105,d+.002,.004,me_,(s*(w/2-.0045),0,h),bev=.001) for s in(-1,1)]
        return par(q,p)
    par([shell(h,empty())],e);L=empty((0,d/2,h+.004),(180-open,0,0));sh=shell(.045,empty((0,-d/2,0)));sh.rotation_euler=(0,0,0);sh.location=(0,d/2,0);L.rotation_euler=(rad(-open+180),0,0);sh.parent=L
    # the lid is a second, shallow tray that hinges up behind the case
    sh.location=(0,d/2,0);L.location=(0,d/2,h+.002);L.rotation_euler=(rad(180-open),0,0);L.parent=e;e['lid']=L.name
    for x in(-.14,.14): par([box(.045,.008,.028,me_,(x,-d/2-.003,h*.72),bev=.003)],e)
    if full:
        rn=np.random.default_rng(5);X=[];A=[];nz=int(9*full)
        for z in range(nz):
            for i in range(6):
                for j in(-1,1): X.append((-.2065+i*.0826+rn.normal(0,.0012),j*.0855+rn.normal(0,.001),.0125+BH/2+z*(BH+.0004)));A.append(math.pi/2+rn.normal(0,.012))
        c=cash(X,yaw(A));c.parent=e
    return e
def lid(e,deg): bpy.data.objects[e['lid']].rotation_euler=(rad(180-deg),0,0)   # open the case by this many degrees
def setpts(o,P,Q=None,S=None):  # move the points of an instances() object
    me=o.data;me.vertices.foreach_set('co',np.asarray(P,np.float32).ravel())
    if Q is not None: me.attributes['rot'].data.foreach_set('value',np.asarray(Q,np.float32).ravel())
    if S is not None: me.attributes['sc'].data.foreach_set('value',np.asarray(S,np.float32))
    me.update()
def spinq(ax,a):  # rotation by angle a about axis ax, for arrays
    ax=np.asarray(ax,float);ax=ax/np.linalg.norm(ax,axis=1,keepdims=True);a=np.asarray(a)/2;return np.concatenate([np.cos(a)[:,None],ax*np.sin(a)[:,None]],1)
def settle(o,t,x,y,z,T=1.0,a0=82,turn=2.4):  # a spun coin wobbles and falls flat on height z
    k=cl(t/T);a=rad(a0)*(1-k)**.62;f=2*math.pi*(turn*t+turn*1.3*t*t);o.rotation_mode='QUATERNION';o.rotation_quaternion=Quaternion((math.cos(f),math.sin(f),0),a)@Quaternion((0,0,1),-f*.92);o.location=(x,y,z+CR*math.sin(a)+CH/2*math.cos(a))
def hid(e,v):
    for o in [e]+list(e.children_recursive): o.hide_render=v
def flipcard(a,b,loc,rz=0,s=.12,head='DAY'):  # a day card that whips round and shows the next day: call f(t,start)
    A,B=daycard(a,loc,rz,s,head),daycard(b,loc,rz,s,head)
    def f(t,t0,d=.32):
        k=sm((t-t0)/d)
        for e in(A,B): e.rotation_euler=(0,0,rad(rz+360*k))
        hid(A,k>=.25);hid(B,k<.25)
    return f
def doubling(n,z,gap=.0215,seed=0):  # n coins lying in a tight field, nearest the middle first; returns f(t,times): the count doubles at each time, every new coin hops out of an old one
    C=[(i*gap+(j%2)*gap/2,j*gap*.866) for i in range(-14,15) for j in range(-14,15)];C.sort(key=lambda p:math.hypot(*p)+.001*math.atan2(p[1],p[0]));C=C[:n];rn=np.random.default_rng(seed);O=[coin((x+rn.normal(0,.0008),y+rn.normal(0,.0008),z+CH/2),(0,0,rn.uniform(0,360)),64,1.2) for x,y in C];H=[(o.location.copy(),o.rotation_euler.copy()) for o in O]
    def f(t,at,d=.24):
        for i,o in enumerate(O):
            if not i: continue
            g=int(math.log2(i));p=i-2**g
            if g>=len(at) or t<at[g]: o.hide_render=True;continue
            o.hide_render=False;k=cl((t-at[g])/d);a,b=H[p][0],H[i][0];e=1-(1-k)**2;o.location=a.lerp(b,e)+V((0,0,(.012+.45*(a-b).length)*4*k*(1-k)));o.rotation_euler=(2*math.pi*k*(1 if (b-a).y<0 else -1),0,H[i][1].z)
    f.coins=O;return f
def glassy(tint=(.93,.97,.96)):  # light glass that costs almost nothing to render
    m=bpy.data.materials.new('glass');m.use_nodes=True;t=m.node_tree;N=t.nodes;L=t.links;N.clear();o=N.new('ShaderNodeOutputMaterial');a=N.new('ShaderNodeBsdfTransparent');a.inputs[0].default_value=(*tint,1);g=N.new('ShaderNodeBsdfGlossy');g.inputs['Roughness'].default_value=.03;f=N.new('ShaderNodeLayerWeight');f.inputs[0].default_value=.5;p=N.new('ShaderNodeMath');p.operation='POWER';p.inputs[1].default_value=3;q=N.new('ShaderNodeMath');q.operation='MULTIPLY_ADD';q.inputs[1].default_value=.45;q.inputs[2].default_value=.035;L.new(f.outputs['Facing'],p.inputs[0]);L.new(p.outputs[0],q.inputs[0]);x=N.new('ShaderNodeMixShader');L.new(q.outputs[0],x.inputs[0]);L.new(a.outputs[0],x.inputs[1]);L.new(g.outputs[0],x.inputs[2]);L.new(x.outputs[0],o.inputs[0]);return m
def jar(n=512,r=.041,h=.125,seed=0):  # glass jar with n pennies (512 fill about a third of a litre)
    g=glassy();P=[lathe([(0,.001),(r*.93,.001),(r,.006),(r,h*.80),(r*.86,h*.90),(r*.86,h),(r*.82,h),(r*.82,h*.9),(r*.96,h*.79),(r*.96,.008),(0,.006)],g),lathe([(r*.86,h),(r*.90,h+.002),(r*.90,h+.006),(r*.84,h+.006)],g)];rn=np.random.default_rng(seed);fill=n*7.0e-7/(math.pi*(r*.95)**2);a=rn.random(n)*6.28;q=(r*.95-CR*.92)*np.sqrt(rn.random(n));q=np.where(rn.random(n)<.45,(r*.95-CR*.92)*rn.uniform(.93,1,n),q);X=np.stack([q*np.cos(a),q*np.sin(a),.010+fill*np.sort(rn.random(n))],-1);P.append(instances(X,quats(np.tile([0,0,1.],(n,1)),32,rn),stash(coin(n=40,shine=1.1))));P.append(cyl(r*.80,r*.80,fill*.92,plain((.12,.05,.03),.5,.6),(0,0,.009+fill*.44)));return par(P,empty())
def bucket(c=(.10,.22,.42),fill=1,seed=0):  # 32,768 pennies fill one like this to the brim (and weigh 82 kg)
    P=[lathe([(0,0),(.105,0),(.145,.25),(.153,.253),(.153,.262),(.146,.262),(.138,.245),(.10,.01),(0,.01)],plain(c,.32)),lathe([(.143,.20),(.149,.202),(.149,.210),(.144,.212)],plain(c,.32))]
    if fill: f=lambda x,y:.226+.055*(1-np.minimum(1,np.hypot(x,y)/.135)**2)+.004*rough(x,y,.12,seed);P.append(heap(f,disc(.124),ext=(-.088,.088,-.088,.088),layers=6,seed=seed))
    k=plain((.55,.56,.58),.3,1);H=empty((0,0,.232));w=tube([(.150*math.cos(a),0,.150*1.15*math.sin(a)) for a in [i*math.pi/18 for i in range(19)]],.0035,k);g=cyl(.012,.012,.10,plain((.02,.02,.022),.5),(0,0,.1725),(0,90,0));par([w,g],H);P.append(H);e=par(P,empty());e['bail']=H.name;return e
def spray(n,ob,src,vel,seed=0,T=(0,1),floor_=0,g=9.8,sc=None):  # coins thrown through the air; src(rn,n), vel(rn,n) give arrays
    rn=np.random.default_rng(seed);p=src(rn,n);v=vel(rn,n);e=rn.uniform(T[0],T[1],n);ax=rn.normal(0,1,(n,3));w=rn.uniform(8,30,n);o=instances(np.zeros((n,3)),np.tile([1.,0,0,0],(n,1)),ob,sc)
    def f(t,ground=None):
        u=t-e;P=p+v*np.maximum(0,u)[:,None];P[:,2]-=g/2*np.maximum(0,u)**2;G=floor_ if ground is None else ground(P[:,0],P[:,1]);P[:,2]=np.where((u<=0)|(P[:,2]<G),-9,P[:,2]);setpts(o,P,spinq(ax,w*np.maximum(0,u)+e*9))
    return f
def livepile(c,n,ob,f,a=(0,2*math.pi),seed=0,tilt=20,sink=.012,under=(.075,.032,.017),met=.2):  # coins sliding outwards on a heap that can grow: up(R, flow, *args) with height f(x,y,*args) above c
    rn=np.random.default_rng(seed);A=rn.uniform(*a,n);u0=rn.random(n);j=rn.random(n);o=instances(np.zeros((n,3)),np.tile([1.,0,0,0],(n,1)),ob);k=70;ga,gr=np.meshgrid(np.linspace(*a,k),np.linspace(0,1,k)**.7);me=bpy.data.meshes.new('under');me.from_pydata(np.zeros((k*k,3)).tolist(),[],[(q*k+i,q*k+i+1,(q+1)*k+i+1,(q+1)*k+i) for q in range(k-1) for i in range(k-1)]);un=obj(me,plain(under,.8,met),smooth=True)
    def up(R,flow,*g):
        r=R*np.sqrt((u0+flow)%1);x=r*np.cos(A);y=r*np.sin(A);z=f(x,y,*g);e=.03;nr=np.stack([-(f(x+e,y,*g)-f(x-e,y,*g))/(2*e),-(f(x,y+e,*g)-f(x,y-e,*g))/(2*e),np.ones(n)],-1);Q=quats(nr,tilt,np.random.default_rng(seed+1));setpts(o,np.stack([c[0]+x,c[1]+y,np.where(z>.012,c[2]+z-j*sink,-9)],-1),Q)
        G=gr.ravel()*R;X=G*np.cos(ga.ravel());Y=G*np.sin(ga.ravel());Z=f(X,Y,*g);un.data.vertices.foreach_set('co',np.stack([c[0]+X,c[1]+Y,c[2]+Z-sink*1.2-.012],-1).astype(np.float32).ravel());un.data.update()
    up.objs=[o,un];return up
def cone(H,R,lump=.10,seed=0,soft=.12): return lambda x,y,h=1,q=1:(H*h*(1-np.sqrt(x*x+y*y+(R*q*soft)**2)/(R*q)*.995)+H*h*lump*rough(x,y,R*.8,seed)*np.clip(1-np.hypot(x,y)/(R*q),0,1)**.5)
