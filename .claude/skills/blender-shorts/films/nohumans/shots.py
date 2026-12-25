# "What if every human vanished right now?"  One city: today, a year on, centuries on.
from city import *
from city import _nm
from scans import scan
import sets,land
TXT=MY
CAST['friend']={**CAST['friend'],'brow':'eyebrow009'}
CAST['wo2']={**CAST['woman'],'skin':'young_asian_female','race':{'asian':1},'hair':('toigo_curled_under_bob',(.07,.05,.05)),'eyes':'darkbrown','tex':{'female_casualsuit01':'wtee_rose.jpg'}}
CAST['mum']=dict(male=0,age=34,muscle=.45,weight=.5,height=.5,race={'african':1},skin='young_african_female',eyes='darkbrown',brow='eyebrow010',lash='eyelashes03',outfit='female_casualsuit01',tex={'female_casualsuit01':'wtee_teal.jpg'},shoes='shoes04',hair=('braid01',(.05,.035,.03)),d={**EY})
CAST['ranger']={**CAST['guy'],'age':38,'outfit':'male_casualsuit04','tex':{'male_casualsuit04':'tee_olive.jpg'},'st':dict(style='crop',color=(.05,.03,.018),seed=5,scale=.8)}
def art():
    if os.path.exists(MY+'nh_sub.png'): return
    im=Image.new('RGB',(1400,420),(16,18,20));d=ImageDraw.Draw(im);d.rectangle((0,30,1400,44),fill=(235,235,235));d.text((60,240),'SUBWAY',font=ImageFont.truetype(DV,210),fill=(240,240,240),anchor='lm')
    d.ellipse((1130,130,1340,340),fill=(20,120,60));d.text((1235,236),'7',font=ImageFont.truetype(DV,150),fill='white',anchor='mm');im.save(MY+'nh_sub.png')
    im=Image.new('RGB',(900,520),(232,226,206));d=ImageDraw.Draw(im);d.rectangle((14,14,886,506),outline=(40,60,90),width=10);d.text((450,170),'PUMP ROOM',font=ImageFont.truetype(DV,110),fill=(40,60,90),anchor='mm');d.text((450,340),'KEEP RUNNING',font=ImageFont.truetype(DV,92),fill=(180,34,28),anchor='mm');im.save(MY+'nh_pump.png')
art()
def people(L_,skin=1): H=[(make(n),x,y,rz,ph) for n,x,y,rz,ph in L_];[(setattr(h.rig,'location',(x,y,0)),setattr(h.rig,'rotation_euler',(0,0,rad(rz)))) for h,x,y,rz,ph in H];return H
def dust(H,n=460,seed=1,c=(.36,.29,.22)):  # each person breaks into drifting specks
    me=bpy.data.meshes.new('p');bm=bmesh.new();bmesh.ops.create_icosphere(bm,subdivisions=1,radius=.0125);bm.to_mesh(me);bm.free();me.materials.append(plain(c,.8));rn=np.random.default_rng(seed);P=[]
    for i,(h,x,y,rz,ph) in enumerate(H):
        for j in range(n): z=rn.uniform(.05,h.hgt);w=.10+.16*math.sin(math.pi*z/h.hgt);a=rn.uniform(0,6.28);P.append((link(bpy.data.objects.new('p',me)),i,V((w*math.cos(a),w*.6*math.sin(a),z)),V(rn.normal(0,.35,3))+V((.5,.1,.35)),rn.uniform(.5,1.7)))
    return P
def dustat(P,H,pos,g,t):
    for o,i,a,v,s in P: u=t-g[i];o.hide_render=u<=0 or u>1.3;k=max(0,u);o.location=pos[i]+a+v*k**1.2;o.scale=[s*max(1e-3,1-k/1.3)]*3
def vis(h,on): [setattr(o,'hide_render',not on) for o in h.rig.children_recursive]
def daylight(el=48,az=150,k=1): return land.daysky(el,az,.15,3.8*k,.5)
def A():  # a busy street, then nobody
    daylight();D=avenue(0,0,2,5);H=people([('guy',-7.75,5.0,0,0),('wo2',-8.7,6.0,0,.3),('friend',-7.6,5.6,180,.6),('mum',-8.9,9.2,0,.15),('woman',7.4,7.0,0,.4),('doc',8.4,8.0,180,.7),('randy',-8.0,12.0,0,.9)]);P=dust(H);area((-10,-1,4),(-8,4,1.3),3,300,(1,.93,.82));c=cam((0,-4,1.6),(0,5,1.6),50,5,4);T_=3.6;cr=[D['cars'][i][0] for i in(0,1)]
    e,dd=autocar((.55,.42,.10),lights=1,seats=1);e.location=(-2.9,20,0)
    def up(t):
        pos=[];g=[2.02+.05*i for i in range(7)]
        for i,(h,x,y,rz,ph) in enumerate(H): s=1 if rz==0 else -1;tt=min(t,g[i]);p=V((x,y-s*1.25*tt,.16));h.rig.location=p;pos.append(p);walk(h,tt*.92+ph,step=.33,arms=.2);h.head(0,0,8*math.sin(t+i));h.expr({'smile':.3});h.apply();vis(h,t<g[i])
        dustat(P,H,pos,g,t);e.location.y=20-5.5*t;roll(dd,-e.location.y/WR);k=t/T_;shotcam(c,(lr(-8.5,-8.7,k),lr(-2.6,-1.6,k),1.72),(-7.55,8,1.55),t,58,(-7.8,2.5,1.4) if t<2.1 else (-7.6,5,1.2),.9,0,1)
    return up,T_
def cup():
    w=plain((.72,.70,.65),.6);sl=plain((.36,.20,.10),.85);return par([lathe([(0,0),(.026,0),(.036,.098),(.0375,.100),(.035,.098),(.025,.004),(0,.004)],w),lathe([(.0295,.030),(.0342,.076)],sl),lathe([(0,.108),(.033,.108),(.038,.103),(.038,.099)],plain((.03,.03,.03),.4)),lathe([(.0302,.030),(.0349,.076)],sl)],empty())
def B():  # a coffee is still falling
    daylight();rm=roadmat(0);box(30,30,.1,plain((.20,.195,.185),.9),(0,0,-.05),bev=0);cn=plain((.12,.12,.11),.9);[box(30,.012,.002,cn,(0,y,.001),bev=0) for y in np.arange(-6,12,1.5)];[box(.012,30,.002,cn,(x,0,.001),bev=0) for x in np.arange(-6.2,7,1.5)];bk=[halo(6,(x,24,z),(x,0,z),c_,.5,1.1) for x,z,c_ in((-7,3,(.4,.36,.30)),(5,5,(.25,.3,.36)),(0,1,(.34,.33,.31)))];m=cup();rn=np.random.default_rng(3);bm=plain((.10,.045,.018),.08,0,1);S_=[(ball(rn.uniform(.0025,.009),bm),V((rn.normal(0,.55),rn.normal(0,.45),rn.uniform(.5,1.7)))) for _ in range(110)];pu=cyl(1,1,.002,plain((.050,.020,.007),.30,0,0),(0,0,.002),n=60);area((-1,-1.2,1.2),(0,0,.15),.5,14,(1,.92,.8));c=cam((0,-1,.3),(0,0,.2),36,1,3);D=1.05;ti=.42
    def up(t):
        if t<ti: z=.62-.5*9.8*(t*.80)**2;m.location=(0,0,max(0,z));m.rotation_euler=(rad(25+80*t),rad(20*t),0)
        else: u=t-ti;m.location=(.16*sm(u/.6),.05*u,.030+.10*abs(math.sin(min(1,u/.34)*math.pi))*math.exp(-u*3));m.rotation_euler=(rad(92),0,rad(60*sm(u/.6)))
        for o,v in S_: u=t-ti;o.hide_render=u<=0;u=max(0,u);o.location=(v.x*u,v.y*u,max(.004,.05+v.z*u-4.9*u*u))
        s=.20*sm((t-ti)/.45)+1e-3;pu.scale=(s*1.3,s,1);pu.location=(.05,0,.002);shotcam(c,(.20-.05*t,-.86,.30),(.02,0,.17),t,38,(0,0,.15),.5,0,2)
    return up,D
def C1():  # a car with nobody in it
    daylight(30,120);avenue(0,0,5,5,cars=0,far=1);e,d=autocar(lights=1);e.location=(-2.9,14,0);area((-6,0,3),(-3,6,1),2,150,(1,.92,.8));c=cam((0,-4,1.6),(0,5,1.6),50,5,5);D=1.55
    def up(t): y=13.5-6.6*t;e.location=(-2.9,y,0);roll(d,-y/WR);d['steer'].rotation_euler=(rad(-66),0,rad(7*math.sin(t*6)));shotcam(c,(-.7,y-6.0-.3*t,1.35),(-2.7,y,.95),t,40,(-2.7,y-1.2,1.1),.8,0,3)
    return up,D
