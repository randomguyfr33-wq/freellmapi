# "What if a giant solar storm hit Earth tomorrow?"
from ground import *
CAST['op']=dict(male=1,age=38,muscle=.45,weight=.48,height=.5,skin='middleage_caucasian_male',eyes='brown',brow='eyebrow001',outfit='toigo_suit_with_jacket_and_bowtie',shoes='shoes03',st=dict(style='side',color=(.05,.025,.012),seed=6),d={**EY,'head/head-rectangular':.3})
CAST['sci']=dict(CAST['woman'],outfit='toigo_female_suit',tex={},hair=('toigo_blunt_bob',(.10,.055,.035)),eyes='brown')
CAST['dad']=dict(CAST['randy'],age=40,skin='middleage_caucasian_male',outfit='male_casualsuit03')
def orb(d): return V(d).normalized()
def plasma(R,c=(1,.30,.05),s=2.2,seed=0,edge=.55,sub=6):  # glowing storm cloud, thin in the middle and bright at the rim
    m=bpy.data.materials.new('pl');m.use_nodes=True;t=m.node_tree;t.nodes.remove(t.nodes['Principled BSDF']);tc=nd(t,'TexCoord').outputs['Object'];mp=nd(t,'Mapping');mp.name='mv';t.links.new(tc,mp.inputs[0]);f=fbm(t,mp.outputs[0],1.7,11,.62,1.1);lw=nd(t,'LayerWeight');lw.inputs[0].default_value=.5;q=mth(t,'MULTIPLY',ramp(t,f,((.40,(0,0,0)),(.56,(.35,.35,.35)),(.74,(1,1,1)))),ramp(t,lw.outputs['Facing'],((0,(.10,.10,.10)),(edge,(.35,.35,.35)),(.86,(1,1,1)),(1,(.0,.0,.0)))));pw=nd(t,'Value');pw.name='on';pw.outputs[0].default_value=s;e=nd(t,'Emission');t.links.new(ramp(t,f,((.42,(c[0],c[1]*.35,c[2]*.2)),(.60,c),(.80,(1,min(1,c[1]*2.6),min(1,c[2]*6))))),e.inputs[0]);t.links.new(mth(t,'MULTIPLY',q,pw.outputs[0]),e.inputs[1]);tr=nd(t,'BsdfTransparent');ad=nd(t,'AddShader');t.links.new(e.outputs[0],ad.inputs[0]);t.links.new(tr.outputs[0],ad.inputs[1]);t.links.new(ad.outputs[0],t.nodes['Material Output'].inputs[0]);o=puff(m,seed,sub,.30);o.scale=(R,R,R);o.visible_shadow=False;return o,mp,pw.outputs[0]
def particles(n,seed,box_,c=(1,.52,.18),s=2.6,ln=(.10,.35),r=.0032):  # storm particles rushing along +x
    g=np.random.default_rng(seed);M=[glow(c,s),glow((1,.35,.12),s),glow((1,.85,.6),s*1.6)];S=[(box(float(g.uniform(*ln)),r*float(q),r*float(q),M[int(g.integers(3))],bev=0),*[float(g.uniform(-b,b)) for b in box_],float(g.uniform(.7,1.4))) for q in g.uniform(.5,1.6,n)]
    def f(t,v):
        for o,x,y,z,w in S: o.location=((x+v*w*t+box_[0])%(2*box_[0])-box_[0],y,z)
    return f
def A():  # the Sun lets go
    world((0,0,0),0);stars(500,300,4);c=cam((0,-4,0),(0,0,0),40,4,8);o=SPC.sun_ball(1,power=1.5);SPC.glare(2.6,(0,.4,0),(1,.34,.07),.42,.36);P=[plasma(.5,(1,.22,.03),2.0,i) for i in range(2)];D=2.6
    lp=[tube([(.0+.93*math.cos(a+w),-.25,.93*math.sin(a+w)),(1.35*k*math.cos(a+w*.8),-.30,1.35*k*math.sin(a+w*.8)),(1.6*k*math.cos(a),-.3,1.6*k*math.sin(a)),(1.35*k*math.cos(a-w*.8),-.30,1.35*k*math.sin(a-w*.8)),(.93*math.cos(a-w),-.25,.93*math.sin(a-w))],.008,glow((1,.22,.03),2.2)) for a,w,k in((.62,.20,.78),(.70,.16,.72),(.55,.13,.70),(2.6,.12,.68),(-.8,.10,.67))]
    def up(t):
        SPC.sun_time(o,t*.05);g=sm((t-.35)/2.3);d=V((.42,-.30,.86)).normalized()
        for i,(p,mp,on) in enumerate(P): R=.12+(1.15+.35*i)*g;p.scale=(R,R*.8,R);p.location=d*(.86+R*.80+.55*g*(1+.3*i));mp.inputs['Location'].default_value=(0,0,-t*.35-i*3);on.default_value=(2.2-1.1*g)*sm((t-.3)/.25);p.rotation_euler=(0,rad(35),t*.1)
        for i,q in enumerate(lp): q.scale=[1+.012*math.sin(t*2+i)]*3
        k=t/D;shotcam(c,(lr(.35,.55,k),lr(-4.1,-4.7,k),.25),(lr(.12,.30,k),0,lr(.10,.72,k)),t,44,(0,-1,0),.4,lr(0,-3,k),1)
    return up,D
def B(D=1.65,view=0):  # it reaches Earth
    world((0,0,0),0);stars(900,300,2);S=(-1,-.35,.12);e=SPC.earth(1,sun=S,lights=2.6);e.rotation_euler=SPC.face(-20 if not view else -75,28);SPC.sunlight(S,4.5);f=particles(900,3,(6,3.4,2.6));P=[plasma(1.35,(1,.32,.06),1.3,i) for i in range(2)];au=[aurora([(q*math.cos(a),q*math.sin(a)) for a in np.linspace(0,6.283,60)],.075,math.sqrt(1.02**2-q*q),((.10,1,.35),(1,.08,.2)),2.5,i,300,.012) for i,q in enumerate((.36,.42))];c=cam((0,-4,0),(0,0,0),40,4,8)
    tl=empty((0,0,0),(18,8,0));par([a[0] for a in au],tl)
    def up(t):
        f(t+3,3.6);k=t/D;e.rotation_euler=SPC.face((-20 if not view else -75)-2*t,28)
        for i,(p,mp,on) in enumerate(P): p.location=(-5.4+3.3*k+i*-1.1,.6*i,.3*i);p.scale=(1.5,2.5,2.5);mp.inputs['Location'].default_value=(-t*.5,i*2,0)
        for i,(o,mp) in enumerate(au): mp.inputs['Location'].default_value=(t*.25*(-1)**i,0,0);o.data.materials[0].node_tree.nodes['on'].outputs[0].default_value=lr(.4,3.4,k)
        shotcam(c,(lr(-1.5,-.8,k),lr(-4.6,-4.0,k),lr(1.5,1.7,k)),(lr(-.35,-.1,k),0,.05),t,44,(0,-1,0),.6,0,2)
    return up,D
def office59(dark=0):
    world((.10,.14,.24),.14);wl=paint((.20,.17,.12));tr=plain((.16,.08,.04),.5);wall(5,2.9,wl,(0,1.35,0),0,(1.0,1.55,1.0,1.3),tr);wall(5,2.9,wl,(-1.9,0,0),90);floor(6,5,wood((.17,.085,.04),(.08,.036,.017),1,.45,'X',.16));pic(3.4,3.4,TEX+'night.png',(1.2,3.4,1.7),(90,0,0),em=.6);wd=wood((.24,.115,.05),(.12,.052,.022),1,.35);table((0,-.10,0),1.6,.78,.76,wd)
    br=plain((.62,.42,.13),.22,1);bk=plain((.03,.018,.012),.4)
    for i in range(3): box(.50,.02,.02,wd,(-1.0,1.28,1.2+.32*i));[cyl(.035,.04,.12,plain([(.10,.16,.12),(.25,.18,.10),(.12,.10,.16)][(i+j)%3],.15,0,1),(-1.16+j*.11,1.27,1.27+.32*i),n=20) for j in range(4)]
    # the instrument: base, key lever, coils, sounder, paper reel
    k=empty((-.16,-.24,.76));kl=par([box(.13,.018,.008,br,(-.02,0,0),bev=.002),cyl(.017,.017,.012,bk,(-.085,0,.010),n=24)],empty((0,0,.035)));par([box(.21,.09,.018,wd,(0,0,.009)),cyl(.012,.012,.03,br,(.0,-.025,.030),(90,0,0),16),cyl(.012,.012,.03,br,(.0,.025,.030),(90,0,0),16),cyl(.007,.007,.02,br,(-.055,0,.022),n=12),kl],k)
    r=empty((.20,-.12,.76));par([box(.30,.18,.03,wd,(0,0,.015))]+[cyl(.026,.026,.075,plain((.10,.28,.12) if 0 else (.35,.10,.05),.45),(x,.03,.07),n=28) for x in(-.045,.025)]+[cyl(.030,.030,.006,br,(x,.03,z),n=28) for x in(-.045,.025) for z in(.034,.110)]+[box(.16,.02,.012,br,(-.01,.03,.128),(0,4,0))]+[box(.012,.03,.16,br,(.10,0,.09)),box(.012,.03,.16,br,(.10,.055,.09))],r)
    re=par([cyl(.075,.075,.018,plain((.78,.72,.58),.9),(0,0,0),(90,0,0),48),cyl(.080,.080,.004,br,(0,.012,0),(90,0,0),48),cyl(.080,.080,.004,br,(0,-.012,0),(90,0,0),48)],empty((.30,-.095,.95)));tp=[(.225,-.095,.95),(.20,-.095,.90),(.13,-.095,.892),(.03,-.10,.87),(-.02,-.13,.80),(-.04,-.17,.772),(-.02,-.26,.768),(.05,-.33,.768)];pm,t,b=newmat('ptape');b.inputs['Base Color'].default_value=(.76,.70,.56,1);b.inputs['Roughness'].default_value=.9;x=nd(t,'NewGeometry');sx=nd(t,'SeparateXYZ');t.links.new(x.outputs['Position'],sx.inputs[0]);n=fbm(t,x.outputs['Position'],60,5,.6);bn=nd(t,'Value');bn.name='burn';bn.outputs[0].default_value=9
    dd=mth(t,'SUBTRACT',mth(t,'ADD',sx.outputs[1],mth(t,'MULTIPLY',n,.03)),bn.outputs[0]);t.links.new(ramp(t,mth(t,'ADD',dd,.5),((.48,(.76,.70,.56)),(.50,(.05,.03,.02)))),b.inputs['Base Color']);t.links.new(ramp(t,mth(t,'ADD',dd,.5),((.492,(0,0,0)),(.499,(1,.30,.04)),(.504,(0,0,0)))),b.inputs['Emission Color']);b.inputs['Emission Strength'].default_value=8
    P=np.array(tp);u=np.linspace(0,1,90);W=np.stack([np.interp(u,np.linspace(0,1,len(tp)),P[:,i]) for i in range(3)],1)
    for _ in range(14): W[1:-1]=(W[:-2]+W[1:-1]*2+W[2:])/4
    v=np.concatenate([W+[0,-.008,0],W+[0,.008,0]]);mesh(v,[(i,i+1,i+91,i+90) for i in range(89)],pm).modifiers.new('so','SOLIDIFY').thickness=.0004
    ol=par([lathe([(0,0),(.055,0),(.058,.02),(.025,.045),(.05,.08),(.055,.10),(.03,.125),(.022,.13)],br),lathe([(.022,.13),(.045,.17),(.048,.20),(.026,.26),(.020,.33)],plain((.95,.95,.95),.03,0,0,1))],empty((-.52,.02,.76)));fl=flame((-.52,.02,.905),.055,.013,7);l=bpy.data.lights.new('l','POINT');l.energy=13;l.color=(1,.62,.28);l.shadow_soft_size=.03;L=link(bpy.data.objects.new('lamp',l));L.location=(-.52,.02,.96)
    return dict(key=kl,reel=re,burn=bn.outputs[0],flame=fl,lamp=L)
