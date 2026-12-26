# "What if you moved to Mars?"
from land import *
import importlib.util
from PIL import Image,ImageDraw,ImageFont
def _load(n): q=importlib.util.spec_from_file_location(n+'sets',os.path.join(os.path.dirname(os.path.abspath(__file__)),f'../{n}/shots.py'));m=importlib.util.module_from_spec(q);q.loader.exec_module(m);return m
RG=_load('rings');SU,MO,Z=RG.SU,RG.MO,RG.Z;shotcam,hold,sit,rest,livingroom,spacecam,desk,farcam=MO.shotcam,MO.hold,MO.sit,MO.rest,MO.livingroom,MO.spacecam,MO.desk,RG.farcam
FB='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf';COLD=(.50,.66,1.0);HZ=(.60,.36,.20)
def fog(m,col=HZ,near=30,far_=420,k=.92):  # dust in the air: far ground fades into the sky colour
    T=NT(m.node_tree);p=T.N['Principled BSDF'];o=next(n for n in T.N if n.type=='OUTPUT_MATERIAL');c=T.n('CameraData');f=T.m('MULTIPLY',T.m('SUBTRACT',1.,T.m('EXPONENT',T.m('DIVIDE',T.m('SUBTRACT',near,c.outputs['View Distance']),far_))),k);f=T.m('MAXIMUM',0.,f);e=T.n('Emission');e.name='fog';e.inputs[0].default_value=(*col,1);x=T.n('MixShader');T.L.new(f,x.inputs[0]);T.L.new(p.outputs[0],x.inputs[1]);T.L.new(e.outputs[0],x.inputs[2]);T.L.new(x.outputs[0],o.inputs[0]);return m
def msky(hor=HZ,top=(.24,.145,.085),s=1.0,sun=None,glowc=(.35,.55,.95),glow_=0):  # butterscotch sky; with sun + glow_ the blue light round a low Martian sun
    w=bpy.data.worlds.new('w');bpy.context.scene.world=w;w.use_nodes=True;T=NT(w.node_tree);b=T.N['Background'];tc=T.n('TexCoord');z=T.n('SeparateXYZ');T.L.new(tc.outputs['Generated'],z.inputs[0]);c=T.mix(T.m('POWER',T.m('MAXIMUM',0.,z.outputs[2]),.55),(*hor,1),(*top,1))
    if glow_: a=T.dot(tc.outputs['Generated'],tuple(V(sun).normalized()));c=T.mix(T.m('MULTIPLY',T.m('POWER',T.m('MAXIMUM',0.,a),9.),.62*glow_),c,(*glowc,1));c=T.mix(T.m('MULTIPLY',T.m('POWER',T.m('MAXIMUM',0.,a),90.),.85*glow_),c,(.72,.86,1.0,1))
    T.L.new(c,b.inputs[0]);b.inputs[1].default_value=s;w.cycles.sampling_method='NONE';return b
def mfn(X,Y,seed=7): return .10*fbm(X*.5,Y*.5,5,3)+.45*fbm(X*.06,Y*.06,4,seed+1)+np.maximum(0,fbm(X*.012,Y*.012,5,seed)+.02)*58*np.clip((Y-60)/70,0,1)
mz=lambda x,y,f=None:float((f or mfn)(np.array([float(x)]),np.array([float(y)]))[0])
def marsland(sun=(-.6,.35,.55),power=3.0,seed=4,rocks=70,fn=None,clear=(-.7,.7,-2.5,3.2),sky=1,fogk=1,col=(1,.86,.72)):
    fn=fn or mfn
    if sky: msky()
    l=sunlight(sun,power,col,1.0);g=ground((.36,.135,.052),(.25,.088,.034),.9,.035,fine=26)
    if fogk: fog(g)
    grid(-46,46,-9,60,380,300,fn,g);grid(-420,420,55,560,240,200,lambda X,Y:fn(X,Y)-.35*np.clip((62-Y)/6,0,1),g);r=np.random.default_rng(seed);rm=ground((.24,.095,.045),(.13,.055,.03),3,.03,fine=30);B=[rock(1,(0,0,-90),i+3,rm,(1,.85,.62)) for i in range(6)]
    for i in range(rocks):
        y=-3+38*r.random()**1.7;x=r.uniform(-1,1)*(3+y*.42);q=.035*(9**(r.random()**2.0))*(1+.02*y)
        if clear and clear[0]<x<clear[1] and clear[2]<y<clear[3]: continue
        o=link(bpy.data.objects.new('mr',B[i%6].data));o.scale=(q,q*.85,q*.62);o.location=(x,y,mz(x,y,fn)+q*.12);o.rotation_euler=(0,0,r.uniform(0,6.28))
    return l,g,rm