def C2():  # an empty swing, still moving
    land.daysky(20,130,.15,3.4,.5);land.far((.10,.16,.045),-.02);gm=land.grassmat();rn=np.random.default_rng(1);land.blades(np.stack([rn.uniform(-3,3,15000),rn.uniform(-1,9,15000),np.zeros(15000)],1),.07,gm,.004);[land.tree((x,y,0),h,i,leaves=7000) for i,(x,y,h) in enumerate(((-4,9,6),(3,11,7),(6,8,5)))];st=plain((.45,.08,.05),.4,.3);tube([(-1.3,0,2.3),(1.3,0,2.3)],.04,st);[tube([(s*1.3,0,2.3),(s*1.5,q*.8,0)],.04,st) for s in(-1,1) for q in(-1,1)];S_=[]
    for x in(-.5,.5): e=empty((x,0,2.3));par([box(.46,.18,.03,plain((.05,.05,.055),.6),(0,0,-1.85),bev=.01)]+[tube([(s*.21,0,0),(s*.21,0,-1.85)],.007,plain((.4,.4,.4),.3,.9)) for s in(-1,1)],e);S_.append(e)
    area((-2,-2.4,2.4),(0,0,1),1,60,(1,.9,.75));c=cam((0,-3,1.2),(0,0,1.1),44,3,3);D=.95
    def up(t): S_[1].rotation_euler=(rad(26*math.sin(t*3.2+.6)),0,0);S_[0].rotation_euler=(rad(5*math.sin(t*3.0)),0,0);shotcam(c,(-.5+.2*t,-3.4,1.05),(.1,0,1.05),t,48,(.4,0,.6),.7,0,4)
    return up,D
def D1():  # the power station stops
    land.daysky(12,60,.10,2.4,.75,col=(1,.72,.5));land.grid(-600,600,-40,1400,40,60,lambda X,Y:-1+.004*np.maximum(0,Y-200)+3*land.pnoise(X*.01,Y*.01),land.ground((.05,.07,.03),(.10,.10,.05),.05));cm=plain((.52,.50,.46),.9);pr=[(33,0),(29,16),(24.5,40),(22.5,60),(22.8,75),(24.2,92),(23.4,92),(22,75)]
    for x,y in((-34,190),(36,230)): lathe(pr,cm,(x,y,0),96);[tube([((33.2)*math.cos(a),33.2*math.sin(a),0),(33*math.cos(a+.05),33*math.sin(a+.05),6)],.4,cm,(x,y,0)) for a in np.linspace(0,6.28,40)]
    box(60,26,22,plain((.34,.36,.38),.8),(70,150,11),bev=0);box(70,22,14,plain((.42,.42,.40),.8),(-60,140,7),bev=0);[cyl(2.2,1.6,88,plain((.55,.52,.48),.8),(x,158,44)) for x in(58,82)];[ball(.9,glow((1,.05,.02),18),(x,155,z)) for x in(58,82) for z in(86,)];rn=np.random.default_rng(3);sm_=newmat('steam');sm_[2].inputs['Base Color'].default_value=(.9,.9,.92,1);sm_[2].inputs['Roughness'].default_value=1;sm_[2].inputs['Alpha'].default_value=.55;sm_[2].inputs['Emission Color'].default_value=(.8,.75,.75,1);sm_[2].inputs['Emission Strength'].default_value=.10;me=bpy.data.meshes.new('puff');bm=bmesh.new();bmesh.ops.create_icosphere(bm,subdivisions=4,radius=1)
    for v in bm.verts: v.co*=1+.32*noise.noise(v.co*1.6)+.14*noise.noise(v.co*4)
    bm.to_mesh(me);bm.free();me.materials.append(sm_[0]);me.polygons.foreach_set('use_smooth',[True]*len(me.polygons));P=[(link(bpy.data.objects.new('s',me)),(-34,190) if i%2 else (36,230),rn.uniform(0,1),rn.uniform(0,6.28,3),rn.uniform(.8,1.2)) for i in range(54)];L_=[ball(.7,glow((1,.72,.35),14),(rn.uniform(-90,95),136,rn.uniform(3,18))) for _ in range(34)];c=cam((0,-10,14),(0,190,40),50,150,8);c.data.clip_end=5000;T_=2.0
    def up(t):
        q=sm((t-.55)/.9)
        for o,(x,y),p,r,s in P: u=(p+t*.10)%1;born=t-u/.10*0;k=u;o.location=(x+30*k**1.5+6*math.sin(r[0]+k*4),y+5*math.sin(r[1]+k*3),90+95*k);o.scale=[s*(15+26*k)*max(1e-3,1-q*cl((1.25-k)*1.0))]*3;o.rotation_euler=(r[0]+t*.2,r[1],r[2])
        for i,o in enumerate(L_): o.hide_render=t>.75+.02*i
        shotcam(c,(-6+3*t,-14,10),(2,190,62),t,52,(0,190,50),2,0,5)
    return up,T_
def skyline(n=70,seed=1):
    rn=np.random.default_rng(seed);B_=[];dk=plain((.020,.022,.028),.7,.1)
    for i in range(n):
        y=40+rn.random()**.8*260;x=rn.uniform(-.55,.55)*(y+30);h=rn.uniform(18,60)+45*rn.random()**4*(y>90)+ (35 if abs(x)<30 and y>120 else 0);w=rn.uniform(9,17);m,t,b=newmat('sky');N=t.nodes;L=t.links;tc=N.new('ShaderNodeTexCoord');br=N.new('ShaderNodeTexBrick');br.offset=0;br.inputs['Scale'].default_value=1;br.inputs['Brick Width'].default_value=1.5;br.inputs['Row Height'].default_value=2.1;br.inputs['Mortar Size'].default_value=.42;br.inputs['Color1'].default_value=(0,0,0,1);br.inputs['Color2'].default_value=(1,1,1,1);br.inputs['Mortar'].default_value=(0,0,0,1);sx=N.new('ShaderNodeSeparateXYZ');L.new(tc.outputs['Object'],sx.inputs[0]);cb=N.new('ShaderNodeCombineXYZ');a=N.new('ShaderNodeMath');a.operation='ADD';L.new(sx.outputs[0],a.inputs[0]);L.new(sx.outputs[1],a.inputs[1]);L.new(a.outputs[0],cb.inputs[0]);L.new(sx.outputs[2],cb.inputs[1]);L.new(cb.outputs[0],br.inputs['Vector']);r=N.new('ShaderNodeValToRGB');r.color_ramp.elements[0].position=.50;r.color_ramp.elements[1].position=.62;L.new(br.outputs[0],r.inputs[0]);mu=N.new('ShaderNodeMath');mu.operation='MULTIPLY';L.new(r.outputs[0],mu.inputs[0]);mu.inputs[1].default_value=2.4;L.new(mu.outputs[0],b.inputs['Emission Strength']);b.inputs['Emission Color'].default_value=(*[(1,.66,.32),(1,.80,.55),(.80,.90,1)][i%3],1);b.inputs['Base Color'].default_value=(.02,.022,.028,1);b.inputs['Roughness'].default_value=.4;box(w,w*rn.uniform(.7,1.1),h,m,(x,y,h/2),bev=0);box(w*.5,w*.4,h*.10,dk,(x,y,h*1.05),bev=0);B_.append((mu.inputs[1],y,x,rn.random()))
    return B_
def D2(off=0):  # the city at night ... and the lights go out
    space_world(.8,60);w=bpy.context.scene.world.node_tree;B_=skyline();floor(1200,1200,plain((.012,.013,.017),.25,0,.3),(0,300,0));area((-60,-60,120),(0,100,20),60,60000,(.35,.5,1));mo=moon(14,(60,420,170),0,20,160);mo.data.materials[0].node_tree.nodes['Principled BSDF'].inputs['Emission Color'].default_value=(.8,.85,.95,1);mo.data.materials[0].node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=.10;sun((-.5,-.8,.5),.9,(.6,.72,1));c=cam((0,-30,40),(0,150,30),50,120,8);c.data.clip_end=5000;T_=2.15
    def up(t):
        for m,y,x,r in B_: g=.25+1.15*(1-(y-40)/260)*.8+.25*r;f=1 if not off or t<g else (0 if t>g+.10 else (math.sin(t*140)>0)*.6);m.default_value=2.4*f
        shotcam(c,(6-3*t,-34+2*t,46),(0,150,42),t,50,(0,120,30),1.5,0,6+off)
    return up,T_