def C1():
    q=office59();h=make('op');h.rig.location=(-.02,.62,-.42);chair((-.02,.78,0),0,wood((.2,.1,.05),(.1,.05,.02)));area((1.4,1.0,2.0),(0,.4,1.1),.9,60,(.45,.62,1));area((-1.2,-1.3,1.6),(0,.3,1.05),.7,48,(1,.68,.36));c=cam((0,-1.4,1.3),(0,.5,1.2),30,1.5,2.0);D=3.2
    def up(t):
        h.reset();sit(h);tp=max(0,math.sin(t*15)*(math.sin(t*4.3)>-.4));n=sm((t-1.9)/.4);h.spine(lr(17,9,n),0,0);h.head(lr(13,0,n),0,lr(6,16,n));h.look(lr(8,0,n),lr(2,6,n));kp=V((-.245,-.24,.808-.004*tp));hold(h,'R',kp+V((.02,.16,.045)),pole=(-1,.5,-.3),fingers=(-.12,-1,-.28),palm=(0,-.2,-1));h.curl('R',16+3*tp,10,0,[10,18,30,36]);hold(h,'L',(.30,.14,.80),pole=(1,.5,-.5),fingers=(-.55,-.85,0),palm=(0,0,-1));h.curl('L',14,8)
        q['key'].rotation_euler=(0,rad(2.4*tp-1),0);q['reel'].rotation_euler=(0,-t*.8,0);q['flame'].scale=(1,1,1+.10*math.sin(t*17)+.06*math.sin(t*29));q['lamp'].data.energy=13*(1+.05*math.sin(t*17))
        h.expr({'calm':1-n,'confused':.7*n},eye_closure=blink(t,.8,2.3));h.apply();k=t/D;shotcam(c,(lr(.16,.02,k),lr(-1.52,-1.30,k),1.40),(-.10,.30,1.02),t,46,face_at(h),.6,0,3)
    return up,D
def C2():  # sparks
    q=office59();S=[(sparks(60,i,(1,.60,.22),9,(.0006,.0018)),t0) for i,t0 in enumerate((.12,.55,.80,1.30,1.75))];lg=bpy.data.lights.new('l','POINT');lg.color=(.75,.85,1);lg.shadow_soft_size=.01;L=link(bpy.data.objects.new('zap',lg));L.location=(.02,-.22,.86);bz=glow((.55,.72,1),14);g=np.random.default_rng(2);Z=[]
    for i in range(12): p=[V((-.10,-.25,.80)).lerp(V((.17,-.10,.86)),u)+V(g.normal(0,.016,3))*math.sin(math.pi*u) for u in np.linspace(0,1,14)];Z.append(tube(p,.0008,bz));Z[-1].data.splines[0].order_u=2
    area((-.9,-1.0,1.5),(0,-.2,.8),.5,14,(1,.66,.34));area((1.1,.5,1.5),(0,-.2,.8),.6,18,(.45,.62,1));c=cam((0,-.7,1.0),(0,-.2,.8),30,.5,3.0);D=2.35
    def up(t):
        fz=0
        for b,t0 in S: b(t-t0,(.02+.1*math.sin(t0*9),-.20,.835),1.3);fz=max(fz,max(0,1-abs(t-t0-.05)/.10))
        i=int(t*24);[setattr(z,'hide_render',not(fz>.05 and j==i%12)) for j,z in enumerate(Z)];lg.energy=2.6*fz;q['key'].rotation_euler=(0,rad(3*math.sin(t*50)*(fz>0)),0);q['reel'].rotation_euler=(0,-t*2,0);k=t/D;shotcam(c,(lr(-.18,-.08,k),lr(-.92,-.78,k),1.10),(.075,-.17,.835),t,34,(.02,-.2,.83),.6+2*fz,0,4)
    return up,D
def C3():  # paper on fire
    q=office59();h=make('op');h.rig.location=(-.02,.66,-.42);F_=[flame((0,0,0),.09,.017,3) for _ in range(7)];lf=bpy.data.lights.new('l','POINT');lf.color=(1,.50,.16);lf.shadow_soft_size=.04;L=link(bpy.data.objects.new('fire',lf));area((1.4,1.0,2.0),(0,.4,1.1),.9,26,(.45,.62,1));area((-1.2,-1.3,1.6),(0,.3,1.05),.7,9,(1,.68,.36));c=cam((0,-1.4,1.3),(0,.5,1.2),30,1.5,2.0);D=2.45
    def up(t):
        g=sm(t/1.6);q['burn'].default_value=-.30+.21*g;e=-.33+.20*g
        for i,f in enumerate(F_): u=i/6;y=lr(-.32,e+.02,u);z=.770+.09*sm((y+.17)/.06);f.location=(lr(.05,-.02,u)+.05*max(0,(y+.16)*8),y,z);w=(.35+.9*g)*(1+.28*math.sin(t*19+i*2.1)+.15*math.sin(t*31+i));f.scale=(.8+.3*g,.8+.3*g,w);f.rotation_euler=(.12*math.sin(t*11+i),.12*math.cos(t*13+i*2),0)
        L.location=(.02,-.22,.93);lf.energy=(2+8*g)*(1+.15*math.sin(t*23));h.reset();sit(h);n=sm((t-.12)/.28);h.spine(lr(14,-7,n),0,0);h.head(lr(14,4,n),0,2);h.look(8,0);b=.03*math.sin(t*11)
        hold(h,'R',V((-.24,.02,.87)).lerp(V((-.30,.24+b,1.16)),n),pole=(-1,.4,-.7),fingers=V((.0,-1,-.2)).lerp(V((.15,-.30,1)),n),palm=V((0,0,-1)).lerp(V((.2,-1,-.2)),n));hold(h,'L',V((.30,.14,.80)).lerp(V((.29,.22-b,1.12)),n),pole=(1,.4,-.7),fingers=V((-.5,-.85,0)).lerp(V((-.15,-.30,1)),n),palm=V((0,0,-1)).lerp(V((-.2,-1,-.2)),n));h.curl('R',12,8,5);h.curl('L',12,8,5)
        h.expr({'shock':.95*n});h.apply();k=t/D;shotcam(c,(lr(-.32,-.22,k),lr(-1.45,-1.25,k),1.34),(0,.30,1.04),t,45,face_at(h),1.2,0,5)
    return up,D
def nightsky(gain=1.4,az=20,el=35): return SPC.stars(gain,SPC.galaxy(az,el,40),.10)
def D1():  # northern lights over a palm beach
    nightsky(1.2,-60,25);s,m=sea(60,14,.55,1.0,7,(.003,.010,.016),.25,3,2,(-60,2,0));LD.far((.004,.008,.013),-.9);G_=lambda X,Y:.35-.16*(Y+3)+.03*fb(X*.8,Y*.8,4);grid(np.linspace(-30,30,160),np.linspace(-9,6,80),G_,dirt((.34,.27,.18),(.22,.17,.11),2));A_=[aurora([(-70,60),(-30,72),(5,66),(40,80),(90,70)],30,9,((1,.10,.12),(.75,.05,.28)),1.5,1,340,3.5),aurora([(-80,90),(-20,100),(30,92),(90,110)],38,12,((1,.18,.12),(.9,.06,.25)),1.3,4,340,4)]
    pm=plain((.010,.014,.010),.8);LD.palm((-1.9,1.2,.1),6.2,1.3,2,-20);LD.palm((2.7,3.0,-.3),7.4,-1.0,5,30);LD.palm((-3.6,4.0,-.3),7.0,.8,8,10);h=make('dad',st=dict(style='side',color=(.02,.012,.01),n=5000));w=make('woman',tex={'female_casualsuit01':'wtee_navy.jpg'});h.rig.location=(-.25,-1.6,.10);h.rig.rotation_euler=(0,0,rad(172));w.rig.location=(.38,-1.5,.09);w.rig.rotation_euler=(0,0,rad(190));area((0,40,26),(0,-1.6,1),30,26000,(1,.16,.14));area((-3,-5,3),(0,-1.5,1),2,14,(.55,.35,.5));c=cam((0,-5,1),(0,0,2.5),50,4,2.8);D=2.8
    def up(t):
        m.time=t+3
        for i,(o,mp) in enumerate(A_): mp.inputs['Location'].default_value=(t*.10*(-1)**i,0,0);o.data.materials[0].node_tree.nodes['on'].outputs[0].default_value=(1.7-.3*i)*(1+.2*math.sin(t*3+i))
        for q,s in((h,1),(w,-1)): q.reset();q.stand();q.spine(-3,0,0);q.head(-16+2*math.sin(t+s),0,6*s);q.apply()
        k=t/D;shotcam(c,(lr(.2,.0,k),lr(-5.7,-5.1,k),1.25),(.05,0,lr(2.7,3.2,k)),t,58,(0,-1.5,1.5),.7,0,6)
    return up,D
