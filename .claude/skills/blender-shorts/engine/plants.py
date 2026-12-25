"""Flowers, blossom, fruit, crops and honey, plus the honey bee. Macro models are in millimetres (scale .001 for real size).  from plants import *"""
from bugs import *
from bugs import _nm
import land
@once
def petalmat(c1,c2,R=9,vein=.4,sss=.4):  # c2 at the heart, c1 at the tips
    m,t,b=newmat('pet');N=t.nodes;L=t.links;tc=N.new('ShaderNodeTexCoord');ln=N.new('ShaderNodeVectorMath');ln.operation='LENGTH';L.new(tc.outputs['Object'],ln.inputs[0]);r=N.new('ShaderNodeMapRange');r.inputs[1].default_value=R*.2;r.inputs[2].default_value=R;L.new(ln.outputs['Value'],r.inputs[0]);x=N.new('ShaderNodeMix');x.data_type='RGBA';x.inputs[6].default_value=(*c2,1);x.inputs[7].default_value=(*c1,1);L.new(r.outputs[0],x.inputs['Factor']);w=N.new('ShaderNodeValue');w.name='wilt';y=N.new('ShaderNodeMix');y.data_type='RGBA';y.inputs[7].default_value=(.16,.085,.035,1);L.new(w.outputs[0],y.inputs['Factor']);w.outputs[0].default_value=0;L.new(x.outputs[2],y.inputs[6]);L.new(y.outputs[2],b.inputs['Base Color']);b.inputs['Subsurface Weight'].default_value=sss;b.inputs['Subsurface Scale'].default_value=.06*R;b.inputs['Roughness'].default_value=.55;n=N.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=11/R;L.new(tc.outputs['Object'],n.inputs[0]);_nm(b,L,n.outputs[0],vein,.022*R);return m
def petals(n,R,mat,wd=.25,rings=1,seed=0,cup=1.0,r0=.2,round_=.8,notch=0):  # cup 1 = flat dish, 2 = deep bowl
    rn=np.random.default_rng(seed);v=[];F=[]
    for ring in range(rings):
        for i in range(n):
            a=(i+ring*.5)*2*math.pi/n+rn.normal(0,.04);o0=len(v);nu,nv=12,8;l=R*(1-.12*ring)*rn.uniform(.93,1.05);tw=rn.normal(0,.10)
            for j in range(nu+1):
                u=j/nu;w=wd*R*math.sin(math.pi*min(1,.12+u*round_))**.75
                for k in range(nv+1): s=k/nv*2-1;uu=u-(notch*(1-abs(s))**2*.18 if j==nu else 0);z=R*(.17*cup*math.sin(uu*2.2)+.055*ring-.18*uu*uu*(2-cup)-.033*(1-s*s)+tw*s*wd+.013*math.sin(k*2.0+i));q=V((r0*R+uu*(l-r0*R),s*w,z));v.append((q.x*math.cos(a)-q.y*math.sin(a),q.x*math.sin(a)+q.y*math.cos(a),q.z))
            for j in range(nu):
                for k in range(nv): q=o0+j*(nv+1)+k;F.append((q,q+1,q+nv+2,q+nv+1))
    me=bpy.data.meshes.new('pet');me.from_pydata(v,[],F);return obj(me,mat,smooth=True)
def daisy(n=13,c1=(.92,.90,.86),c2=(.86,.55,.62),R=9,seed=0,eye=((.80,.46,.04),(.95,.68,.12)),stem=1,fine=1):
    rn=np.random.default_rng(seed);P=[petals(n,R,petalmat(c1,c2,R),2.3/9*(9/n)**.3,2 if fine else 1,seed)];ym=plain(eye[0],.7);y2=plain(eye[1],.8);k=R/9;P.append(ball(2.7*k,plain(tuple(q*.6 for q in eye[0]),.8),(0,0,.4*k),(1,1,.55)));m=int(230*fine)
    if fine:
        for i in range(m): f=i/m;a=i*2.39996;q=2.6*math.sqrt(f);z=.4+2.7*.55*math.sqrt(max(0,1-(q/2.75)**2));h=.5+.35*rn.random();o=cyl(.10*k,.07*k,h*k,ym,(q*k*math.cos(a),q*k*math.sin(a),(z+h/2)*k),(-math.degrees(q*.12*math.sin(a)),math.degrees(q*.12*math.cos(a)),0),n=6);P+=[o,ball(.13*k,y2,(q*k*math.cos(a),q*k*math.sin(a),(z+h)*k))] if i%2 else [o]
    if stem: P.append(limb([(0,0,0),(.6*k,.3*k,-9*k),(0,1.5*k,-stem*24*k)],[1.0*k,.8*k,.8*k],plain((.10,.20,.05),.6)))
    return par(P,empty())