def D3(): return D2(1)
def E1():  # under New York
    daylight(40,140);avenue(0,0,9,4,cars=1);gr=plain((.03,.12,.07),.45,.3);tl=plain((.30,.30,.28),.8);e=empty((7.6,8.2,.16));P=[box(2.2,.06,.10,gr,(0,0,.98)),box(.08,4,.08,gr,(-1.05,2,.98)),box(.08,4,.08,gr,(1.05,2,.98))]+[cyl(.018,.018,.95,gr,(s*1.05,.1+.16*i,.48)) for s in(-1,1) for i in range(25)]+[cyl(.05,.05,2.6,gr,(s*1.05,0,1.3)) for s in(-1,1)]+[pic(2.3,.69,MY+'nh_sub.png',(0,-.06,2.55)),box(2.34,.08,.73,gr,(0,-.015,2.55),bev=.01)]+[ball(.16,glow((.35,1,.55),3),(s*1.05,0,2.98)) for s in(-1,1)]+[box(2.0,3.8,.03,plain((.004,.004,.004),1),(0,2,.012),bev=0)];par(P,e);area((4.5,3.5,3),(7.6,8.2,1.8),1.5,120,(1,.93,.82));c=cam((0,-4,1.6),(7.6,3,1.6),40,5,3.5);D=1.2
    def up(t): shotcam(c,(6.05+.12*t,3.15+.3*t,1.6),(7.55,8.2,1.72),t,46,(7.6,8.2,2.2),.8,0,8)
    return up,D
def E2():  # the pumps stop
    world((.10,.13,.15),.25);wall(6,3.2,facade((.26,.27,.25),(.32,.33,.30),1.6,.6),(0,1.3,0),0);floor(6,5,plain((.10,.10,.095),.35,0,.3));gn=plain((.05,.16,.13),.35,.3,.4);st=plain((.45,.46,.47),.28,.9);rd=plain((.45,.05,.03),.4);P=[cyl(.34,.34,1.0,gn,(-.05,.45,.62),(0,90,0)),box(1.5,.8,.18,plain((.07,.07,.07),.6),(0,.45,.09),bev=.02),cyl(.40,.40,.12,gn,(-.60,.45,.62),(0,90,0))]+[box(.9,.02,.05,gn,(-.05,.45+.36*math.cos(a),.62+.36*math.sin(a)),(math.degrees(a),0,0),bev=0) for a in np.linspace(0,6.28,15)]+[tube([(.75,.55,.62),(1.0,.55,.62),(1.05,.55,.9),(1.05,.55,3.2)],.13,st),tube([(-1.0,.75,0),(-1.0,.75,3.2)],.09,st),tube([(-1.35,.8,0),(-1.35,.8,3.2)],.09,st)]+[cyl(.17,.17,.05,st,(1.05,.55,z)) for z in(1.1,2.1)];wh=empty((-.76,.45,.62),(0,-90,0));par([tube([(.30*math.cos(a),.30*math.sin(a),0) for a in np.linspace(0,6.2832,41)],.030,rd)]+[box(.58,.045,.03,rd,(0,0,0),(0,0,k)) for k in(0,60,120)]+[cyl(.05,.05,.08,st,(0,0,0))],wh);gg=empty((.30,-.02,1.18));par([cyl(.15,.15,.06,st,(0,0,0),(90,0,0)),cyl(.135,.135,.01,plain((.8,.8,.76),.5),(0,-.033,0),(90,0,0))]+[box(.004,.002,.022,plain((.02,.02,.02),.6),(.115*math.cos(a),-.039,.115*math.sin(a)),(0,90-math.degrees(a),0),bev=0) for a in np.linspace(-.7,3.84,19)]+[tube([(0,.02,-.12),(0,.3,-.3)],.02,st)],gg);nd=empty((.30,-.062,1.18));q=box(.105,.003,.008,rd,(.045,0,0),bev=.001);q.parent=nd;pic(.62,.36,MY+'nh_pump.png',(-.15,1.17,1.95));lm=glow((.25,1,.4),6);lb=ball(.035,lm,(.72,.0,1.25));lb2=newmat('lb');lb2[2].inputs['Emission Color'].default_value=(1,.05,.02,1);lb.data.materials[0]=lb2[0];area((-1.4,-1.6,2.4),(0,.4,.8),.7,40,(1,.86,.66));l2=area((1.6,-1.0,2.2),(0,.4,.8),.6,22,(.6,.8,1));c=cam((0,-2,1.3),(0,.4,.9),44,2,3.2);D=1.8
    def up(t):
        k=max(0,1-max(0,t-.35)/.85);a=t*17 if t<.35 else .35*17+17*(t-.35-(t-.35)**2/(2*.85)) if t<1.2 else .35*17+17*.425;wh.rotation_euler=(a,rad(-90),0) if 0 else Euler((0,rad(-90),0)).to_matrix().to_4x4().to_euler();wh.rotation_euler=(Matrix.Rotation(a,3,'X')@Matrix.Rotation(rad(-90),3,'Y')).to_euler();nd.rotation_euler=(0,rad(-lr(215,40,k)+3*math.sin(t*40)*k),0);lb2[2].inputs['Emission Strength'].default_value=.3 if t<.9 else 9*((t*3)%1<.5);shotcam(c,(-1.55+.08*t,-1.65+.1*t,1.32),(-.12,.45,.98),t,54,(-.5,.2,.9),.4+1.0*k,0,9)
    return up,D
def station_():  # subway platform; water(z)
    world((.10,.14,.17),1.0);ti=facade((.55,.56,.52),(.62,.62,.58),.75,.25);wall(26,3.6,ti,(-3.2,6,0),90);box(3.2,26,1.1,plain((.24,.24,.23),.7),(-1.6,6,-.55),bev=.02);box(.35,26,.012,plain((.62,.45,.04),.7),(-.22,6,.006),bev=0);wall(26,4.7,ti,(4.2,6,-1.1),-90);box(8,26,.2,plain((.14,.14,.14),.9),(.5,6,3.6),bev=0);box(9,.1,6,plain((.006,.007,.008),1),(.5,18.9,1),bev=0);floor(5,26,land.ground((.04,.036,.03),(.08,.07,.06),4,.03),(2.1,6,-1.1));[box(.08,26,.14,plain((.35,.33,.31),.25,.9),(x,6,-1.0),bev=.01) for x in(1.3,2.75)];[box(2.1,.2,.08,plain((.08,.05,.03),.9),(2.0,y,-1.07),bev=0) for y in np.arange(-6,19,.65)];gc=plain((.05,.17,.12),.45,.2);[box(.24,.24,3.5,gc,(-.75,y,1.75),bev=.02) for y in np.arange(2.4,19,3.4)];pic(2.6,.78,MY+'nh_sub.png',(-3.12,5.0,2.35),(90,0,90))
    sv=plain((.52,.53,.55),.25,.9);dg=plain((.02,.025,.03),.06,0,1);tr=par([box(2.5,16,2.9,sv,(0,8,.45),bev=.12,seg=4),box(2.52,16.02,.14,plain((.05,.15,.36),.4),(0,8,-.55),bev=0)]+[box(.02,1.5,.85,dg,(-1.26,1.6+i*3.1,.75),bev=.05) for i in range(5)]+[box(.03,.70,1.95,plain((.40,.41,.43),.3,.9),(-1.255,3.1+i*4.6+s*.36,.28),bev=.02) for i in range(3) for s in(-1,1)]+[box(1.9,.03,.95,dg,(0,-.012,.95),bev=.08),box(.24,.03,.24,glow((1,.9,.7),5),(-.85,-.02,-.45),bev=.08),box(.24,.03,.24,glow((1,.9,.7),5),(.85,-.02,-.45),bev=.08)],empty((2.05,6.5,0)))
    L_=[area((-1.4,y,3.4),(-1.2,y,0),.5,95,(.80,.95,1),160) for y in(0,5,10,15)];[box(1.2,.16,.05,glow((.80,.95,1),5),(-1.4,y,3.46),bev=0) for y in(0,5,10,15)]
    w,t,b=newmat('wat');N=t.nodes;L=t.links;tc=N.new('ShaderNodeTexCoord');n=N.new('ShaderNodeTexNoise');n.noise_dimensions='4D';n.inputs['Scale'].default_value=2.2;n.inputs['Detail'].default_value=4;L.new(tc.outputs['Object'],n.inputs['Vector']);_nm(b,L,n.outputs[0],.30,.05);b.inputs['Base Color'].default_value=(.030,.045,.030,1);b.inputs['Roughness'].default_value=.04;b.inputs['Alpha'].default_value=.86;W_=box(7.4,26,.02,w,(.5,6,-2),bev=0)
    def water(z,t): W_.location.z=z;n.inputs['W'].default_value=t*.8
    return water,L_
def F1():  # water runs down on to the tracks
    water,L_=station_();dm=thinglass((.75,.88,.92),1.33);rn=np.random.default_rng(2);S_=[(ball(1,dm),rn.uniform(0,1),V((rn.normal(0,.05),rn.normal(0,.05),0)),rn.uniform(.008,.022)) for _ in range(190)];SP=[(3.95,1.6),(3.95,4.2),(.7,3.0)];c=cam((0,-2,1.4),(1,5,.2),50,4,4);D=1.65
    def up(t):
        water(-.98+.10*t,t)
        for i,(o,p,q,r) in enumerate(S_): x,y=SP[i%3];u=(p+t*1.35)%1;f=u*.86;o.location=V((x-.25*f*(1 if x>2 else 0),y,3.3))+q*(1+2*f)+V((0,0,-4.9*f*f*1.2));o.scale=(r,r,r*(1.5+4*f));o.hide_render=o.location.z<-1.0
        shotcam(c,(-.55+.1*t,-1.5+.2*t,1.45),(1.55,3.6,.10),t,60,(1.8,3,.0),.9,0,10)
    return up,D
