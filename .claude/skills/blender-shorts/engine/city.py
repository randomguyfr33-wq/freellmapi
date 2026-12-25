"""A city block that can be new, overgrown or ruined.  from city import *   avenue(age) : 0 today, 1 years later, 2 centuries later. The street runs along y, camera usually looks to +y."""
from beasts import *
from beasts import _nm
@once
def facade(c1,c2,sc=1.0,dirt=.5,age=0):
    m,t,b=newmat('fac');N=t.nodes;L=t.links;tc=N.new('ShaderNodeTexCoord');k=N.new('ShaderNodeTexBrick');mp=N.new('ShaderNodeMapping');L.new(tc.outputs['Object'],mp.inputs[0]);sx=N.new('ShaderNodeSeparateXYZ');L.new(tc.outputs['Object'],sx.inputs[0]);cb=N.new('ShaderNodeCombineXYZ');a=N.new('ShaderNodeMath');a.operation='ADD';L.new(sx.outputs[0],a.inputs[0]);L.new(sx.outputs[1],a.inputs[1]);L.new(a.outputs[0],cb.inputs[0]);L.new(sx.outputs[2],cb.inputs[1]);L.new(cb.outputs[0],k.inputs['Vector'])
    for q,v in(('Scale',1),('Mortar Size',.008*sc),('Brick Width',.23*sc),('Row Height',.075*sc)): k.inputs[q].default_value=v
    k.inputs['Color1'].default_value=(*c1,1);k.inputs['Color2'].default_value=(*c2,1);k.inputs['Mortar'].default_value=(*[q*.7+.06 for q in c1],1);n=N.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=.35;n.inputs['Detail'].default_value=9;n.inputs['Roughness'].default_value=.65;L.new(tc.outputs['Object'],n.inputs[0]);q=N.new('ShaderNodeValToRGB');q.color_ramp.elements[0].position=.36;q.color_ramp.elements[1].position=.62;q.color_ramp.elements[0].color=(*[1-dirt]*3,1);L.new(n.outputs[0],q.inputs[0]);x=N.new('ShaderNodeMix');x.data_type='RGBA';x.blend_type='MULTIPLY';x.inputs['Factor'].default_value=1;L.new(k.outputs[0],x.inputs[6]);L.new(q.outputs[0],x.inputs[7]);c=x.outputs[2]
    if age: y=N.new('ShaderNodeMix');y.data_type='RGBA';y.inputs[7].default_value=(.045,.075,.022,1);w=N.new('ShaderNodeMapRange');w.inputs[1].default_value=.50;w.inputs[2].default_value=.62;w.inputs[4].default_value=.8;L.new(n.outputs[0],w.inputs[0]);L.new(w.outputs[0],y.inputs['Factor']);L.new(c,y.inputs[6]);c=y.outputs[2]
    L.new(c,b.inputs['Base Color']);b.inputs['Roughness'].default_value=.88;_nm(b,L,k.outputs[1],-.5,.01);return m
def winmesh(W,H,mats,lit):  # window with frame, sill and glass, all in one mesh, faces -y
    P=[box(W+.16,.10,.10,mats[0],(0,-.02,H/2+.05),bev=0),box(W+.26,.18,.09,mats[0],(0,-.05,-H/2-.04),bev=0),box(.08,.09,H,mats[0],(-W/2-.04,-.01,0),bev=0),box(.08,.09,H,mats[0],(W/2+.04,-.01,0),bev=0),box(W,.05,.045,mats[0],(0,.03,0),bev=0),box(W,.02,H,mats[1],(0,.06,0),bev=0)]
    if lit: P.append(box(W*.9,.01,H*.42,plain((.5,.47,.4),.9),(0,.045,H*.24),bev=0))
    return P