def blossom(R=11,seed=0,pink=.5):  # apple or pear blossom, opens to +z
    rn=np.random.default_rng(seed);P=[petals(5,R,petalmat((.93,.90,.90),(.90,lr(.88,.52,pink),lr(.86,.62,pink)),R),.50,1,seed,1.25,.14,.86)];st=plain((.72,.80,.55),.6);an=plain((.86,.62,.16),.7)
    for i in range(20): a=i*2.399;q=R*(.10+.05*(i%3));h=R*(.36+.10*rn.random());p=V((q*math.cos(a)*1.9,q*math.sin(a)*1.9,h));P+=[limb([(q*.4*math.cos(a),q*.4*math.sin(a),0),(q*math.cos(a),q*math.sin(a),h*.6),p],[.028*R,.018*R,.014*R],st,None,3),ball(.035*R,an,p,(1,1,.75))]
    P.append(limb([(0,0,.05*R),(0,0,-.3*R),(.05*R,.1*R,-1.2*R)],[.07*R,.05*R,.04*R],plain((.16,.26,.08),.6)));return par(P,empty())
def bee(sc=1,fine=1,pollen=1,c=(.52,.26,.05),band=(.40,.17,.025),dark=(.018,.011,.007),shine=.30,thin=1.0,pose='fly',loc=(0,0,0),big=0,metal=0):
    """honey bee about 13 mm long, nose to -y. pose fly / sit (feet at z=-3.1). Change the colours for other kinds. big=1 = fat and furry"""
    R=empty(loc);B=empty();B.parent=R;D={};bk=shell(dark,tuple(q*2.6+.01 for q in dark),5,shine,.3,30,.4) if not metal else plain(dark,.22,.85,1);f1=furmat(c,.6,.4);f2=furmat(tuple(min(1,q*1.5+.05) for q in c),.6,.35);fk=furmat((.05,.03,.02),.6,.4);lg=shell((.030,.018,.010),(.09,.05,.025),8,.4,.2,30,.3)
    th=ball(1,bk,(0,0,0),(1.95*thin,2.15,1.80*thin));th.parent=B;fur(th,int(9000*fine*(1+big)),.95+.5*big,.020,f1,(0,.5,.2),.30,1,None,.10,B);fur(th,int(3000*fine),1.25+.6*big,.016,f2,(0,.4,.4),.22,2,None,.12,B)
    # abdomen with rings
    m,t,b=newmat('abd');N=t.nodes;L=t.links;tc=N.new('ShaderNodeTexCoord');sx=N.new('ShaderNodeSeparateXYZ');L.new(tc.outputs['Object'],sx.inputs[0]);n=N.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=2.2;L.new(tc.outputs['Object'],n.inputs[0]);mu=N.new('ShaderNodeMath');mu.operation='MULTIPLY_ADD';mu.inputs[1].default_value=1/1.25;L.new(sx.outputs[2],mu.inputs[0]);jj=N.new('ShaderNodeMath');jj.operation='MULTIPLY';jj.inputs[1].default_value=.16;L.new(n.outputs[0],jj.inputs[0]);L.new(jj.outputs[0],mu.inputs[2]);fr=N.new('ShaderNodeMath');fr.operation='FRACT';L.new(mu.outputs[0],fr.inputs[0]);q=N.new('ShaderNodeValToRGB');E=q.color_ramp.elements;E[0].position=.46;E[1].position=.60;E[0].color=(*band,1);E[1].color=(*dark,1);L.new(fr.outputs[0],q.inputs[0]);L.new(q.outputs[0],b.inputs['Base Color']);b.inputs['Roughness'].default_value=.30;b.inputs['Coat Weight'].default_value=.5;b.inputs['Metallic'].default_value=.8*metal;b.inputs['Subsurface Weight'].default_value=.12;b.inputs['Subsurface Scale'].default_value=.4
    pr_=[(0,0),(.35,.02),(.9,.25)]
    for i in range(6): z=.55+i*1.20;r=(1.75,2.05,2.05,1.80,1.35,.75)[i]*(1+.25*big)*thin;pr_+=[(r*.95,z),(r,z+.35),(r*.995,z+.95),(r*.93,z+1.16)]
    pr_+=[(.25,7.9),(0,8.05)];ab=lathe(pr_,m,n=56);ab.parent=B;ab.location=(0,1.95,-.1);ab.rotation_euler=(rad(-90-16),0,0);D['belly']=ab;fur(ab,int(5200*fine*(1+1.5*big)),.42+.6*big,.013,f1 if not big else f1,(0,1,-.25),.62,3,(lambda P:np.clip(.25+1.0*(np.abs(((P[:,1]-1.95)/1.2)%1-.15)<.22),0,1)),.08,B);fur(ab,int(2500*fine),.35,.012,fk,(0,1,-.25),.7,4,None,.08,B)
    # head
    H=empty((0,-2.35,-.35));H.parent=B;D['head']=H;hd=ball(1,bk,(0,-.55,-.15),(1.45,.80,1.50));hd.parent=H;ey=eyemat((.012,.007,.005),(.09,.05,.03),17)
    for s in(-1,1):
        e=ball(1,ey,(s*1.25,-.62,.10),(.42,.60,1.05));e.rotation_euler=(rad(8),rad(s*-10),rad(s*14));e.parent=H;fur(e,int(260*fine),.22,.008,f2,(0,-.3,.6),.3,5,None,.05,H)
        a0=V((s*.30,-1.30,.10));a1=V((s*.95,-1.85,1.05));a2=V((s*1.65,-3.1,.65));limb([a0,(a0+a1)/2,a1],[.10,.09,.10],lg,H);limb([a1,(a1+a2)/2+V((0,0,.18)),a2],[.12,.125,.10],shell((.02,.013,.009),(.05,.03,.02),14,.5,.3,30,.1),H);limb([V((s*.32,-1.12,-1.32)),V((s*.12,-1.42,-1.62)),V((s*.02,-1.45,-1.72))],[.14,.12,.04],shell((.10,.045,.015),(.2,.09,.03),6,.35,.2,20,.4),H)
    for i in range(3): o=ball(.13,ey,((i-1)*.30,-.72,1.30-.12*(i!=1)));o.parent=H
    fur(hd,int(3200*fine),.62,.014,f2,(0,-.5,.5),.25,6,lambda P:(np.abs(P[:,0])<1.05)*1.0,.10,H);tg=limb([(0,-1.2,-1.45),(0,-1.45,-2.1),(0,-1.5,-2.7)],[.12,.09,.05],shell((.12,.05,.015),None,6,.3,.2,20,.4),H);D['tongue']=tg
    # wings: front pair and back pair
    O1=[(0,.50),(.15,.62),(.45,.74),(.80,.82),(.95,.74),(1.0,.58),(.93,.38),(.75,.24),(.45,.20),(.18,.34)];V1=[([(0,.5),(.3,.655),(.62,.755),(.78,.79)],15),([(.02,.49),(.3,.60),(.60,.70),(.76,.78)],10),([(.05,.47),(.40,.44),(.72,.42),(.95,.44)],9),([(.05,.45),(.25,.33),(.45,.24)],8),([(.40,.44),(.40,.23)],7),([(.40,.44),(.47,.655)],7),([(.60,.70),(.62,.43)],7),([(.62,.55),(.80,.56),(.80,.42)],7),([(.76,.78),(.80,.56)],7),([(.47,.56),(.62,.55)],7)]
    O2=[(0,.5),(.2,.62),(.55,.70),(.9,.66),(1,.54),(.88,.38),(.55,.28),(.22,.34)];V2=[([(0,.5),(.4,.63),(.9,.62)],13),([(.05,.48),(.5,.47),(.95,.50)],9),([(.05,.46),(.35,.38),(.6,.30)],8),([(.45,.635),(.5,.47)],7)]
    mt,op=wingmat(wingtex('bee1',smooth_loop(O1),V1),(.12,.06,.02),.03);mt2,op2=wingmat(wingtex('bee2',smooth_loop(O2),V2),(.12,.06,.02),.03);t_=mt2.node_tree
    def two(s): a=wingmesh(O1,9.0,5.0,mt,s,.05);b_=wingmesh(O2,6.4,3.9,mt2,s,.05);b_.location=(0,1.1,-.10);b_.rotation_euler=(0,0,rad(-16*s));return par([a,b_],empty())
    W=Wings(B,[((1.25,-.35,1.25),two)],mt,op);D['wings']=W;sb,ss=W.beat,W.still
    def setop(v): op2.outputs[0].default_value=v
    def hide():
        for g,sd,e,o in W.G: [setattr(q,'hide_render',o.hide_render) for q in o.children]
    def beat(ph,**k): sb(ph,**{**dict(mid=20,amp=60),**k});setop(op.outputs[0].default_value);hide()
    def still(*a,**k): ss(*a,**k);setop(1);hide()
    W.beat=beat;W.still=still
    # legs
    def leg(P_,r,last=0):
        P_=[V(p) for p in P_]
        for i in range(len(P_)-1): o=limb([P_[i],(P_[i]+P_[i+1])/2+V((0,0,.06)),P_[i+1]],[r[i],r[i]*1.12,r[i+1]],lg,B);ball(r[i+1]*1.1,lg,P_[i+1]).parent=B
        return P_
    pm=plain((.86,.50,.06),.9)
    for s in(-1,1):
        if pose=='fly': A=[(s*.9,-1.0,-1.3),(s*1.7,-1.9,-2.3),(s*1.5,-2.3,-3.7),(s*1.1,-1.8,-4.8)];C=[(s*1.1,.2,-1.5),(s*2.3,.6,-2.5),(s*2.2,1.5,-3.9),(s*1.7,2.5,-4.9)];Z=[(s*1.0,1.3,-1.3),(s*2.0,2.7,-2.1),(s*2.1,4.3,-3.3),(s*1.7,5.9,-4.3)]
        else: A=[(s*.9,-1.0,-1.2),(s*2.2,-2.1,-.9),(s*2.9,-2.9,-2.3),(s*3.3,-3.8,-3.1)];C=[(s*1.1,.2,-1.4),(s*3.0,.4,-.7),(s*4.0,.8,-2.2),(s*4.7,1.4,-3.1)];Z=[(s*1.0,1.3,-1.2),(s*2.7,2.6,-.5),(s*3.5,4.0,-2.0),(s*4.0,5.4,-3.1)]
        leg(A,[.28,.22,.17,.09]);leg(C,[.30,.23,.18,.09]);Z=leg(Z,[.34,.40,.24,.10])
        if pollen:
            p=Z[1].lerp(Z[2],.55);o=ball(.72,pm,p+V((s*.25,0,0)),(.62,1.25,.9));o.rotation_euler=(rad(-38),0,0);o.parent=B;rn=np.random.default_rng(3);me=o.data
            for v in me.vertices: v.co*=1+.10*noise.noise(v.co*4)
        for P_ in(A,C): 
            o=limb([P_[1],(V(P_[1])+V(P_[2]))/2,P_[2]],[.02]*3,lg,B);fur(o,int(140*fine),.40,.010,f2,(0,0,-1),.4,7,None,.05,B) if fine>.3 else None
    if pollen and fine>.3:  # grains caught in the fur
        rn=np.random.default_rng(8);v=[]
        for i in range(150): d=V(rn.normal(0,1,3)).normalized();ball(.085,pm,V((d.x*2.35,d.y*2.5,d.z*2.2))).parent=B
    R.scale=[sc]*3;return R,D