def F2():  # over the platform
    water,L_=station_();P=[(cup(),V((-1.1,.4,0)),1.2),(box(.30,.21,.01,plain((.7,.68,.62),.8),(0,0,0),bev=0),V((-.5,1.6,0)),.4),(box(.24,.15,.10,plain((.30,.06,.05),.6),(0,0,0),bev=.03),V((-1.8,2.2,0)),2.2)];c=cam((0,-2,1.4),(1,5,.2),50,4,4);D=2.7
    def up(t):
        z=lr(-.35,.42,cl(t/2.6));water(z,t);f=(1 if t<1.7 else 0 if t>2.05 else (math.sin(t*90)>.2));[setattr(l.data,'energy',95*(.35+.65*f)) for l in L_]
        for i,(o,p,s) in enumerate(P): o.location=p+V((.35*t*(1-.3*i),-.22*t,max(z,.0)+.012*math.sin(t*4+s)));o.rotation_euler=(rad(80 if i==0 else 4*math.sin(t*3+s)),rad(5*math.sin(t*2.5)),s+t*.5)
        shotcam(c,(-1.5+.1*t,-2.1+.12*t,1.02),(.35,4.5,.65),t,58,(-.6,1.2,.4),.9,0,11)
    return up,D
def F3():  # full tunnel
    water,L_=station_();[setattr(l.data,'energy',150) for l in L_];area((1.8,1.5,.45),(1.5,5,1),.7,200,(1,.88,.62));area((-2.0,-1.5,2.8),(0,4,1),.8,420,(.35,.65,.8));c=cam((0,-2,1.4),(1,5,.2),50,4,4);D=3.1
    def up(t): water(lr(.92,1.28,t/3.1),t);shotcam(c,(.2+.12*t,-1.6+.22*t,1.95),(1.6,6.2,1.05),t,54,(1.6,5,1.2),1.0,1.5*math.sin(t*.9),12)
    return up,D
def G1():  # weeds push up through the street
    daylight(34,130);rm=roadmat(1);r=box(20,20,.1,rm,(0,4,-.05),bev=0);rn=np.random.default_rng(3);pts=[(-.6,-.35),(-.35,-.12),(-.1,-.02),(.12,.10),(.34,.13),(.7,.38)];ck=plain((.012,.010,.008),1);tube([(x,y,-.004) for x,y in pts],.016,ck);[Building((x,15,0),0,14,20,10,k,1,seed=k) for x,k in((-14.5,1),(0,0),(14.5,3))];box(60,4,.16,plain((.24,.24,.21),.9),(0,12.6,.08));_c=[autocar(cc,'BP 62%d'%i,lights=0,seats=0)[0] for i,cc in enumerate(((.45,.46,.47),(.50,.022,.012)))];[setattr(e_,'location',(x,9.4,0)) or setattr(e_,'rotation_euler',(0,0,rad(90))) for e_,x in zip(_c,(-1.6,3.9))];sm1=land.ground((.05,.032,.02),(.10,.07,.045),30,.01);G=[]
    for i in range(150): u=rn.random()*4.99;j=int(u);x=lr(pts[j][0],pts[j+1][0],u-j)+rn.normal(0,.014);y=lr(pts[j][1],pts[j+1][1],u-j)+rn.normal(0,.014);h=rn.uniform(.05,.20);G.append((x,y,h,rn.uniform(0,6.28),rn.uniform(.1,.7),rn.uniform(0,.75)))
    gm=[plain(q,.55) for q in((.07,.16,.025),(.11,.22,.04),(.05,.12,.02))];B_=[]
    for i,(x,y,h,a,l,g) in enumerate(G):
        v=[];F=[]
        for k in range(8): u=k/7;w=.0042*(1-u**1.6)+.0002;d=l*h*u*u;cx=d*math.cos(a);cy=d*math.sin(a);v+=[(cx-w*math.sin(a),cy+w*math.cos(a),h*u),(cx+w*math.sin(a),cy-w*math.cos(a),h*u)]
        for k in range(7): F.append((2*k,2*k+1,2*k+3,2*k+2))
        me=bpy.data.meshes.new('g');me.from_pydata(v,[],F);o=obj(me,gm[i%3],(x,y,-.004),smooth=True);B_.append((o,g))
    D_=[]
    for x,y,s in((-.12,-.02,1),(.33,.13,.8)):  # dandelions
        e=daisy(R=17,seed=3,c1=(.95,.68,.03),c2=(.90,.45,.01),stem=0,fine=.5);e.scale=[.001*s]*3;st=limb([(0,0,0),(.004,0,.06),(0,.004,.125*s)],[.0024,.002,.002],gm[1]);st.location=(x,y,-.003);D_.append((e,st,x,y,.125*s))
    area((-.6,-.8,.8),(0,0,.05),.4,12,(1,.92,.8));area((.8,.3,.5),(0,0,.05),.3,7,(.7,.85,1));c=cam((0,-.7,.25),(0,0,.06),38,.7,3.2);D=2.1
    def up(t):
        for o,g in B_: k=sm((t-g*1.0)/.75);o.scale=(max(.02,k),max(.02,k),max(.001,k))
        for i,(e,st,x,y,h) in enumerate(D_): k=sm((t-.45-.25*i)/.8);st.scale=(1,1,max(.001,k));e.location=(x,y+.004,h*k-.003);e.scale=[max(1e-5,.001*(h/.125)*sm((t-1.0-.2*i)/.5))]*3;e.rotation_euler=(rad(28),0,0)
        shotcam(c,(-.10+.08*t,-.66+.04*t,.150),(0,.02,.098),t,44,(0,-.02,.06),.3,0,13)
    return up,D
def G2():  # vines climb
    daylight(36,150);D=avenue(1,0,4,4,cars=1,gr=.7);area((-3,-2,8),(-10,8,9),4,1200,(1,.93,.8));c=cam((0,-4,1.6),(-10,8,9),50,12,8);T_=2.0
    def up(t): k=sm(t/1.7);[g(lr(.12,.95,cl(k*1.15-.02*i))) for i,g in enumerate(D['V'][:6])];shotcam(c,(1.0-.3*t,-9.5+.5*t,1.8+.5*t),(-2.6,14,8.8),t,62,(-9,8,8),.8,0,14)
    return up,T_
def H1():  # lightning
    space_world(.15,60);w=bpy.context.scene.world;B_=skyline(60,1);[setattr(m,'default_value',0) for m,_,_,_ in B_];floor(1200,1200,plain((.012,.013,.017),.25,0,.3),(0,300,0));C=cloudsea(120,900,34,5,(.05,.06,.09),(200,700),200);C.scale=(1,1,-1);C.location.z=250;fl=area((-20,270,150),(0,260,300),90,0,(.75,.82,1),170);f2=area((-40,-40,120),(0,140,30),60,20000,(.35,.45,.8));bm=glow((.80,.86,1),60);rn=np.random.default_rng(4);Z=[]
    def bolt(x,y,seed):
        r=np.random.default_rng(seed);p=V((x+r.uniform(-12,12),y,185));q=[p.copy()];O=[]
        while p.z>24: p=p+V((r.normal(0,4)+(x-p.x)*.10,0,-r.uniform(3,7)));q.append(p.copy())
        O.append(tube([tuple(a) for a in q],.62,bm));O[0].data.splines[0].order_u=2
        for i in range(5): b=q[int(r.integers(2,len(q)-3))].copy();s=[b.copy()];d=r.choice([-1,1]);[s.append(s[-1]+V((d*r.uniform(1,5),0,-r.uniform(1,5)))) for _ in range(int(r.integers(4,9)))];o=tube([tuple(a) for a in s],.24,bm);o.data.splines[0].order_u=2;O.append(o)
        return O
    A_=bolt(-27,150,3);B2=bolt(36,170,8);c=cam((0,-30,40),(0,150,30),50,120,8);c.data.clip_end=5000;T_=1.8
    def up(t):
        a=(.05<t<.13) or (.22<t<.30) or (.36<t<.52);b=(1.05<t<1.12) or (1.18<t<1.32);[setattr(o,'hide_render',not a) for o in A_];[setattr(o,'hide_render',not b) for o in B2];e=1.0*a+.8*b+.35*max(0,1-max(0,t-.52)/.25)*(t>.52 and t<.8);fl.data.energy=1.6e6*e;f2.data.energy=20000+4e5*e;shotcam(c,(4-2*t,-34+2*t,44),(0,150,60),t,54,(0,150,60),1.5+2*e,0,15)
    return up,T_