def D2():  # reading by its light
    nightsky(1.0,30,30);A_=[aurora([(-60,40),(-20,48),(10,42),(50,55)],26,8,((1,.12,.10),(.8,.05,.25)),1.5,2,320,3)];floor(60,60,lawn((.03,.05,.015),(.015,.025,.01)));[tree((x,y,0),h_,s,bare=False,n=4000,leaf=(.02,.035,.012)) for x,y,h_,s in((-5,12,7,1),(4.5,15,8,3),(9,11,6,5))];house((-1.5,18,0),8,(.20,.17,.13),9,7,2.9,2,(.05,.045,.04),1.2)
    h=make('op');np_=pic(.48,.64,TEX+'news59.png',(0,0,0),(0,0,0),r=.9);me=np_.data;bm=bmesh.new();bm.from_mesh(me);bmesh.ops.subdivide_edges(bm,edges=bm.edges[:],cuts=14,use_grid_fill=True)
    for v in bm.verts: v.co.z=.05*abs(v.co.x/.24)**1.5*1.0-.0
    bm.to_mesh(me);bm.free();back=np_.copy();back.data=np_.data.copy();link(back);back.location=(0,0,-.001);area((-2.0,-4.0,3.6),(0,0,1.2),2.2,130,(1,.30,.22));area((1.8,1.6,2.4),(0,0,1.4),1.0,55,(1,.20,.22));area((.2,-1.4,1.7),(0,0,1.4),.8,5,(1,.75,.6));c=cam((0,-2,1.5),(0,0,1.3),42,2,2.2);D=3.5
    def up(t):
        A_[0][1].inputs['Location'].default_value=(t*.1,0,0);h.reset();h.stand();n=sm((t-1.9)/.45);h.spine(4,0,0);h.head(lr(15,-13,n),0,lr(-3,-9,n));h.look(lr(10,-4,n),2*math.sin(t*3)*(1-n));pc=V((0,-.37,1.16+.004*math.sin(t*2)));R=Matrix.Rotation(rad(48),4,'X')@Matrix.Rotation(rad(180),4,'Z')
        for o,dz in((np_,.0),(back,-.002)): o.location=pc;o.rotation_euler=(rad(42),0,0)
        # the reader sees the print; we see its back page
        np_.rotation_euler=(rad(118),0,0);back.rotation_euler=(rad(118),0,0)
        for sd,s in(('L',1),('R',-1)): hold(h,sd,pc+V((s*.265,.095,-.075)),pole=(s,.4,-.8),fingers=(-s*.45,-.75,.45),palm=(-s*.6,-.35,.6));h.curl(sd,34,22)
        h.expr({'calm':1-n,'shock':.45*n,'smile':.3*n},eye_closure=blink(t,1.1,2.9));h.apply();k=t/D;shotcam(c,(lr(-.42,-.25,k),lr(-1.95,-1.65,k),lr(1.36,1.42,k)),(0,0,1.36),t,44,face_at(h),.7,0,7)
    return up,D
def E1():  # a world lit by flames
    world((.05,.07,.12),.12);wl=paint((.13,.11,.09));wall(4,2.7,wl,(0,.9,0),0);wd=wood((.22,.11,.05),(.11,.05,.02),1,.35);table((0,.10,0),1.5,.8,.76,wd);cs=[candle((-.12,.0,.76),.16),candle((.14,.12,.76),.11),candle((.02,.26,.76),.20)];[box(.20,.15,.035,plain(q,.6),(.34,.02,.778+.036*i),(0,0,9*i),bev=.004) for i,q in enumerate([(.25,.06,.04),(.06,.12,.16)])];h=make('op');h.rig.location=(-.38,.74,-.42);area((1.5,-.4,1.8),(0,.3,1),.8,9,(.45,.60,1));area((-.05,-.1,1.0),(-.38,.7,1.2),.2,3,(1,.60,.28));c=cam((0,-1,1),(0,.1,.9),32,1,2.2);D=3.4
    def up(t):
        for i,(e,f,l) in enumerate(cs): w=1+.12*math.sin(t*13+i*2)+.08*math.sin(t*23+i);f.scale=(1,1,w);f.rotation_euler=(.05*math.sin(t*5+i),.05*math.cos(t*4+i),0);l.data.energy=2.2*w
        h.reset();sit(h);h.spine(15,0,0);h.head(10,0,-12);h.look(6,-8);hold(h,'L',(-.16,.22,.80),pole=(1,.5,-.5),fingers=(-.7,-.7,0),palm=(0,0,-1));hold(h,'R',(-.62,.22,.80),pole=(-1,.5,-.5),fingers=(.6,-.8,0),palm=(0,0,-1));h.curl('L',16,8);h.curl('R',16,8);h.expr({'calm':1},eye_closure=blink(t,.9,2.6));h.apply();k=t/D;shotcam(c,(lr(.24,.10,k),lr(-1.10,-1.30,k),1.14),(lr(.02,-.13,k),.3,lr(.94,1.02,k)),t,44,(-.0,.05,.95) if t<1.3 else face_at(h),.6,0,8)
    return up,D
