# Shops, food and signs: supermarket aisle, bakery, loaf, burger, trolley, a trillion-dollar note, giant cubes of cash. Own drawings, no real brands or currency.
from kit import *
from kit import _nm
from money import *
import random
import numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageFilter
FT=lambda s,n='DejaVuSans-Bold':ImageFont.truetype(f'/usr/share/fonts/truetype/dejavu/{n}.ttf',s)
def sign(name,lines,w=512,h=256,c=(235,230,220),ink=(30,30,34),border=None,font='DejaVuSans-Bold',pad=.07):
    """picture with centred text; lines = [(text, size[, colour]), ...]. Returns the file. Use with pic(w,h,file,loc)"""
    f=MY+'sg_'+name+'.png';im=Image.new('RGB',(w,h),c);d=ImageDraw.Draw(im);H=[(FT(l[1],font),l) for l in lines];T_=sum(l[1]*1.16 for l in lines);y=h/2-T_/2
    if border: b=int(min(w,h)*pad*.45);d.rectangle((b,b,w-b,h-b),outline=border,width=max(3,b//2))
    for fo,l in H: d.text((w/2,y+l[1]*.58),l[0],font=fo,fill=l[2] if len(l)>2 else ink,anchor='mm');y+=l[1]*1.16
    im.save(f);return f
def shelfmat(): return plain((.62,.63,.62),.38)
_G=[]
def goods():  # the things on the shelves: tins, boxes, bottles, jars, bags; each one a single mesh that gets repeated
    if _G: return _G
    R=_G;C=[(.55,.07,.05),(.05,.20,.42),(.62,.42,.06),(.08,.30,.14),(.50,.18,.05),(.30,.08,.28),(.62,.60,.54),(.06,.32,.36)]
    def lab(i,k):
        f=MY+f'goods{i}_{k}.png'
        if not os.path.exists(f):
            r=np.random.default_rng(i*7+k);c=tuple(int(255*q**.45) for q in C[i]);c2=tuple(int(255*q**.45) for q in C[(i+3)%8]);im=Image.new('RGB',(512,512),c);d=ImageDraw.Draw(im);d.rectangle((0,330,512,400),fill=c2)
            if k==0: d.ellipse((130,70,382,322),fill=(240,234,216));d.ellipse((190,130,322,262),fill=c2)
            else: d.rectangle((60,60,452,200),fill=(240,234,216));[d.rectangle((90,90+j*34,90+int(r.integers(150,320)),106+j*34),fill=c) for j in range(3)];d.polygon([(256,220),(330,320),(182,320)],fill=c2)
            im.save(f)
        return f
    def m(i,k):
        q,t,b=newmat('gd');a=t.nodes.new('ShaderNodeTexImage');a.image=bpy.data.images.load(lab(i,k),check_existing=True);t.links.new(a.outputs[0],b.inputs['Base Color']);b.inputs['Roughness'].default_value=.42;return q
    def bx(w,d,h,mt):
        me=bpy.data.meshes.new('gb');v=[(x*w/2,y*d/2,z*h) for z in(0,1) for x,y in((-1,-1),(1,-1),(1,1),(-1,1))];F=[(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7),(4,5,6,7)];me.from_pydata(v,[],F);u=me.uv_layers.new()
        for p in me.polygons:
            for l,q in zip(p.loop_indices,((0,0),(1,0),(1,1),(0,1))): u.data[l].uv=q
        return stash(obj(me,mt))
    def can(r,h,mt,top=.0):
        n=28;v=[];F=[];pr=[(r,0),(r,h),(r*.94,h+.003),(0,h+.002)] if not top else [(r,0),(r,h*.62),(r*.42,h*.80),(r*.40,h),(0,h)];me=bpy.data.meshes.new('gc')
        for a,z in pr: v+=[(a*math.cos(2*math.pi*j/n),a*math.sin(2*math.pi*j/n),z) for j in range(n)]
        F=[(i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j) for i in range(len(pr)-1) for j in range(n)];me.from_pydata(v,[],F);u=me.uv_layers.new()
        for p in me.polygons:
            j=p.index%n;i=p.index//n
            for l,q in zip(p.loop_indices,((j,0),(j+1,0),(j+1,1),(j,1))): u.data[l].uv=(q[0]/n*2,q[1] if i==0 else .02)
        me.materials.append(mt);me.polygons.foreach_set('use_smooth',[True]*len(me.polygons));o=link(bpy.data.objects.new('gc',me));return stash(o)
    for i in range(8): k=i%2;R.append((bx(.12+.02*(i%3),.06,.20+.02*(i%2),m(i,1)),.135+.02*(i%3),.24) if i%4<2 else (can(.036,.10,m(i,k)),.080,.11) if i%4==2 else (can(.038,.24,m(i,k),1),.085,.25))
    return R
def gondola(loc=(0,0,0),rz=0,L=6,H=1.95,n=5,fill=1.0,seed=0,skip=()):
    """shelving that faces -y before rotation; fill 0..1 = how much is left. Price strips on every shelf edge."""
    e=empty(loc,(0,0,rz));s=shelfmat();rn=np.random.default_rng(seed);P=[box(L,.03,H,plain((.50,.51,.50),.5),(0,.24,H/2),bev=0),box(L,.50,.12,plain((.10,.11,.12),.5),(0,0,.06),bev=.004)];G=goods();B=[([],[]) for _ in G];strip=plain((.62,.50,.10),.5);tag=plain((.75,.75,.72),.5)
    for i in range(int(L/1.2)+1): P.append(box(.035,.05,H,s,(-L/2+i*1.2,.215,H/2),bev=.003))
    for k in range(n):
        z=.13+k*(H-.18)/n;P+=[box(L,.46,.022,s,(0,-.0,z),bev=.004),box(L,.008,.045,strip,(0,-.235,z),bev=0)];x=-L/2+.08
        T_=[(-L/2+.3+.6*i+rn.normal(0,.03),-.240,z) for i in range(int(L/.6))];P+=[box(.07,.004,.034,tag,p,bev=0) for p in T_]
        while x<L/2-.15:
            q=int(rn.integers(len(G)));o,w,h=G[q];m=int(rn.integers(3,7))
            if h>(H-.18)/n-.03: continue
            for j in range(m):
                if x+w>L/2-.05: break
                if rn.random()<fill and (k not in skip):
                    dp=int(rn.integers(1,4))
                    for d in range(dp):
                        B[q][0].append((x+w/2,-.18+d*(.085 if w<.1 else .07),z+.012));B[q][1].append(rn.normal(0,.05))
                x+=w+.004
            x+=.012
    for (pt,an),(o,w,h) in zip(B,G):
        if pt: c=instances(np.array(pt),yaw(an),o);c.parent=e
    return par(P,e)
def aisle(fill=.02,L=14,seed=0,world_=1):
    """supermarket aisle along y, shelves left and right, open towards -y"""
    if world_: world((.60,.68,.75),.16)
    fl=plain((.46,.47,.46),.16);floor(8,L+6,fl);[box(8,.008,.002,plain((.30,.31,.31),.4),(0,-L/2-2+i*1.2,.001),bev=0) for i in range(int(L/1.2)+3)];[box(.008,L+6,.002,plain((.30,.31,.31),.4),(x,0,.001),bev=0) for x in(-1.2,0,1.2)]
    gondola((-1.38,0,0),90,L,1.95,5,fill,seed);gondola((1.38,0,0),-90,L,1.95,5,fill,seed+1)
    box(8,.1,3.4,paint((.42,.47,.48)),(0,L/2+1.6,1.7),bev=0);box(8,L+6,.08,plain((.55,.56,.57),.8),(0,0,3.25),bev=0)
    for i in range(int(L/2.2)): box(1.25,.16,.03,glow((.92,.97,1),7),(0,-L/2+1.1+i*2.2,3.18),bev=0)
    area((0,-1.5,3.1),(0,-1.5,0),1.6,85,(.95,.98,1));area((0,2.5,3.1),(0,2.5,0),1.6,85,(.95,.98,1));area((0,-5,3.0),(0,-4,0),1.6,60,(.95,.98,1))
@once
def crust():
    m,t,b=newmat('crust');N=t.nodes;L=t.links;at=N.new('ShaderNodeAttribute');at.attribute_name='cut';tc=N.new('ShaderNodeTexCoord');n=N.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=14;n.inputs['Detail'].default_value=6;L.new(tc.outputs['Object'],n.inputs['Vector']);sp=N.new('ShaderNodeSeparateXYZ');L.new(tc.outputs['Object'],sp.inputs[0]);mr=N.new('ShaderNodeMapRange');mr.inputs[1].default_value=-.02;mr.inputs[2].default_value=.11;L.new(sp.outputs[2],mr.inputs[0]);ad=N.new('ShaderNodeMath');ad.operation='MULTIPLY_ADD';ad.inputs[1].default_value=.55;L.new(n.outputs[0],ad.inputs[0]);L.new(mr.outputs[0],ad.inputs[2]);r=N.new('ShaderNodeValToRGB');E=r.color_ramp.elements;E[0].position=.25;E[0].color=(.62,.33,.11,1);E[1].position=1.15 if False else 1.0;E[1].color=(.23,.065,.014,1);q=E.new(.62);q.color=(.46,.17,.040,1);L.new(ad.outputs[0],r.inputs[0]);mx=N.new('ShaderNodeMix');mx.data_type='RGBA';L.new(at.outputs[2],mx.inputs['Factor']);L.new(r.outputs[0],mx.inputs[6]);mx.inputs[7].default_value=(.70,.46,.20,1);L.new(mx.outputs[2],b.inputs['Base Color']);b.inputs['Roughness'].default_value=.52;b.inputs['Coat Weight'].default_value=.12;n2=N.new('ShaderNodeTexNoise');n2.inputs['Scale'].default_value=95;n2.inputs['Detail'].default_value=5;L.new(tc.outputs['Object'],n2.inputs['Vector']);_nm(b,L,n2.outputs[0],.35,.004);return m
def loafmesh(l=.27,w=.125,h=.105,seed=0,cuts=4):
    nu,nv=130,72;v=[];C=[];rn=random.Random(seed)
    for i in range(nu+1):
        a=-math.pi/2+math.pi*i/nu;sx=math.copysign(abs(math.sin(a))**.80,math.sin(a));rr=abs(math.cos(a))**.52
        for j in range(nv):
            b=2*math.pi*j/nv;y=math.copysign(abs(math.cos(b))**.86,math.cos(b));z=math.sin(b);z=z if z>0 else z*.42;x=sx*l/2;k=noise.fractal((x*16+seed*3,y*2.2,z*2.2),1,2,4)*.035;c=0
            if z>.25:
                for q in range(cuts):
                    x0=(-.5+(q+.5)/cuts)*l*.86+y*.030;d=abs(x-x0);c=max(c,math.exp(-(d/.0085)**2)*sm((z-.25)/.35)*sm((1-abs(sx))/.12))
            s=1+k;Z=z*h*.70*rr*s;v.append((x*(1+k*.4),y*w/2*rr*s,Z+h*.30-c*.007+math.exp(-(0)**2)*0));C.append(min(1,c*1.15))
    f=[(i*nv+j,(i+1)*nv+j,(i+1)*nv+(j+1)%nv,i*nv+(j+1)%nv) for i in range(nu) for j in range(nv)];me=bpy.data.meshes.new('loaf');me.from_pydata(v,[],f);at=me.attributes.new('cut','FLOAT','POINT');at.data.foreach_set('value',C);me.materials.append(crust());me.polygons.foreach_set('use_smooth',[True]*len(me.polygons));return me
def loaf(loc=(0,0,0),rz=0,seed=0,s=1): o=link(bpy.data.objects.new('loaf',loafmesh(seed=seed)));o.location=loc;o.rotation_euler=(0,0,rad(rz));o.scale=(s,s,s);return o
def burger(loc=(0,0,0),s=1):
    """12 cm across, sits on z"""
    e=empty(loc);rn=np.random.default_rng(2);bun,t,b=newmat('bun');N=t.nodes;L=t.links;tc=N.new('ShaderNodeTexCoord');sp=N.new('ShaderNodeSeparateXYZ');L.new(tc.outputs['Object'],sp.inputs[0]);mr=N.new('ShaderNodeMapRange');mr.inputs[1].default_value=.0;mr.inputs[2].default_value=.028;L.new(sp.outputs[2],mr.inputs[0]);n=N.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=22;n.inputs['Detail'].default_value=5;L.new(tc.outputs['Object'],n.inputs['Vector']);ad=N.new('ShaderNodeMath');ad.operation='MULTIPLY_ADD';ad.inputs[1].default_value=.35;L.new(n.outputs[0],ad.inputs[0]);L.new(mr.outputs[0],ad.inputs[2]);r=N.new('ShaderNodeValToRGB');E=r.color_ramp.elements;E[0].position=.18;E[0].color=(.74,.50,.22,1);E[1].position=1;E[1].color=(.36,.110,.022,1);q=E.new(.5);q.color=(.58,.25,.065,1);L.new(ad.outputs[0],r.inputs[0]);L.new(r.outputs[0],b.inputs['Base Color']);b.inputs['Roughness'].default_value=.38;b.inputs['Coat Weight'].default_value=.35;b.inputs['Coat Roughness'].default_value=.25;_nm(b,L,n.outputs[0],.12,.004)
    P=[lathe([(0,0),(.052,0),(.060,.006),(.061,.014),(.057,.020),(0,.021)],bun,n=72)]
    def disc_(r,h,mat,z,amp,fr,seed,drop=0,n=120,m=10):  # wobbly round slice
        v=[];F=[]
        for q,zz in((1,h),(-1,0)):
            for i in range(m+1):
                for j in range(n):
                    a=2*math.pi*j/n;k=i/m;w=amp*(.6*math.sin(a*fr+seed)+.4*math.sin(a*(fr*1.7//1+1)+seed*2)+noise.fractal((math.cos(a)*2+seed,math.sin(a)*2,k),1,2,3)*.8);R=r*k*(1+w*k*.8);v.append((R*math.cos(a),R*math.sin(a),zz+(w*r*1.1*k**3 if amp>.05 else noise.fractal((R*math.cos(a)*90,R*math.sin(a)*90,seed+q),1,2,4)*amp*.02)-drop*k**4))
        o_=n*(m+1)
        for i in range(m):
            for j in range(n): F+=[(i*n+j,(i+1)*n+j,(i+1)*n+(j+1)%n,i*n+(j+1)%n),(o_+i*n+(j+1)%n,o_+(i+1)*n+(j+1)%n,o_+(i+1)*n+j,o_+i*n+j)]
        F+=[(m*n+j,o_+m*n+j,o_+m*n+(j+1)%n,m*n+(j+1)%n) for j in range(n)];me=bpy.data.meshes.new('sl');me.from_pydata(v,[],F);return obj(me,mat,(0,0,z),smooth=True)
    pm,t,b=newmat('patty');N=t.nodes;L=t.links;tc=N.new('ShaderNodeTexCoord');n=N.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=130;n.inputs['Detail'].default_value=7;L.new(tc.outputs['Object'],n.inputs['Vector']);r=N.new('ShaderNodeValToRGB');r.color_ramp.elements[0].color=(.022,.009,.005,1);r.color_ramp.elements[1].color=(.17,.065,.030,1);r.color_ramp.elements[0].position=.32;r.color_ramp.elements[1].position=.72;L.new(n.outputs[0],r.inputs[0]);L.new(r.outputs[0],b.inputs['Base Color']);b.inputs['Roughness'].default_value=.45;b.inputs['Coat Weight'].default_value=.25;_nm(b,L,n.outputs[0],.9,.006)
    le=plain((.16,.36,.040),.38,0,.2);tm=plain((.50,.035,.018),.22,0,.5);ch=plain((.80,.36,.022),.36,0,.15)
    P+=[disc_(.066,.0022,le,.024,.13,9,1.0),disc_(.040,.007,tm,.028,.012,3,.4),disc_(.062,.017,pm,.034,.045,5,2.2)];P[-2].location.x=.018;q=disc_(.040,.007,tm,.029,.012,3,1.4);q.location=(-.022,-.008,.0285);P.append(q)
    c=[];k=26  # cheese square, corners hang down
    for i in range(k+1):
        for j in range(k+1): x=(i/k-.5)*.118;y=(j/k-.5)*.118;d=max(0,math.hypot(x,y)-.056);c.append((x*(1-d*2.5),y*(1-d*2.5),.0535-1.25*d+.0006*math.sin(x*200)))
    me=bpy.data.meshes.new('ch');me.from_pydata(c,[],[(i*(k+1)+j,(i+1)*(k+1)+j,(i+1)*(k+1)+j+1,i*(k+1)+j+1) for i in range(k) for j in range(k)]);o=obj(me,ch,smooth=True);sd=o.modifiers.new('s','SOLIDIFY');sd.thickness=.0028;o.rotation_euler=(0,0,.35);P.append(o)
    top=lathe([(0,0),(.054,0),(.0615,.006),(.063,.014),(.059,.025),(.048,.035),(.032,.0415),(.015,.0445),(0,.045)],bun,(0,0,.056),72);P.append(top);sd=stash(ball(1,plain((.78,.66,.42),.5)));sd.scale=(1,1,1);me=sd.data;X=[];Q=[];S=[]
    for i in range(150):
        a=i*2.39996;k=math.sqrt((i+.5)/150)*.052;z=.056+float(np.interp(k,[0,.015,.032,.048,.059],[.045,.0445,.0415,.035,.025]));X.append((k*math.cos(a)+rn.normal(0,.0012),k*math.sin(a)+rn.normal(0,.0012),z+.0004))
    for v in me.vertices: v.co=(v.co.x*.0021,v.co.y*.0012,v.co.z*.0008)
    nr=np.array([(p[0]*12,p[1]*12,1) for p in X]);P.append(instances(np.array(X),quats(nr,8,rn),sd));par(P,e);e.scale=(s,s,s);return e
def pricetag(loc,rot=(80,0,0),w=.12,h=.07,name='p',lines=(('$4',120),),c=(248,214,60),ink=(24,24,26)):  # card on a little foot
    e=empty(loc,(0,0,rot[2]));m=plain((.05,.05,.06),.5);p=pic(w,h,sign(name,list(lines),768,int(768*h/w),c,ink),(0,-.0032,h/2+.006),(rot[0],0,0));par([box(w+.006,.004,h+.006,m,(0,0,h/2+.006),(rot[0]-90,0,0),bev=.0015),p,box(w*.5,.04,.006,m,(0,.012,.003),bev=.002)],e);e['pic']=p.name;return e
def trolley(loc=(0,0,0),rz=0):  # shopping trolley, handle at +y
    m=plain((.60,.62,.64),.22,1);r_=plain((.50,.04,.03),.4);bk=plain((.03,.03,.035),.5);P=[];e=empty(loc,(0,0,rz))
    def ring(z,k): return [(-.20*k-.07,-.42*k-.02,z),(.20*k+.07,-.42*k-.02,z),(.27,.36,z),(-.27,.36,z)]
    def wire(a,b,r=.0032): c=(V(a)+V(b))/2;d=V(b)-V(a);o=cyl(r,r,d.length,m,n=8);o.location=c;o.rotation_euler=d.to_track_quat('Z','Y').to_euler();P.append(o)
    Z=[.42,.52,.62,.72,.82,.92];R=[ring(z,.78+.22*(z-.42)/.5) for z in Z]
    for i,q in enumerate(R): [wire(q[j],q[(j+1)%4],.0065 if i in(0,5) else .003) for j in range(4)]
    for j in range(4):
        n=(9,14,9,14)[j]
        for i in range(n): k=i/n;a=V(R[0][j]).lerp(V(R[0][(j+1)%4]),k);b=V(R[-1][j]).lerp(V(R[-1][(j+1)%4]),k);wire(a,b)
    for i in range(9): k=(i+.5)/9;wire(V(R[0][0]).lerp(V(R[0][3]),k),V(R[0][1]).lerp(V(R[0][2]),k))
    for s in(-1,1): wire((s*.23,.34,.42),(s*.23,.30,.12),.010);wire((s*.23,.32,.16),(s*.19,-.36,.16),.010);wire((s*.19,-.36,.16),(s*.22,-.30,.42),.010);wire((s*.27,.36,.92),(s*.27,.46,1.0),.010)
    P.append(cyl(.014,.014,.56,r_,(0,.46,1.0),(0,90,0)))
    for x,y in((-.19,-.34),(.19,-.34),(-.23,.30),(.23,.30)): P+=[cyl(.055,.055,.028,bk,(x,y,.055),(0,90,0)),box(.036,.03,.07,m,(x,y,.115),bev=.004)]
    return par(P,e)
def trillion():  # a fantasy note: one hundred trillion dollars
    f=MY+'trillion.png'
    if os.path.exists(f): return f
    w,h=2400,1160;rn=np.random.default_rng(5);yy,xx=np.mgrid[0:h,0:w].astype(np.float32);g=(np.sin(xx/19+9*np.sin(yy/120))+np.sin(yy/15+7*np.sin(xx/170)))*5;b=np.stack([208+20*xx/w,220-14*xx/w,205-20*yy/h],-1)+g[...,None];im=Image.fromarray(b.clip(0,255).astype('uint8'));d=ImageDraw.Draw(im);G=(28,74,70);B=(120,60,44)
    for i in range(26): d.ellipse((1180-i*17,560-i*13,1180+i*17+420,560+i*13+130),outline=(132,168,150),width=3)
    d.rectangle((30,30,w-30,h-30),outline=G,width=10);d.rectangle((52,52,w-52,h-52),outline=(120,150,140),width=3)
    for x,y,a,c,q in((330,850,210,84,0),(350,700,170,72,6),(315,565,150,66,-8),(345,455,96,52,4)):  # balanced stones
        s=Image.new('L',(2*a+60,2*c+60),0);ImageDraw.Draw(s).rounded_rectangle((30,30,2*a+30,2*c+30),radius=int(c*.85),fill=255);sh=np.array(s.rotate(q));Y,X=np.mgrid[0:sh.shape[0],0:sh.shape[1]];tx=np.clip(150-60*(X/sh.shape[1])+70*(1-Y/sh.shape[0])+rn.normal(0,9,sh.shape),30,235);k=Image.fromarray(np.stack([tx*.78,tx*.72,tx*.58],-1).clip(0,255).astype('uint8'));im.paste(k,(int(x-sh.shape[1]/2),int(y-sh.shape[0]/2)),Image.fromarray(sh))
    d=ImageDraw.Draw(im);S='DejaVuSerif-Bold';d.text((1330,170),'BANK OF ZEROS',font=FT(82,S),fill=G,anchor='mm');d.text((1420,470),'100 000 000 000 000',font=FT(148,S),fill=B,anchor='mm');d.text((1420,640),'ONE HUNDRED TRILLION',font=FT(100,S),fill=G,anchor='mm');d.text((1420,770),'DOLLARS',font=FT(100,S),fill=G,anchor='mm');d.text((1900,980),'AA 0014 2008',font=FT(56),fill=(150,30,30),anchor='mm');d.text((330,170),'100T',font=FT(120,S),fill=B,anchor='mm')
    for i in range(16): d.line((980+i*9,930,1040+i*9,1040),fill=G,width=3)
    im.filter(ImageFilter.GaussianBlur(.6)).save(f);return f
def note(f,w=.148,h=.0715,loc=(0,0,0),rot=(0,0,0),bend=0,n=24):  # one bank note lying flat (z up), bend in metres; edit later with bendnote
    me=bpy.data.meshes.new('note');v=[((i/n-.5)*w,(j/4-.5)*h,0) for i in range(n+1) for j in range(5)];me.from_pydata(v,[],[(i*5+j,(i+1)*5+j,(i+1)*5+j+1,i*5+j+1) for i in range(n) for j in range(4)]);u=me.uv_layers.new()
    for l in me.loops: x,y,z=v[l.vertex_index];u.data[l.index].uv=(x/w+.5,y/h+.5)
    m,t,b=newmat('note');a=t.nodes.new('ShaderNodeTexImage');a.image=bpy.data.images.load(f,check_existing=True);t.links.new(a.outputs[0],b.inputs['Base Color']);b.inputs['Roughness'].default_value=.62;o=obj(me,m,loc,rot,True)
    if bend: bendnote(o,bend)
    return o
def bendnote(o,a,ph=0):
    for v in o.data.vertices: x=v.co.x/.074;v.co.z=a*math.sin(x*2.2+ph)*(.6+.4*x)
    o.data.update()
@once
def cashwall():  # tiled picture of stacked bundles, for cubes of money far bigger than any mesh
    f=MY+'cashwall.png'
    if not os.path.exists(f):
        rn=np.random.default_rng(2);im=Image.new('RGB',(1024,1024),(60,70,58));d=ImageDraw.Draw(im)
        for j in range(32):
            for i in range(-1,8):
                x=i*146+(j%2)*73;y=j*32;k=int(rn.integers(-14,14));d.rectangle((x+2,y+2,x+143,y+30),fill=(168+k,184+k,154+k));[d.line((x+3,y+q,x+142,y+q),fill=(138+k,154+k,126+k)) for q in range(6,30,5)];d.rectangle((x+58,y+2,x+88,y+30),fill=(206+k,186+k,120+k))
        im.save(f)
    m,t,b=newmat('cw');N=t.nodes;L=t.links;tc=N.new('ShaderNodeTexCoord');mp=N.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=(1,1,1);L.new(tc.outputs['Object'],mp.inputs[0]);a=N.new('ShaderNodeTexImage');a.image=bpy.data.images.load(f,check_existing=True);a.projection='BOX';a.projection_blend=0;L.new(mp.outputs[0],a.inputs[0]);n=N.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=.6;L.new(tc.outputs['Object'],n.inputs['Vector']);mx=N.new('ShaderNodeMix');mx.data_type='RGBA';mx.blend_type='MULTIPLY';mx.inputs['Factor'].default_value=.5;L.new(a.outputs[0],mx.inputs[6]);L.new(n.outputs[0],mx.inputs[7]);L.new(mx.outputs[2],b.inputs['Base Color']);b.inputs['Roughness'].default_value=.8;m['map']=mp.name;return m