def H2():  # and nobody puts the fires out
    space_world(.3,60);D=avenue(1,0,4,4,cars=1,gr=.5);T=[];rn=np.random.default_rng(3);to=(0,-9,2)
    for s,yy in((-1,0),(1,0),(-1,17),(1,17)):
        for j in range(4):
            for i in range(3): 
                if rn.random()<.72: T.append(flamecard(2.0,3.6,(s*9.85,yy-4.4+i*4.4,5.0+j*3.2),to,len(T),3.5))
    for y,s in((0,-1),(0,1),(17,-1),(17,1)): T.append(flamecard(9,7,(s*13,y+2,(D['B'][0].h if s<0 else D['B'][1].h)-1 if y==0 else 24),to,len(T),3))
    T+=[flamecard(w,h,(x,y,0),to,70+i,3) for i,(w,h,x,y) in enumerate(((4.4,4.8,-3.6,13),(5.5,7,3.8,19),(3.0,2.6,2.2,9.5),(11,11,-1,34),(6,5,-6.4,24)))];area((0,14,3),(0,4,0),4,1800,(1,.38,.08));L_=[area((s*7,y,8),(0,y+3,2),3,1500,(1,.36,.08)) for s,y in((-1,0),(1,5),(-1,15))];em=[(ball(rn.uniform(.012,.035),glow((1,.35,.05),20)),V((rn.uniform(-8,8),rn.uniform(-3,18),0)),rn.random()) for _ in range(90)];area((0,-12,14),(0,6,2),5,900,(.35,.5,1));c=cam((0,-9,1.7),(0,10,6),50,9,5);T_=1.65
    def up(t):
        for i,n in enumerate(T): n.default_value=t+i*1.7
        for i,l in enumerate(L_): l.data.energy=1500*(1+.35*math.sin(t*19+i*2)*math.sin(t*31+i))
        for o,p,r in em: u=(r+t*.25)%1;o.location=p+V((1.2*math.sin(u*9+r*6),0,14*u))
        shotcam(c,(.8-.4*t,-9+.6*t,1.7),(0,12,7.2),t,60,(0,6,3),1.0,0,16)
    return up,T_
def paws(name): return scan(name,.42)
def I1():  # your dog is confused
    daylight(30,150);avenue(0,0,6,4,cars=1);e,dp=quad('dog',1.0);dp(0,0,0);sg=empty((-7.4,1.0,.16));e.parent=sg;area((-9,-1.5,1.6),(-7.4,1,.4),.8,40,(1,.92,.8));le=plain((.30,.03,.03),.6);tube([(-7.36,.70,.17),(-7.2,.4,.165),(-6.9,.35,.165),(-6.75,.0,.165),(-7.0,-.3,.165)],.007,le);c=cam((0,-1,.6),(-7.4,1,.4),36,2,3);D=2.4
    def up(t): sg.rotation_euler=(0,0,rad(-24));dp(t,0,0,lr(-38,30,sm((t-.55)/.35))-46*sm((t-1.45)/.35),6+5*math.sin(t*2),0);shotcam(c,(-7.72+.10*t,-1.20+.06*t,.72),(-7.56,1.0,.56),t,52,(-7.5,.55,.75),.5,0,17)
    return up,D
def I2():  # your cat? fine
    sets.livingroom();e,p=quad('cat',1.5);p(0,0,0);box(1.5,1.0,.40,wood(),(0,-1.0,.20),bev=.02);e.location=(0,-1.05,.40);pw=soft(1.0,.80,.10,fabric((.30,.05,.06)),(0,-1.05,.46),seed=3);cr=plain((.85,.55,.12),.2,1);area((-1.3,-2.6,1.7),(0,-1.1,.6),.8,40,(1,.90,.76));area((1.4,-.5,1.5),(0,-1.1,.6),.5,18,(.6,.76,1));c=cam((0,-2,.8),(0,-1,.6),40,1,2.6);D=2.05;e.location.z=.50
    def up(t): p(t,.0,0,14*math.sin(t*1.5)-10,4+3*math.sin(t*1.1),.7);e.rotation_euler=(0,0,rad(24));shotcam(c,(.16-.06*t,-2.62+.10*t,.90),(.09,-1.12,.70),t,42,(0,-1.32,.78),.5,0,18)
    return up,D
def J1():  # the heating is off
    world((.30,.42,.60),.5);wl=paint((.30,.32,.32));wall(5,2.7,wl,(0,1.0,0),0,(.5,1.5,1.4,1.2),plain((.6,.6,.58),.5));floor(6,5,wood((.16,.09,.05),(.08,.04,.02),1,.5),(0,-1,0));pic(9,9,TXT+'garden.png',(.8,-30,2),(90,0,0),em=.0);box(14,.05,10,glow((.46,.56,.70),.95),(.8,13,3),bev=0);land.grid(-7,9,2,13,40,40,lambda X,Y:.3+.05*Y+.10*land.pnoise(X,Y),plain((.62,.70,.82),.9));dkb=plain((.05,.055,.07),.9);[land.tree((x,y,.4),h_,i,leaves=0,bark=dkb) for i,(x,y,h_) in enumerate(((-.9,6.5,3.6),(1.9,8.5,4.4),(3.2,6.8,3.2),(.6,11,5)))];wm=plain((.66,.66,.63),.45,.2);par([box(.10,.12,.62,wm,((i-4)*.115,0,.40),bev=.04,seg=4) for i in range(9)]+[box(1.1,.06,.06,wm,(0,0,.12)),box(1.1,.06,.06,wm,(0,0,.68))],empty((.5,.88,0)));sn=plain((.85,.89,.94),.75);land.grid(-.35,1.35,.70,1.0,60,20,lambda X,Y:.85+.05*np.exp(-((X-.5)/.6)**2)+.012*land.pnoise(X*9,Y*9),sn);fl_=land.grid(-1.6,2.4,-.5,.98,90,50,lambda X,Y:.10*np.exp(-((X-.5)/.75)**2-((Y-.85)/.45)**2)-.012+.008*land.pnoise(X*8,Y*8),sn);rn=np.random.default_rng(3);S_=[(ball(rn.uniform(.004,.009),sn),V((rn.uniform(-.9,1.8),rn.uniform(-.9,1.6),0)),rn.random(),rn.uniform(0,6.28)) for _ in range(260)];ic=thinglass((.86,.94,1),1.31);[limb([(-.15+i*.10,.90,.86),(-.15+i*.10,.90,.80),(-.15+i*.10,.90,.86-rn.uniform(.08,.24))],[.013,.010,.001],ic) for i in range(14)];area((-1.4,-1.6,2.0),(.4,.6,1),.9,34,(.75,.86,1));area((.5,1.6,1.7),(.4,0,.8),1.0,40,(.8,.9,1));c=cam((0,-2,1.3),(.4,.8,1),46,2,3.5);D=1.15
    def up(t):
        for o,p,r,f in S_: u=(r+t*.22)%1;o.location=p+V((.08*math.sin(u*8+f),.05*math.cos(u*7+f),2.5*(1-u)))
        shotcam(c,(.10+.10*t,-1.75+.1*t,1.22),(.45,.8,.98),t,50,(.5,.85,.9),.7,0,19)
    return up,D
def J2():  # even the cockroaches freeze
    world((.35,.48,.68),.5);e,ms=scan('roach',.075,faces=200000);fr=[ms[0]];sn=plain((.86,.90,.95),.7);land.grid(-.35,.35,-.3,.5,110,110,lambda X,Y:.006*land.pnoise(X*14,Y*14)+.003*land.pnoise(X*45,Y*45)-.004,sn);ic=thinglass((.90,.96,1),1.31);rn=np.random.default_rng(5);bpy.context.view_layer.update();M=ms[0];v=np.empty(len(M.data.vertices)*3,np.float32);M.data.vertices.foreach_get('co',v);v=v.reshape(-1,3);top=v[v[:,2]>v[:,2].max()*.35];Q=top[rn.integers(0,len(top),2200)];cr=plain((.90,.94,1),.35,0,.5);me=bpy.data.meshes.new('cr');bm=bmesh.new();bmesh.ops.create_icosphere(bm,subdivisions=1,radius=.00036);bm.to_mesh(me);bm.free();me.materials.append(cr);K=[(link(bpy.data.objects.new('c',me)),V(q),rn.uniform(.3,1.6),rn.uniform(0,.9)) for q in Q];[setattr(o,'parent',e) for o,_,_,_ in K];S_=[(ball(rn.uniform(.0007,.0016),sn),V((rn.uniform(-.12,.12),rn.uniform(-.12,.2),0)),rn.random()) for _ in range(120)];area((-.2,-.25,.3),(0,0,.01),.15,1.5,(1,.95,.9));area((.25,.2,.2),(0,0,.01),.15,1.6,(.5,.72,1));c=cam((0,-.2,.08),(0,0,.01),34,.2,5);c.data.clip_start=.002;D=2.3
    def up(t):
        for o,q,s,g in K: k=sm((t-.2-g)/.4);o.location=q;o.scale=[max(1e-3,s*k)]*3
        for o,p,r in S_: u=(r+t*.5)%1;o.location=p+V((.01*math.sin(u*9),0,.16*(1-u)))
        w=.0006*math.sin(t*70)*max(0,1-t/1.4);e.location=(w,0,.0);e.rotation_euler=(0,0,rad(35));shotcam(c,(-.045+.012*t,-.150+.008*t,.082),(0,0,.006),t,33,(0,-.010,.012),.06,0,20)
    return up,D