# ---------- fruit and crops, metres ----------
@once
def skinfruit(c1,c2,streak=(1,1,9),r=.28,sp=(.8,.7,.45),sps=60,coat=.6):
    m,t,b=newmat('fr');N=t.nodes;L=t.links;tc=N.new('ShaderNodeTexCoord');mp=N.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=(30*streak[0],30*streak[1],30/streak[2]);L.new(tc.outputs['Object'],mp.inputs[0]);n=N.new('ShaderNodeTexNoise');n.inputs['Detail'].default_value=7;L.new(mp.outputs[0],n.inputs['Vector']);n.inputs['Scale'].default_value=1.4;q=N.new('ShaderNodeValToRGB');q.color_ramp.elements[0].position=.38;q.color_ramp.elements[1].position=.62;q.color_ramp.elements[0].color=(*c1,1);q.color_ramp.elements[1].color=(*c2,1);L.new(n.outputs[0],q.inputs[0]);v=N.new('ShaderNodeTexVoronoi');v.inputs['Scale'].default_value=sps*4;L.new(tc.outputs['Object'],v.inputs['Vector']);s=N.new('ShaderNodeMath');s.operation='LESS_THAN';s.inputs[1].default_value=.13;L.new(v.outputs[0],s.inputs[0]);x=N.new('ShaderNodeMix');x.data_type='RGBA';x.inputs[7].default_value=(*sp,1);k=N.new('ShaderNodeMath');k.operation='MULTIPLY';k.inputs[1].default_value=.55;L.new(s.outputs[0],k.inputs[0]);L.new(k.outputs[0],x.inputs['Factor']);L.new(q.outputs[0],x.inputs[6]);L.new(x.outputs[2],b.inputs['Base Color']);b.inputs['Roughness'].default_value=r;b.inputs['Coat Weight'].default_value=coat;b.inputs['Subsurface Weight'].default_value=.12;b.inputs['Subsurface Scale'].default_value=.01;return m