def merge_(P):  # several objects into one mesh datablock
    bpy.context.view_layer.update();bm=bmesh.new();ms=[]
    for o in P:
        me=o.data.copy();me.transform(o.matrix_basis);k=len(ms);ms+=list(o.data.materials);n0=len(bm.faces);bm.from_mesh(me);bm.faces.ensure_lookup_table()
        for f in bm.faces[n0:]: f.material_index+=k
        bpy.data.objects.remove(o)
    me=bpy.data.meshes.new('mg');bm.to_mesh(me);bm.free();[me.materials.append(m) for m in ms];return me
def put_(me,loc,rot=(0,0,0),sc=(1,1,1),par_=None): o=link(bpy.data.objects.new('i',me));o.location=loc;o.rotation_euler=[rad(q) for q in rot];o.scale=sc;o.parent=par_;return o
BR=[((.26,.10,.065),(.34,.15,.10)),((.42,.36,.27),(.50,.44,.34)),((.16,.12,.10),(.23,.18,.15)),((.36,.20,.12),(.44,.27,.17)),((.30,.30,.29),(.38,.38,.36))]
class Building:
    """box with real windows on its front (local -y). lights: emission node list for night"""
    def __init__(s,loc,rz,w,h,d=10,k=0,age=0,lit=0,seed=0,shop=1,broken=0):
        rn=np.random.default_rng(seed);e=s.e=empty(loc,(0,0,rz));st=plain((.46,.43,.37),.85) if k%2 else plain((.30,.28,.25),.85);fc=facade(*BR[k%5],1.0,.35 if not age else .7,age);b=box(w,d,h,fc,(0,d/2,h/2),bev=0);b.parent=e;s.body=b;s.w=w;s.h=h;P=[box(w+.5,.5,.45,st,(0,-.05,h-.1),bev=.04),box(w+.3,.3,.22,st,(0,-.03,4.0),bev=.03)]+[box(w,.06,.12,st,(0,0,z),bev=0) for z in np.arange(4+3.2*3,h-2,3.2*3)];[setattr(p,'parent',e) for p in P]
        fr=plain((.10,.10,.10) if k%3 else (.55,.53,.48),.6);dg=newmat('gd');dg[2].inputs['Base Color'].default_value=(.03,.04,.05,1);dg[2].inputs['Roughness'].default_value=.08 if not age else .4;dg[2].inputs['Coat Weight'].default_value=1;s.L=[]
        A=[merge_(winmesh(1.15,1.75,(fr,dg[0]),0))]
        for i in range(4): g=newmat('gl');g[2].inputs['Base Color'].default_value=(.05,.05,.05,1);g[2].inputs['Emission Color'].default_value=(*[(1,.70,.36),(1,.80,.52),(.85,.92,1),(1,.62,.26)][i],1);g[2].inputs['Emission Strength'].default_value=lit*(1.6,2.4,1.5,1.0)[i];A.append(merge_(winmesh(1.15,1.75,(fr,g[0]),1)));s.L.append((g[2].inputs['Emission Strength'],lit*(1.6,2.4,1.5,1.0)[i]))
        n=max(2,int((w-1)/2.2));f=int((h-4.6)/3.2);s.W=[]
        for j in range(f):
            for i in range(n):
                if broken and rn.random()<broken: q=box(1.15,.3,1.75,plain((.004,.004,.004),1),((i-(n-1)/2)*2.2,.12,5.9+j*3.2),bev=0);q.parent=e;continue
                on=lit and rn.random()<.46;s.W.append(put_(A[1+int(rn.integers(4))] if on else A[0],((i-(n-1)/2)*2.2,0,5.9+j*3.2),par_=e))
        if shop:
            sg=[(.35,.05,.04),(.05,.20,.14),(.06,.10,.24),(.35,.22,.04),(.14,.14,.15)][seed%5];m=int(w//4.6) or 1
            for i in range(m):
                x=(i-(m-1)/2)*4.6;Q=[box(4.0,.12,.65,plain(sg,.5),(x,-.10,3.35),bev=.03),box(4.0,.05,2.6,dg[0] if not lit else A[2].materials[-2] if 0 else dg[0],(x,-.02,1.65),bev=0),box(4.0,.14,.45,plain((.08,.08,.08),.7),(x,-.04,.22),bev=.02)]+[box(.10,.14,2.7,plain((.08,.08,.08),.6),(x+q,-.05,1.65),bev=0) for q in(-2,-.6,.6,2)]
                if not age: ca=box(4.2,1.3,.05,plain(sg,.8),(x,-.75,2.95),(16,0,0),bev=0);Q.append(ca)
                [setattr(q,'parent',e) for q in Q]
def leaves(P,D,size,seed=0,c=None): return land.leafmesh(np.asarray(P),np.asarray(D),size,land.leafmat(*(c or ((.030,.075,.016),(.09,.17,.04)))),seed,.7)
def vines(x0,x1,h,n=6,seed=0,per=420,grow=None):
    """ivy on a wall in the x,z plane at y=0 (leaves towards -y). returns object; grow(k 0..1) shows it climbing"""
    rn=np.random.default_rng(seed);P=[];D=[];st=[];bk=plain((.10,.075,.05),.9)
    for i in range(n):
        x=rn.uniform(x0,x1);z=0;a=rn.normal(0,.25);pts=[(x,-.03,0)];top=h*rn.uniform(.45,1)
        while z<top: a=a*.8+rn.normal(0,.30);x+=math.sin(a)*.45;z+=.45*math.cos(a);pts.append((x,-.04,z))
        st.append(tube(pts,.022,bk));pa=np.array(pts);m=int(per*top/h);u=rn.random(m)*(len(pa)-1.001);j=u.astype(int);p=pa[j]+(pa[j+1]-pa[j])*(u-j)[:,None];sp=(.55*(1-.55*p[:,2]/max(top,.1)))[:,None];p=p+rn.normal(0,1,(m,3))*[1,0,1]*sp;p[:,1]=-.05-rn.random(m)*.16;p[:,2]=np.maximum(p[:,2],.02);P.append(p);D.append(rn.normal(size=(m,3))*[.8,.5,.8]+[0,-.7,-.5])
    P=np.concatenate(P);D=np.concatenate(D);o=np.argsort(P[:,2]);P=P[o];D=D[o];q=leaves(P,D,.17,seed);e=par(st+[q],empty());full=_co_(q);vn=len(full)//len(P)
    def grow(k):
        z=np.repeat(P[:,2],vn);s=np.clip((k*h*1.12-z)/.9,0,1)[:,None];r=np.repeat(P,vn,0);q.data.vertices.foreach_set('co',(r+(full-r)*s).astype(np.float32).ravel());q.data.update()
        for t in st: t.data.bevel_factor_end=min(1,max(.001,k*1.1))
    return e,grow
def _co_(o): v=np.empty(len(o.data.vertices)*3,np.float32);o.data.vertices.foreach_get('co',v);return v.reshape(-1,3).copy()
def crackgrass(n,x,y,seed=0,h=.35,lines=1,mat=None):  # grass and weeds in lines, as in split asphalt
    rn=np.random.default_rng(seed);P=[]
    for i in range(int(n/60)):
        a=V((rn.uniform(*x),rn.uniform(*y),0));d=rn.uniform(0,6.28);l=rn.uniform(.5,2.5)
        for j in range(60): q=rn.random()*l;P.append((a.x+math.cos(d)*q+rn.normal(0,.05),a.y+math.sin(d)*q+rn.normal(0,.05),0))
    return land.blades(np.array(P),h,mat or land.grassmat((.05,.11,.02),(.19,.24,.06)),.007,.4,seed,5,.6)
@once
def roadmat(age=0):
    m,t,b=newmat('rd');N=t.nodes;L=t.links;tc=N.new('ShaderNodeTexCoord');n=N.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=.5;n.inputs['Detail'].default_value=9;L.new(tc.outputs['Object'],n.inputs[0]);q=N.new('ShaderNodeValToRGB');E=q.color_ramp.elements;E[0].position=.34;E[1].position=.7;E[0].color=(.030,.030,.032,1);E[1].color=(.075,.074,.072,1)
    if age: e=E.new(.60);e.color=(.07,.07,.05,1);E[2].position=.66;E[2].color=(.075,.10,.035,1)
    L.new(n.outputs[0],q.inputs[0]);v=N.new('ShaderNodeTexVoronoi');v.feature='DISTANCE_TO_EDGE';v.inputs['Scale'].default_value=.45 if age else .12;n2=N.new('ShaderNodeTexNoise');n2.inputs['Scale'].default_value=1.5;n2.inputs['Detail'].default_value=6;L.new(tc.outputs['Object'],n2.inputs[0]);mx=N.new('ShaderNodeMix');mx.data_type='VECTOR';mx.inputs['Factor'].default_value=.35;L.new(tc.outputs['Object'],mx.inputs[4]);L.new(n2.outputs['Color'],mx.inputs[5]);L.new(mx.outputs[1],v.inputs['Vector']);r=N.new('ShaderNodeValToRGB');r.color_ramp.elements[0].color=(.10,.10,.10,1);r.color_ramp.elements[1].position=.022 if age else .008;L.new(v.outputs[0],r.inputs[0]);x=N.new('ShaderNodeMix');x.data_type='RGBA';x.blend_type='MULTIPLY';x.inputs['Factor'].default_value=1 if age else .5;L.new(q.outputs[0],x.inputs[6]);L.new(r.outputs[0],x.inputs[7]);L.new(x.outputs[2],b.inputs['Base Color']);b.inputs['Roughness'].default_value=.78;g=N.new('ShaderNodeTexNoise');g.inputs['Scale'].default_value=120;L.new(tc.outputs['Object'],g.inputs[0]);_nm(b,L,g.outputs[0],.35,.004);return m
def lamp_(x,y,sd,on=0):
    m=plain((.05,.07,.06),.5,.4);g=glow((1,.72,.40),on) if on else plain((.6,.6,.55),.4);return par([cyl(.09,.06,7,m,(0,0,3.5)),tube([(0,0,6.9),(sd*.5,0,7.4),(sd*1.6,0,7.4)],.05,m),box(.7,.24,.12,m,(sd*1.8,0,7.38),bev=.04),box(.5,.18,.03,g,(sd*1.8,0,7.31),bev=0),cyl(.16,.13,.7,m,(0,0,.35))],empty((x,y,0)))
class Light3:  # traffic light on a pole, face to -y; set(0 red 1 amber 2 green None off)
    def __init__(s,loc,rz=0):
        k=plain((.06,.055,.03),.5);y=plain((.42,.28,.02),.5);s.M=[newmat('tl') for _ in range(3)];C=[(1,.03,.015),(1,.45,.02),(.03,1,.35)];P=[cyl(.075,.075,5,k,(0,0,2.5)),tube([(0,0,4.9),(-1.2,0,5.15),(-2.9,0,5.2)],.055,k),box(.34,.28,1.02,y,(-2.8,0,4.7),bev=.04)]
        for i,(m,t,b) in enumerate(s.M): b.inputs['Base Color'].default_value=(*[q*.10 for q in C[i]],1);b.inputs['Emission Color'].default_value=(*C[i],1);b.inputs['Emission Strength'].default_value=0;P+=[cyl(.105,.105,.04,m,(-2.8,-.15,5.0-.30*i),(90,0,0)),cyl(.13,.13,.20,k,(-2.8,-.22,5.02-.30*i),(90,0,0),caps=False)]
        s.e=par(P,empty(loc,(0,0,rz)))
    def set(s,i): [setattr(b.inputs['Emission Strength'],'default_value',14 if j==i else .0) for j,(m,t,b) in enumerate(s.M)]
def avenue(age=0,lit=0,seed=0,n=6,w=6.2,far=1,cars=1,gr=1.0,hmul=1.0,skip=()):
    """returns dict: B buildings, cars, road half width. The road is centred on x=0 from y=-12 to y=n*17"""
    D=dict(B=[],cars=[],V=[]);rn=np.random.default_rng(seed);L_=n*17;rm=roadmat(age);sl=plain((.33,.32,.30),.9) if not age else land.ground((.20,.20,.17),(.11,.14,.07),1.2,.02);sheet(lambda U,W_:((U-.5)*2*w,-14+W_*(L_+20),.0*U),3,3,rm,False)
    for s in(-1,1): box(4.0,L_+20,.16,sl,(s*(w+2),-14+(L_+20)/2,.08),bev=.02);box(.16,L_+20,.18,plain((.40,.40,.38),.9),(s*(w+.06),-14+(L_+20)/2,.09),bev=.02)
    wl=plain((.62,.61,.57) if not age else (.24,.24,.20),.8);yl=plain((.55,.36,.05) if not age else (.22,.17,.07),.8)
    if age<2: [box(.12,2.4,.006,wl,(s*w*.5,y,.004),bev=0) for s in(-1,1) for y in np.arange(-10,L_,6)];[box(.12,L_,.006,yl,(s*.14,L_/2-10,.004),bev=0) for s in(-1,1)]
    for i in range(n):
        for s in(-1,1):
            h=float(rn.uniform(16,34)*(1 if age<2 else .7))*hmul;ww=float(rn.uniform(13.5,16.4));
            if (i,s) in skip: continue
            b=Building((s*(w+4),i*17,0),-90*s,ww,h,12,int(rn.integers(5)),age,lit,seed*31+i*2+(s>0),broken=(0,.18,.6)[age]);D['B'].append(b)
            if age: v,g=vines(-ww/2+.5,ww/2-.5,h*(.55 if age<2 else .95),7 if age<2 else 11,seed*17+i*2+s,int(520*gr) if i<4 else 200);v.location=(s*(w+4)-s*.02,i*17,0);v.rotation_euler=(0,0,rad(-90*s));D['V'].append(g)
    for y in np.arange(4,L_,17):
        for s in(-1,1): lamp_(s*(w+.7),y,-s,lit*4)
    if cars:
        C=[(.50,.022,.012),(.06,.10,.17),(.45,.46,.47),(.02,.02,.022),(.10,.20,.14),(.55,.42,.10)]
        for i in range(cars*3):
            for s in(-1,1): e,d=autocar(C[(i*2+(s>0)+seed)%6],'NY %d'%(410+i*7+s) if 0 else 'UP 62',lights=0,seats=i<2);e.location=(s*(w-1.3),2+i*7.5+(2.5 if s>0 else 0),0);e.rotation_euler=(0,0,0 if s>0 else math.pi);D['cars'].append((e,d))
    if age: crackgrass(int(5200*gr),(-w,w),(-6,34),seed,.30 if age<2 else .6);crackgrass(int(3600*gr),(-w-4,-w),(-6,34),seed+1,.45);crackgrass(int(3600*gr),(w,w+4),(-6,34),seed+2,.45)
    if far:  # hazy towers closing the view
        hz=plain((.30,.34,.38) if not lit else (.012,.014,.022),1);[box(rn.uniform(9,16),6,rn.uniform(30,85)*(1 if age<2 else .45),hz,(x,L_+30+rn.uniform(0,30),20),bev=0) for x in np.arange(-60,61,13)]
    return D
def sapling(x,y,h,seed): return land.tree((x,y,0),h,seed,leaves=2600)
def rust(): return land.ground((.20,.075,.03),(.10,.05,.03),6,.01,.9)
def flamecard(w,h,loc,to,seed=0,s=9):  # licking fire on a card facing the camera; returns the noise time input
    m=bpy.data.materials.new('fire');m.use_nodes=True;t=m.node_tree;N=t.nodes;L=t.links;N.remove(N['Principled BSDF'])
    def M(op,a,b_=0,c=False):
        q=N.new('ShaderNodeMath');q.operation=op;q.use_clamp=c
        for i,v in enumerate((a,b_)): L.new(v,q.inputs[i]) if hasattr(v,'links') else setattr(q.inputs[i],'default_value',v)
        return q.outputs[0]
    tc=N.new('ShaderNodeTexCoord');sx=N.new('ShaderNodeSeparateXYZ');L.new(tc.outputs['Generated'],sx.inputs[0]);tm=N.new('ShaderNodeValue');cb=N.new('ShaderNodeCombineXYZ');L.new(M('MULTIPLY',sx.outputs[0],3.2*w/max(h,.1)),cb.inputs[0]);L.new(M('SUBTRACT',M('MULTIPLY',sx.outputs[1],2.0),M('MULTIPLY',tm.outputs[0],1.7)),cb.inputs[1]);L.new(M('ADD',M('MULTIPLY',tm.outputs[0],.5),seed*7.3),cb.inputs[2]);n=N.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=1.9;n.inputs['Detail'].default_value=7;n.inputs['Distortion'].default_value=.6;L.new(cb.outputs[0],n.inputs['Vector']);x=M('SUBTRACT',M('MULTIPLY',sx.outputs[0],2),1);ed=M('SUBTRACT',1,M('MULTIPLY',x,x));body=M('SUBTRACT',M('MULTIPLY',ed,1.15),M('MULTIPLY',sx.outputs[1],1.25));f=M('MULTIPLY',M('ADD',body,M('MULTIPLY',M('SUBTRACT',n.outputs[0],.5),2.3)),1.7,True);f=M('MULTIPLY',f,M('MULTIPLY',sx.outputs[1],14,True));q=N.new('ShaderNodeValToRGB');E=q.color_ramp.elements;E[0].color=(.35,.02,.002,1);E[1].color=(1,.62,.16,1);e=E.new(.5);e.color=(1,.20,.015,1);L.new(f,q.inputs[0]);em=N.new('ShaderNodeEmission');L.new(q.outputs[0],em.inputs[0]);L.new(M('MULTIPLY',f,s),em.inputs[1]);tr=N.new('ShaderNodeBsdfTransparent');k=N.new('ShaderNodeMixShader');L.new(M('MULTIPLY',f,1.8,True),k.inputs[0]);L.new(tr.outputs[0],k.inputs[1]);L.new(em.outputs[0],k.inputs[2]);L.new(k.outputs[0],N['Material Output'].inputs[0]);me=bpy.data.meshes.new('fc');me.from_pydata([(-w/2,0,0),(w/2,0,0),(w/2,h,0),(-w/2,h,0)],[],[(0,1,2,3)]);o=obj(me,m,loc);d=V(to)-V(loc);o.rotation_euler=(rad(90),0,math.atan2(d.y,d.x)+math.pi/2);return tm.outputs[0]
def voyager(sc=1):  # the probe: white dish 3.7 m, ten-sided body, booms, golden record. Dish looks to +z
    wt=plain((.74,.74,.72),.45);bk=plain((.02,.02,.022),.55,.2);al=plain((.55,.56,.58),.3,.9);gd=plain((.85,.52,.12),.20,1);P=[lathe([(0,.0),(.3,.02),(.8,.10),(1.3,.27),(1.83,.52),(1.85,.55),(1.82,.55),(1.28,.31),(.78,.14),(.3,.06),(0,.04)],wt,n=72),cyl(.16,.10,.35,wt,(0,0,1.22)),cyl(.28,.28,.04,al,(0,0,1.38))]
    P+=[tube([(1.05*math.cos(a),1.05*math.sin(a),.20),(.16*math.cos(a),.16*math.sin(a),1.25)],.018,al) for a in(0,2.09,4.19)];bd=cyl(.90,.90,.46,bk,(0,0,-.36),n=10);bd.data.polygons.foreach_set('use_smooth',[False]*len(bd.data.polygons));P.append(bd)
    for i in range(10): a=(i+.5)*math.pi/5;P.append(box(.44,.02,.36,[plain((.60,.50,.28),.35,.8),wt,bk,al][i%4],(.875*math.cos(a),.875*math.sin(a),-.36),(0,0,math.degrees(a)+90),bev=.01))
    a=.5*math.pi/5+0;rc=empty((.90*math.cos(-math.pi/2+math.pi/10*0),-.90,-.36),(90,0,0));R_=record();R_.parent=rc;R_.scale=[1]*3;P.append(rc)
    def truss(a,b_,r=.10,k=14):
        a,b_=V(a),V(b_);d=(b_-a);u=d.normalized();x=u.orthogonal().normalized();y=u.cross(x);C=[x*r,(-x*.5+y*.866)*r,(-x*.5-y*.866)*r];Q=[tube([a+c_,b_+c_*.6],.008,al) for c_ in C]
        for i in range(k): p=a+d*i/k;q=a+d*(i+1)/k;Q+=[tube([p+C[j],q+C[(j+1)%3]],.004,al) for j in range(3)]
        return Q
    P+=truss((.9,.1,-.3),(3.0,.5,-.5),.12,9)+truss((-.9,0,-.3),(-2.9,-.4,-.6),.12,9)+truss((-.2,.9,-.4),(-2.4,9.5,-1.4),.08,30);P+=[box(.42,.34,.34,wt,(3.15,.52,-.42),bev=.03),cyl(.09,.09,.5,bk,(3.25,.30,-.62),(70,0,20)),cyl(.12,.12,.42,wt,(3.0,.80,-.35),(80,0,0)),box(.26,.3,.3,al,(2.6,.40,-.70),bev=.02)]
    for i in range(3): p=V((-3.05-i*.55,-.42-.08*i,-.62));P.append(cyl(.20,.20,.48,bk,p,(0,90,8)));P+=[box(.46,.01,.14,bk,p+V((0,.25*math.cos(j*1.05),.25*math.sin(j*1.05))),(j*60+90,0,8),bev=0) for j in range(6)]
    P+=[tube([(.2,-.8,-.55),(2.2,-6.5,-3.6)],.010,al),tube([(-.2,-.8,-.55),(-3.8,-6.0,-3.4)],.010,al)];e=par(P,empty());e.scale=[sc]*3;e['rec']=1;return e
def record():  # gold disc 30 cm across, drawing on its cover (our own simple marks), faces +z
    f='vo_rec.png'
    if not os.path.exists(MY+f):
        S=1400;im=Image.new('L',(S,S),205);d=ImageDraw.Draw(im);c=S//2
        for r in range(150,650,5): d.ellipse((c-r,c-r,c+r,c+r),outline=170 if (r//5)%2 else 215,width=2)
        d.ellipse((c-140,c-140,c+140,c+140),fill=214,outline=120,width=6)
        for a,l in zip(np.linspace(0,6.28,15)[:-1],(210,150,240,120,190,260,140,230,170,250,130,200,160,220)): d.line((c,c+0,c+l*math.cos(a)*.52,c+l*math.sin(a)*.52),fill=95,width=5)
        d.ellipse((c-14,c-14,c+14,c+14),fill=60);im.save(MY+f)
    m,t,b=newmat('rec');N=t.nodes;L=t.links;tc=N.new('ShaderNodeTexCoord');mp=N.new('ShaderNodeMapping');mp.inputs['Location'].default_value=(.5,.5,0);mp.inputs['Scale'].default_value=(1/.31,1/.31,1);L.new(tc.outputs['Object'],mp.inputs[0]);i=N.new('ShaderNodeTexImage');i.image=im_(f,'Non-Color');L.new(mp.outputs[0],i.inputs[0]);b.inputs['Base Color'].default_value=(.90,.52,.12,1);b.inputs['Metallic'].default_value=1;b.inputs['Roughness'].default_value=.20;b.inputs['Anisotropic'].default_value=.5;_nm(b,L,i.outputs[0],.6,.0012);d_=cyl(.152,.152,.006,m,(0,0,.004),n=96);return par([d_,cyl(.158,.158,.003,plain((.7,.42,.12),.35,1),(0,0,.0005),n=96)]+[cyl(.006,.006,.004,plain((.5,.5,.5),.3,1),(.143*math.cos(a),.143*math.sin(a),.008)) for a in(0,1.57,3.14,4.71)],empty())