def K1():  # hunting
    daylight(24,150);avenue(1,0,8,3,cars=1,gr=.4);e,p=quad('cat',1.4);b,ms=scan('dove',.30,rot=(0,0,-90));e.location=(-7.4,2.6,.165);b.location=(-7.65,1.35,.15);area((-9.4,-.6,1.8),(-7.5,2,.4),.9,46,(1,.9,.74));gm=land.grassmat();rn=np.random.default_rng(3);land.blades(np.stack([rn.uniform(-9,-6,1500),rn.uniform(.4,5,1500),np.full(1500,.16)],1),.20,gm,.004,.5);c=cam((0,-1,.6),(-7.4,1,.4),36,2,3);D=1.75
    def up(t): u=t*.55;e.location=(-7.42,2.75-.42*t,.165-.02);e.scale=(1,1,.93);p(t,u,.45,3*math.sin(t*2),6,.25,.25);e.rotation_euler=(0,0,rad(8));b.rotation_euler=(rad(5*max(0,math.sin(t*7))),0,rad(6*math.sin(t*2)));shotcam(c,(-7.0+.05*t,-.10+.05*t,.50),(-7.5,2.3,.36),t,42,(-7.42,2.2-.4*t,.40),.5,0,21)
    return up,D
def K2():  # or they don't make it: an empty bowl, a collar
    world((.35,.42,.52),.25);wl=paint((.28,.29,.27));wall(5,2.7,wl,(0,1.0,0),0);floor(6,5,wood((.15,.085,.045),(.07,.035,.018),1,.6),(0,-1,0));bw=lathe([(0,.012),(.075,.012),(.098,.062),(.106,.062),(.125,0),(0,0)],plain((.42,.06,.05),.4,0,.3),(0,0,0),64);lathe([(0,.013),(.074,.013),(.097,.061)],plain((.60,.61,.63),.35,.9),(0,0,.0005),64);co=empty((.24,-.10,.012),(4,0,25));par([tube([(.075*math.cos(a),.060*math.sin(a),0) for a in np.linspace(0,6.1,40)],.0095,plain((.05,.14,.34),.7)),cyl(.017,.017,.003,plain((.80,.56,.16),.25,1),(.0,-.082,-.004),(8,0,0)),box(.022,.004,.02,plain((.6,.6,.62),.3,1),(.074,0,0))],co);rn=np.random.default_rng(2);du=land.leafmat((.20,.11,.03),(.34,.20,.06));P=rn.uniform(-1,1,(60,3))*[.9,.6,0]+[0,.1,.004];land.leafmesh(P,rn.normal(size=(60,3))*[1,1,.15],.055,du,3,.6);sh=area((-1.2,-.4,1.3),(0,0,0),.25,16,(1,.82,.58),70);area((.9,-1.1,1.2),(0,0,0),.5,3,(.55,.72,1));c=cam((0,-1,.5),(0,0,.03),36,1,3.4);D=1.4
    def up(t): shotcam(c,(-.10+.06*t,-.78+.05*t,.44),(.07,-.02,.03),t,38,(.05,-.03,.03),.4,0,22)
    return up,D
def L1():  # deer in the avenue
    land.daysky(16,150,.13,3.2,.6,col=(1,.85,.65));avenue(1,0,11,5,cars=1,gr=1.4);H=[]
    for i,(x,y,rz,ph) in enumerate(((-1.6,8.5,18,.1),(1.5,11.0,-10,.45))): e,p=quad('deer',1.3 if i==0 else .9);e.location=(x,y,0);H.append((e,p,x,y,rz,ph))
    [sapling(x,y,h,i) for i,(x,y,h) in enumerate(((-5.2,14,4.5),(5.4,18,5),(-5,30,6)))];area((-5,2,4),(-1,8,1),2,600,(1,.88,.68));c=cam((0,0,1.5),(0,9,1.4),46,8,4);D=1.65
    def up(t):
        for e,p,x,y,rz,ph in H: u=t*.62+ph;e.location=(x+.30*t*math.sin(rad(rz)),y-.80*t,0);e.rotation_euler=(0,0,rad(rz));p(t,u,.8,10*math.sin(t*1.3+ph*5),2)
        shotcam(c,(.7-.2*t,.3+.2*t,1.35),(-.35,9,2.0),t,52,(-1.4,7.6,1.5),.8,0,23)
    return up,D
def L2():  # a fox on a car
    land.daysky(16,150,.13,3.0,.6,col=(1,.85,.65));avenue(1,0,12,4,cars=1,gr=1.0);e,d=autocar((.10,.20,.14),lights=0);e.location=(-1.6,4.2,0);e.rotation_euler=(0,0,rad(30));f,p=quad('fox',1.6);f.parent=e;f.location=(0,-1.45,.90);f.rotation_euler=(0,0,rad(6));lv=land.leafmat((.18,.10,.03),(.30,.18,.05));rn=np.random.default_rng(2);q=rn.uniform(-1,1,(80,3))*[.75,1.9,0]+[0,.1,0];q[:,2]=np.where(q[:,1]<-.8,.95+.05*(q[:,1]+1.7)*.8,1.52);q=q[(q[:,1]<-.95)|((q[:,1]>-.1)&(q[:,1]<1.3)&(np.abs(q[:,0])<.55))];o=land.leafmesh(q,rn.normal(size=(len(q),3))*[1,1,.15],.07,lv,3,.6);o.parent=e;area((-4,-1,3),(-1,3,1),1.4,150,(1,.88,.68));c=cam((0,0,1.5),(-1,3,1.2),42,4,3);D=1.2
    def up(t): p(t,0,0,16*math.sin(t*2.0)-8,4,.15);shotcam(c,(-2.9+.12*t,-1.35+.1*t,1.55),(-.9,3.0,1.30),t,44,(-.95,2.6,1.35),.6,0,24)
    return up,D
def pripyat(snow=0):
    land.daysky(20,140,.11,2.0,.85,col=(1,.93,.85));land.grid(-60,60,-6,110,90,120,lambda X,Y:.25*land.pnoise(X*.12,Y*.12)+.05*land.pnoise(X*.8,Y*.8),land.ground((.07,.075,.03),(.14,.12,.06),1.2,.04));gm=land.grassmat((.10,.11,.03),(.26,.23,.09));rn=np.random.default_rng(1);land.blades(np.stack([rn.uniform(-7,7,17000),rn.uniform(-2,16,17000),np.zeros(17000)],1),.24,gm,.004,.45)
def M1():  # the wheel at Pripyat
    pripyat();rs=rust();ye=land.ground((.48,.30,.03),(.24,.13,.03),5,.01,.7);C=V((1.5,24,13));R=11
    for s in(-1,1):
        tube([(C.x+R*math.cos(a),C.y+s*.7,C.z+R*math.sin(a)) for a in np.linspace(0,6.2832,49)],.10,rs);tube([(C.x+(R-1.4)*math.cos(a),C.y+s*.7,C.z+(R-1.4)*math.sin(a)) for a in np.linspace(0,6.2832,49)],.07,rs)
        for i in range(20): a=i*math.pi/10;tube([(C.x,C.y+s*.7,C.z),(C.x+R*math.cos(a),C.y+s*.7,C.z+R*math.sin(a))],.045,rs);b_=a+math.pi/20;tube([(C.x+(R-1.4)*math.cos(a),C.y+s*.7,C.z+(R-1.4)*math.sin(a)),(C.x+R*math.cos(b_),C.y+s*.7,C.z+R*math.sin(b_)),(C.x+(R-1.4)*math.cos(a+math.pi/10),C.y+s*.7,C.z+(R-1.4)*math.sin(a+math.pi/10))],.03,rs)
        for q in(-1,1): tube([(C.x,C.y+s*1.1,C.z),(C.x+q*6,C.y+s*2.4,0)],.20,rs)
    cyl(.5,.5,2.6,rs,C,(90,0,0));G=[]
    for i in range(20): a=i*math.pi/10+.08;p=V((C.x+R*math.cos(a),C.y,C.z+R*math.sin(a)));g=par([lathe([(0,-1.75),(.5,-1.72),(.78,-1.45),(.80,-1.0),(.76,-1.0),(.45,-1.6),(0,-1.65)],ye,n=24),lathe([(.86,-.12),(.45,.10),(0,.16)],ye,n=24)]+[cyl(.02,.02,1.7,rs,(.6*math.cos(k),.6*math.sin(k),-.6)) for k in(0,1.57,3.14,4.71)],empty(p));G.append((g,i))
    for i,(x,y,h) in enumerate(((-5,12,8),(7.5,14,9),(-8,20,10),(10,22,11),(-3.2,28,9),(5.5,33,10),(-12,30,12),(14,34,12))): land.tree((x,y,0),h,i,leaves=6500,mat=land.leafmat((.09,.09,.02),(.22,.17,.05)))
    [box(26,9,24,facade((.42,.42,.40),(.48,.48,.45),3,.6,1),(x,70,12),bev=0) for x in(-26,8,40)];area((-6,2,8),(1,20,8),4,900,(1,.9,.78));c=cam((0,-2,1.7),(1,24,9),56,20,6);D=2.55
    def up(t):
        for g,i in G: g.rotation_euler=(0,rad(3.5*math.sin(t*1.4+i)),0)
        shotcam(c,(-1.4+.3*t,-1.5+.3*t,1.7),(1.1,24,10.4),t,62,(1.5,22,8),1,0,25)
    return up,D