def cityset(seed=1,blocks=6):  # a long avenue seen from above the traffic; returns power groups
    g=np.random.default_rng(seed);M=[winmat(i,.24+.07*(i%3),1.15,((.035,.036,.042),(.055,.045,.04),(.03,.036,.045))[i%3],(2.1,2.6,1.7)[i%3],3.3) for i in range(blocks)];floor(400,600,asphalt(),(0,240,0));lm=[]
    for r in range(18):
        for s in(-1,1):
            for k in range(4):
                w,d=g.uniform(15,24),g.uniform(16,22);hh=g.uniform(18,60)*(1.5 if g.random()<.22 else 1)*(1+.25*k);x=s*(17+k*27+w/2);y=r*28+6;box(w,d,hh,M[(r//2+k)%blocks] if 0 else M[min(blocks-1,r//3)],(x,y,hh/2),bev=0)
                if g.random()<.5: box(w*.4,d*.4,3,plain((.05,.05,.055),.8),(x,y,hh+1.5),bev=0)
    L=[]
    for r in range(18):
        for s in(-1,1): y=r*28-6;b=min(blocks-1,r//3);cyl(.08,.06,7,plain((.08,.08,.085),.6),(s*8.6,y,3.5),n=8);o=ball(.26,glow((1,.66,.32),14+b*.001),(s*7.8,y,7));L.append((b,o));o=pool(8.5,11,(s*7.2,y,.03),s=.55);L.append((b,o))
    cars=[];wh=glow((1,.93,.8),16);rd=glow((1,.06,.03),7);bk=plain((.03,.03,.035),.3,0,1)
    for i in range(36): ln=int(g.integers(4));x=(-5.2,-2,2,5.2)[ln];P=[box(1.8,4.2,.8,bk,(0,0,.6),bev=.2),box(1.5,2.1,.6,bk,(0,.1,1.2),bev=.2)]+[ball(.17,wh if x<0 else rd,(q*.6,-2.15,.65)) for q in(-1,1)]+[ball(.14,rd if x<0 else wh,(q*.6,2.15,.7)) for q in(-1,1)];cars.append((par(P,empty()),x,g.uniform(0,480),(-1 if x<0 else 1)*g.uniform(7,11)))
    def go(t):
        for o,x,y,v in cars: o.location=(x,(y+v*t)%480,0)
    return M,L,go
def E2(D=2.0,dark=0,sd=1):
    world((.030,.045,.095),1.0);M,L,go=cityset(sd);A_=[aurora([(-160,520),(-50,560),(60,540),(200,580)],170,60,((.12,1,.4),(1,.10,.25)),0,i,300,14) for i in range(1)];c=cam((0,-60,40),(0,60,20),50,100,20);nb=len(M)
    def up(t):
        go(t+(2.0 if dark else 0));k=t/D;A_[0][1].inputs['Location'].default_value=(t*.12,0,0);A_[0][0].data.materials[0].node_tree.nodes['on'].outputs[0].default_value=2.4*sm((t-1.6)/1.6) if dark else 0
        for i,m in enumerate(M):
            u=t-(2.7-.42*i) if dark else -1;on=1 if u<0 else (.15 if u<.05 else .8 if u<.10 else .0);setpower(m,on)
            for b,o in L:
                if b==i: o.hide_render=on<.5
        shotcam(c,(lr(-3,3,k)*(1 if dark else -1),lr(-62,-50,k),lr(40,45,k) if dark else lr(24,32,k)),(0,80,lr(24,27,k)),t,52,(0,60,20),6 if 0 else 1,0,9)
    return up,D
def F1():  # shaking the magnetic field
    world((0,0,0),0);stars(900,300,6);S=(-1,-.5,.25);e=SPC.earth(1,sun=S,lights=2);SPC.sunlight(S,4.5);f=particles(420,5,(6,3.2,2.6),r=.003);c=cam((0,-7,1),(0,0,0),44,7,8);D=3.7;U=[]
    m=bpy.data.materials.new('fld');m.use_nodes=True;t_=m.node_tree;t_.nodes.remove(t_.nodes['Principled BSDF']);em=nd(t_,'Emission');em.inputs[0].default_value=(.25,.62,1,1);em.inputs[1].default_value=1.7;tr=nd(t_,'BsdfTransparent');mx=nd(t_,'MixShader');mx.inputs[0].default_value=.62;t_.links.new(tr.outputs[0],mx.inputs[1]);t_.links.new(em.outputs[0],mx.inputs[2]);t_.links.new(mx.outputs[0],t_.nodes['Material Output'].inputs[0]);n=46
    for L_ in(1.7,2.3,3.1):
        for a in np.linspace(0,2*np.pi,11)[:-1]:
            q=np.arccos(math.sqrt(1/L_));lt=np.linspace(-q,q,n);r=L_*np.cos(lt)**2;o=tube([(0,0,i) for i in range(n)],.0085,m);o.data.splines[0].order_u=3;o.visible_shadow=False;U.append((o,r*np.cos(lt)*math.cos(a+.15),r*np.cos(lt)*math.sin(a+.15),r*np.sin(lt),L_))
    def up(t):
        f(t+2,3.2);e.rotation_euler=SPC.face(-60-3*t,12);hit=sm((t-.5)/.35)
        for o,X,Y,Z,L_ in U:
            r=np.sqrt(X*X+Y*Y+Z*Z);w=np.clip((r-1)/2,0,1);sq=np.where(X<0,1-.34*w*hit,1+.62*w*hit);j=.13*w*hit*np.sin(t*15+r*3.2)*math.exp(-max(0,t-1.0)*.30);x=X*sq+j;z=Z*(1-.06*w*hit)+j*.5
            for i,p in enumerate(o.data.splines[0].points): p.co=(x[i],Y[i],z[i],1)
        k=t/D;shotcam(c,(lr(.6,-.4,k),lr(-8.2,-7.4,k),lr(1.6,1.2,k)),(.0,0,0),t,46,(0,-1,0),.8+2.5*hit*math.exp(-(t-.6)*2 if t>.6 else 0),0,10)
    return up,D
def F2():  # current in the lines
    world((.030,.045,.095),1.0);nightsky(.45,20,20);G_=lambda X,Y:2.2*fb(X*.012,Y*.012,4)-1.5;grid(np.linspace(-150,150,120),np.linspace(-30,420,160),G_,lawn((.05,.07,.03),(.025,.035,.018),.3));P=[];ys=(18,95,172,250,330)
    for y in ys: p,W=pylon((0,y,float(G_(np.array(0.),np.array(float(y))))),27);P.append((y,p.location.z))
    al=plain((.30,.31,.32),.35,.9);cur=[];g=np.random.default_rng(4)
    for x,z in W:
        for (a,za),(b,zb) in zip([(-60,P[0][1])]+P,P): tube([(x,lr(a,b,u),lr(za,zb,u)+z-9*u*(1-u)) for u in np.linspace(0,1,9)],.045,al)
    def wire(x,z,y):
        Q=[(-60,P[0][1])]+P
        for (a,za),(b,zb) in zip(Q,Q[1:]):
            if a<=y<=b: u=(y-a)/(b-a);return V((x,y,lr(za,zb,u)+z-9*u*(1-u)))
        return V((x,y,-99))
    gm=[glow((.55,.78,1),30),glow((1,.72,.40),24)]
    for i in range(48): x,z=W[i%6];cur.append((box(.16,float(g.uniform(1.5,5)),.16,gm[i%5==0],bev=0),x,z,g.uniform(0,390),g.uniform(110,170)))
    A_=aurora([(-120,300),(-30,340),(50,320),(160,350)],95,34,((.10,1,.4),(1,.10,.25)),1.7,3,320,8);area((-30,-10,60),(0,60,10),30,24000,(.35,.8,.55));Z=[sparks(50,i,(.7,.85,1),30,(.02,.05)) for i in range(2)];c=cam((0,-14,3),(0,60,18),50,60,16);D=2.9
    def up(t):
        A_[1].inputs['Location'].default_value=(t*.14,0,0)
        for o,x,z,y,v in cur: yy=(y+v*t)%390-58;o.location=wire(x,z,yy);o.scale=[sm((t-.1)/.5)]*3
        k=t/D
        shotcam(c,(lr(7.5,6,k),lr(-22,-14,k),2.6),(-.5,40,lr(14.5,16.5,k)),t,56,(0,30,18),1,0,11)
    return up,D
def night_room(): SL.livingroom(1)
def H1():  # no lights
    SL.livingroom(1);h=make('woman');h.rig.location=(-.05,.29,-.255);S=bpy.context.scene;S.world.node_tree.nodes['Background'].inputs[1].default_value=.10;ls=lamp((-1.32,.55,.6),1.7);stand((-1.32,.55,0));bpy.context.view_layer.update();pt=[o for o in bpy.data.objects if o.type=='LIGHT' and o.data.type=='POINT'];sh=[m for m in bpy.data.materials if m.name.startswith('shade')];k1=area((-1.5,-1.9,2.0),(0,.3,1.0),1.0,46,(1,.80,.55));k2=area((1.7,-1.5,1.7),(0,.3,1.0),1.0,44,(.42,.62,1));bk=par([box(.26,.19,.03,plain((.30,.06,.05),.5),(0,0,0),bev=.003),box(.25,.18,.024,plain((.72,.68,.58),.8),(0,0,.004),bev=.002)],empty());c=cam((0,-1.4,1.3),(0,.5,1.2),30,1.5,2.0);D=1.05
    def up(t):
        on=1 if t<.22 or .28<t<.33 else 0
        for o in pt: o.data.energy=16*on
        for m in sh: m.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=1.7*on
        k1.data.energy=lr(1.2,52,on);h.reset();sit(h,.13,-.46,.35,-3);n=sm((t-.36)/.25);h.spine(8,0,0);h.head(lr(14,-9,n),0,lr(0,12,n));h.look(lr(8,-5,n),0);p=V((0,.06,.80));bk.location=p;bk.rotation_euler=(rad(38),0,0)
        for sd,s in(('L',1),('R',-1)): hold(h,sd,p+V((s*.190,.058,-.047)),pole=(s,.5,-.6),fingers=(-s*.88,-.37,-.29),palm=(0,-.62,.79));h.curl(sd,0,4)
        h.expr({'calm':1-n,'shock':.55*n});h.apply();shotcam(c,(.10,-1.55,1.20),(-.08,.35,1.05),t,46,face_at(h),.6,0,12)
    return up,D
def H2():  # no fridge
    world((.12,.18,.32),.10);wh=plain((.62,.64,.66),.35,0,.3);inn=plain((.70,.72,.73),.3);gl=clear_((.8,.95,.98),.12,.8,.05);sh=[]
    P=[box(.05,.62,1.7,wh,(-.36,.3,.85)),box(.05,.62,1.7,wh,(.36,.3,.85)),box(.72,.05,1.7,inn,(0,.6,.85)),box(.77,.62,.06,wh,(0,.3,1.70)),box(.77,.62,.10,wh,(0,.3,.05))];[box(.66,.48,.012,gl,(0,.32,z)) for z in(.42,.74,1.06,1.36)];it=[((-.22,.22,.75),.045,.24,(.75,.77,.78)),((-.10,.28,.75),.038,.20,(.55,.12,.05)),((.20,.25,1.07),.05,.12,(.70,.52,.12)),((.05,.30,1.07),.055,.10,(.20,.36,.14)),((-.20,.26,1.07),.05,.16,(.62,.60,.52)),((.20,.22,.75),.05,.17,(.10,.30,.36))];[lathe([(0,0),(r,0),(r,h_*.72),(r*.45,h_*.86),(r*.45,h_),(0,h_)],plain(c,.25,0,.6),l,28) for l,r,h_,c in it];[ball(.04,plain((.55,.06,.03),.35,0,.4),(-.24+i*.085,.24,.465)) for i in range(4)];[box(.12,.16,.06,plain(c,.6),(x,.25,1.40)) for x,c in((-.2,(.7,.6,.2)),(0,(.2,.4,.6)),(.2,(.65,.62,.55)))]
    dr=empty((.38,-.02,0),(0,0,62));par([box(.74,.06,1.72,wh,(.37,0,.86)),box(.6,.10,.10,inn,(.37,.07,.55)),box(.6,.10,.10,inn,(.37,.07,1.0))]+[lathe([(0,0),(.04,0),(.04,.18),(.018,.23),(.018,.26),(0,.26)],plain(c,.2,0,.8),(.2+i*.12,.07,.60),24) for i,c in enumerate(((.05,.2,.08),(.35,.06,.03),(.75,.75,.72)))],dr);wall(5,2.7,paint((.13,.16,.18)),(0,.75,0),0);floor(5,5,wood((.14,.08,.045),(.07,.035,.02),1,.4,'X',.12));bb=ball(.03,glow((1,.95,.85),12),(0,.30,1.655));lt=area((0,.12,1.63),(0,.30,.5),.35,26,(1,.96,.90));area((-1.6,-1.6,1.9),(0,.2,.9),.9,13,(.42,.60,1));h=make('woman');h.rig.location=(-.42,-.50,0);h.rig.rotation_euler=(0,0,rad(148));c=cam((0,-2,1.3),(0,.2,1),42,2,2.4);D=1.05
    def up(t):
        on=1 if t<.30 or .38<t<.44 else 0;lt.data.energy=26*on+.01;bb.hide_render=not on;h.reset();h.stand();h.spine(7,0,0);h.head(6,0,-4);h.apply();k=t/D;shotcam(c,(.52,-1.95+.08*t,1.42),(-.02,.1,1.12),t,48,(0,.2,1.0),.6,0,13)
    return up,D
def H3():  # no card payments
    world((.35,.36,.40),.22);ct=box(2.4,.9,.05,wood((.24,.13,.06),(.13,.065,.03),1,.3),(0,0,.975));bk=plain((.022,.023,.026),.4,0,.3);bokeh(22,5,(-3,3),(2.5,5),(.6,2.4),(.05,.13));sc=[pic(.066,.050,TEX+f'card{i}.png',(0,.052,.0225),(0,0,0),em=1.2) for i in(0,1)];T_=par([box(.085,.185,.040,bk,(0,0,0),bev=.012,seg=4)]+sc+[box(.016,.012,.008,plain((.14,.145,.15),.5),(-.024+.024*i,.008-.020*j,.021),bev=.003) for i in range(3) for j in range(4)]+[box(.016,.012,.008,plain(q,.5),(-.024+.024*i,-.072,.021),bev=.003) for i,q in enumerate(((.5,.03,.03),(.5,.4,.03),(.03,.35,.08)))],empty((0,0,1.045),(32,0,6)));h=make('woman',st=None);h.rig.location=(.0,-.44,.02);h.rig.rotation_euler=(0,0,rad(180));cd=box(.086,.054,.0011,plain((.05,.14,.30),.3,0,.6),bev=.003);area((-.7,-.2,2.0),(0,0,1),.5,16,(1,.90,.76));area((.9,.8,1.6),(0,0,1),.5,12,(.6,.76,1));c=cam((0,-.5,1.4),(0,0,1),30,.6,2.8);D=1.45
    def up(t):
        for i,s in enumerate(sc): s.hide_render=(i==1)!=(t>.50)
        n=kf(t,(0,.0),(.28,1),(.62,1),(1.0,.2));p=V((.075,-.050,1.085)).lerp(V((.012,.062,1.128)),n);h.reset();cd.location=p;cd.rotation_euler=(rad(32),0,rad(8));hold(h,'R',p+V((.080,-.120,-.012)),pole=(-1,.3,-.7),fingers=(.38,-.85,.0),palm=(.15,-.10,-1));h.curl('R',30,30,0,[26,34,48,56]);tip=[(lambda qh,b:qh[1]+qh[0]@(h.T[b]-h.H[b]))(h.fk(b),b) for b in('finger1-3.R','finger2-3.R')];M=h.rig.rotation_euler.to_matrix();pn=V(h.rig.location)+M@((tip[0]+tip[1])/2);cd.location=pn+cd.rotation_euler.to_matrix()@V((-.026,.016,0));h.apply();shotcam(c,(-.20,-.44+.03*t,1.56),(.035,-.02,1.052),t,38,(0,.03,1.06),.6+2.5*max(0,1-abs(t-.52)/.08),0,14)
    return up,D
def M3(v): return tuple(v)
def pump(loc=(0,0,0)):
    rd=plain((.55,.05,.035),.35,0,.6);wh=plain((.70,.70,.68),.4);bk=plain((.02,.02,.022),.5);P=[box(.75,.50,1.75,rd,(0,0,1.0),bev=.05,seg=4),box(.78,.52,.42,wh,(0,0,1.55),bev=.04,seg=4),box(.52,.02,.24,plain((.01,.012,.014),.12,0,1),(0,-.262,1.57),bev=.01),box(.80,.56,.14,bk,(0,0,.07)),box(.10,.08,.26,bk,(.34,-.28,1.08),bev=.02)];return par(P,empty(loc))
def I():  # gas pumps need power too
    world((.030,.045,.095),1.0);nightsky(.8,-30,30);floor(40,40,asphalt());cn=plain((.55,.55,.53),.5);box(9,6,.5,cn,(0,2,4.3),bev=.03);[cyl(.16,.16,4.2,cn,(x,2.4,2.1),n=20) for x in(-3,3)];tl=[box(1.5,.5,.03,glow((.95,.97,1),7),(x,1.6,4.04),bev=0) for x in(-1.6,1.6)];lt=area((0,1.2,3.95),(0,.6,0),2.4,190,(.93,.97,1));pump((0,1.35,.0));pump((2.6,1.35,0));dg=box(.42,.004,.14,glow((.4,1,.6),2.6),(0,1.074,1.57),bev=0);ho=None;carbody((-1.95,.7,0),0,(.05,.10,.17));h=make('friend');h.rig.location=(.30,.58,0);h.rig.rotation_euler=(0,0,rad(18));nz_=par([box(.035,.05,.17,plain((.02,.02,.022),.4),(0,0,0),bev=.012),tube([(0,-.0,.07),(0,-.06,.13),(0,-.17,.12)],.012,plain((.6,.6,.62),.25,1))],empty());area((-2.0,-2.4,2.2),(.2,.6,1.3),1,170,(.50,.68,1));area((1.9,-.6,2.0),(.3,.6,1.4),.6,50,(.35,1,.6));A_=aurora([(-60,60),(-20,72),(20,64),(70,80)],34,14,((.12,1,.4),(1,.1,.25)),1.4,3,300,3);tb=tube([(.47,1.10,1.10),(.56,1.02,.55),(.50,1.08,.30),(.40,1.15,.62),(.38,1.2,1.0)],.016,plain((.015,.015,.016),.5));c=cam((0,-2.6,1.5),(0,.6,1.3),46,3,2.6);D=2.1
    def up(t):
        on=1 if t<.42 or .50<t<.56 else 0;lt.data.energy=190*on+.01;dg.hide_render=not on;[setattr(o,'hide_render',not on) for o in tl];A_[1].inputs['Location'].default_value=(t*.1,0,0);h.reset();h.stand();n=sm((t-.65)/.35);h.spine(4,0,0);h.head(lr(9,-10,n),0,lr(-10,14,n));h.look(lr(6,-3,n),0);nz_.location=(.47,1.12,1.22);nz_.rotation_euler=(rad(10),0,rad(90));[(h.arm(sd,h.fk('upperarm01.'+sd)[1]+(V((s*.09,-.03,-.50))).lerp(V((s*.10,-.30,-.20)),n),pole=(s,.6,-.6),fingers=V((0,-.1,-1)).lerp(V((s*.35,-.75,.30)),n),palm=V((-s,.1,0)).lerp(V((0,.25,1)),n)),h.curl(sd,18,10,3*n)) for sd,s in(('L',1),('R',-1))];h.expr({'calm':1-n,'confused':1.0*n},eye_closure=blink(t,.6));h.apply();k=t/D;shotcam(c,(lr(-.30,-.15,k),lr(-2.35,-2.1,k),1.45),(.12,.6,1.28),t,46,face_at(h),.7,0,15)
    return up,D
def J1():  # a satellite dies
    world((0,0,0),0);stars(700,300,9);S=(-.8,-.6,.5);e=SPC.earth(22,(5,24,-24.5),S,lights=2);e.rotation_euler=SPC.face(-40,-28);SPC.sunlight(S,5);s=satellite();sp=[(sparks(70,i,(.8,.9,1),34,(.008,.02)),t0) for i,t0 in enumerate((.30,.62,.9))];lg=bpy.data.lights.new('l','POINT');lg.color=(.75,.86,1);L=link(bpy.data.objects.new('z',lg));L.location=(.5,-.9,.6);f=particles(260,7,(9,6,5),r=.006,ln=(.3,.9));bk=[ball(.05,glow((1,.1,.05),30),(.4,-.58,.72)),ball(.05,glow((.2,1,.3),30),(-.4,-.58,.72))];par(bk,s);c=cam((0,-9,1),(0,0,0),44,9,6);D=1.7
    def up(t):
        f(t,9);z=sm((t-.3)/1.3);s.rotation_euler=(rad(12+14*z),rad(10*z),rad(-24+26*z));fz=0
        for b,t0 in sp:
            u=t-t0;b(u,(.4-.5*(t0-.3),-.75,.55),2.6,3.0);fz=max(fz,max(0,1-abs(u-.05)/.1))
        lg.energy=900*fz;bk[1].hide_render=t>.3;bk[0].hide_render=not(t>.3 and int(t*8)%2);shotcam(c,(-1.2+.4*t,-8.4,1.6),(0,0,.0),t,46,(0,0,0),1+5*fz,-6,16)
    return up,D
def J2():  # lost
    SL.nightlight();_,wh=SL.car();h=make('woman');h.rig.location=(0,.13,-.40);bokeh(24,3,(-3,4),(-14,-8),(.6,3.0));floor(40,40,plain((.01,.012,.016),.4),(0,0,-.1));sc=[pic(.082,.164,TEX+f'gps{i}.png',(0,-.006,0),(90,0,0),em=1.1) for i in range(3)];ph=par([box(.088,.010,.172,plain((.015,.015,.017),.3,0,.6),(0,0,0),bev=.004)]+sc+[box(.03,.05,.03,plain((.02,.02,.02),.5),(0,.03,-.06))],empty((.245,-.42,1.02)));area((.25,-1.35,1.45),(0,.15,1.15),.5,22,(1,.72,.42));area((-1.3,-.4,1.5),(0,.2,1.1),.5,26,(.5,.68,1));area((.25,-.30,1.05),(0,.15,1.15),.12,1.6,(.65,.8,1));c=cam((0,-1,1),(0,0,1),30,1,2.2);D=1.75
    def up(t):
        n=0 if t<.35 else 1+(int(t*2.4)%2);[setattr(s,'hide_render',i!=n) for i,s in enumerate(sc)];ph.rotation_euler=(rad(-8),0,rad(205));h.reset();h.rot('root',-4,0,0);h.spine(6,0,-4);h.head(4,0,lr(0,24,sm((t-.25)/.3)));h.look(-1,6)
        for sd,s in(('L',1),('R',-1)): a=h.H['foot.'+sd];h.leg(sd,(s*.12,-.50,a.z+.44),foot=(-15,0,s*5));q=wh.location+V((s*.155,.02,.10));hold(h,sd,q+V((s*.02,.09,-.02)),pole=(s,.5,-.9),fingers=(-s*.35,-1,.35),palm=(-s*.4,-.3,-1));h.curl(sd,42,22)
        h.expr({'confused':1.1},eye_closure=blink(t,1.4));h.apply();shotcam(c,(-.20,-.92,1.24),(.09,.1,1.10),t,46,face_at(h),1.2,0,17)
    return up,D
def J2b():  # the phone itself
    SL.nightlight();_,wh=SL.car();bokeh(30,3,(-3,4),(-14,-8),(.6,3.0));floor(40,40,plain((.01,.012,.016),.4),(0,0,-.1));sc=[pic(.082,.164,TEX+f'gps{i}.png',(0,.0062,0),(90,0,180),em=1.1) for i in range(3)];par([box(.088,.010,.172,plain((.015,.015,.017),.3,0,.6),(0,0,0),bev=.004)]+sc+[box(.03,.05,.03,plain((.02,.02,.02),.5),(0,-.03,-.06))],empty((.24,-.52,1.05),(0,0,0)));area((.6,.4,1.35),(.24,-.5,1.0),.4,5,(.55,.70,1));area((-.4,.2,1.35),(.24,-.5,1.0),.3,3,(1,.7,.4));c=cam((0,0,1),(0,-1,1),30,1,2.2);D=.9
    def up(t): n=0 if t<.22 else 1+int(t*3.3)%2;[setattr(s,'hide_render',i!=n) for i,s in enumerate(sc)];shotcam(c,(.20,-.02,1.13),(.235,-.52,1.04),t,34,(.24,-.52,1.05),1.4,2,18)
    return up,D
def J3():  # radio silence
    world((.10,.14,.24),.5);sky(3,20,.05,.45,.45,.6,cloudc=(.6,.5,.55),seed=3);LD.far((.02,.028,.015));[pine((x,y,0),8+i%4,i,n=1400) for i,(x,y) in enumerate(((-7,16),(-4,20),(-1.5,24),(2.5,18),(5,22),(8,17)))];h=make('worker_');hardhat(h,(.62,.62,.60));bk=plain((.02,.021,.024),.45,0,.2);rd=par([box(.058,.034,.13,bk,(0,0,0),bev=.008),cyl(.007,.006,.15,bk,(-.018,0,.135),n=14),cyl(.008,.008,.018,bk,(.014,0,.074),n=14),box(.036,.002,.022,glow((1,.45,.10),2.2),(0,-.018,.035),bev=.001)]+[box(.036,.002,.003,plain((.10,.10,.11),.5),(0,-.018,-.012-.008*i),bev=0) for i in range(5)],empty());area((-1.3,-1.5,2.1),(0,0,1.5),.7,38,(1,.76,.50));area((1.4,.4,1.9),(0,0,1.5),.7,34,(.45,.65,1));c=cam((0,-1.4,1.5),(0,0,1.5),40,1.5,2.0);D=1.7
    def up(t):
        h.reset();h.stand();a=sm((t-.55)/.25)*(1-sm((t-1.35)/.2));h.spine(3,0,0);h.head(3,-6,-8);h.look(2,-10);sh=.012*math.sin(t*38)*a;p=V((-.155,-.165+sh,1.475+.02*a));rd.location=p;rd.rotation_euler=(rad(-6),rad(8),rad(-22));hold(h,'R',p+V((-.058,.062,-.055)),pole=(-1,.1,-.9),fingers=(.45,-.42,.72),palm=(.72,-.10,-.35));h.curl('R',58,28);tk=max(0,math.sin(t*13))*(t<.55);h.expr({'talk':.9*tk,'worry':.45,'angry':.45*a,'confused':.5*(t>.5)},eye_closure=blink(t,.6,1.5));h.apply();shotcam(c,(.12,-1.30+.05*t,1.52),(-.05,0,1.50),t,38,face_at(h),.8,0,19)
    return up,D
CAST['worker_']=dict(male=1,age=46,muscle=.6,weight=.58,height=.55,skin='middleage_caucasian_male',eyes='grey',brow='eyebrow001',outfit='male_worksuit01',shoes='shoes02',st=dict(style='crop',color=(.10,.07,.05),seed=9,scale=.8),d={'head/head-square':.4,'eyes/*-eye-scale-incr':.35})
def K1():  # 1989, in front of the television
    world((.16,.18,.26),.15);wl=paint((.30,.20,.12));wall(5,2.7,wl,(0,1.0,0),0,(.95,1.55,1.1,1.1));pic(3.4,3.4,TEX+'night.png',(1.2,3.0,1.7),(90,0,0),em=.8);floor(6,5,fabric((.22,.13,.07),300),(0,-1,0));sofa((0,.42,0),0,(.26,.13,.06));stand((-1.42,.55,0));lp=lamp((-1.42,.55,.6),1.5);h=make('dad');h.rig.location=(0,.42,-.40);frame(.5,.4,TEX+'pic1.png',(-.45,.98,1.7));pt=[o for o in bpy.data.objects if o.type=='LIGHT' and o.data.type=='POINT'];sh=[m for m in bpy.data.materials if m.name.startswith('shade')];tv=area((.1,-2.0,.95),(0,.3,1.0),.6,30,(.55,.72,1));kk=area((-1.5,-1.6,2.0),(0,.3,1.0),1,20,(1,.78,.5));fl=area((1.6,.7,1.9),(0,.3,1),.7,40,(.45,.60,1));bw=lathe([(0,0),(.05,0),(.105,.06),(.11,.075),(.104,.075),(.05,.012),(0,.012)],plain((.55,.40,.10),.3,0,.8));g=np.random.default_rng(1);pc=[puff(plain((.85,.76,.50),.8),i,3,.4) for i in range(40)]
    for i,p in enumerate(pc): a=i*2.4;r=.08*math.sqrt((i+.5)/40);p.location=(r*math.cos(a),r*math.sin(a),.072+.022*(1-r/.08));p.scale=[.013]*3;p.rotation_euler=(i,i*2,0);p.parent=bw
    c=cam((0,-1.8,1.2),(0,.4,1),42,2,2.0);D=3.4
    def up(t):
        off=t>2.55 and not(2.62<t<2.68);tv.data.energy=0.01 if off else 30*(1+.35*math.sin(t*11)*math.sin(t*4.1));kk.data.energy=.5 if off else 20
        for o in pt: o.data.energy=.01 if off else 13
        for m in sh: m.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=0 if off else 1.5
        h.reset();sit(h,.17,-.46,.40,-8);n=sm((t-2.72)/.25);h.spine(2,0,0);h.head(lr(3,-10,n),0,lr(0,-12,n));h.look(lr(2,-4,n),0);bp=V((0,.06,.60));bw.location=bp;g_=kf(t,(.3,0),(.8,1),(.95,1),(1.4,0),(9,0));hold(h,'L',bp+V((.150,.065,.035)),pole=(1,.5,-.5),fingers=(-.30,-.95,.0),palm=(-.95,.30,.1));h.curl('L',26,10);mo=face_at(h)+V((0,-.05,-.085));hold(h,'R',(bp+V((-.03,.05,.19))).lerp(mo+V((-.06,-.05,-.055)),g_),pole=(-1,.3,-.7),fingers=V((.5,-.35,-.8)).lerp(V((.45,.35,.75)),g_),palm=V((.3,.9,-.2)).lerp(V((.3,.8,-.3)),g_));h.curl('R',44,24);ch=max(0,math.sin(t*14))*(1.0<t<2.5);h.expr({'calm':1-n,'shock':.5*n},mouth_open=.15*ch+.25*g_,eye_closure=blink(t,.5,1.8));h.apply();k=t/D;shotcam(c,(lr(.25,.12,k),lr(-1.75,-1.45,k),1.18),(0,.35,.98),t,46,face_at(h),.6,0,20)
    return up,D
def snowtown(t_off=0):
    world((.020,.030,.065),1.0);nightsky(.7,20,25);s=snowm();G_=lambda X,Y:np.clip((Y-20)*.09,0,40)+.5*fb(X*.05,Y*.05,4);grid(np.linspace(-90,90,150),np.linspace(-30,170,170),G_,s);g=np.random.default_rng(8);H=[];pr=[]
    for r in range(6):
        for i in range(7):
            x=(i-3)*13+g.uniform(-2,2)+(r%2)*6;y=22+r*17+g.uniform(-2,2);n0=set(bpy.data.objects);house((x,y,float(G_(np.array(x),np.array(y)))),g.uniform(-14,14),[(.32,.10,.07),(.42,.40,.36),(.16,.22,.28),(.45,.36,.20)][int(g.integers(4))],8.5,7,2.7,int(g.integers(1,3)),(.62,.66,.72),1.8 if r<3 or g.random()<.7 else 1.8,seed=r*9+i);new=[o for o in bpy.data.objects if o not in n0];H.append((r,new))
    for r,O in H:
        for o in O:
            if o.type=='LIGHT': bpy.data.objects.remove(o)
    L=[]
    for r,O in H:
        for o in list(O):
            try: m=o.data.materials[0].name if o.type=='MESH' and o.data.materials else ''
            except ReferenceError: continue
            if m.startswith('winlit') or m.startswith('g'): L.append((r,o))
    for i in range(30): x=g.uniform(-70,70);y=g.uniform(26,140);pine((x,y,float(G_(np.array(x),np.array(y)))-.3),g.uniform(6,11),i,snow=.45,n=700)
    return L
def K2(D=2.6):  # a whole province goes dark
    L=snowtown();fl=None;A_=aurora([(-150,190),(-50,215),(40,200),(160,225)],95,13,((.12,1,.42),(1,.10,.28)),.4,5,340,8);k_=area((-40,-20,70),(0,60,0),50,30000,(.45,.62,.95));c=cam((0,-24,14),(0,40,10),50,50,16);m0=[(1,o) for o in ()]
    def up(t):
        A_[1].inputs['Location'].default_value=(t*.10,0,0);A_[0].data.materials[0].node_tree.nodes['on'].outputs[0].default_value=lr(.5,2.6,sm((t-1.0)/1.4))
        for r,o in L: u=t-(1.35-.0*r+(5-r)*.17);o.hide_render=u>0 and not .05<u<.10
        k=t/D;shotcam(c,(lr(-4,3,k),lr(-16,-10,k),lr(17,19,k)),(0,60,lr(14,17,k)),t,54,(0,50,8),1.2,0,21)
    return up,D
def control(mode='89'):  # control room: a wall of lamps and dials, or of screens
    world((.10,.12,.16),.12)
def K3():  # under two minutes
    world((.10,.12,.16),.16);pn_=plain((.16,.20,.18),.5);wall(6,3,pn_,(0,.6,0),0);[box(.012,.02,3,plain((.06,.07,.07),.6),(-3+i*.75,.59,1.5),bev=0) for i in range(9)];g=np.random.default_rng(2);L=[];gm=glow((.15,1,.35),5);rm=glow((1,.06,.03),9)
    for r in range(4):
        for i in range(12): x=-1.32+i*.24;z=1.02+r*.27;cyl(.036,.036,.02,plain((.5,.5,.5),.3,1),(x,.58,z),(90,0,0),24);a=ball(.026,gm,(x,.565,z),(1,.6,1));b=ball(.026,rm,(x,.565,z),(1,.6,1));L.append((a,b,abs(x)*.55+g.uniform(0,.28)))
    ds=[(disc(.11,TEX+'power.png',(x,.575,2.24),em=.12),par([box(.006,.003,.085,plain((.7,.04,.02),.4),(0,0,.03),bev=.001)],empty((x,.568,2.24)))) for x in(-.75,-.25,.25,.75)];box(3.2,.7,.08,plain((.22,.24,.22),.5),(0,.05,.86),(12,0,0));[box(.05,.05,.03,plain(q,.4),(-.9+i*.15,-.06,.89),(12,0,0)) for i,q in enumerate([(.5,.05,.03),(.5,.4,.05),(.05,.3,.1)]*4)]
    h=make('dad',outfit='male_elegantsuit01',shoes='shoes03');h.rig.location=(-.12,-.50,0);h.rig.rotation_euler=(0,0,rad(180));area((-1.6,-1.7,2.5),(0,.2,1.4),1,44,(1,.90,.75));al=area((0,-.2,2.7),(0,-.3,1),1.4,1,(1,.10,.06));c=cam((0,-2.4,1.6),(0,.4,1.5),44,2.4,2.8);D=2.3
    def up(t):
        n=0
        for a,b,d in L: r=t>.12+d;n+=r;a.hide_render=r;b.hide_render=not r or (int(t*7+d*9)%3==0 and t<1.6)
        for i,(d,e) in enumerate(ds): e.rotation_euler=(0,rad(lr(60,-120,sm((t-.2-.1*i)/.9))+3*math.sin(t*30+i)),0)
        al.data.energy=60*n/len(L)*(.6+.4*math.sin(t*14));h.reset();h.stand();h.spine(4,0,0);m=sm((t-.6)/.3);h.head(-6,0,lr(12,-16,m));p=h.fk('upperarm01.L')[1]
        for sd,s in(('L',1),('R',-1)): q,p=h.fk('upperarm01.'+sd);hh=h.eyeh+V((s*.105,.03,.115));a=(p+V((s*.08,-.05,-.50))).lerp(hh,m);h.arm(sd,a,pole=(s,-.2,.1),fingers=V((0,-.1,-1)).lerp(V((-s*.7,.45,.5)),m),palm=V((-s,0,0)).lerp(V((-s*.6,.5,-.6)),m));h.curl(sd,18,10)
        h.apply();k=t/D;shotcam(c,(lr(.45,.25,k),lr(-2.5,-2.2,k),1.62),(.02,.4,1.55),t,50,(0,.5,1.5),1.0,0,22)
    return up,D
def L1(v=0):  # nine cold hours
    SL.livingroom(1);S=bpy.context.scene;S.world.node_tree.nodes['Background'].inputs[1].default_value=.09;a=make('dad');b=make('woman');a.rig.location=(-.31,.42,-.40);b.rig.location=(.33,.29,-.255);a.rig.rotation_euler=(0,0,rad(8));b.rig.rotation_euler=(0,0,rad(-10));table((.02,-.55,0),1.0,.5,.44,wood());cs=[candle((-.16,-.55,.44),.17),candle((.10,-.50,.44),.11),candle((.24,-.62,.44),.14)];area((1.8,-1.0,1.9),(0,.3,1.0),1,13,(.42,.60,1));area((0,-.75,.75),(0,.35,1.0),.4,9,(1,.56,.24))
    def posed(t):
        for h,s0 in((a,1),(b,-1)):
            h.reset();sit(h,.13,-.46,.40 if s0>0 else .35,-3);sh=.4*math.sin(t*43+s0);h.spine(10,s0*2+sh*.4,0);h.head(6,s0*5,s0*(8 if s0>0 else 10));h.look(6,0)
            for sd,s in(('L',1),('R',-1)): h.arm(sd,(s*.075,-.235,1.05+.012*math.sin(t*9+s0)*s),pole=(s,.4,-.5),fingers=(-s*.62,-.55,.42),palm=(-s*.8,.1,-.3));h.curl(sd,36,14)
    posed(0);[h.apply() for h in(a,b)]
    c=cam((0,-2.3,1.2),(0,.4,.9),44,2.4,2.0);D=4.2
    def up(t):
        for i,(e,f,l) in enumerate(cs): w=1+.12*math.sin(t*13+i*2)+.08*math.sin(t*23+i);f.scale=(1,1,w);l.data.energy=2.6*w
        posed(t);n=sm((t-2.0)/.5);b.head(4,-3,lr(-10,22,n));b.look(4,lr(0,10,n));a.expr({'worry':.7,'tired':.4},eye_closure=blink(t,1.2,3.1));b.expr({'worry':.8,'tired':.25},eye_closure=blink(t,.7,2.5));a.apply();b.apply();k=t/D;shotcam(c,(lr(.35,.05,k),lr(-2.45,-2.05,k),lr(1.25,1.15,k)),(.0,.25,.90),t,46,face_at(a),.6,0,23) if not v else shotcam(c,(lr(.62,.52,k),lr(-1.25,-1.05,k),1.20),(.30,.3,1.03),t,38,face_at(b),.6,0,23)
    return up,D
def M1():  # the monster of 2012
    world((0,0,0),0);stars(700,300,8);c=cam((0,-4,0),(0,0,0),40,4,8);o=SPC.sun_ball(1,(-1.25,1.5,-.2),power=1.5);SPC.glare(2.8,(-1.25,1.9,-.2),(1,.40,.10),1.0,.28);P=[plasma(1,(1,.28,.05),2.0,i) for i in range(3)];f=particles(500,11,(6,3,3));D=3.3
    def up(t):
        f(t,2.4);SPC.sun_time(o,t*.04);g=sm(t/3.6)
        for i,(p,mp,on) in enumerate(P): R=.35+1.35*g+.15*i;p.scale=(R*.8,R,R);p.location=(-.55+1.9*g+.45*i*g,.9-1.1*g+.2*i,.05*i);mp.inputs['Location'].default_value=(-t*.3,i*3,t*.1);on.default_value=2.4-.9*g
        k=t/D;shotcam(c,(lr(.6,1.0,k),lr(-4.4,-5.0,k),.55),(lr(-.35,.25,k),0,0),t,48,(0,0,0),.6+1.2*g,lr(-3,3,k),24)
    return up,D
def M2():  # it crosses the orbit where Earth was a week before
    world((0,0,0),0);stars(900,300,8);c=cam((0,-8,6),(0,0,0),44,8,16);su=SPC.sun_ball(.42,power=1.8);SPC.glare(1.7,(0,0,0),(1,.45,.12),.6,.26);R=3.0;ob=tube([(R*math.cos(a),R*math.sin(a),0) for a in np.linspace(0,6.2832,90)],.010,glow((.55,.75,1),1.3));a0=rad(-52);S=(0,0,0);l=bpy.data.lights.new('l','POINT');l.energy=900;l.color=(1,.95,.85);l.shadow_soft_size=.3;link(bpy.data.objects.new('l',l));area((-3.5,-7.5,4),(0,-3,0),1.5,520,(1,.93,.82));er=SPC.earth(.21,(0,0,0),(-.65,-.55,.55),lights=2,seg=128);P=[plasma(1,(1,.28,.05),2.2,i) for i in range(2)];tr=[ball(.014,glow((.6,.8,1),4)) for i in range(7)];rg=tube([(.36*math.cos(a),.36*math.sin(a),0) for a in np.linspace(0,6.2832,40)],.008,glow((1,.25,.12),6));D=2.9;ah=rad(-88)
    ae=ah+rad(16)
    def up(t):
        th=ae+rad(1.4)*t;er.location=(R*math.cos(th),R*math.sin(th),0);d=V((math.cos(ah),math.sin(ah),0));g=sm(t/2.4)
        for i,o in enumerate(tr): q=lr(ah,ae,i/7);o.location=(R*math.cos(q),R*math.sin(q),0)
        rg.location=(R*math.cos(ah),R*math.sin(ah),0);rg.scale=[1+.12*math.sin(t*9)]*3
        for i,(p,mp,on) in enumerate(P): w=.25+.40*g;p.scale=(w*.95,w*1.25,w);p.location=d*lr(.6,3.7+.25*i,g);p.rotation_euler=(0,0,ah+math.pi/2);mp.inputs['Location'].default_value=(0,t*.3,i*2);on.default_value=2.4
        k=t/D;shotcam(c,(lr(1.7,1.5,k),lr(-8.6,-7.4,k),lr(5.2,4.6,k)),(lr(.4,.55,k),lr(-1.5,-1.9,k),0),t,38,(0,-2.5,0),.6,0,25)
    return up,D
def N1():  # racing through space
    world((0,0,0),0);stars(1200,300,10);S=(.1,-1,.15);e=SPC.earth(1,(0,0,0),S,lights=2,seg=192);SPC.sunlight(S,4.5);g=np.random.default_rng(6);M=[glow((1,.45,.14),5),glow((1,.28,.08),4),glow((1,.8,.5),8)];P=[(box(.006*float(q),float(g.uniform(.4,1.4)),.006*float(q),M[int(g.integers(3))],bev=0),float(g.uniform(-2.2,2.2)),float(g.uniform(0,34)),float(g.uniform(-2.6,2.6))) for q in g.uniform(.5,2,620)];C=[plasma(1,(1,.30,.06),.9,i,.75) for i in range(4)];c=cam((0,-30,0),(0,0,0),44,30,16);D=3.45
    def up(t):
        k=t/D;y=lr(-34,-5.4,k**1.35);e.rotation_euler=SPC.face(-95-2*t,20)
        for o,x,q,z in P: o.location=(x*1.6,y-1+((q+t*9)%34),z*1.6)
        for i,(p,mp,on) in enumerate(C): a=i*1.7+.5;p.location=(4.1*math.cos(a),y+6+2.4*i,4.3*math.sin(a));p.scale=(3.1,5.2,3.1);mp.inputs['Location'].default_value=(i*2,-t*.8,0)
        shotcam(c,(.05,y,.15),(0,0,0),t,46,(0,0,0),1.5,lr(-10,4,k),26)
    return up,D
def screens():  # today's space weather office
    world((.10,.13,.20),.14);wall(7,3.2,plain((.05,.06,.075),.7),(0,1.2,0),0);floor(8,6,fabric((.07,.08,.10),300));bz=plain((.012,.012,.014),.35);S=[]
    box(1.76,.05,1.76,bz,(0,1.14,1.80));S=[pic(1.68,1.68,TEX+f'sunscr{i}.png',(0,1.112-.0*i,1.80),em=1.25) for i in(0,1)]
    for s in(-1,1): box(1.12,.05,.68,bz,(s*1.52,1.12,2.28));pic(1.06,.60,TEX+'flux.png',(s*1.52,1.09,2.28),em=1.2);box(1.12,.05,.68,bz,(s*1.52,1.12,1.50));pic(1.06,.60,TEX+'flux.png',(s*1.52,1.09,1.50),em=1.2)
    return S
def O1():
    S=screens();S[1].hide_render=True;h=make('sci');h.rig.location=(-.30,-.05,0);h.rig.rotation_euler=(0,0,rad(150));area((-1.3,-1.7,2.2),(-.2,0,1.4),.8,75,(1,.86,.70));area((.3,.95,1.8),(-.2,0,1.3),1.2,30,(1,.55,.25));area((1.7,.2,1.9),(-.2,0,1.4),.6,16,(.5,.68,1));cp=mug(plain((.08,.16,.22),.25,0,.6));c=cam((0,-2,1.5),(0,.5,1.5),42,2,2.2);D=4.2
    def up(t):
        h.reset();h.stand();n=sm((t-1.7)/.6)*(1-sm((t-3.4)/.5));h.spine(0,0,0);h.head(-3,0,lr(18,64,n));h.look(-2,lr(0,8,n));M=h.rig.rotation_euler.to_matrix();p=V(h.rig.location)+M@V((-.13,-.27,1.10));cp.location=p-V((0,0,.05));cp.rotation_euler=(0,0,rad(150+115));hold(h,'R',p+M@V((-.055,.072,-.005)),pole=(-1,.5,-.7),fingers=(.42,-.9,.02),palm=(.9,.42,0));h.curl('R',46,24);h.expr({'calm':1,'smile':.55*n},eye_closure=blink(t,.9,2.4,3.6));h.apply();k=t/D;shotcam(c,(lr(.55,.30,k),lr(-2.15,-1.85,k),1.52),(lr(.0,-.05,k),.5,1.55),t,48,face_at(h),.6,0,27)
    return up,D
def O1b():  # lit by the Sun on the screen
    world((.05,.07,.12),.3);wall(7,3.2,plain((.05,.06,.08),.7),(0,3.0,0),0);h=make('sci',hi=1);h.rig.location=(0,0,0);bokeh(16,4,(-2,2),(2.2,2.8),(.8,2.4),(.02,.05));ss=area((.95,-1.25,1.95),(0,0,1.5),.55,46,(1,.66,.40));area((-1.4,.4,1.9),(0,0,1.5),.5,30,(.45,.62,1));cp=mug(plain((.08,.16,.22),.25,0,.6));c=cam((0,-1.4,1.5),(0,0,1.5),40,1.4,2.2);D=1.9
    def up(t):
        h.reset();h.stand();h.spine(0,0,0);h.head(-5,0,5);h.look(-3,3*math.sin(t*1.7));g=kf(t,(0,0),(.35,1),(.9,1),(1.3,0),(3,0));f=face_at(h);p=V((-.13,-.27,1.18)).lerp(f+V((-.012,-.085,-.115)),g);cp.location=p-V((0,0,.05));cp.rotation_euler=(rad(-24*g),0,rad(200));hold(h,'R',p+V((-.066,.070,-.010)),pole=(-1,.4,-.7),fingers=(.42,-.90,.05),palm=(.90,.42,0));h.curl('R',44,14);h.expr({'calm':1,'smile':.7*(1-g)},eye_closure=blink(t,1.5));h.apply();ss.data.energy=46*(1+.10*math.sin(t*3));shotcam(c,(.24-.04*t,-1.28,1.52),(0,0,1.535),t,25,f,.45,0,30)
    return up,D
def O2():  # the warning
    S=screens();h=make('sci',hi=1);h.rig.location=(0,-1.05,0);al=area((0,.6,2.0),(0,-1,1.5),1.4,20,(1,.10,.06));area((-1.0,-2.3,1.9),(0,-1,1.5),.6,40,(1,.86,.72));area((1.3,-1.4,1.7),(0,-1,1.5),.5,12,(.5,.68,1));c=cam((0,-2.2,1.5),(0,-1,1.5),42,1.2,2.6);D=1.55
    def up(t):
        w=int(t*5)%2 if t>.15 else 0;S[1].hide_render=t<.15;S[0].hide_render=t>=.15;al.data.energy=(70 if w else 26) if t>.15 else 4;h.reset();h.stand();n=sm((t-.2)/.3);h.spine(0,0,0);h.head(2,0,lr(4,-30,n));h.look(0,lr(0,-10,n));h.expr({'calm':1-n,'shock':.55*n,'worry':.3*n});h.apply();shotcam(c,(.50,-2.35+.06*t,1.52),(.10,-.9,1.57),t,40,face_at(h),.7,0,28)
    return up,D
def P1():  # plug it in
    SL.livingroom(0);table((.2,-.55,0),1.0,.5,.5,wood());h=make('woman');h.rig.location=(.02,.29,-.255);area((-1.5,-1.9,2.0),(0,.3,1.0),1.0,60,(1,.88,.74));area((1.7,-.9,1.7),(0,.3,1.0),.6,18,(.65,.78,1));sc=pic(.071,.150,TEX+'charge.png',(0,-.0055,0),(90,0,0),em=1.3);ph=par([box(.076,.009,.158,plain((.02,.02,.022),.2,0,.6),(0,0,0),bev=.004),sc],empty());cb=[None];wc=plain((.75,.75,.74),.4);pl_=par([box(.012,.008,.026,wc,(0,0,-.013),bev=.002)],empty());ca=bpy.data.curves.new('c','CURVE');ca.dimensions='3D';ca.bevel_depth=.0022;ca.materials.append(wc);s=ca.splines.new('NURBS');s.points.add(5);s.use_endpoint_u=True;s.order_u=4;link(bpy.data.objects.new('cable',ca));c=cam((0,-1.4,1.3),(0,.5,1.2),32,1.5,2.0);D=3.6
    def up(t):
        h.reset();sit(h,.13,-.46,.35,-2);n=sm((t-1.15)/.35);h.spine(9,0,0);h.head(lr(17,0,n),lr(0,5,n),lr(-3,2,n));h.look(lr(10,0,n),0);p=V((-.02,-.10,.98));ph.location=p;ph.rotation_euler=(rad(-14),0,rad(7));g=sm((t-.25)/.45);R=ph.rotation_euler.to_matrix();e=p+R@V((0,0,lr(-.17,-.079,g)));pl_.location=e;pl_.rotation_euler=ph.rotation_euler;sc.hide_render=t<.74;pp=[e+R@V((0,0,-.025)),e+R@V((0,0,-.07)),e+V((.05,.02,-.20)),e+V((.22,-.10,-.33)),V((.42,-.55,.52)),V((.75,-.6,.505))]
        for a,b in zip(s.points,pp): a.co=(*b,1)
        hold(h,'R',p+V((-.072,.078,-.045)),pole=(-1,.5,-.6),fingers=(.48,-.55,.62),palm=(.75,.10,-.45));h.curl('R',34,20);q=sm((t-.85)/.4);hold(h,'L',(e+V((.050,.095,-.075))).lerp(V((.20,.0,.66)),q),pole=(1,.5,-.6),fingers=V((-.42,-.80,.42)).lerp(V((-.25,-1,-.1)),q),palm=V((-.75,.2,.3)).lerp(V((0,0,-1)),q));h.curl('L',lr(44,16,q),lr(26,8,q))
        h.expr({'calm':1-n,'smile':1.1*n},eyebrows_up=.3*n,eye_closure=blink(t,.6,1.9,3.0));h.apply();k=t/D;shotcam(c,(lr(.16,.06,k),lr(-1.34,-1.12,k),1.24),(-.0,.25,lr(1.0,1.07,n)),t,42,p if t<1.1 else face_at(h),.6,0,29)
    return up,D
FN=dict(A=A,B=B,C1=C1,C2=C2,C3=C3,D1=D1,D2=D2,E1=E1,E2=E2,F1=F1,F2=F2,G1=lambda:E2(3.95,1,1),H1=H1,H2=H2,H3=H3,I=I,J1=J1,J2=J2,J2b=J2b,J3=J3,K1=K1,K2=K2,K3=K3,L1=L1,L1b=lambda:L1(1),M1=M1,M2=M2,N1=N1,N2=lambda:B(2.2,1),O1=O1,O1b=O1b,O2=O2,P1=P1)
SPEED=1.0
CUTS=[('A',0,0),('B',2.52,0),('C1',4.14,0),('C2',7.31,0),('C3',9.64,0),('D1',12.07,0),('D2',14.91,0),('E1',18.42,0),('E2',21.8,0),('F1',23.79,0),('F2',27.48,0),('G1',30.48,0),('H1',34.38,0),('H2',35.4,0),('H3',36.44,0),('I',37.86,0),('J1',39.94,0),('J2b',41.48,0),('J2',42.3,0),('J3',43.16,0),('K1',44.79,0),('K2',48.12,0),('K3',50.65,0),('L1',52.92,0),('L1b',55.32,58),('M1',57.16,0),('M2',60.36,0),('N1',63.19,0),('N2',66.6,0),('O1',68.68,0),('O1b',70.9,0),('O2',72.68,0),('P1',74.09,0)]