def share(e):  # list of mesh children, to repeat a fruit many times cheaply
    return [(o.data,o.matrix_local.copy() if 0 else (o.location.copy(),o.rotation_euler.copy(),o.scale.copy())) for o in e.children]
def copy(S_,loc,rot=(0,0,0),sc=1):
    e=empty(loc,rot);e.scale=[sc]*3
    for d,(l,r,s) in S_: o=link(bpy.data.objects.new('c',d));o.location=l;o.rotation_euler=r;o.scale=s;o.parent=e
    return e
def apple(c1=(.42,.018,.012),c2=(.62,.16,.03),R=.04):
    pr=[(0,-.60),(.16,-.66),(.30,-.74),(.52,-.70),(.74,-.50),(.92,-.15),(1.0,.18),(.97,.48),(.82,.72),(.58,.84),(.34,.80),(.18,.68),(.07,.52),(0,.48)];s=PC(np.linspace(0,1,len(pr)),pr);P=[tuple(q) for q in s(np.linspace(0,1,40))];P=[(max(0,a)*R,b*R) for a,b in P];o=lathe(P,skinfruit(c1,c2));o.data.transform(Matrix.Translation((0,0,.73*R)))
    for v in o.data.vertices: a=math.atan2(v.co.y,v.co.x);k=1+.022*math.sin(a*5)*(1-abs(v.co.z/R-.8)*.3);v.co.x*=k;v.co.y*=k
    return par([o,limb([(0,0,1.18*R),(.05*R,0,1.55*R),(.16*R,.04*R,1.95*R)],[.055*R,.042*R,.06*R],plain((.12,.07,.035),.8))],empty())