def M2():  # an empty classroom
    world((.40,.46,.52),.35);wl=land.ground((.30,.34,.30),(.42,.42,.36),2.5,.01,.9);wall(7,4.4,wl,(0,4.6,0),0,(-1.2,1.7,1.7,1.5),plain((.35,.36,.33),.9));wall(9,4.4,wl,(-3,2,0),90);wall(9,4.4,wl,(3,2,0),-90);floor(8,9,land.ground((.13,.10,.07),(.22,.19,.14),3,.02),(0,2,0));box(2.6,.05,1.1,plain((.03,.07,.05),.7),(1.3,4.55,1.6));pic(8,8,TXT+'garden.png',(-1.6,9,2.4),(90,0,0),em=1.6);wd=wood((.30,.20,.12),(.18,.11,.06),1,.8);rn=np.random.default_rng(3)
    for i in range(3):
        for j in range(3): x,y=(i-1)*1.5+rn.normal(0,.1),.7+j*1.25;t_=table((x,y,0),.95,.5,.70,wd);t_.rotation_euler=(0,0,rad(rn.normal(0,9)));ch=chair((x+.1,y-.55,0),180+rn.normal(0,25),wd);(setattr(ch,'rotation_euler',(rad(88),0,rad(40))),setattr(ch,'location',(x+.4,y-.5,.2))) if (i+j)%4==1 else None
    pp=plain((.62,.58,.48),.9);[box(.21,.29,.002,pp,(rn.uniform(-2.3,2.3),rn.uniform(-.6,4),.004+.001*i),(0,0,rn.uniform(0,180)),bev=0) for i in range(46)];gm=land.grassmat();land.blades(np.stack([rn.uniform(-2.8,2.8,1200),rn.uniform(2.8,4.5,1200),np.zeros(1200)],1),.20,gm,.004,.4);v,g=vines(-1.1,1.1,2.6,4,3,260);v.location=(-1.2,4.62,.3);area((-1.4,4.0,2.4),(-.5,1,0),1.0,75,(1,.9,.74),120);area((1.8,-.8,2.4),(0,2,.6),.8,60,(.6,.75,1));c=cam((0,-1,1.4),(0,3,1),54,3,4);D=1.35
    def up(t): shotcam(c,(.5-.15*t,-1.2+.25*t,1.35),(-.15,3.2,.98),t,58,(0,2,.8),.9,0,26)
    return up,D
def N1():  # scientists counted
    pripyat();[land.tree((x,y,0),h,i,leaves=5500,mat=land.leafmat((.09,.09,.02),(.22,.17,.05))) for i,(x,y,h) in enumerate(((-3,6,6),(3,8,7),(0,13,8),(-6,12,8)))];h=make('ranger');h.rig.location=(0,.2,0);bi=plain((.02,.022,.02),.5);B_=par([cyl(.026,.032,.13,bi,(s*.034,0,0),(90,0,0)) for s in(-1,1)]+[box(.05,.05,.03,bi,(0,.01,0))]+[cyl(.028,.028,.004,plain((.12,.05,.16),.05,0,1),(s*.034,-.066,0),(90,0,0)) for s in(-1,1)],empty());area((-1.4,-1.8,2.3),(0,.2,1.5),.9,50,(1,.92,.8));c=cam((0,-1.6,1.6),(0,.2,1.5),40,1.6,2.2);D=1.35
    def up(t):
        n=sm((t-.55)/.3);h.reset();h.stand();h.spine(3,0,0);h.head(0,0,lr(-6,6,sm(t/1)));h.look(0,0);h.apply();f=V(face_at(h));a=rad(lr(-6,6,sm(t/1))+0);d=V((math.sin(a),-math.cos(a),0));p=f+d*.105+V((0,0,-.004)) if 1 else f;p=p+V((0,-.075*n,-.285*n));B_.location=p;B_.rotation_euler=(rad(18*n),0,a)
        for sd,s in(('L',1),('R',-1)): hold(h,sd,p+V((s*.085,.055,-.055)),pole=(s,.1,-.8),fingers=(-s*.45,-.35,.85),palm=(-s*.8,.0,-.3));h.curl(sd,38,20)
        h.expr({'shock':.35*n,'smile':.3*n},eyebrows_up=.5*n);h.apply();shotcam(c,(.12-.05*t,-1.25+.05*t,1.60),(0,.2,1.50),t,40,f,.7,0,27)
    return up,D
def wolves(n,fine=.8):
    L_=[]
    for i,(x,y,rz,ph) in enumerate(((-.5,4.6,4,.0),(.75,6.0,-6,.4),(-1.7,7.0,10,.7),(1.9,8.0,-8,.2),(-.2,8.8,0,.55),(-2.4,10.2,8,.85),(1.0,11.0,-4,.1))[:n]): e,p=quad('wolf',fine if i<3 else fine*.5);e.location=(x,y,0);e.scale=[1+.05*math.sin(i*3)]*3;L_.append((e,p,x,y,rz,ph))
    return L_
def N2():  # seven times more wolves
    pripyat();[land.tree((x,y,0),h,i,leaves=5000,mat=land.leafmat((.09,.09,.02),(.22,.17,.05))) for i,(x,y,h) in enumerate(((-4.5,9,7),(4.6,11,8),(-7,15,9),(7,17,9),(0,22,9),(-3,20,8),(3.6,24,9)))];W=wolves(7);area((-4,1,3.4),(-.5,5,.8),1.8,240,(1,.88,.70));c=cam((0,0,1.0),(0,6,.7),44,5,4);D=2.15
    def up(t):
        for e,p,x,y,rz,ph in W: e.location=(x,y-1.05*t,.02);e.rotation_euler=(0,0,rad(rz));p(t,t*.95+ph,1,6*math.sin(t*1.7+ph*6),6,.05,.12)
        shotcam(c,(.35-.1*t,.2-.10*t,1.05),(-.05,6,.95),t,50,(-.5,4.0-1.05*t,.8),.8,0,28)
    return up,D
def N3():  # eye to eye
    pripyat();[land.tree((x,y,0),h,i,leaves=5000,mat=land.leafmat((.09,.09,.02),(.22,.17,.05))) for i,(x,y,h) in enumerate(((-3.5,9,7),(3.6,11,8),(0,16,9)))];e,p=quad('wolf',2.4);e.location=(0,2,0);area((-1.6,-.2,1.9),(0,1.2,.9),.7,30,(1,.86,.66));area((1.5,2.6,1.7),(0,1.4,.9),.6,34,(.6,.76,1));c=cam((0,0,1),(0,1.3,.9),36,1.4,2.8);D=1.65
    def up(t): p(t,0,0,-6+32*sm((t-.2)/.5),7,.1,.05);k=sm(t/1.6);shotcam(c,(.72-.20*k,lr(-.80,-.32,k),1.02),(.045,1.26,.90),t,32,(.08,1.0,.95),.5,0,29)
    return up,D
def O1():  # thousands of years on
    land.daysky(22,150,.14,3.4,.6,col=(1,.9,.75));avenue(2,0,14,5,cars=0,gr=2.2,hmul=.8);rn=np.random.default_rng(6)
    for i in range(9): sapling(rn.uniform(-6,6)*(1 if i%2 else .9),9+i*4.6,rn.uniform(5,10),i+20)
    rs=rust();[box(.3,.3,rn.uniform(9,26),rs,(s*10+rn.normal(0,1.5),y,8),(rn.normal(0,5),rn.normal(0,7),0),bev=0) for s in(-1,1) for y in np.arange(-2,50,6)];cc=land.ground((.22,.21,.19),(.10,.13,.06),1.5,.05)
    for i in range(46): s=rn.choice([-1,1]);k=rn.uniform(.3,1.6);box(k*1.4,k,k*.7,cc,(s*rn.uniform(4.0,9.5),rn.uniform(-3,30),k*.2),tuple(rn.uniform(-35,35,3)),bev=.05)
    area((-4,-4,8),(0,8,3),4,900,(1,.9,.7));c=cam((0,-8,2),(0,14,6),58,12,6);D=1.85
    def up(t): shotcam(c,(1.0-.4*t,-7.5+.7*t,2.2+.2*t),(0,14,6.4),t,60,(0,8,3),.9,0,30)
    return up,D