def suit(name='guy',tint=(.66,.65,.62),accent=(.62,.20,.04),visor=.30):  # pressure suit on one of the people; call post() after h.apply()
    h=make(name,outfit='male_casualsuit02',tex={'male_casualsuit02':'tee_green.jpg'},shoes='shoes03',st=dict(style='side',color=(.085,.028,.011),scale=.6,lift=.5));puffer(h,tint,amt=.034,all_=True,rib=.105,quilt=.55,r=.72,sheen=.05);gr=plain((.10,.105,.11),.5);wt=plain(tint,.4,0,.3);ac=plain(accent,.5)
    me=h.body.data;hb=[i for i,g in enumerate(h.body.vertex_groups) if any(k in g.name for k in('wrist','finger','metacarpal'))];w=np.zeros(len(me.vertices),np.float32)
    for v in me.vertices:
        for g in v.groups:
            if g.group in hb: w[v.index]+=g.weight
    w=np.clip(w*1.6,0,1);a=me.attributes.new('glove','FLOAT','POINT');a.data.foreach_set('value',w);vg=h.body.vertex_groups.new(name='glove');[vg.add([int(i)],float(w[i]),'REPLACE') for i in np.nonzero(w>.02)[0]];d=h.body.modifiers.new('gl','DISPLACE');d.strength=.0075;d.mid_level=0;d.vertex_group='glove';bpy.context.view_layer.objects.active=h.body;h.body.modifiers.move(len(h.body.modifiers)-1,0)
    T=NT(me.materials[0].node_tree);o=next(n for n in T.N if n.type=='OUTPUT_MATERIAL');p=T.N['Principled BSDF'];q=T.n('BsdfPrincipled');q.inputs['Base Color'].default_value=(.13,.135,.14,1);q.inputs['Roughness'].default_value=.6;at=T.n('Attribute');at.attribute_name='glove';x=T.n('MixShader');T.L.new(T.ss(at.outputs['Fac'],.25,.45),x.inputs[0]);T.L.new(p.outputs[0],x.inputs[1]);T.L.new(q.outputs[0],x.inputs[2]);T.L.new(x.outputs[0],o.inputs[0])
    for k in h.parts:
        if 'shoes' in k.name:
            k.data.materials[0]=gr;d=k.modifiers.new('b','DISPLACE');d.strength=.014;d.mid_level=0;bpy.context.view_layer.objects.active=k;k.modifiers.move(len(k.modifiers)-1,0)
    H=empty();gl,t2,b=newmat('visor');T=NT(t2);b.inputs['Base Color'].default_value=(.95,.62,.25,1);b.inputs['Roughness'].default_value=.03;b.inputs['Metallic'].default_value=.0;b.inputs['Coat Weight'].default_value=1;lw=T.n('LayerWeight');lw.inputs[0].default_value=.30;T.L.new(T.m('ADD',visor*.35,T.m('MULTIPLY',lw.outputs['Facing'],.62)),b.inputs['Alpha'])
    def cap(r,cut,mat,front,n=72):
        me=bpy.data.meshes.new('hc');bm=bmesh.new();bmesh.ops.create_uvsphere(bm,u_segments=n,v_segments=n//2,radius=r);D=[f for f in bm.faces if (f.calc_center_median().y<cut)!=front or f.calc_center_median().z<-r*.80];bmesh.ops.delete(bm,geom=D,context='FACES');bm.to_mesh(me);bm.free();return obj(me,mat,smooth=True)
    vs=cap(.163,.030,gl,True);vs.scale=(.94,1.02,1.06);bk=cap(.170,.020,wt,False);bk.scale=(.94,1.02,1.06);so=bk.modifiers.new('s','SOLIDIFY');so.thickness=.010;rim=tube([(.1625*.94*math.cos(a),.026,.1625*1.06*math.sin(a)) for a in np.linspace(-.86,math.pi+.86,60)],.0085,gr);par([vs,bk,rim,lathe([(.128,-.150),(.150,-.150),(.152,-.118),(.132,-.112),(.128,-.150)],gr),box(.05,.05,.035,gr,(.135,-.055,.125),bev=.008),box(.05,.05,.035,gr,(-.135,-.055,.125),bev=.008),cyl(.014,.014,.006,glow((1,.95,.85),6),(.135,-.082,.125),(90,0,0)),cyl(.014,.014,.006,glow((1,.95,.85),6),(-.135,-.082,.125),(90,0,0))],H)
    C=empty();par([box(.40,.20,.56,wt,(0,.205,.02),bev=.05,seg=5),box(.32,.05,.20,gr,(0,.31,.10),bev=.015),box(.24,.075,.15,wt,(0,-.175,.02),bev=.02,seg=4),box(.07,.02,.045,plain((.02,.05,.07),.1,0,1),(-.06,-.215,.045),bev=.004),cyl(.012,.012,.018,ac,(.03,-.218,.05),(90,0,0)),cyl(.012,.012,.018,plain((.05,.30,.12),.4),(.07,-.218,.05),(90,0,0)),box(.17,.02,.03,ac,(0,-.214,-.02),bev=.004)]+[tube([(x*.09,-.18,-.02),(x*.24,-.13,-.02),(x*.235,.06,.06),(x*.16,.15,.12)],.014,gr) for x in(-1,1)],C)
    def post():
        M=h.rig.rotation_euler.to_matrix();L=V(h.rig.location);q,p=h.fk('neck02');e=V((0,h.eyeh.y+.075,h.eyeh.z+.012))-h.H['neck02'];Q=(M@q.to_matrix());H.location=L+M@(p+q@e);H.rotation_euler=Q.to_euler();q,p=h.fk('spine01');C.location=L+M@(p+q@(V((0,.0,h.H['upperarm01.L'].z-.17))-V((0,h.H['spine01'].y,h.H['spine01'].z))));C.rotation_euler=(M@q.to_matrix()).to_euler()
    h.helmet=H;h.chest=C;return h,post
def sstand(h,out=.13):  # arms hang a little wider in the suit
    for sd,x in(('L',1),('R',-1)):
        q,g=h.fk('upperarm01.'+sd);l=(h.H['wrist.'+sd]-h.H['upperarm01.'+sd]).length;h.arm(sd,g+V((x*out,-.05,-l*.96)),fingers=(x*.05,-.15,-1),palm=(-x,.15,0));h.curl(sd,24,14);f=h.H['foot.'+sd];h.leg(sd,(x*.125,f.y,f.z),foot=(0,0,x*9))
def habitat(D=5.2,win=True):  # inside of a small Mars home
    world((.40,.38,.36),.13);wh=plain((.56,.555,.54),.5);wl=paint((.50,.49,.47),.7,.15,60);gr=plain((.20,.21,.22),.5);floor(6,6,plain((.17,.175,.18),.55),(0,0,0))
    wall(5.2,2.6,wl,(0,1.7,0),0,(.62,1.5,1.05,.95) if win else None,wh);wall(5,2.6,wl,(-2.2,0,0),90);wall(5,2.6,wl,(2.2,0,0),-90);box(5,5,.1,wl,(0,0,2.6),bev=0)
    for x in(-2.0,-.55,1.85): cyl(.05,.05,2.6,wh,(x,1.62,1.3))
    for z in(.25,2.35): cyl(.035,.035,4.4,gr,(0,1.60,z),(0,90,0))
    if win: 
        g=ground((.36,.135,.052),(.25,.088,.034),.9,.03,fine=26);grid(-30,30,2.5,120,160,160,lambda X,Y:-.4+.5*fbm(X*.1,Y*.1,4,3)+np.maximum(0,fbm(X*.03,Y*.03,4,8))*14*np.clip((Y-30)/20,0,1),fog(g,(.60,.36,.20),12,90));pic(120,60,skypic(),(0,119,20),(90,0,0),em=1.1);[rock(q,(x,y,-.3),i,g) for i,(x,y,q) in enumerate(((.2,6,.3),(1.6,7,.5),(.9,11,.8)))]
    sh=plain((.48,.48,.47),.5)
    for z in(1.0,1.45,1.9): box(1.15,.34,.03,sh,(-1.28,1.48,z))
    r=np.random.default_rng(2);lm=leafmat((.05,.16,.03),(.16,.34,.07))
    for z in(1.02,1.47):
        box(1.05,.26,.09,plain((.60,.60,.58),.5),(-1.28,1.46,z+.045),bev=.01)
        for i in range(7): x=-1.74+i*.153;n=60;a=r.uniform(0,6.28,n);u=r.random(n);leafmesh(np.stack([x+.01*np.cos(a),1.46+.01*np.sin(a),z+.09+.03*u],1),np.stack([np.cos(a),np.sin(a),.7+.8*u],1),.085,lm,i,.5)
        box(1.0,.03,.02,glow((1,.42,.85),5),(-1.28,1.40,z+.405),bev=0)
    l=area((-1.28,1.2,1.42),(-1.28,1.6,1.05),.6,3,(1,.45,.85))
    return wl
def skypic():
    q=MY+'marssky.png'
    if not os.path.exists(q): y=np.linspace(0,1,300)[:,None,None];a=np.array([105,72,46])*(1-y)+np.array([206,158,112])*y;Image.fromarray(np.repeat(a,600,1).clip(0,255).astype('uint8')).save(q)
    return q
def A():  # you
    livingroom();h=make('guy');h.rig.location=(0,.40,-.40);area((-1.3,-1.5,1.9),(0,.3,1.1),.8,34,(1,.90,.78));area((1.4,-.6,1.6),(0,.3,1.1),.6,16,(1,.45,.25));c=cam((0,-1.4,1.3),(0,.5,1.2),30,1.5,2.2);D=1.2
    def up(t): h.reset();sit(h,.15,-.46,.40,0);rest(h,.22,-.33,.60);n=sm((t-.35)/.3);h.spine(4,0,0);h.head(1,3*n,lr(-9,2,n));h.look(-1,lr(-4,0,n));h.expr({'calm':1-n,'smile':.35*n},eyebrows_up=.7*n,eye_closure=blink(t,.3));h.apply();f=face_at(h);shotcam(c,(f.x+.06,f.y-1.12+.16*t,f.z+.01),(f.x,f.y,f.z-.07),t,33,f,.6,0,1)
    return up,D
def B():  # Mars
    S=(-.75,-.8,.35);stars(1.1);sunlight(S,5);m=mars(sun=S);c=farcam((0,-5,0),(0,0,0),40);D=1.5
    def up(t): m.rotation_euler=face(-75-5*t,-6);spacecam(c,(.1-.1*t,-5.4+.75*t,.1),(0,0,0),lr(42,38,t/D))
    return up,D
def rocket():
    w=plain((.66,.66,.64),.3,0,.5);k=plain((.025,.027,.03),.45);g=plain((.30,.31,.33),.3,1);P=[cyl(1.0,1.0,13,w,(0,0,8.5),n=64),lathe([(1.0,15),(.98,16.2),(.85,17.6),(.58,19),(.25,20.1),(0,20.6)],w),cyl(1.012,1.012,.9,k,(0,0,13.2),n=64),cyl(1.012,1.012,.35,k,(0,0,6.2),n=64),cyl(1.02,1.06,1.0,k,(0,0,2.2),n=64)]+[lathe([(.18,1.8),(.24,1.5),(.38,1.0),(.42,.75)],g,(.5*math.cos(a),.5*math.sin(a),0)) for a in np.linspace(0,2*math.pi,6)[:5]]+[cyl(.16,.16,.02,plain((.02,.04,.07),.05,0,1),(.0+.45*math.sin(a),-.93*math.cos(a)-.02,15.9),(80,0,math.degrees(a))) for a in(-.45,0,.45)]
    for a in(45,135,225,315):
        me=bpy.data.meshes.new('fn');me.from_pydata([(1,0,2),(2.1,0,1.2),(2.1,0,2.4),(1,0,5.2)],[],[(0,1,2,3)]);o=obj(me,w);o.modifiers.new('s','SOLIDIFY').thickness=.12;o.rotation_euler=(0,0,rad(a));P.append(o)
    return par(P,empty())
def C():  # lift-off
    l,b=daysky(9,-60,cloud=.7,power=3.0,seed=4,s=.13,dust=1.4);far((.07,.09,.05));grid(-150,150,-10,400,60,60,lambda X,Y:0*X,ground((.08,.10,.05),(.10,.085,.055),.3,.05));tw=plain((.24,.10,.07),.6);c=farcam((0,-14,2.2),(0,30,12),52);c.data.dof.use_dof=False;r=rocket()
    for x in(-1,1):
        for y in(-1,1): box(.22,.22,22,tw,(-5.2+x,34+y,11),bev=0)
    for z in range(0,22,2): box(2.2,2.2,.14,tw,(-5.2,34,z+1),bev=0);[box(.10,.10,3.0,tw,(-5.2,34+y,z+1),(0,47,0),bev=0) for y in(-1,1)]
    fl=[lathe([(.75,0),(.95,-1.5),(.72,-4.5),(.30,-8.5),(.02,-12)],glow((1,.62,.25),14)),lathe([(.45,0),(.55,-1.2),(.36,-3.5),(.05,-7)],glow((1,.92,.70),30))];[setattr(o,'parent',r) for o in fl];[setattr(o,'visible_shadow',False) for o in fl];pl=bpy.data.lights.new('f','POINT');pl.energy=60000;pl.color=(1,.60,.28);pl.shadow_soft_size=1.5;po=link(bpy.data.objects.new('f',pl));PL=[Plume((x,34,.5),13,7,(2.2,6.5),q,.95,.34,(d,-.1),i,.35,1.0) for i,(x,d,q) in enumerate(((0,.05,(.72,.62,.54)),(3,.9,(.62,.56,.52)),(-3,-.9,(.62,.56,.52)),(6,1.3,(.55,.52,.50)),(-6.5,-1.3,(.55,.52,.50))))];h=make('friend');h.rig.location=(.75,-6.6,0);h.rig.rotation_euler=(0,0,rad(176));D=1.7
    def up(t):
        z=.4+.9*t+2.1*t*t;r.location=(0,34,z);po.location=(0,33,max(1.5,z-3));pl.energy=60000*(1+.12*math.sin(t*47));[p.set(t+1.6,1) for p in PL];fl[0].scale=(1,1,1+.06*math.sin(t*61));h.reset();h.stand();h.head(-8-3*t,0,5);h.apply();shotcam(c,(.2,-10+.2*t,1.5),(-.2,34,9.0+1.6*t),t,42,(0,34,8),1.6,0,2);c.data.dof.use_dof=False
    return up,D
def panel(w,h,nx,nz,pn,g): P=[box(w,.03,h,g,(0,.004,0),bev=.004)]+[box(w/nx-.02,.012,h/nz-.02,pn,(-w/2+(i+.5)*w/nx,-.016,-h/2+(j+.5)*h/nz),bev=0) for i in range(nx) for j in range(nz)];return par(P,empty())
def ship():  # small Mars ship, nose to -x
    w=plain((.62,.62,.60),.38,0,.4);k=plain((.05,.052,.056),.45);g=plain((.35,.36,.38),.3,1);pn=plain((.012,.03,.12),.12,.3,1);e=empty();fo=RG.satellite();gold=fo.children[0].data.materials[0]
    for o in [fo]+list(fo.children): bpy.data.objects.remove(o)
    P=[lathe([(0,-1.05),(.20,-1.02),(.30,-.92),(.78,-.10),(.82,0),(0,0)],w),cyl(.80,.80,1.5,w,(0,0,.78),n=64),cyl(.815,.815,.16,k,(0,0,.18),n=64),cyl(.815,.815,.10,k,(0,0,1.42),n=64),cyl(.62,.62,1.1,gold,(0,0,2.1),n=48),lathe([(.16,2.6),(.22,2.75),(.42,3.2),(.50,3.5)],g)]+[ball(.30,gold,(.62*math.cos(a),.62*math.sin(a),2.1),(1,1,1.3)) for a in(.785,2.356,3.927,5.498)]+[cyl(.12,.12,.03,glow((1,.80,.50),3),(-.80*math.sin(a)*1.0,-.80*math.cos(a),.85),(90,0,-math.degrees(a)),n=32) for a in(-.5,0,.5)]
    for s in(-1,1): q=panel(2.6,1.0,9,4,pn,g);q.location=(s*2.35,0,1.9);P+=[q,cyl(.03,.03,.6,g,(s*.85,0,1.9),(0,90,0))]
    par(P,e);return e
def D_():  # alone between the planets
    S=(-.5,-.9,.5);stars(1.4,galaxy(5,0,50));sunlight(S,5);s=ship();e=earth(.34,(1.7,16,3.1),sun=S,seg=128);c=farcam((0,-8,0),(0,0,0),46);D=1.9
    def up(t): s.location=(-.25+.12*t,.4*t,-.7+.05*t);s.rotation_euler=(rad(8),rad(-128+3*t),rad(16+6*t));e.rotation_euler=face(-60-3*t,15);spacecam(c,(.2-.2*t,-12.6,.2),(0,0,.05),46)
    return up,D
def E():  # a very small cabin
    world((.30,.33,.40),.12);wh=plain((.50,.50,.49),.5);gr=plain((.16,.165,.175),.5);r=np.random.default_rng(3);N_=12
    for i in range(N_):
        a=2*math.pi*i/N_;x,z=1.0*math.sin(a),1.35+1.0*math.cos(a)
        if i%3==0: box(.50,3.2,.05,wh,(x,1.0,z),(0,math.degrees(a),0),bev=.01)
        else:
            for j in range(4): box(.46,.70,.10,[wh,plain((.40,.41,.42),.6),gr][int(r.integers(3))],(x,-.3+j*.76,z),(0,math.degrees(a),0),bev=.025,seg=3);box(.12,.03,.02,plain((.55,.16,.03),.5),(x*.94,-.3+j*.76-.25,1.35+(z-1.35)*.94),(0,math.degrees(a),0))
    cyl(1.08,1.08,.08,gr,(0,2.4,1.35),(90,0,0),n=48);cyl(.42,.42,.05,plain((.30,.31,.32),.4,.6),(0,2.33,1.35),(90,0,0),n=48);tube([(-.7,-.2,1.95),(-.55,.6,2.05),(-.65,1.3,1.95),(-.5,2.2,2.0)],.022,plain((.30,.04,.03),.5));tube([(.72,-.2,1.9),(.6,.8,2.0),(.7,2.2,1.9)],.018,plain((.04,.08,.30),.5));h=make('guy');h.rig.location=(.02,.55,-.22);area((0,-.6,2.15),(0,.5,1.4),.5,20,(1,.95,.88));area((-.7,-.6,1.0),(0,.5,1.4),.4,8,(.5,.68,1));area((.3,1.8,2.0),(0,.6,1.5),.4,12,(.6,.75,1));it=[par([box(.10,.03,.14,plain((.60,.58,.52),.7),bev=.01),box(.08,.032,.05,plain((.10,.25,.45),.6))],empty()),ball(.03,plain((.55,.05,.03),.25,0,.4)),par([cyl(.004,.004,.14,plain((.6,.4,.05),.5))],empty())];c=cam((0,-1.4,1.4),(0,.5,1.4),42,1.8,3);D=1.6
    def up(t):
        b=.02*math.sin(t*1.7);h.reset();h.loc=V((.01*math.sin(t),0,b));h.spine(8,2,0);h.head(6,4+2*math.sin(t),lr(14,2,sm((t-.7)/.5)));h.look(3,0)
        for sd,x in(('L',1),('R',-1)): q,g=h.fk('upperarm01.'+sd);h.arm(sd,g+V((x*.20,-.34+.02*math.sin(t*1.5+x),-.18)),pole=(x*.8,.4,-.6),fingers=(-x*.2,-1,.05+.1*math.sin(t*2)),palm=(-x*.3,0,-1));h.curl(sd,22,12);f=h.H['foot.'+sd];h.leg(sd,(x*.12,f.y+.18,f.z+.34),pole=(x*.2,-1,.2),foot=(24,0,0))
        h.expr({'tired':.75,'sad':.25},eye_closure=.10+blink(t,.8)*.7);h.apply()
        for i,o in enumerate(it): o.location=((-.34,.36,.24)[i]+.05*t*(-1)**i,(-.10,.05,-.12)[i],(1.62,1.28,1.72)[i]+.03*math.sin(t+i));o.rotation_euler=(t*.5+i,t*.4,t*.3+i)
        shotcam(c,(.10-.05*t,-1.42+.10*t,1.40),(0,.5,1.38),t,50,face_at(h),.9,3*math.sin(t*1.1),3)
    return up,D
def F():  # the hatch opens, first step
    marsland((-.5,.5,.5),3.4,clear=(-2,2,-3,5));k=plain((.05,.052,.056),.5);w=plain((.30,.30,.30),.5);gr=plain((.16,.165,.175),.5)
    for s in(-1,1): box(1.2,.5,3.4,w,(s*1.18,-.7,1.26),bev=.02);box(.12,.52,2.5,k,(s*.60,-.72,1.21),bev=.02)
    box(3.6,.5,.7,w,(0,-.7,2.81),bev=.02);box(1.3,.52,.12,k,(0,-.72,2.42),bev=.02);box(3.6,1.8,.10,gr,(0,-1.6,-.02),bev=.02);L=[box(.60,.05,2.36,plain((.46,.46,.45),.45,0,.3),(0,0,0),bev=.02) for _ in range(2)];h,post=suit();area((0,-2.2,2.06),(0,-.4,.9),.6,14,(.7,.82,1));c=farcam((0,-3,1.6),(0,2,1.4),50);D=2.15
    def up(t):
        n=sm((t-.05)/.75)
        for s,o in zip((-1,1),L): o.location=(s*(.29+.60*n),-.66,1.22)
        y=lr(-1.15,.95,cl((t-.25)/1.9));z=.035 if y<-.6 else lr(.035,mz(0,y)+.012,sm((y+.6)/.35));h.rig.location=(0,y,z);h.rig.rotation_euler=(0,0,rad(180));walk(h,t*.72+.05,step=.24,lift=.12,arms=.14,wide=.12,lean=4);h.apply();post();shotcam(c,(.12-.06*t,-3.35+.25*t,1.30),(0,1.5,1.24),t,50,(0,y,1.4),1.0,0,4);c.data.dof.use_dof=False
    return up,D
def G():  # the hero shot
    l,g,rm=marsland((-.55,-.55,.5),3.6,seed=5);h,post=suit();z=mz(0,.3);area((1.8,1.6,2.4),(0,.3,1.4),.8,60,(1,.72,.48));c=farcam((0,-3,1),(0,.3,1.2),40,3.2,4);D=1.55
    def up(t): h.rig.location=(0,.3,z);h.rig.rotation_euler=(0,0,rad(-10));h.reset();h.rot('root',0,0,0);sstand(h);h.spine(-2,0,4);h.head(-2,0,lr(-8,10,sm(t/1.3)));h.expr({'smile':.5},eye_closure=blink(t,.7));h.apply();post();a=rad(-14+16*t);shotcam(c,(3.0*math.sin(a),.3-3.0*math.cos(a),.85+z),(0,.3,1.18+z),t,42,(0,.1,1.5+z),.6,0,5)
    return up,D
def H():  # always
    marsland((-.55,-.55,.5),3.0,seed=6,rocks=30);h,post=suit(visor=.18);z=mz(0,.3);h.rig.location=(0,.3,z);area((-.8,-1.5,1.9+z),(0,.2,1.6+z),.5,9,(1,.92,.82));area((.9,1.2,2.0+z),(0,.3,1.6+z),.5,30,(1,.66,.40));c=farcam((0,-1,1.6),(0,.3,1.6),34,1.2,3.4);D=2.15
    def up(t): n=sm((t-.7)/.35);h.reset();sstand(h);h.head(2-3*n,4*n,lr(12,-2,n));h.look(1-2*n,lr(5,0,n));h.expr({'calm':1-n,'confused':.35*n,'smile':.35*n},eyebrows_up=.7*n,eye_closure=blink(t,.55,1.6));h.apply();post();f=face_at(h);shotcam(c,(f.x+.12-.06*t,f.y-1.18+.08*t,f.z-.02),(f.x,f.y,f.z-.05),t,35,f,.6,0,6)
    return up,D
def I():  # thin air, blowing dust
    l,g,rm=marsland((-.7,.2,.35),2.8,seed=9);c=farcam((0,-4,1.4),(0,12,2.6),50);dd=[Plume((-3.2+i*.05,24+i,-.5),12,h_,(.9,r_),(.56,.33,.19),.42,.5,(0,0),i,.10) for i,(h_,r_) in enumerate(((11,2.6),(7,1.5)))];st=Plume((0,8,.1),14,.7,(.8,2.2),(.60,.37,.22),.20,.5,(0,0),7,1.0);po=cyl(.022,.022,2.4,plain((.4,.4,.42),.3,1),(.75,3.0,1.2));me=bpy.data.meshes.new('fl');n=26;v=[(i/n*1.05,0,j/8*.62) for j in range(9) for i in range(n+1)];f=[(j*(n+1)+i,j*(n+1)+i+1,(j+1)*(n+1)+i+1,(j+1)*(n+1)+i) for j in range(8) for i in range(n)];me.from_pydata(v,[],f);fg=obj(me,fabric((.62,.20,.05),300),(.75,3.0,1.72),smooth=True);V0=np.array(v);D=2.15
    def up(t):
        [p.set(t+2) for p in dd]
        for p in dd: 
            for o,*_ in p.P: o.location.x+=1.5*t+.35*math.sin(o.location.z*.8+t*3)
        st.set(t+2);p=V0.copy();x=p[:,0];p[:,1]=.09*x*np.sin(x*6-t*5+p[:,2]*2);p[:,2]-=.42*x**1.5*(1+.08*np.sin(t*4));p[:,0]=x*.86;me.vertices.foreach_set('co',p.astype(np.float32).ravel());me.update();shotcam(c,(-.1+.12*t,-3.0+.15*t,1.45),(.05,12,2.9),t,50,(0,8,2),.7,0,7);c.data.dof.use_dof=False
    return up,D
def screen(f,lines,bg=(8,16,20),sz=(900,640)):  # a simple instrument display
    q=MY+f
    if not os.path.exists(q):
        im=Image.new('RGB',sz,bg);d=ImageDraw.Draw(im)
        for s,x,y,px,c in lines:
            if s=='bar': d.rounded_rectangle((x,y,x+px[0],y+px[1]),10,fill=c)
            else: d.text((x,y),s,font=ImageFont.truetype(FB,px),fill=c,anchor='lm' if x<200 else 'mm')
        im.save(q)
    return q
def J():  # nearly all carbon dioxide
    marsland((-.6,-.5,.5),3.2,seed=11,rocks=40);z=mz(0,.6);g=plain((.35,.36,.38),.3,1);w=plain((.60,.60,.58),.45,0,.3);s=screen('co2.png',[('AIR ON MARS',450,70,64,(170,220,230)),('CO',70,215,120,(255,150,60)),('2',250,250,70,(255,150,60)),('95%',670,215,170,(255,150,60)),('bar',60,320,(780,70),(40,52,58)),('bar',60,320,(741,70),(255,140,50)),('OXYGEN',70,480,70,(120,200,255)),('0.2%',700,480,90,(120,200,255)),('bar',60,545,(780,40),(40,52,58)),('bar',60,545,(6,40),(120,200,255))]);par([box(1.0,.14,.74,w,(0,0,0),bev=.03,seg=4),pic(.90,.64,s,(0,-.0715,0),em=1.25),cyl(.03,.03,1.5,g,(0,.02,-1.0))]+[tube([(0,.02,-1.05),(.42*math.cos(a),.02+.42*math.sin(a),-1.62)],.018,g) for a in(-.6,1.5,3.7)],empty((0,.6,1.45+z),(0,0,6)));c=farcam((0,-1.4,1.5),(0,.6,1.4),40,2,3.5);D=2.75
    def up(t): shotcam(c,(-.24+.14*t,-1.62+.10*t,1.42+z),(0,.6,1.40+z),t,46,(0,.52,1.45+z),.6,0,8)
    return up,D
def K():  # home is indoors
    habitat();h=make('guy');h.rig.location=(-.34,.95,0);h.rig.rotation_euler=(0,0,rad(-150));area((.9,-1.2,2.2),(0,.6,1.2),.9,40,(1,.93,.84));c=cam((0,-2.2,1.5),(0,1,1.3),46,2.8,4);wc=par([lathe([(0,0),(.055,0),(.062,.14),(.057,.14),(.05,.006),(0,.006)],plain((.04,.20,.34),.35)),cyl(.007,.007,.16,plain((.04,.20,.34),.35),(-.10,0,.10),(0,-62,0),n=12)],empty());D=1.95
    def up(t): h.reset();h.stand();h.spine(5,0,0);h.head(8,0,4);h.look(6,0);p=V((-.72,1.26,1.35+.01*math.sin(t*4)));wc.location=p;wc.rotation_euler=(0,rad(-24-8*math.sin(t*2)),rad(10));hold(h,'R',p+V((.10,-.05,.045)),pole=(-.6,.6,-.8),fingers=(-.05,-1,.05),palm=(.8,.1,-.3));h.curl('R',52,30);h.expr({'smile':.5},eye_closure=blink(t,.8));h.apply();shotcam(c,(.55-.2*t,-1.55+.1*t,1.48),(-.10,1.2,1.28),t,50,(-.3,1,1.4),.6,0,9)
    return up,D
def mound(cx=0,cy=9,r=5.2,h=3.1): return lambda X,Y:mfn(X,Y)*(1-np.exp(-(np.hypot(X-cx,Y-cy)/r)**4)*.8)+h*np.sqrt(np.maximum(0,1-(np.hypot(X-cx,Y-cy)/r)**2.6))*(1+.05*pnoise(X*.9,Y*.9,3))+.06*pnoise(X*3,Y*3,8)
def dugout(sun=(-.6,-.35,.5),power=3.2,**k):  # the home from outside, under its heap of soil
    fn=mound();o=marsland(sun,power,fn=fn,clear=(-7,7,-3,16),**k);w=plain((.60,.60,.58),.45,0,.3);d=plain((.06,.065,.07),.5);P=[cyl(1.35,1.35,3.2,w,(0,4.6,.95),(90,0,0),n=64),cyl(1.42,1.42,.22,d,(0,3.0,.95),(90,0,0),n=64),cyl(.78,.78,.10,plain((.40,.41,.42),.4,.4),(0,2.92,.95),(90,0,0),n=48),cyl(.20,.20,.12,glow((1,.76,.42),6),(0,2.89,1.28),(90,0,0),n=32),box(.5,.05,.06,plain((.6,.18,.03),.5),(0,2.86,.80))]+[box(.10,.10,.05,glow((1,.8,.5),8),(x,2.86,1.9)) for x in(-.8,.8)];l=bpy.data.lights.new('p','POINT');l.energy=30;l.color=(1,.74,.42);l.shadow_soft_size=.1;link(bpy.data.objects.new('p',l)).location=(0,2.3,1.7);return o
def L():  # under a pile of dirt
    dugout();h,post=suit();z=mz(-1.35,1.7);area((-3,-2,3),(-1.5,1.8,1),1,60,(1,.85,.7));sv=par([cyl(.016,.016,1.15,wood(),(0,0,.40),n=12),box(.24,.02,.30,plain((.30,.31,.33),.3,1),(0,0,-.30),(8,0,0),bev=.01)],empty());dt=Plume((0,0,0),10,.5,(.10,.35),(.40,.19,.09),.75,1.1,(.2,0),3,.3);c=farcam((0,-5,2.2),(0,6,1.6),48);D=1.95
    def up(t):
        k=.5-.5*math.cos(t*4.4);h.rig.location=(-1.35,1.7,z);h.rig.rotation_euler=(0,0,rad(112));h.reset();h.rot('root',8,0,0);h.spine(10+10*(1-k),0,8*k)
        for sd,x in(('L',1),('R',-1)): f=h.H['foot.'+sd];h.leg(sd,(x*.18,f.y+x*.14,f.z),foot=(0,0,x*12))
        a=V((.10,-.42,.95+.22*k));b=V((-.12,-.30,1.22+.22*k));h.arm('L',a,pole=(1,.3,-.5),fingers=(-.8,-.5,0),palm=(0,.2,-1));h.arm('R',b,pole=(-1,.3,-.3),fingers=(.8,-.5,-.1),palm=(0,.2,-1));h.curl('L',60,30);h.curl('R',60,30);h.head(10,0,0);h.apply();post();M=h.rig.rotation_euler.to_matrix();A=V(h.rig.location)+M@a;B=V(h.rig.location)+M@b;d=(B-A).normalized();sv.location=A-d*.38;sv.rotation_euler=d.to_track_quat('Z','Y').to_euler();shotcam(c,(-.6+.25*t,-5.2+.3*t,2.3),(-.1,6,1.75),t,50,(0,4,1),.6,0,10);c.data.dof.use_dof=False
    return up,D
def M():  # radiation stops in the soil
    dugout((-.6,-.35,.5),1.3);r=np.random.default_rng(2);fn=mound();d=V((.34,.22,-1)).normalized();R_=[]
    for i in range(64): x,y=r.uniform(-4.2,4.2),r.uniform(4.4,11);z=float(fn(np.array([x]),np.array([y]))[0]);k=cyl(.020,.004,1.7,glow((.50,.35,1),9),n=8);k.rotation_euler=(-d).to_track_quat('Z','Y').to_euler();k.visible_shadow=False;f=ball(.10,glow((.80,.60,1),12));f.visible_shadow=False;R_.append((k,f,V((x,y,z)),r.uniform(0,.9)))
    c=farcam((0,-5,2.2),(0,6,1.6),48);D=1.6
    def up(t):
        for k,f,p,o in R_: u=((t+o)%.9)/.42;k.location=p-d*(9*(1-min(u,1))+.9);k.hide_render=u>1;q=cl((u-1)/.45);f.location=p;f.scale=[.3+1.4*q]*3;f.scale[2]*=.35;f.hide_render=not(1<=u<1.45)
        shotcam(c,(1.0-.25*t,-4.4+.2*t,2.8),(0,7,2.5),t,54,(0,4,1),.6,0,11);c.data.dof.use_dof=False
    return up,D
def N():  # freezing
    marsland((-.75,.35,.16),1.5,seed=14,rocks=90,clear=(-.5,.5,-1,1.5),col=(1,.80,.62));fr=ground((.40,.17,.08),(.28,.11,.05),1.4,.03,fine=40,snow=.40,snowc=(.72,.80,.92));r=np.random.default_rng(4);[rock(q,(x,y,mz(x,y)+q*.1),i,fr,(1,.85,.6)) for i,(x,y,q) in enumerate(((-.75,1.0,.30),(.70,1.7,.42),(-.35,2.6,.35),(1.6,.8,.3),(-1.7,2.2,.5)))];h,post=suit(visor=.2);z=mz(0,.5);h.rig.location=(0,.5,z);area((-1.2,-1.4,1.9+z),(0,.4,1.4+z),.8,20,(.55,.72,1));area((1.4,1.8,2+z),(0,.5,1.4+z),.6,34,(1,.62,.36));c=farcam((0,-2,1.5),(0,.5,1.3),40,2.2,3.4);D=2.0
    def up(t):
        sh=math.sin(t*2*math.pi*8);h.reset();sstand(h);h.spine(9,1*sh,0);h.head(4+sh,1.4*sh,lr(-10,10,sm(t/1.6)));L_=(h.fk('upperarm01.L')[1].z+h.fk('upperarm01.R')[1].z)/2;h.arm('R',(.10,-.36+.003*sh,L_-.16),pole=(-1,.0,-.8),fingers=(.85,.35,.16),palm=(-.35,.9,.05));h.arm('L',(-.09,-.32+.003*sh,L_-.27),pole=(1,.0,-.8),fingers=(-.85,.38,.10),palm=(.35,.9,.05));h.curl('R',22,8);h.curl('L',22,8);h.expr({'worry':.9},mouth_parling=.5,eye_closure=blink(t,.7)*.8);h.apply();post();shotcam(c,(.14-.08*t,-1.72+.08*t,1.42+z),(0,.4,1.36+z),t,42,face_at(h),.7,0,12)
    return up,D
def O():  # minus eighty
    marsland((-.7,-.4,.35),2.0,seed=15,rocks=40);z=mz(0,.6);e,s=thermo('thermo.png');e.scale=[1.9]*3;e.location=(0,.55,1.5+z);cyl(.035,.035,2.2,plain((.35,.36,.38),.3,1),(0,.66,1.0+z));area((-.9,-1.0,2.2+z),(0,.5,1.5+z),.5,13,(1,.88,.74));area((1,-.5,1.8+z),(0,.5,1.5+z),.5,11,COLD);c=farcam((0,-1,1.5),(0,.5,1.5),36,1.5,3.6);D=3.0
    def up(t): s(lr(34,-80,sm((t-.1)/1.7)));shotcam(c,(-.14+.07*t,-.80+.06*t,1.40+z),(0,.55,1.37+z),t,42,(0,.5,1.4+z),.5,0,13)
    return up,D
def P():  # the fun part
    habitat();h=make('guy');h.rig.location=(0,.55,0);area((-1.0,-1.2,2.1),(0,.5,1.5),.8,30,(1,.92,.82));area((1.4,-.2,1.9),(0,.5,1.5),.5,12,(1,.62,.42));c=cam((0,-1.2,1.6),(0,.5,1.5),36,1.6,2.4);D=1.6
    def up(t):
        n=sm((t-.25)/.3);h.reset();h.stand();h.spine(3*n,0,0);h.head(-2*n,4*n,lr(-10,2,n));h.look(-1,0);q=h.fk('upperarm01.R')[1];g=h.fk('wrist.R')[1];w=math.sin(t*9)*n;h.arm('R',V(g).lerp(V((-.17,-.34,q.z-.03+.012*w)),n),pole=(-1,.2,-.8),fingers=V((0,-.1,-1)).lerp(V((.12,-.10,1)),n),palm=V((1,0,0)).lerp(V((.75,-.55,0)),n));h.curl('R',20,12,each=[lr(20,2,n),lr(20,66,n),lr(20,70,n),lr(20,72,n)]);h.expr({'grin':.75*n,'calm':1-n},eyebrows_up=.6*n,eye_closure=blink(t,.2,1.1));h.apply();shotcam(c,(.12-.06*t,-1.12+.12*t,1.56),(-.03,.5,1.49),t,38,face_at(h),.7,0,14)
    return up,D
def scalepic(n): return screen(f'scale{n}.png',[(str(n),285 if n>99 else 330,170,205 if n>99 else 250,(255,120,50)),('LB',610,215,90,(255,120,50))],(14,9,8),(720,320))
def scales(num,mars_=0):  # bathroom scale with bare-looking feet and a big display
    if mars_: habitat(win=False)
    else: world((.5,.55,.65),.22);tl=RG.SU and plain((.52,.56,.58),.22,0,.5);floor(5,5,plain((.30,.33,.35),.25,0,.4));[box(.30,.30,.012,tl,(-1.2+i*.305,-.9+j*.305,.004),bev=.003) for i in range(9) for j in range(9)];wall(5,2.6,paint((.36,.44,.46)),(0,1.5,0),0,None,plain((.62,.61,.58),.5));box(1.0,.7,.02,fabric((.16,.30,.36),260),(0,-.62,.02))
    e=empty((0,0,.012));w=plain((.62,.62,.61),.2,0,.8);par([box(.40,.38,.045,w,(0,0,.028),bev=.016,seg=5),box(.20,.085,.012,plain((.015,.015,.018),.12,0,1),(0,-.143,.0505),bev=.005)],e);S_=[(pic(.180,.080,scalepic(n),(0,-.143,.0573),(0,0,0),em=2.0),n) for n in num];[setattr(o,'parent',e) for o,_ in S_];h=make('guy',st=None,shoes='shoes01');h.rig.location=(0,.108,.062);return S_,h
def Q():  # a hundred pounds on Earth
    S_,h=scales((0,46,83,100));area((-.9,-1.3,1.6),(0,0,.1),.8,24,(1,.95,.88));area((1.1,.2,1.4),(0,0,.1),.6,10,COLD);c=cam((0,-.7,.6),(0,0,.1),34,.8,4.5);D=2.15
    def up(t):
        n=0 if t<.42 else 1 if t<.52 else 2 if t<.66 else 3
        for i,(o,_) in enumerate(S_): o.hide_render=i!=n
        h.reset();h.stand()
        for sd,x,t0 in(('L',1,.18),('R',-1,.0)): a=h.H['foot.'+sd];k=sm((t-t0)/.30);h.leg(sd,(x*.095,a.y+.24*(1-k),a.z+.10*math.sin(math.pi*k)),foot=(lr(12,0,k),0,x*7))
        h.apply();shotcam(c,(.10-.05*t,-.66+.04*t,.56),(0,-.02,.10),t,40,(0,-.12,.07),.5,0,15)
    return up,D
def R():  # thirty-eight on Mars
    S_,h=scales((100,84,57,38),1);area((-.9,-1.3,1.6),(0,0,.1),.8,24,(1,.90,.80));area((1.1,.2,1.4),(0,0,.1),.6,14,(1,.50,.26));box(.9,.7,.012,ground((.36,.135,.052),(.25,.088,.034),6,.01),(0,.0,.0),bev=0);c=cam((0,-.7,.6),(0,0,.1),34,.8,4.5);D=2.0
    def up(t):
        n=0 if t<.45 else 1 if t<.62 else 2 if t<.80 else 3
        for i,(o,_) in enumerate(S_): o.hide_render=i!=n
        h.reset();h.stand();k=.012*math.sin(max(0,t-.8)*9)*math.exp(-max(0,t-.8)*3);h.loc=V((0,0,k));h.stand();h.apply();shotcam(c,(-.08+.05*t,-.62+.03*t,.52),(0,-.03,.09),t,38,(0,-.12,.07),.5,0,16)
    return up,D
def jump(h,post,u,top=1.55,z0=0,flip=0):  # u 0..1: crouch, fly, land
    c0,c1=.16,.90;air_=cl((u-c0)/(c1-c0));z=top*4*air_*(1-air_) if c0<u<c1 else 0;cr=.17*math.sin(math.pi*cl(u/c0))+.14*math.sin(math.pi*cl((u-c1)/(1-c1)));tk=math.sin(math.pi*air_)*(c0<u<c1);h.reset();h.loc=V((0,0,z-cr));h.rot('root',cr*60,0,0);h.spine(6+cr*60-6*tk,0,0)
    for sd,x in(('L',1),('R',-1)):
        a=h.H['foot.'+sd];h.leg(sd,(x*(.13+.05*tk),a.y+.16*tk+(x*.10*tk),a.z+z+.14*tk),foot=(28*tk,0,x*8));q,g=h.fk('upperarm01.'+sd);up_=sm(cl((u-.10)/.16))*(1-sm((u-.62)/.3));h.arm(sd,g+V((x*.20,-.08+.12*cr*3,-.50)).lerp(V((x*.34,-.10,.40)),up_),pole=(x,.4,-.2),fingers=V((0,-.2,-1)).lerp(V((x*.35,-.1,1)),up_),palm=V((-x,0,0)).lerp(V((-x*.4,-.8,0)),up_));h.curl(sd,18,10)
    return z
def Ss():  # jumping
    marsland((-.55,-.6,.5),3.4,seed=18);h,post=suit();z0=mz(0,1.2);h.rig.location=(0,1.2,z0);h.rig.rotation_euler=(0,0,rad(14));area((2,3,3.5),(0,1.2,1.8),1,90,(1,.72,.48));c=farcam((0,-4,1.3),(0,1.2,1.9),44,5,5);du=Plume((0,1.2,z0+.02),12,.35,(.15,.7),(.55,.32,.18),.55,.8,(0,0),5,.9);D=1.95
    def up(t): u=.02+t/2.05;z=jump(h,post,u);h.head(-6,0,0);h.expr({'grin':1},mouth_open=.25);h.apply();post();du.set(t+1,max(0,1-abs(t-.45)/.55));shotcam(c,(.4-.15*t,-4.0,1.05),(0,1.2,1.55+z0+.35*z),t,45,(0,1.2,1.6),.8,0,17)
    return up,D
def T_():  # hanging in the air, seen from below
    msky(HZ,(.30,.18,.10));sunlight((-.5,.2,.7),3.2,(1,.86,.72),1);h,post=suit();area((1.0,-1.4,.2),(0,0,1.6),1.0,40,(1,.60,.36));c=farcam((0,-1.8,.1),(0,0,1.5),44,2.4,4);D=.95
    def up(t):
        u=.40+t*.12;jump(h,post,u,1.0);h.head(8,0,-4);h.look(8,0);h.expr({'grin':1},mouth_open=.30);h.apply();post();shotcam(c,(.25-.10*t,-1.75,.55+.1*t),(0,0,2.02),t,54,face_at(h),.7,-4+3*t,18)
    return up,D
def fisthole(h,sd):  # centre and direction of the hole inside a closed fist (rig space): the bar goes there
    C=[]
    for f in range(2,6):
        P=[h.fk(f'finger{f}-{j}.{sd}') for j in(1,2,3)];b=f'finger{f}-3.{sd}';C.append((P[0][1]*.8+P[1][1]+P[2][1]+(P[2][1]+P[2][0]@(h.T[b]-h.H[b])))/3.8)
    return (C[0]+C[1]+C[2]+C[3])/4,(C[0]-C[3]).normalized()
def U():  # weaker
    habitat();h=make('guy');h.rig.location=(0,.55,0);k=plain((.05,.052,.056),.45,.5);bar=par([cyl(.013,.013,.30,plain((.5,.5,.52),.25,1),(0,0,0),(0,90,0))]+[cyl(.062,.062,.05,k,(x,0,0),(0,90,0),n=32) for x in(-.11,-.165,.11,.165)],empty());area((-1.0,-1.2,2.1),(0,.5,1.5),.8,30,(1,.92,.82));area((1.4,-.2,1.9),(0,.5,1.5),.5,12,COLD);c=cam((0,-1.5,1.5),(0,.5,1.35),40,2,3);D=1.25
    def up(t):
        k_=sm((t-.1)/.5)*(1-.25*sm((t-.65)/.4));sh=math.sin(t*2*math.pi*9)*k_;h.reset();h.stand();h.spine(-4*k_,4*k_,0);h.head(4,-6*k_+sh,-5);h.look(8,-8);p=V((-.30,-.30,.98+.30*k_+.006*sh));hold(h,'R',V((0,.55,0))+p+V((-.0,.075,-.0)),pole=(-.5,.8,-1),fingers=(.15,-.85,.55),palm=(.1,.5,.85));h.curl('R',68,40);q,d=fisthole(h,'R');bar.location=V((0,.55,0))+q;bar.rotation_euler=d.to_track_quat('X','Z').to_euler();h.expr({'angry':.55*k_,'worry':.6*k_},mouth_parling=.7*k_,mouth_retraction=.4*k_,eye_slit=.4*k_);h.apply();shotcam(c,(.08-.06*t,-1.56+.08*t,1.45),(-.16,.5,1.32),t,44,face_at(h),.8,0,19)
    return up,D
def V_():  # bones thin out
    world((.10,.14,.22),.35);m,t2,b=newmat('bone');T=NT(t2);tc=T.n('TexCoord');v=T.n('TexVoronoi');T.L.new(tc.outputs['Object'],v.inputs['Vector']);v.inputs['Scale'].default_value=52;n=T.n('TexNoise');T.L.new(tc.outputs['Object'],n.inputs[0]);n.inputs['Scale'].default_value=9;n.inputs['Detail'].default_value=6;th=T.n('Value');th.name='thin';hole=T.ss(T.m('SUBTRACT',v.outputs['Distance'],T.m('MULTIPLY',th.outputs[0],T.m('ADD',.10,T.m('MULTIPLY',n.outputs[0],.75)))),-.03,.05);T.L.new(T.mix(hole,(.26,.15,.09,1),T.mix(n.outputs[0],(.52,.44,.32,1),(.80,.74,.60,1))),b.inputs['Base Color']);b.inputs['Roughness'].default_value=.45;b.inputs['Subsurface Weight'].default_value=.2;b.inputs['Subsurface Scale'].default_value=.01;bp=T.n('Bump');bp.inputs['Strength'].default_value=1;bp.inputs['Distance'].default_value=.02;T.L.new(hole,bp.inputs['Height']);T.L.new(bp.outputs[0],b.inputs['Normal']);o=meta([(0,0,z,.055+.045*max(0,(abs(z)-.28)/.2)**1.5,1,.92,1.6) for z in np.linspace(-.42,.42,17)]+[(.075,0,.50,.085),(-.06,0,.50,.078),(0,.03,.46,.07),(.15,0,.40,.058),(.075,0,-.50,.080),(-.075,0,-.50,.080),(0,.035,-.46,.07)],m,.010,k=3);area((-.9,-1.0,1.0),(0,0,0),.5,24,(1,.90,.78));area((1.0,.5,.5),(0,0,0),.4,34,(1,.42,.18));area((.6,-1.0,-.8),(0,0,0),.6,6,COLD);c=cam((0,-1.8,0),(0,0,0),40,1.8,4);D=1.6
    def up(t): setval(m,'thin',lr(-.35,.72,sm((t-.15)/1.2)));o.rotation_euler=(rad(8),rad(-16),t*.7);shotcam(c,(0,-1.95+.12*t,.05),(0,0,0),t,42,(0,-.06,0),.3,0,20)
    return up,D
def W():  # worn out
    habitat();chair((0,.75,0),0,plain((.45,.45,.44),.5));h=make('guy',tone=(.95,.97,.95));h.rig.location=(0,.66,-.42);area((-1.0,-1.2,2.1),(0,.5,1.2),.8,24,(1,.92,.82));area((1.4,-.2,1.9),(0,.5,1.2),.5,12,COLD);c=cam((0,-1.5,1.3),(0,.5,1.1),42,2,3);D=1.25
    def up(t): n=sm(t/.7);h.reset();sit(h,.17,-.42,.42,6);h.spine(6+12*n,2*n,0);h.head(4+14*n,3,4);h.look(4,0);rest(h,.20,-.36,.66);h.expr({'tired':1.0,'sad':.35},mouth_open=.12*n,eye_closure=.15*n);h.apply();shotcam(c,(.16-.08*t,-1.30+.06*t,1.22),(0,.45,.98),t,45,face_at(h),.7,0,21)
    return up,D
def X_():  # a new day
    habitat();b=bed((-.30,.35,.0),1.0,1.9);b.rotation_euler=(0,0,rad(180));h=make('guy');h.rig.location=(-.22,.55,-.24);h.rig.rotation_euler=(0,0,rad(-160));a=area((.62,2.5,1.9),(-.2,.5,1.0),.9,90,(1,.72,.50));area((1.4,-1.4,2.0),(0,.4,1.2),.8,20,(1,.9,.8));c=cam((0,-1.8,1.5),(0,1,1.3),48,2.4,4);D=2.45
    def up(t):
        n=kf(t,(0,.90),(.7,1),(1.5,1),(2.45,.94));a.data.energy=lr(20,110,sm(t/1.6));h.reset();sit(h,.14,-.42,.36,2);h.spine(-6*n,0,0);h.head(-10*n,0,lr(0,-18,sm((t-1.4)/.5)))
        for sd,x in(('L',1),('R',-1)): q,g=h.fk('upperarm01.'+sd);h.arm(sd,V((x*.24,-.28,1.04)).lerp(g+V((x*.30,.02,.40)),n),pole=(x,.3,-.2),fingers=V((-x*.3,-1,-.1)).lerp(V((x*.1,0,1)),n),palm=V((0,0,-1)).lerp(V((-x*.6,-.7,0)),n));h.curl(sd,lr(14,60,n),lr(8,30,n))
        h.expr({'yawn':.0,'smile':.6},eye_closure=.4*n);h.apply();shotcam(c,(.70-.15*t,-1.62+.12*t,1.45),(-.20,.95,1.20),t,52,(-.2,.5,1.2),.6,0,22)
    return up,D
def Y():  # 24 h 37 min
    habitat(win=False);S_=[screen(f'mclock{i}.png',[('EARTH DAY',450,90,70,(140,200,255)),('24:00',450,210,150,(140,200,255)),('MARS DAY',450,380,70,(255,150,70)),(s,450,510,170,(255,150,70))]) for i,s in enumerate(('24:00','24:11','24:24','24:37'))];gr=plain((.16,.165,.175),.5);box(1.06,.08,.80,gr,(.45,1.62,1.50),bev=.03,seg=4);O_=[pic(.94,.668,s,(.45,1.575,1.50),em=1.35) for s in S_];area((-.6,-.4,2.2),(.4,1.6,1.4),.8,24,(1,.92,.82));area((1.8,.4,1.6),(.4,1.6,1.4),.5,14,(1,.5,.28));c=cam((0,-.2,1.5),(.45,1.6,1.5),40,1.8,4);D=2.95
    def up(t):
        n=0 if t<1.15 else 1 if t<1.32 else 2 if t<1.50 else 3
        for i,o in enumerate(O_): o.hide_render=i!=n
        shotcam(c,(.70-.10*t,-.15+.10*t,1.52),(.45,1.6,1.49),t,42,(.45,1.58,1.5),.5,0,23)
    return up,D
def olympus(top=0):  # Olympus Mons, and beside Everest
    msky((.62,.40,.24),(.22,.14,.09));sunlight((-.75,-.45,.42),3.6,(1,.86,.70),1);r=lambda X,Y:np.hypot(X*.88,(Y-60));fn=lambda X,Y:22*np.exp(-(r(X,Y)/20)**2.3)*(1+.02*pnoise(X*.3,Y*.3,2))-np.where(r(X,Y)<4.0,2.2*(1-(r(X,Y)/4.0)**6),0)+.55*fbm(X*.10,Y*.10,6,4)*np.exp(-(r(X,Y)/34)**2)+.3*fbm(X*.05,Y*.05,4,9);g=fog(ground((.40,.155,.06),(.26,.095,.04),.18,.25,fine=5),(.62,.40,.24),60,420);grid(-130,130,-30,190,420,360,fn,g);w=ground((.16,.15,.15),(.09,.09,.10),.7,.12,fine=6,snow=.42,snowc=(.80,.84,.90))
    def ev(X,Y): d=np.hypot(X+8.6,(Y-16)*1.0);k=np.maximum(0,1-d/7.8);return 7.6*k**1.15*(1+.20*fbm(X*.35,Y*.35,5,6,1))+.8*k*fbm(X*.9,Y*.9,4,3,1)-.35
    grid(-16.6,-.6,8,24,260,260,ev,w) if not top else None
    for f,s,x,y,z,sz,cc in((('m_ol.png','OLYMPUS MONS',2.5,40,27.6,(25,5.0),(255,214,170)),('m_ev.png','EVEREST',-7.6,13,10.0,(10.5,3.4),(232,238,248))) if not top else ()):
        q=MY+f
        if not os.path.exists(q): im=Image.new('RGBA',(int(sz[0]*80),int(sz[1]*80)),(0,0,0,0));ImageDraw.Draw(im).text((im.size[0]/2,im.size[1]/2),s,font=ImageFont.truetype(FB,int(sz[1]*42)),fill=(*cc,255),anchor='mm',stroke_width=6,stroke_fill=(30,16,10,255));im.save(q)
        o=pic(sz[0],sz[1],q,(x,y,z),em=1.0);mt=o.data.materials[0];tx=next(n for n in mt.node_tree.nodes if n.type=='TEX_IMAGE');mt.node_tree.links.new(tx.outputs['Alpha'],mt.node_tree.nodes['Principled BSDF'].inputs['Alpha']);o.visible_shadow=False
    c=farcam((0,-30,8),(0,50,11),44);c.data.dof.use_dof=False;D=2.65
    if top:
        def up(t): shotcam(c,(-26+7*t,-22+4*t,58-3*t),(0,58,9),t,42,(0,40,9),1.2,0,23);c.data.dof.use_dof=False
        return up,2.2
    def up(t): shotcam(c,(-2+1.1*t,-48+1.8*t,9.5),(-1.2,50,13.5),t,43,(0,40,9),1.2,0,24);c.data.dof.use_dof=False
    return up,D
Z1=lambda:olympus(1)
Aa=lambda:olympus(0)
def bluesunset(el=6.5,az=4,rocks=50):
    d=V((math.sin(rad(az))*math.cos(rad(el)),math.cos(rad(az))*math.cos(rad(el)),math.sin(rad(el))));msky((.20,.16,.145),(.075,.058,.055),1.0,d,(.16,.34,.72),1);l,g,rm=marsland((d.x,d.y,.10),1.5,fn=lambda X,Y:.10*fbm(X*.5,Y*.5,5,3)+.45*fbm(X*.06,Y*.06,4,8)+np.maximum(0,fbm(X*.012,Y*.012,5,7)+.02)*17*np.clip((Y-60)/70,0,1),rocks=rocks,sky=0,fogk=0,col=(.66,.80,1));[setattr(m.node_tree.nodes['Principled BSDF'].inputs['Specular IOR Level'],'default_value',0) or setattr(m.node_tree.nodes['Principled BSDF'].inputs['Roughness'],'default_value',1) for m in (g,rm)];fog(g,(.13,.14,.17),30,260,.9);sunlight((-.3,-.6,.7),.20,(.85,.72,.62),25);s=ball(8.0,glow((.80,.90,1),16),d*400);s.visible_shadow=False;return d
def Ab():  # a blue sunset
    d=bluesunset();h,post=suit();z=mz(-.15,1.4);h.rig.location=(-.15,1.4,z);h.rig.rotation_euler=(0,0,rad(182));c=farcam((0,-3,1.4),(0,20,3),50,4,6);glare(70,d*380,(.45,.66,1),.55,.03,3.4);area((-2.4,-1.4,2.4),(0,1.4,1.3),1.2,18,(1,.80,.64));D=1.95
    def up(t): h.reset();sstand(h);h.head(-3,0,3*math.sin(t));h.apply();post();shotcam(c,(.40-.2*t,-2.6+.2*t,1.35),(.30,20,3.6),t,48,(0,1.4,1.4),.6,0,25);c.data.dof.use_dof=False
    return up,D
def Ac():  # the small blue sun
    d=bluesunset(5.0,0,30);c=farcam((0,-3,1.4),(0,20,3),24);glare(60,d*380,(.45,.66,1),.6,.04,3.2);c.data.dof.use_dof=False;D=1.2
    def up(t): p=V((0,-3,1.6));l=p+(d*100);shotcam(c,p,(l.x,l.y,l.z-3.2+1.0*t),t,25,(0,30,2),.4,0,26);c.data.dof.use_dof=False
    return up,D
def Ad():  # calling mom
    habitat();wd=plain((.45,.45,.44),.5);table((0,.10,0),1.3,.6,.74,wd);chair((0,.85,0),0,wd);h=make('guy');h.rig.location=(0,.78,-.42);tb=par([box(.30,.012,.21,plain((.02,.02,.022),.2,0,.6),bev=.005),pic(.28,.19,screen('call.png',[('CALLING MOM...',450,250,78,(230,240,250)),('bar',250,380,(400,16),(60,80,90)),('bar',250,380,(40,16),(90,220,140))],(16,34,48)),(0,.0065,0),(90,0,180),em=1.5)],empty((0,-.02,.86),(16,0,0)));box(.10,.09,.02,wd,(0,-.05,.75));area((0,.05,.95),(0,.6,1.15),.25,2.6,(.60,.85,1));area((-1.2,-1.0,2.1),(0,.6,1.2),.8,26,(1,.90,.80));area((1.5,.2,1.8),(0,.6,1.2),.5,10,(1,.55,.32));c=cam((0,-1.4,1.4),(0,.6,1.15),40,2,2.6);D=2.1
    def up(t):
        h.reset();sit(h);h.spine(9,0,0);tk=max(0,math.sin(t*12))*(t<1.25);h.head(4,3*math.sin(t*3),3*math.sin(t*2.1));h.look(5,0);w=kf(t,(0,0),(.25,1),(1.0,1),(1.4,0));v=math.sin(t*14)*w;h.expr({'grin':.55*w,'smile':.5},mouth_open=.10+.20*tk,eyebrows_up=.4*w,eye_closure=blink(t,1.45));hold(h,'L',(.24,.30,.78),pole=(1,.5,-.5),fingers=(-.6,-.8,0),palm=(0,0,-1));h.curl('L',18,8);hold(h,'R',V((-.24,.30,.78)).lerp(V((-.33+.04*v,.33,1.12)),w),pole=(-1,.4,-.7),fingers=V((.6,-.8,0)).lerp(V((.12+.22*v,-.06,1)),w),palm=V((0,0,-1)).lerp(V((0,-1,0)),w));h.curl('R',lr(18,5,w),6,4*w);h.apply();shotcam(c,(.30-.12*t,-1.20+.08*t,1.36),(-.03,.5,1.08),t,43,face_at(h),.7,0,27)
    return up,D
def Ae():  # the message crawls across space
    stars(1.2);S=(-.2,-1,.35);sunlight(S,5);m=mars(.62,(-.95,0,-2.25),sun=S);e=earth(.40,(.95,3.0,2.55),sun=S,seg=160);m.rotation_euler=face(-70,-5);c=farcam((0,-8,0),(0,0,0),48);a=V((-.75,-.3,-1.5));b=V((.86,2.6,2.05));N_=5;R_=[]
    for i in range(N_): o=tube([(math.cos(q),math.sin(q),0) for q in np.linspace(0,2*math.pi,49)],.03,glow((.35,1,.62),5));o.visible_shadow=False;R_.append(o)
    dt=[ball(.016,glow((.35,1,.62),2)) for _ in range(46)];hd=glare(.5,(0,0,0),(.4,1,.65),2.2,0,3);d=(b-a);D=1.85
    for i,o in enumerate(dt): o.location=a+d*(i+.5)/46;o.visible_shadow=False
    def up(t):
        u=lr(.05,.74,t/D);hd.location=a+d*u;q=d.to_track_quat('Z','Y').to_euler()
        for i,o in enumerate(R_): k=u-.05*i;o.location=a+d*max(0,k);o.rotation_euler=q;s=.16+.050*i;o.scale=[s]*3;o.hide_render=k<.01
        e.rotation_euler=face(-40-4*t,20);m.rotation_euler=face(-70-3*t,-5);spacecam(c,(0,-8.6,.1),(0,0,.1),50)
    return up,D
CAST['mom']=dict(male=0,age=58,muscle=.45,weight=.54,height=.45,skin='middleage_caucasian_female',eyes='brown',brow='eyebrow010',browc=(.9,.8,.7),lash='eyelashes03',outfit='female_casualsuit01',tex={'female_casualsuit01':'wtee.jpg'},shoes='shoes04',hair=('toigo_blunt_bob',(.42,.36,.32)),d={'eyes/*-eye-scale-incr':.4})
def Af():  # mom, waiting
    Z.kitchen();table((0,-.05,0),1.25,.75,.76,wood((.30,.17,.09),(.17,.085,.04),1,.32));h=make('mom');h.rig.location=(0,.62,-.40);ph=par([box(.076,.158,.009,plain((.02,.02,.022),.2,0,.6),bev=.004),pic(.070,.150,screen('momph.png',[('CONNECTING',300,520,64,(230,240,250)),('...',300,640,90,(230,240,250))],(18,40,56),(600,1200)),(0,0,.0048),(0,0,0),em=1.4)],empty());area((.5,1.45,1.9),(0,.3,1.1),1.1,50,(.85,.93,1));area((-1.6,-1.0,1.9),(0,.5,1.1),1.0,40,(1,.90,.78));c=cam((0,-1.4,1.3),(0,.5,1.2),30,1.5,2.2);D=1.25
    def up(t):
        h.reset();sit(h);h.spine(5,0,0);h.head(3,-7,6);h.look(-1,3);f=face_at(h);p=f+V((-.083,.075,-.052));ph.location=p;ph.rotation_euler=(rad(78),0,rad(-84));hold(h,'R',p+V((-.030,.030,-.085)),pole=(-1,.1,-1),fingers=(.10,-.10,1),palm=(.92,-.25,0));h.curl('R',26,20);hold(h,'L',(.20,.12,.80),pole=(1,.5,-.5),fingers=(-.7,-.7,0),palm=(0,0,-1));h.curl('L',18,8);h.expr({'confused':.8,'worry':.35},mouth_open=.06+.12*max(0,math.sin(t*10))*(t>.5),eye_closure=blink(t,.35));h.apply();shotcam(c,(.24-.08*t,-1.02+.05*t,1.34),(0,.45,1.06),t,42,face_at(h),.7,0,28)
    return up,D
def Ag():  # still waiting
    habitat();wd=plain((.45,.45,.44),.5);table((0,.10,0),1.3,.6,.74,wd);chair((0,.85,0),0,wd);h=make('guy');h.rig.location=(0,.78,-.42);box(.10,.09,.02,wd,(.22,-.05,.75));par([box(.30,.012,.21,plain((.02,.02,.022),.2,0,.6),bev=.005),pic(.28,.19,screen('wait.png',[('NO ANSWER YET',450,250,80,(230,240,250)),('40:00',450,420,170,(255,150,70))],(16,34,48)),(0,-.0065,0),(90,0,0),em=1.3)],empty((.22,-.02,.86),(-14,0,14)));area((-1.2,-1.0,2.1),(0,.6,1.2),.8,24,(1,.90,.80));area((1.5,.2,1.8),(0,.6,1.2),.5,12,COLD);c=cam((0,-1.4,1.4),(0,.6,1.05),40,2,2.8);D=1.7
    def up(t):
        n=kf(t,(0,.2),(.6,1),(.8,.35),(1.7,.9));h.reset();sit(h);h.spine(19,-5,0);h.head(6+9*n,-9,-3);h.look(6,0);f=face_at(h);hold(h,'R',f+V((-.090,.030,-.172)),pole=(-1,-.1,-1),fingers=(.10,.15,1),palm=(.85,.20,.3));h.curl('R',46,20);hold(h,'L',(.16,.26,.79),pole=(1,.4,-.4),fingers=(-1,-.35,0),palm=(0,0,-1));h.curl('L',16,8);h.expr({'tired':1.0},eye_closure=.55*n,mouth_open=.05);h.apply();shotcam(c,(.12-.03*t,-1.34+.05*t,1.28),(.075,.4,.98),t,44,f,.6,0,29)
    return up,D
def cover():
    q=MY+'marsmag.png'
    if not os.path.exists(q):
        im=Image.new('RGB',(900,1200),(206,92,40));d=ImageDraw.Draw(im);a=np.asarray(im).astype(float);y=np.linspace(0,1,1200)[:,None,None];a=np.array([232,150,84])*(1-y)+np.array([150,58,26])*y;im=Image.fromarray(np.repeat(a,900,1).astype('uint8'));f=os.environ.get('SHORTS',os.path.expanduser('~/shorts'))+'/films/mars/st/H_1.4.png'
        if os.path.exists(f): p=Image.open(f).convert('RGB');p=p.resize((900,1600)).crop((0,190,900,1190));im.paste(p,(0,200))
        d=ImageDraw.Draw(im);d.rectangle((0,0,900,215),fill=(24,16,14));d.text((450,108),'MARS WEEKLY',font=ImageFont.truetype(FB,98),fill=(255,206,150),anchor='mm');d.rectangle((0,950,900,1200),fill=(24,16,14));d.text((450,1020),'MOST FAMOUS',font=ImageFont.truetype(FB,98),fill='white',anchor='mm');d.text((450,1130),'PERSON ALIVE!',font=ImageFont.truetype(FB,98),fill=(255,206,150),anchor='mm');im.save(q)
    return q
def Ah():  # on the cover
    habitat();h=make('guy');h.rig.location=(0,.55,0);mg=par([box(.27,.006,.36,plain((.6,.6,.58),.5),(0,.004,0),bev=0),pic(.27,.36,cover(),(0,0,0),r=.3,em=.12)],empty());area((-1.0,-1.3,2.1),(0,.3,1.4),.9,40,(1,.92,.82));area((1.4,-.2,1.9),(0,.5,1.5),.5,12,(1,.62,.42));c=cam((0,-1.2,1.6),(0,.5,1.4),40,1.8,4.5);D=2.45
    def up(t):
        n=sm((t-.0)/.45);h.reset();h.stand();h.head(2,5*math.sin(t*1.6),2);h.look(2,0);p=V((.03,.10,lr(.95,1.27,n)));mg.location=p;mg.rotation_euler=(rad(-7),0,rad(2))
        for sd,x in(('L',1),('R',-1)): hold(h,sd,p+V((x*.172,.045,-.05)),pole=(x,.4,-.8),fingers=(-x*.55,-.62,.55),palm=(-x*.6,.45,.4));h.curl(sd,26,24)
        h.expr({'grin':.9},eyebrows_up=.5,eye_closure=blink(t,.8,1.9));h.apply();shotcam(c,(.10-.05*t,-1.20+.05*t,1.46),(.01,.4,1.285),t,45,(0,.25,1.42),.6,0,30)
    return up,D
def Ai():  # the winner, clapped by nobody
    l,g,rm=marsland((-.55,-.55,.5),3.4,seed=22,rocks=40);z=mz(0,.6);gd=plain((.75,.48,.10),.18,1);w=plain((.60,.60,.58),.45,0,.3);box(1.0,.8,.36,w,(0,.6,z+.16),bev=.03);pic(.62,.24,MO.sign('no1.png','NO. 1',(620,240),(190,60,24),(255,236,210),150),(0,.195,z+.17));tp=par([lathe([(0,0),(.055,0),(.058,.018),(.020,.035),(.013,.075),(.050,.115),(.072,.165),(.078,.215),(.073,.215),(.064,.165),(0,.125)],gd)]+[tube([(x*.072,0,.19),(x*.115,0,.185),(x*.11,0,.14),(x*.055,0,.125)],.0065,gd) for x in(-1,1)],empty());h,post=suit();area((1.8,1.8,2.6+z),(0,.6,1.6+z),.8,60,(1,.72,.48));r=np.random.default_rng(3);C_=[plain(q,.5) for q in((.75,.10,.05),(.80,.55,.08),(.08,.30,.65),(.10,.45,.18))];cf=[(box(.022,.022,.002,C_[i%4],bev=0),r.uniform(-1.1,1.1),r.uniform(-.4,1.4),r.uniform(0,3.2),r.uniform(0,6)) for i in range(110)];c=farcam((0,-3,1.4),(0,.6,1.4),44,3.4,4.5);D=2.5
    def up(t):
        n=sm(t/.4);h.rig.location=(0,.6,z+.34);h.reset();sstand(h);h.head(-3,0,6*math.sin(t*2));q,g_=h.fk('upperarm01.R');h.arm('R',g_+V((-.10,-.12,-.4)).lerp(V((-.10,-.12,.50+.02*math.sin(t*6))),n),pole=(-1,.3,-.2),fingers=(.15,-.35,1),palm=(.8,-.3,.1));h.curl('R',56,30);h.expr({'grin':1},eye_closure=blink(t,1.0));h.apply();post();q,p=h.fk('wrist.R');tp.location=V(h.rig.location)+p+V((.045,-.045,.10));tp.rotation_euler=(rad(4),rad(6),0)
        for o,x,y,zz,w_ in cf: o.location=(x+.10*math.sin(t*3+w_),y+.3,z+.05+(zz-.55*t)%3.2);o.rotation_euler=(t*4+w_,t*3+w_,w_)
        shotcam(c,(.25-.12*t,-2.7+.08*t,1.35+z),(0,.6,1.60+z),t,48,(0,.4,1.7+z),.7,0,31)
    return up,D
def Aj():  # the only one
    l,g,rm=marsland((-.65,.30,.38),3.2,seed=25,rocks=120,clear=(-.6,.6,8,10));y=9.0;z=mz(.1,y);h,post=suit();h.rig.location=(.1,y,z);h.rig.rotation_euler=(0,0,rad(-6));fp=plain((.13,.045,.02),1);[box(.11,.27,.012,fp,(.1+.10*(-1)**i+.10*math.sin(i*.5),y+.55*(i+1),mz(.1,y+.55*(i+1))+.004),(0,0,4*(-1)**i),bev=.05,seg=4) for i in range(26)];c=farcam((0,-2,2.2),(0,20,3.2),46);c.data.dof.use_dof=False;D=3.4
    def up(t): n=sm((t-.5)/.5)*(1-sm((t-2.5)/.4));w=math.sin(t*9)*n;h.reset();sstand(h);q,g_=h.fk('upperarm01.R');a=h.fk('wrist.R')[1];h.arm('R',V(a).lerp(g_+V((-.30+.06*w,-.10,.42)),n),pole=(-1,.1,-.4),fingers=V((0,-.1,-1)).lerp(V((.1+.25*w,0,1)),n),palm=V((1,.15,0)).lerp(V((0,-1,0)),n));h.curl('R',14,8);h.apply();post();shotcam(c,(.2,lr(3.6,-7.5,sm(t/3.6)),lr(1.6,3.6,sm(t/3.6))),(.1,20,lr(1.3,5.2,sm(t/3.6))),t,46,(0,9,1),.5,0,32);c.data.dof.use_dof=False
    return up,D
FN=dict(A=A,B=B,C=C,D=D_,E=E,F=F,G=G,H=H,I=I,J=J,K=K,L=L,M=M,N=N,O=O,P=P,Q=Q,R=R,S=Ss,T=T_,U=U,V=V_,W=W,X=X_,Y=Y,Z1=Z1,Aa=Aa,Ab=Ab,Ac=Ac,Ad=Ad,Ae=Ae,Af=Af,Ag=Ag,Ah=Ah,Ai=Ai,Aj=Aj)
SPEED=1.0
CUTS=[('A',0,0),('B',1.15,0),('C',2.60,0),('D',4.20,0),('E',6.02,0),('F',7.52,0),('G',9.62,0),('H',11.12,0),('I',13.22,0),('J',15.32,0),('K',18.02,0),('L',19.92,0),('M',21.86,0),('N',23.44,0),('O',25.38,0),('P',28.34,0),('Q',29.86,0),('R',31.94,0),('S',33.88,0),('T',35.72,0),('U',36.56,0),('V',37.72,0),('W',39.24,0),('X',40.42,0),('Y',42.82,0),('Z1',45.68,0),('Aa',47.80,0),('Ab',50.42,0),('Ac',52.34,0),('Ad',53.47,0),('Ae',55.52,0),('Af',57.30,0),('Ag',58.50,0),('Ah',60.16,0),('Ai',62.58,0),('Aj',65.06,0)]