def pear(R=.036):
    pr=[(0,-1.0),(.2,-1.05),(.6,-.95),(.95,-.55),(1.0,-.1),(.86,.45),(.60,.95),(.46,1.35),(.34,1.62),(.15,1.72),(0,1.68)];s=PC(np.linspace(0,1,len(pr)),pr);o=lathe([(max(0,a)*R,(b+1.05)*R) for a,b in s(np.linspace(0,1,40))],skinfruit((.42,.42,.08),(.62,.55,.16),(1,1,2),.38,(.35,.25,.08),80,.3));return par([o,limb([(0,0,2.7*R),(.05*R,0,3.1*R),(.2*R,0,3.5*R)],[.05*R,.045*R,.06*R],plain((.12,.07,.035),.8))],empty())
def melon(R=.085):  # cantaloupe with a net
    me=bpy.data.meshes.new('me');bm=bmesh.new();bmesh.ops.create_uvsphere(bm,u_segments=96,v_segments=48,radius=R);bm.to_mesh(me);bm.free()
    for v in me.vertices: a=math.atan2(v.co.y,v.co.x);k=1-.028*abs(math.cos(a*5))**6;v.co.x*=k;v.co.y*=k;v.co.z=v.co.z*.95+R*.95
    m,t,b=newmat('mel');N=t.nodes;L=t.links;tc=N.new('ShaderNodeTexCoord');n=N.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=30;L.new(tc.outputs['Object'],n.inputs[0]);ad=N.new('ShaderNodeMix');ad.data_type='VECTOR';ad.inputs['Factor'].default_value=.02;L.new(tc.outputs['Object'],ad.inputs[4]);L.new(n.outputs['Color'],ad.inputs[5]);v=N.new('ShaderNodeTexVoronoi');v.feature='DISTANCE_TO_EDGE';v.inputs['Scale'].default_value=95;L.new(ad.outputs[1],v.inputs['Vector']);q=N.new('ShaderNodeValToRGB');q.color_ramp.elements[0].position=.04;q.color_ramp.elements[1].position=.14;q.color_ramp.elements[0].color=(.62,.52,.34,1);q.color_ramp.elements[1].color=(.36,.34,.13,1);L.new(v.outputs[0],q.inputs[0]);L.new(q.outputs[0],b.inputs['Base Color']);b.inputs['Roughness'].default_value=.75;iv=N.new('ShaderNodeInvert');L.new(q.outputs[0],iv.inputs['Color']);_nm(b,L,q.outputs[0],.8,.0016)
    return par([obj(me,m,smooth=True),limb([(0,0,1.86*R),(.02*R,0,2.02*R),(.10*R,0,2.15*R)],[.07*R,.05*R,.06*R],plain((.22,.20,.10),.8))],empty())