def O2():  # most buildings are gone
    land.daysky(26,150,.14,3.4,.6,col=(1,.9,.75));land.grid(-60,60,-10,120,120,130,lambda X,Y:.4*land.pnoise(X*.12,Y*.12)+.12*land.pnoise(X*.6,Y*.6),land.ground((.06,.09,.03),(.13,.14,.05),.9,.05));gm=land.grassmat();rn=np.random.default_rng(5);land.blades(np.stack([rn.uniform(-9,9,16000),rn.uniform(-4,18,16000),np.full(16000,.0)],1),.5,gm,.008,.4);fc=facade(*BR[1],1.0,.7,1);H=26;NX,NZ=6,9;B_=[]
    for j in range(NZ):
        for i in range(NX):
            for k in(0,1): o=box(2.02,1.2 if k==0 else 3,2.92,fc,((i-2.5)*2,14+k*2.1,1.45+j*2.9),bev=.03);B_.append((o,V(o.location),rn.uniform(-1,1,3),(NZ-j)*.10+rn.uniform(0,.25)));w=box(1.0,.1,1.5,plain((.01,.011,.012),.3),(0,-.58 if k==0 else -1.5,.1),bev=0) if k==0 else None;w and setattr(w,'parent',o)
    v,g=vines(-5.5,5.5,20,9,4,420);v.location=(0,13.38,0);T=[]
    for i,(x,y,h) in enumerate(((-4.5,11.5,8),(4.8,12,9),(0,12.6,7),(-7.5,15,10),(7.8,16,9),(-2.4,17,8),(2.6,16.5,9))): e=sapling(x,y,h,i+40);T.append((e,.9+.10*i if i in(2,5,6) else 0))
    du=[(halo(3.2,(x,12.5,1),(0,-6,3),(.42,.38,.32),.0,1.2),x) for x in np.linspace(-7,7,8)];area((-6,-2,12),(0,14,8),5,1500,(1,.9,.72));c=cam((0,-8,3),(0,14,9),58,20,8);D=2.25
    def up(t):
        for o,p,r,g_ in B_: u=max(0,t*1.0-.15-g_*.7);dz=6.5*u*u;z=max(-1.0+.35*abs(r[2])*2,p.z-dz);f=min(1,(p.z-z)/6);o.location=(p.x+r[0]*1.8*f,p.y+r[1]*1.4*f-.8*f,z);o.rotation_euler=(r[0]*f*1.6,r[1]*f*1.4,r[2]*f)
        g(max(.02,1-cl((t-.2)/.5)))
        for e,g_ in T: e.scale=[max(.02,sm((t-g_)/.9)) if g_ else 1]*3
        shotcam(c,(-1+.5*t,-8.5+.6*t,2.6),(0,14,8.2),t,60,(0,12,5),1.2,0,31)
    return up,D
def spaceset(sd=(-.6,-.6,.5),rz=30): space_world(3.0,rz);sun(sd,5.0,(1,.96,.9),.3);area((6,3,-3),(0,0,0),5,700,(.35,.5,1));e=voyager();return e
def P1():  # one thing keeps going
    e=spaceset(rz=140);e.rotation_euler=(rad(70),rad(20),rad(-40));c=cam((0,-20,0),(0,0,0),40,20,8);D=2.2
    def up(t): e.location=(3.6-1.6*t,18-3*t,1.2+.4*t);e.rotation_euler=(rad(70),rad(20),rad(-40+3*t));shotcam(c,(0,-20,0),(0,0,0),t,40,e.location,.5,0,32)
    return up,D
def P2():  # Voyager
    e=spaceset((-.7,-.65,.35),200);c=cam((0,-20,0),(0,0,0),40,20,6);D=2.55
    def up(t): e.rotation_euler=(rad(38),rad(-14),rad(18+5*t));shotcam(c,(-2.4+1.1*t,-7.6+.5*t,-1.2+.35*t),(.15,-.2,-.05),t,46,(0,-.9,0),.6,0,33)
    return up,D
def Q1():  # music on a golden record
    e=spaceset((-.5,-.8,.45),60);c=cam((0,-2,0),(0,-.9,-.36),30,1,4);D=1.2;area((-.9,-2.2,.6),(0,-.9,-.36),.5,16,(1,.85,.6));area((.8,-1.9,-.9),(0,-.9,-.36),.4,9,(.45,.65,1))
    def up(t): e.rotation_euler=(0,0,rad(-8+6*t));shotcam(c,(.30-.12*t,-1.72+.08*t,-.18),(-.06,-.90,-.355),t,37,(0,-.9,-.36),.2,0,34)
    return up,D
def Q2():  # hellos: four faces, as we were
    N=['mum','guy','wo2','doc'];world((.06,.05,.05),.5);H=[];X=[]
    for i,n in enumerate(N): h=make(n);h.rig.location=(i*6,0,0);H.append(h);wall(5,2.7,paint(((.20,.12,.07),(.07,.13,.15),(.16,.08,.10),(.10,.11,.07))[i]),(i*6,1.6,0),0);area((i*6-1.1,-1.4,2.1),(i*6,0,1.55),.7,34,(1,.86,.70));area((i*6+1.1,.5,1.9),(i*6,0,1.55),.5,26,(.5,.7,1))
    c=cam((0,-1.4,1.6),(0,0,1.5),34,1.2,2.0);D=2.85
    def up(t):
        i=min(3,int(t/.68));h=H[i];u=t-.68*i;e=max(0,math.sin(u*2*math.pi/.34));h.reset();h.stand();h.head(-2+3*math.sin(u*5),2*(-1)**i,-6*(-1)**i);h.look(0,2);w=math.sin(u*15)
        if i in(0,3): h.arm('R',V((-.30,-.16,h.hgt-.16)),pole=(-.6,.4,-1),fingers=(-.05+.28*w,-.1,1),palm=(0,-1,-.05));h.curl('R',8,6,3)
        h.expr({'smile':.75,'grin':.2},mouth_open=.24*e,eyebrows_up=.35);h.apply();f=face_at(h);shotcam(c,(f.x+.08*(-1)**i,f.y-1.12+.06*u,f.z-.01),(f.x,f.y,f.z-.10),t,35,f,.6,0,35)
    return up,D
def R1():  # the last sound of us
    e=spaceset((-.7,-.4,.45),240);E_,a,k=earth(.55,(-6.5,60,3.2),(-.7,-.4,.45),15,-60,96);c=cam((0,-20,0),(0,0,0),40,20,7);D=2.15
    def up(t): e.rotation_euler=(rad(62),rad(10),rad(-28+4*t));e.location=(.9+.15*t,0,-.6);shotcam(c,(0,-13+.3*t,.4),(0,0,.3),t,42,e.location,.6,0,36)
    return up,D
def R2():  # between the stars
    e=spaceset((-.6,-.3,.6),100);c=cam((0,-20,0),(0,0,0),40,20,8);D=4.4
    def up(t): k=t/4.3;e.location=(lr(-1.2,3.0,k),lr(-4,40,k**1.4),lr(-.8,6.5,k));e.rotation_euler=(rad(-70),rad(16),rad(20+6*t));shotcam(c,(0,-15,0),(0,0,.6),t,44,e.location,.5,2*math.sin(t*.4),37)
    return up,D
FN=dict(A=A,B=B,C1=C1,C2=C2,D1=D1,D2=D2,D3=D3,E1=E1,E2=E2,F1=F1,F2=F2,F3=F3,G1=G1,G2=G2,H1=H1,H2=H2,I1=I1,I2=I2,J1=J1,J2=J2,K1=K1,K2=K2,L1=L1,L2=L2,M1=M1,M2=M2,N1=N1,N2=N2,N3=N3,O1=O1,O2=O2,P1=P1,P2=P2,Q1=Q1,Q2=Q2,R1=R1,R2=R2)
SPEED=1.0
CUTS=[('A',0,0),('B',2.6,0),('C1',3.52,0),('C2',4.96,0),('D1',5.93,0),('D2',7.88,0),('D3',9.96,0),('E1',11.98,0),('E2',13.08,0),('F1',14.8,0),('F2',16.4,0),('F3',19.08,0),('G1',22.15,0),('G2',24.28,0),('H1',26.25,0),('H2',27.96,0),('I1',29.41,0),('I2',31.93,0),('J1',33.91,0),('J2',35.05,0),('K1',37.31,0),('K2',39.05,0),('L1',40.44,0),('L2',42.01,0),('M1',43.17,0),('M2',45.69,0),('N1',46.93,0),('N2',48.25,0),('N3',50.41,0),('O1',52,0),('O2',53.85,0),('P1',56.04,0),('P2',58.25,0),('Q1',60.8,0),('Q2',61.93,0),('R1',64.69,0),('R2',66.81,0)]