def almond(L_=.024):
    me=bpy.data.meshes.new('al');bm=bmesh.new();bmesh.ops.create_uvsphere(bm,u_segments=32,v_segments=20,radius=1);bm.to_mesh(me);bm.free()
    for v in me.vertices: x,y,z=v.co;k=.62*(1-.38*z)*(1+.03*noise.noise(V((x*9,y*9,z*2))));v.co=(x*k*L_*.5,y*k*L_*.5*.62,(z+.0)*L_*.5)
    return par([obj(me,skinfruit((.20,.085,.03),(.34,.17,.07),(3,3,10),.6,(.4,.22,.1),100,0),smooth=True)],empty())
def ricegrain(): 
    me=bpy.data.meshes.new('ri');bm=bmesh.new();bmesh.ops.create_uvsphere(bm,u_segments=10,v_segments=8,radius=1);bm.to_mesh(me);bm.free()
    for v in me.vertices: v.co=(v.co.x*.0011,v.co.y*.0011,v.co.z*.0036)
    return obj(me,plain((.80,.78,.72),.45,0,.3),smooth=True)
def cob(L_=.19,husk=1):
    km=[plain((.86,.52,.05),.28,0,.6),plain((.92,.62,.10),.28,0,.6)];me=bpy.data.meshes.new('k');bm=bmesh.new();bmesh.ops.create_icosphere(bm,subdivisions=2,radius=1);bm.to_mesh(me);bm.free();me.polygons.foreach_set('use_smooth',[True]*len(me.polygons));me.materials.append(km[0]);m2=me.copy();m2.materials.clear();m2.materials.append(km[1]);P=[];n=38;k=16
    for i in range(n):
        u=i/(n-1);r=.021*(1-.0*u)*math.sqrt(max(.05,1-max(0,(u-.62)/.40)**2))
        for j in range(k): a=2*math.pi*(j+.5*(i%2)*0)/k;o=link(bpy.data.objects.new('k',me if (i*7+j*3)%5 else m2));o.location=(r*math.cos(a),r*math.sin(a),u*L_);o.rotation_euler=(0,0,a);o.scale=(.0052,.0043*r/.021,.0029);P.append(o)
    P.append(cyl(.019,.012,L_*.95,km[1],(0,0,L_*.47)))
    if husk:
        gm=plain((.30,.42,.12),.6);
        for i in range(6):
            a=i*math.pi/3+.3;v=[];F=[]
            for u in range(13):
                q=u/12;w=.030*math.sin(math.pi*min(1,.18+q*.84))**.8;r=.024+.050*q**1.9;z=-.014+L_*(.46*q-.06*q*q)
                for s in(-1,0,1): v.append(((r+.004*abs(s))*math.cos(a)-s*w*math.sin(a),(r+.004*abs(s))*math.sin(a)+s*w*math.cos(a),z))
            for u in range(12): F+=[(u*3,u*3+1,u*3+4,u*3+3),(u*3+1,u*3+2,u*3+5,u*3+4)]
            me=bpy.data.meshes.new('h');me.from_pydata(v,[],F);P.append(obj(me,gm,smooth=True))
    return par(P,empty())
def wheat(H=.85,seed=0):  # one stalk as a single mesh, so it can be repeated thousands of times
    rn=np.random.default_rng(seed);v=[];F=[];lean=rn.uniform(.05,.16)
    def tb(P,r0,r1,n=4):
        o0=len(v)
        for i,p in enumerate(P):
            r=lr(r0,r1,i/(len(P)-1))
            for j in range(n): a=2*math.pi*j/n;v.append((p[0]+r*math.cos(a),p[1]+r*math.sin(a),p[2]))
        for i in range(len(P)-1):
            for j in range(n): F.append((o0+i*n+j,o0+i*n+(j+1)%n,o0+(i+1)*n+(j+1)%n,o0+(i+1)*n+j))
    pt=lambda z:(lean*(z/H)**2.6*H*1.2,0,z);tb([pt(z) for z in np.linspace(0,H,8)],.0017,.0012)
    for i in range(18):
        z=H-.095+i*.0056;b=V(pt(z))
        for s in(-1,1): d=V((s*math.cos(i*1.57)*.6,s*math.sin(i*1.57)*.6,1)).normalized();tb([b+d*q for q in(0,.004,.009,.012)],.0008,.0022 if i<17 else .001);tb([b+d*.011,b+d*.045,b+d*.085+V((.004,0,0))],.0004,.0001,3)
    for i in range(3): z=H*(.25+.2*i);a=rn.uniform(0,6.28);b=V(pt(z));k=len(v);dd=V((math.cos(a),math.sin(a),.8));sd=V((-math.sin(a),math.cos(a),0))*.004;v.extend([tuple(b-sd),tuple(b+sd),tuple(b+dd*.10+sd*.8),tuple(b+dd*.10-sd*.8),tuple(b+dd*.13+V((math.cos(a)*.08,math.sin(a)*.08,-.05)))]);F.extend([(k,k+1,k+2,k+3),(k+3,k+2,k+4)])
    me=bpy.data.meshes.new('wh');me.from_pydata(v,[],F);m,t,b=newmat('whm');g=t.nodes.new('ShaderNodeObjectInfo');q=t.nodes.new('ShaderNodeValToRGB');q.color_ramp.elements[0].color=(.46,.27,.08,1);q.color_ramp.elements[1].color=(.72,.48,.18,1);t.links.new(g.outputs['Random'],q.inputs[0]);t.links.new(q.outputs[0],b.inputs['Base Color']);b.inputs['Roughness'].default_value=.6;me.materials.append(m);return me
@once
def honeymat():
    m,t,b=newmat('hon');b.inputs['Base Color'].default_value=(.95,.42,.03,1);b.inputs['Transmission Weight'].default_value=.75;b.inputs['Roughness'].default_value=.06;b.inputs['IOR'].default_value=1.45;b.inputs['Emission Color'].default_value=(.9,.30,.01,1);b.inputs['Emission Strength'].default_value=.10;b.inputs['Coat Weight'].default_value=1;return m
