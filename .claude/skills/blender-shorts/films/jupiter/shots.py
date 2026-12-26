# "What if Jupiter was as close as the Moon?"
from land import *
from money import instances,stash,setpts
import importlib.util
from PIL import Image,ImageDraw,ImageFont
def _load(n): q=importlib.util.spec_from_file_location(n+'sets',os.path.join(os.path.dirname(os.path.abspath(__file__)),f'../{n}/shots.py'));m=importlib.util.module_from_spec(q);q.loader.exec_module(m);return m
RG=_load('rings');SU,MO,Z=RG.SU,RG.MO,RG.Z;MA=_load('mars');shotcam,hold,sit,rest,livingroom,spacecam,farcam=MO.shotcam,MO.hold,MO.sit,MO.rest,MO.livingroom,MO.spacecam,RG.farcam
COLD=(.50,.66,1.0);JL=(1,.88,.74);SPOT=(-49,-19);RL=3000.
def dirn(az,el): return V((math.sin(rad(az))*math.cos(rad(el)),math.cos(rad(az))*math.cos(rad(el)),math.sin(rad(el))))
def skyjup(az=0,el=16,size=21,sun=(-.3,-1,.5),power=1.15,solid=0,lon=-30,tilt=8,hz=1):  # Jupiter seen from the ground, true size for the Moon's distance (21 degrees); by day the blue air lies in front of it. returns put(az,el,lon,size)
    m=bpy.data.materials.new('skj');m.use_nodes=True;T=NT(m.node_tree);T.N.remove(T.N['Principled BSDF']);g=T.n('NewGeometry');s=T.n('CombineXYZ');d=V(sun).normalized()
    for i in range(3): s.inputs[i].default_value=d[i]
    k=T.m('POWER',T.ss(T.dot(g.outputs['Normal'],s.outputs[0]),-.06,1.02),.72);z=T.n('SeparateXYZ');T.L.new(g.outputs['Incoming'],z.inputs[0]);f=T.ss(T.m('MULTIPLY',z.outputs[2],-1.),-.005,.13,.42 if hz else 1.,1.);e=T.n('Emission');T.L.new(T.mix(1.,T.tex('jupiter.jpg'),(1.10,1.0,.88,1),'MULTIPLY') if solid else T.mix(1.,T.mix(1.,T.tex('jupiter.jpg'),T.tex('jupiter.jpg'),'MULTIPLY'),(1.62,1.38,1.12,1),'MULTIPLY'),e.inputs[0]);T.L.new(T.m('MULTIPLY',T.m('MULTIPLY',k,f),power),e.inputs[1])
    tr=T.n('BsdfTransparent');q=T.m('SUBTRACT',1.,T.m('MULTIPLY',T.m('MULTIPLY',f,T.ss(T.dot(g.outputs['Normal'],s.outputs[0]),-.05,.30)),.72)) if not solid else 0.;cc=T.n('CombineColor');[T.put(cc.inputs[i],q) for i in range(3)];T.L.new(cc.outputs[0],tr.inputs[0]);x=T.n('AddShader');T.L.new(tr.outputs[0],x.inputs[0]);T.L.new(e.outputs[0],x.inputs[1]);y=T.n('MixShader');T.L.new(g.outputs['Backfacing'],y.inputs[0]);T.L.new(x.outputs[0],y.inputs[1]);T.L.new(T.n('BsdfTransparent').outputs[0],y.inputs[2]);T.L.new(y.outputs[0],T.N['Material Output'].inputs[0])
    o=globe(1,m,160);o.visible_shadow=o.visible_diffuse=False;R0=Matrix.Rotation(rad(tilt),3,'Y')
    def put(az=az,el=el,lon=lon,size=size): u=dirn(az,el);r=RL*math.sin(rad(size/2));o.location=u*RL;o.scale=(r,r,r*.935);o.rotation_euler=(Matrix.Rotation(-rad(az),3,'Z')@R0@face(lon,0).to_matrix()).to_euler()
    put();return put
def jup(r=1,loc=(0,0,0),bright=1.0,rim=.35,seg=256):  # lit by the scene sun
    m,t,b=newmat('jup');T=NT(t);T.L.new(T.mix(1.,T.tex('jupiter.jpg'),(1.10*bright,1.0*bright,.88*bright,1),'MULTIPLY'),b.inputs['Base Color']);b.inputs['Roughness'].default_value=1;b.inputs['Specular IOR Level'].default_value=0;o=globe(r,m,seg);o.scale=(1,1,.935);o.location=loc;return o
def iomoon(r=1,loc=(0,0,0),relief=1.0):
    m,t,b=newmat('io');T=NT(t);T.L.new(T.tex('io.jpg'),b.inputs['Base Color']);b.inputs['Roughness'].default_value=1;b.inputs['Specular IOR Level'].default_value=.05;bp=T.n('Bump');bp.inputs['Strength'].default_value=1;bp.inputs['Distance'].default_value=.05*relief*r;T.L.new(T.tex('io_h.png',True),bp.inputs['Height']);T.L.new(bp.outputs[0],b.inputs['Normal']);o=globe(r,m,256);o.location=loc;return o
def lawn_night(n=45000): grid(-300,300,-10,600,40,40,lambda X,Y:0*X,ground((.05,.08,.03),(.05,.05,.025),1,.05));r=np.random.default_rng(3);P=np.stack([r.uniform(-6,6,n),-3+15*r.random(n)**1.6,np.zeros(n)],1);blades(P,.085,grassmat(),.0035,.5,1)
def A():  # it climbs over the sea
    MO.shore(30,150,cloud=.4,s=.10,power=3.6);S=Sea(-60,60,4,240,200,300,near=2.2,big=4);palm((-2.7,4.4,.05),5.5,1.1,1,170);j=skyjup(0,10,sun=dirn(150,30),power=1.0);h=make('woman');k=make('guy');h.rig.location=(.30,1.3,MO.gz(.30,1.3)-.01);k.rig.location=(-.32,1.2,MO.gz(-.32,1.2)-.01);h.rig.rotation_euler=(0,0,rad(184));k.rig.rotation_euler=(0,0,rad(176));c=farcam((0,-2.6,1.4),(0,10,5),60);D=1.4
    def up(t):
        for q,s in((h,1),(k,-1)): q.reset();q.stand(.10);q.head(-12,0,s*3);q.expr({'smile':1});q.apply()
        j(el=lr(5,15.5,sm((t+.25)/1.5)),lon=-40-14*t);S.set(t,.12);shotcam(c,(.12-.10*t,-2.6+.35*t,1.6),(0,12,4.9),t,60,(0,1.2,1.6),.6,0,1);c.data.dof.use_dof=False
    return up,D
def B():  # the Moon we know ... pops into Jupiter
    MO.night(.7,.05);MO.garden();c=farcam((0,-3,1.4),(0,8,4),46);m,d,g=MO.bigmoon(3,20,90,.95);j=skyjup(3,20,21,sun=(-.35,-1,.35),power=1.5,solid=1,hz=0);l=sunlight(d,.4,JL,4);k=sunlight((-.4,-1,.7),1.0,COLD,10);D=2.2
    def up(t): v=sm((t-.80)/.22);b=1+.10*math.sin(cl((t-1.0)/.35)*math.pi);fl=1-v;m.scale=[max(.001,fl)]*3;glare_power(g,.16*fl);j(size=max(.05,21*v*b),lon=-46-9*t);l.data.energy=.4+2.6*v;shotcam(c,(.2-.1*t,-3+.2*t,1.4),(.2,8,4.4),t,50,(0,8,3),.5,0,2);c.data.dof.use_dof=False
    return up,D
def C():  # look up
    SU.park(el=32,az=150,seed=5,trees=((-6,16),(6,18)));house((-3.2,9,0),6,8,7,lit=(0,));h=make('guy');h.rig.location=(0,-.05,0);c=farcam((0,-2,1.5),(0,0,1.4),36,1.6,3.0);D=1.7
    def up(t): n=sm((t-.12)/.38);h.reset();h.stand(.085);h.spine(-2*n,0,0);h.head(lr(2,-21,n),0,3);h.look(lr(0,-10,n),0);h.expr({'calm':1-n,'shock':.8*n,'smile':.2*n},eyebrows_up=.5*n,eye_closure=blink(t,.05,1.2));h.apply();f=face_at(h);shotcam(c,(.12,-1.52+.10*t,1.38),(-.01,-.05,1.47),t,38,f,.8,0,3)
    return up,D
def D_():  # forty Moons side by side across its face
    S=(-.45,-1,.40);stars(1.0);c=farcam((0,-8,0),(0,0,0),30);j=jup(1.0);j.rotation_euler=face(10,0);sunlight(S,4.2);M=moon(1/40.2,(0,0,0),relief=.35,bright=2.1);M.rotation_euler=face(0,0);MS=[M]+[link(bpy.data.objects.new('mm',M.data)) for _ in range(39)];D=2.1
    for o in MS: o.rotation_euler=face(0,0);o.visible_shadow=False
    def up(t):
        j.rotation_euler=face(10-8*t,0)
        for i,o in enumerate(MS): k=cl((t-.10-i*.030)/.12);q=k*(1+.5*math.sin(k*math.pi));o.scale=[max(.001,q)]*3;o.location=((-39+2*i)/40.2,-1.16,-.02);o.hide_render=k<=0
        spacecam(c,(.0,-9.2+.35*t,.0),(0,0,0),lr(25,24,t/D))
    return up,D
def plate(r=.125):
    w=plain((.70,.70,.68),.25,0,.6);bl=plain((.03,.09,.28),.25,0,.6);ring=lambda q,z,k:tube([(q*math.cos(a),q*math.sin(a),z) for a in np.linspace(0,2*math.pi,60)],k,bl)
    return par([lathe([(0,0),(.55*r,.0),(.62*r,.004),(.72*r,.011),(r,.020),(r,.024),(.72*r,.0155),(.60*r,.008),(0,.005)],w,n=96),ring(.955*r,.0222,.0026),ring(.76*r,.0165,.0009)],empty())
def E():  # through his eyes: a dinner plate at arm's length hides it exactly
    SU.park(el=34,az=150,cloud=.3,seed=7);j=skyjup(0,13,21,sun=dirn(150,34),power=1.0);h=make('guy');h.rig.location=(-.06,.34,-.27);h.rig.rotation_euler=(0,0,rad(180));p=plate(.123);c=farcam((0,0,1.6),(0,8,4.5),52,.65,5);D=2.5;u=dirn(0,13);area((.8,-1.2,2.2),(.1,.5,1.6),.8,16,(1,.95,.88))
    def up(t):
        n=sm((t-.02)/.50);q=sm((t-1.30)/.45);h.reset();h.stand(.10);E0=V((0,.06,1.62));k=E0+u*.66+V((.05,0,-.60))*(1-n)+V((.14,0,-.26))*q;w=k+V((.045,.020,-.215));hold(h,'R',w,pole=(1,-.1,-.8),fingers=(-.10,.16,.97),palm=(-.10,-.98,.12));h.curl('R',16,12,each=[4,10,11,12,13]);h.apply();p.location=k;p.rotation_euler=(-u).to_track_quat('Z','Y').to_euler();j(lon=-46-7*t);shotcam(c,E0,E0+dirn(0,9.5)*10,t,54,k,.6,0,4);c.data.dof.aperture_fstop=14
    return up,D
def F():  # storms rolling by
    S=(-.7,-1,.35);stars(1.0);j=jup(1.0);sunlight(S,4.4);c=farcam((0,-4,0),(0,0,0),30);D=2.35
    def up(t): j.rotation_euler=face(lr(-92,-58,t/D),0);spacecam(c,(-.10,-3.4+.08*t,-.05),(.05,0,-.16),lr(31,28,sm(t/D)))
    return up,D
def G():  # with your bare eyes
    SU.park(el=30,az=165,cloud=.35,seed=6);j=skyjup(5,16,21,sun=dirn(165,30),power=1.0);h=make('woman');h.rig.location=(-.17,.0,0);h.rig.rotation_euler=(0,0,rad(98));area((.9,-1.5,2.2),(-.1,.1,1.5),1.0,34,(1,.92,.82));c=farcam((0,-1.6,1.4),(0,3,2),46,1.6,6);D=1.55
    def up(t): h.reset();h.stand();h.spine(-2,0,0);h.head(-11,0,lr(-14,0,sm(t/.5)));h.look(-6,0);h.expr({'smile':.8,'shock':.25},eyebrows_up=.4,eye_closure=blink(t,.6));h.apply();j(lon=-46-8*t);shotcam(c,(.10-.06*t,-1.70,1.36),(.03,3,2.0),t,54,face_at(h),.7,0,5);c.data.dof.aperture_fstop=9
    return up,D
def H():  # one storm, wider than the whole Earth
    S=(-.55,-1,.45);stars(.6);j=jup(1.0);j.rotation_euler=face(SPOT[0],0);sunlight(S,4.4);c=farcam((0,-4,0),(0,0,0),20);e=earth(.089,sun=S,atm=.8,seg=128);D=2.2;p=V((0,-math.cos(rad(-20)),math.sin(rad(-20))*.935))
    for q in e.children: q.visible_shadow=False
    def up(t): n=sm((t-.35)/.75);j.rotation_euler=face(SPOT[0]+3-3*t,0);e.location=p+V((lr(.62,-.02,n),-.11,lr(.45,.02,n)));e.rotation_euler=face(-80+20*t,15);spacecam(c,(.06-.05*t,-3.0+.12*t,-.50),p+V((0,0,.03)),lr(27,25,t/D))
    return up,D
def I():  # a quiet evening, one enormous neighbour
    stars(.7,galaxy(150,40,50),.07);j=skyjup(3,17,21,sun=(-.75,-.75,.35),power=1.35,solid=1,hz=0);sunlight(dirn(3,24)+V((0,0,.25)),1.5,JL,14);sunlight((-.3,-1,.7),.40,COLD,18);lawn_night();[tree((x,y,0),6.5,i,leaves=5000) for i,(x,y) in enumerate(((-6,14),(6.5,15),(-10,24),(11,26)))];SU.bench((0,2.0,0),180);h=make('guy');k=make('woman');h.rig.location=(-.32,2.0,-.405);k.rig.location=(.34,2.0,-.42);c=farcam((0,-2.4,1.3),(0,8,4),62);area((-2.4,-1.6,2.4),(0,2,1),1.2,34,(1,.75,.50));D=2.4
    for q in(h,k): q.rig.rotation_euler=(0,0,rad(180))
    def up(t):
        for q,s in((h,1),(k,-1)): q.reset();sit(q,.13,-.44,.41,-5);rest(q,.22,-.32,.62);q.head(-13,s*3,s*lr(-3,14,sm((t-.9)/.5)));q.expr({'smile':1});q.apply()
        j(lon=-60-8*t);shotcam(c,(.2-.12*t,-1.5+.12*t,1.15),(0,10,4.6),t,58,(0,2,1),.5,0,6);c.data.dof.use_dof=False
    return up,D
def J():  # pull back: who is the moon now?
    S=(-.9,-.75,.35);stars(1.0);sunlight(S,4.6);e=earth(.16,sun=S,atm=.8,seg=160);J_=jup(1.76,(.85,5.2,.35));c=farcam((0,-2,0),(0,0,0),40);D=2.25
    def up(t): k=sm(t/1.7);e.rotation_euler=face(-95+10*t,18);J_.rotation_euler=face(-70-6*t,0);r=lr(.62,2.3,k);spacecam(c,(-.10*k,-r,.03+.10*k),V((0,0,0)).lerp(V((.22,3,.12)),k*.72),lr(34,52,k))
    return up,D
def K():  # three hundred Earths on the scales
    livingroom();wd=wood((.24,.13,.06),(.13,.065,.03),1,.35);box(1.9,.8,.06,wd,(0,.1,.80));br=plain((.62,.42,.16),.28,1);P0=V((0,.1,.83));par([cyl(.14,.15,.03,br,(0,0,.015)),cyl(.016,.013,.62,br,(0,0,.33)),ball(.028,br,(0,0,.655))],empty(P0));bm=empty(P0+V((0,0,.62)));par([box(.54,.022,.030,br,(0,0,0),bev=.008),ball(.018,br,(-.27,0,0)),ball(.018,br,(.27,0,0))],bm);pans=[]
    for s in(-1,1): pans.append(par([lathe([(0,-.40),(.10,-.397),(.150,-.378),(.158,-.372),(.150,-.374),(.10,-.391),(0,-.394)],br)]+[tube([(0,0,0),(.152*math.cos(a),.152*math.sin(a),-.374)],.0022,br) for a in(.5,2.6,4.7)],empty()))
    J_=jup(.105,seg=160);e=earth(.0165,sun=(-.6,-1,.6),atm=0,clouds=.6,lights=0,seg=32,tint=(3.0,2.7,2.2));g=bpy.data.objects[e['ground']];g.parent=None;stash(g);bpy.data.objects[e['cloud']].hide_render=True;r=np.random.default_rng(5);Q=[]
    for k in range(9):
        R_=.128*(1-(k/9.6)**1.4)
        for a in np.arange(-R_,R_+.001,.0345):
            for b in np.arange(-R_,R_+.001,.0345):
                x=a+(k%2)*.017;y=b+(k%2)*.017
                if math.hypot(x,y)<=R_: Q.append((x,y,.018+k*.0245))
    Q=np.array(Q);q=r.normal(size=(len(Q),4));q/=np.linalg.norm(q,axis=1)[:,None];io=instances(Q*0,q,g,np.ones(len(Q)));area((-1.4,-1.7,2.4),(0,.1,1.2),.8,52,(1,.90,.78));area((1.5,-.9,1.9),(0,.1,1.2),.6,18,(.65,.78,1));c=cam((0,-1.6,1.3),(0,.1,1.15),40,1.6,3.2);D=3.6
    n=len(Q);T0=.35+1.75*np.arange(n)/n
    def up(t):
        k=sm((t-1.2)/1.2);w=lr(13,0,k)+1.6*math.sin((t-2.1)*6)*math.exp(-max(0,t-2.1)*2.2)*(t>2.1);bm.rotation_euler=(0,-rad(w),0);A_=rad(w);ends=[P0+V((0,0,.62))+V((s*.27*math.cos(A_),0,s*.27*math.sin(A_))) for s in(-1,1)]
        for p,d in zip(pans,ends): p.location=d
        J_.location=ends[0]+V((0,0,-.394+.100));J_.rotation_euler=face(-60-10*t,0);u=np.clip((t-T0)/.28,0,1);b=np.array(ends[1])+[0,0,-.392];X=Q+b;X[:,2]+=(1-u**2)*.75;setpts(io,X,None,(u>0).astype(float));shotcam(c,(.12-.06*t,-1.72+.05*t,1.36),(0,.1,1.16),t,49,(.1,0,1.15),.6,0,7)
    return up,D
def L():  # we go round it
    S=(-.35,-1,.8);stars(1.0);J_=jup(1.0);sunlight(S,4.4);R=1.95;ln=SU.ringline(R,r=.009,col=(.55,.72,1),s=1.8);e=earth(.15,sun=S,atm=.7,seg=128);c=farcam((0,-9,5),(0,0,0),36);D=2.4
    def up(t): a=rad(-150+75*t);e.location=(R*math.cos(a),R*math.sin(a),0);e.rotation_euler=face(-60+30*t,10);J_.rotation_euler=face(-70-12*t,0);spacecam(c,(.5-.4*t,-7.6,3.9),(0,0,-.15),lr(50,48,t/D))
    return up,D
def M():  # the sea starts to move
    l,b,sand,gz=MO.shore(16,160,cloud=.7,s=.085,power=2.6,seed=5);S=Sea(-70,70,3,240,220,320,near=2.0,big=16,foam=1.5);j=skyjup(2,14,21,sun=dirn(160,16),power=.95);h=make('guy');h.rig.location=(0,.9,gz(0,.9)-.01);h.rig.rotation_euler=(0,0,rad(180));c=farcam((0,-2.6,1.4),(0,10,5),60);D=2.9
    def up(t): k=sm(t/2.7);h.rig.location=(0,.9-.35*sm((t-.9)/1.2),gz(0,.8)-.01);h.reset();h.stand(.10);h.spine(-3*k,0,0);h.head(-5-7*k,0,3*math.sin(t*2));h.expr({'shock':1});h.apply();S.set(t*1.25,.35+1.15*k,-.10+.55*k);j(lon=-46-5*t);shotcam(c,(.30-.12*t,-2.7+.2*t,1.75),(0,12,4.6),t,58,(0,1,1.5),1.2,0,8);c.data.dof.use_dof=False
    return up,D
def N():  # both seas pulled into bulges
    S=(-.6,-1,.5);stars(1.0);sunlight(S,4.4);J_=jup(1.7,(2.55,3.6,1.75));h=empty();e=earth(.55,sun=S,atm=.6,seg=192);e.parent=h;m,t,b=newmat('bulge');b.inputs['Base Color'].default_value=(.02,.16,.34,1);b.inputs['Roughness'].default_value=.12;T=NT(t);lw=T.n('LayerWeight');lw.inputs[0].default_value=.45;T.L.new(T.m('ADD',.10,T.m('MULTIPLY',lw.outputs['Facing'],.75)),b.inputs['Alpha']);b.inputs['Emission Color'].default_value=(.10,.45,.9,1);b.inputs['Emission Strength'].default_value=.10;w=globe(.565,m,192);c=farcam((0,-5,0),(0,0,0),36);D=4.0
    ax=math.atan2(.10,1)
    def up(t): k=sm((t-.25)/1.6)*(1+.05*math.sin(t*4));w.scale=(1+.62*k,1-.02*k,1-.02*k);w.rotation_euler=(0,rad(-24),rad(16));e.rotation_euler=face(-150+16*t,8);J_.rotation_euler=face(-60-5*t,0);spacecam(c,(-.05+.06*t,-5.0+.08*t,.30),(.30,0,.32),lr(47,49,t/D))
    return up,D
def winpic():
    q=MY+'jwin.png'
    if not os.path.exists(q):
        r=np.random.default_rng(2);im=Image.new('RGB',(512,1024),(44,48,54));d=ImageDraw.Draw(im)
        for i in range(8):
            for k in range(20): v=r.random();d.rectangle((i*64+9,k*51+9,i*64+55,k*51+41),fill=(255,206,130) if v<.16 else (22+int(26*v),32+int(30*v),46+int(36*v)))
        im.save(q)
    return q
def tower(x,y,w,d,h,mat,g):
    me=bpy.data.meshes.new('tw');v=[(sx*w/2,sy*d/2,z) for z in(0,h) for sx,sy in((-1,-1),(1,-1),(1,1),(-1,1))];f=[(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7),(4,5,6,7)];me.from_pydata(v,[],f);l=me.uv_layers.new();U=[]
    for i,q in enumerate(f): a=(w if i%2==0 else d)/9.;U+=[(0,0),(a,0),(a,h/34.),(0,h/34.)] if i<4 else [(.001,.001)]*4
    for i,u in enumerate(U): l.data[i].uv=u
    o=obj(me,mat);o.location=(x,y,0);return par([o,box(w+.5,d+.5,.8,g,(x,y,h+.2),bev=0),box(w*.4,d*.4,2.2,g,(x+w*.1,y,h+1.4),bev=0)],empty())
def O():  # the city goes under
    j=skyjup(5,15,21,sun=dirn(160,20),power=1.0);l,b=daysky(20,160,cloud=.6,seed=8,s=.09,power=3.2);m,t,bb=newmat('tw');T=NT(t);i=T.n('TexImage');i.image=bpy.data.images.load(winpic(),check_existing=True);T.L.new(i.outputs[0],bb.inputs['Base Color']);bb.inputs['Roughness'].default_value=.35;T.L.new(T.mix(1.,i.outputs[0],(1,.72,.40,1),'MULTIPLY'),bb.inputs['Emission Color']);sp=T.n('SeparateColor');T.L.new(i.outputs[0],sp.inputs[0]);T.L.new(T.ss(sp.outputs[0],.6,.9,0.,.8),bb.inputs['Emission Strength']);g=plain((.30,.31,.32),.7);r=np.random.default_rng(9)
    for k in range(30):
        s=1 if k%2 else -1;row=k//2;x=s*(15+r.uniform(0,3)+(row%3)*17);y=14+(row//3)*21+r.uniform(-2,2);tower(x,y,r.uniform(11,15),r.uniform(11,15),r.uniform(24,62)*(1+.12*(row%3)),m,g)
    grid(-400,400,-60,500,8,8,lambda X,Y:0*X-.2,ground((.10,.10,.10),(.07,.07,.07),.3,.02));S=Sea(-90,90,-40,240,260,320,near=1.6,big=26,col=(.012,.040,.045),foam=1.6);c=farcam((0,-40,16),(0,60,20),55);D=3.9
    def up(t): k=sm((t+.2)/3.8);S.set(t*1.3,.45+.35*k,lr(-2,16,k));j(lon=-46-5*t);shotcam(c,(1.5-1.0*t,-34+3*t,23+1.2*t),(3,60,29),t,60,(0,60,20),1.2,0,9);c.data.dof.use_dof=False
    return up,D
def P():  # solid ground tears open
    grid(-3000,3000,45.5,3000,9,9,lambda X,Y:0*X-.12,plain((.10,.085,.05),.95));[grid(x,x+2971,-60,45.6,5,5,lambda X,Y:0*X-.12,plain((.10,.085,.05),.95)) for x in(-3000,29)];l,b=daysky(24,150,cloud=.6,seed=9,s=.10,power=3.4);j=skyjup(-3,15,21,sun=dirn(150,24),power=1.0);grid(-3000,3000,-60,3000,3,3,lambda X,Y:0*X-7,plain((.10,.085,.05),.95));yy=np.linspace(-8,46,240);jag=.55*pnoise(yy*.55,yy*0,3)+.22*pnoise(yy*2.1,yy*0,5)+.08*pnoise(yy*6,yy*0,7);gm=ground((.17,.125,.075),(.12,.10,.05),1.2,.07);dk=ground((.075,.045,.028),(.05,.03,.02),2.4,.12);H=[]
    for s in(-1,1):
        nx=90;u=np.linspace(0,1,nx)**1.8*30;X=jag[:,None]+s*u[None];Y=np.repeat(yy[:,None],nx,1);Zz=.16*fbm(X*.5,Y*.5,4,2)-.10*np.exp(-u[None]/.35);v=np.stack([X,Y,Zz],-1).reshape(-1,3);F=[(i*nx+k,i*nx+k+1,(i+1)*nx+k+1,(i+1)*nx+k) for i in range(239) for k in range(nx-1)];me=bpy.data.meshes.new('gr');me.from_pydata(v.tolist(),[],F);a=obj(me,gm,smooth=True)
        dz=np.linspace(0,1,14);vv=[(jag[i]+s*(.0+.25*pnoise(np.array([yy[i]*1.7]),np.array([q*3.]),11)[0]*q),yy[i],float(Zz[i,0])-3.2*q) for i in range(240) for q in dz];F=[(i*14+k,i*14+k+1,(i+1)*14+k+1,(i+1)*14+k) for i in range(239) for k in range(13)];me=bpy.data.meshes.new('gw');me.from_pydata(vv,[],F);w=obj(me,dk,smooth=True);H.append((par([a,w],empty()),s))
    box(8,54,.05,glow((1,.17,.02),1.7),(0,19,-1.9),bev=0);r=np.random.default_rng(4);PL=[]
    for i in range(3): p=bpy.data.lights.new('lv','POINT');p.energy=420;p.color=(1,.35,.08);p.shadow_soft_size=.6;q=link(bpy.data.objects.new('lv',p));q.location=(0,2+i*5,-1.2)
    rk=[rock(r.uniform(.05,.16),(0,0,0),i,dk) for i in range(16)];K=[(r.uniform(-1.6,1.6),r.uniform(0,14)) for _ in rk];[tree((x,y,0),5.5,i,leaves=3500) for i,(x,y) in enumerate(((-6.5,15),(7,18)))];c=farcam((0,-4,2),(0,10,0),60);D=1.7
    def up(t):
        k=sm((t-.05)/.95);g=.02+.80*k
        for e,s in H: e.location=(s*g,0,-.05*k*(s>0));e.rotation_euler=(0,rad(s*1.6*k),0)
        for o,(x,y) in zip(rk,K): q=abs(math.sin(t*9+x*5+y))*.13*(t<1.3);o.location=(x+math.copysign(g+.25,x),y,.10+q)
        sh=.05*math.exp(-t*.9);shotcam(c,(.15+sh*math.sin(t*41),-3.6+.4*t,1.95+sh*math.sin(t*53)),(0,10,1.6),t,60,(0,6,0),1.6,0,10);c.data.dof.use_dof=False
    return up,D
def Q():  # how do we know?
    RG.study();h=make('doc');h.rig.location=(-.05,.25,0);J_=jup(.085,(.21,.02,1.36),seg=160);J_.rotation_euler=face(-49,0);cyl(.006,.006,.20,plain((.5,.36,.14),.3,1),(.21,.02,1.20));cyl(.06,.065,.02,plain((.5,.36,.14),.3,1),(.21,.02,1.10));box(.9,.42,.04,wood((.24,.13,.06),(.13,.065,.03),1,.35),(.45,.08,1.07));area((-1.4,-1.4,2.1),(0,.2,1.5),.8,34,(1,.88,.70));area((1.5,-.4,1.8),(0,.2,1.5),.5,14,COLD);c=cam((0,-1.4,1.6),(0,.2,1.5),36,1.5,3.2);D=2.4
    def up(t):
        n=sm((t-.25)/.3);h.reset();h.stand();h.spine(2+2*n,0,0);h.head(-1-3*n,3*n,lr(-8,4,n));h.look(-1,lr(-3,0,n));q=h.fk('upperarm01.R')[1];w=math.sin(t*6)*n;g=h.fk('wrist.R')[1];h.arm('R',V(g).lerp(V((-.15,-.34,q.z-.02+.015*w)),n),pole=(-1,.2,-.8),fingers=V((0,-.1,-1)).lerp(V((.12,-.10,1)),n),palm=V((1,0,0)).lerp(V((.75,-.55,0)),n));h.curl('R',20,12,each=[lr(20,2,n),lr(20,66,n),lr(20,70,n),lr(20,72,n)]);tk=max(0,math.sin(t*13))*.6;h.expr({'smile':.5,'calm':.4},eyebrows_up=.75*n,mouth_open=.10+.16*tk,eye_closure=blink(t,.15,1.5));h.apply();J_.rotation_euler=face(-49-25*t,0);shotcam(c,(.14-.05*t,-1.42+.10*t,1.56),(.02,.2,1.47),t,46,face_at(h),.7,0,11)
    return up,D
def R1():  # Io, skimming past the giant
    S=(-.8,-1,.30);stars(1.0);sunlight(S,4.6);J_=jup(3.0,(1.3,7.2,.5));i=iomoon(.26);c=farcam((0,-4,0),(0,0,0),40);D=2.2
    def up(t): i.location=(lr(-.62,.18,t/D),0,-.12);i.rotation_euler=face(90+10*t,-6);J_.rotation_euler=face(-75-5*t,0);spacecam(c,(0,-3.7+.12*t,.05),(.02,0,.02),lr(41,39,t/D))
    return up,D
def vent(o,lon,lat,r,h=.16,w=.13,col=(.45,.58,.85),n=0):  # umbrella-shaped volcano plume on the rim of Io
    P=[Plume((0,0,0),9,h,(w*.25,w),col,.42,.45,(0,0),n+k,.10,2.2) for k in range(1)];return P
def R2():  # up close
    S=(-.9,-.8,.35);stars(1.0);sunlight(S,4.8);i=iomoon(1.0);c=farcam((0,-5,0),(0,0,0),30);g=glare(.30,(.93,.42,.30),(.45,.62,1),.55,0,2.0);D=1.6
    def up(t): i.rotation_euler=face(lr(88,102,t/D),-14);glare_power(g,.55+.10*math.sin(t*7));spacecam(c,(-.1,-4.5+.35*t,0),(0,0,0),lr(33,30,t/D))
    return up,D
def Ss():  # squeezed again and again
    S=(-.8,-1,.35);stars(1.0);sunlight(S,4.6);J_=jup(2.0,(1.75,5.2,2.0));h=empty((0,0,0));h.rotation_euler=(0,rad(-34),0);i=iomoon(.60);i.parent=h;c=farcam((0,-5,0),(0,0,0),36);D=2.6
    def up(t): k=.5-.5*math.cos(t*2*math.pi/.95);h.scale=(1+.15*k,1-.08*k,1-.08*k);i.rotation_euler=(Matrix.Rotation(rad(34),3,'Y')@face(98+7*t,-8).to_matrix()).to_euler();J_.rotation_euler=face(-60-4*t,0);spacecam(c,(.06-.05*t,-4.4+.14*t,.10),(.03,0,.22),lr(38,37,t/D))
    return up,D
IOC=((.42,.34,.13),(.30,.17,.07))
def ioland(seed=3,vent_=(1.5,34),rocks=60,power=2.6):  # Io from the ground: sulphur plains, black sky, Jupiter filling it (20 degrees wide)
    stars(.7,galaxy(20,35,50));g=ground(*IOC,.8,.05,fine=26);cx,cy=vent_
    def fn(X,Y): d=np.hypot(X-cx,(Y-cy));cone=6.5*np.exp(-(d/9.)**1.25)-2.4*np.exp(-(d/1.7)**2);return .10*fbm(X*.5,Y*.5,5,3)+.45*fbm(X*.06,Y*.06,4,seed+1)+cone+np.maximum(0,fbm(X*.012,Y*.012,5,seed)+.04)*46*np.clip((Y-70)/70,0,1)
    grid(-60,60,-9,80,380,320,fn,g);grid(-500,500,75,640,240,200,lambda X,Y:fn(X,Y)-.35*np.clip((82-Y)/6,0,1),g);sunlight((-.75,-.45,.42),power,(1,.95,.85),1);r=np.random.default_rng(seed);rm=ground((.20,.15,.06),(.09,.06,.035),3,.04,fine=30)
    for i in range(rocks):
        y=-2+30*r.random()**1.7;x=r.uniform(-1,1)*(3+y*.42)
        if abs(x)<.8 and y<4: continue
        rock(.05*(7**(r.random()**2)),(x,y,float(fn(np.array([x]),np.array([y]))[0])+.02),i,rm)
    return fn,lambda x,y:float(fn(np.array([float(x)]),np.array([float(y)]))[0])
class Fountain:  # lava thrown up and falling back
    def __init__(s,loc,n=900,v=13,spread=.22,seed=1,g=5.0,size=.10):
        r=np.random.default_rng(seed);s.L=np.array(loc);a=r.uniform(0,6.28,n);q=spread*r.random(n)**.6*v;s.v=np.stack([q*np.cos(a),q*np.sin(a),v*r.uniform(.55,1.05,n)],1);s.T=2*s.v[:,2]/g;s.p=r.random(n);s.g=g;b=ball(1,glow((1,.16,.015),3.2));b.data=b.data;me=bpy.data.meshes.new('lb');bm_=bmesh.new();bmesh.ops.create_icosphere(bm_,subdivisions=1,radius=1);bm_.to_mesh(me);bm_.free();me.materials.append(glow((1,.16,.015),3.2));b.data=me;stash(b);s.s=size*r.uniform(.4,1.3,n);s.o=instances(np.zeros((n,3)),np.tile([1.,0,0,0],(n,1)),b,s.s);s.o.visible_shadow=False
    def set(s,t): u=((t/s.T+s.p)%1)*s.T;P=s.L+s.v*u[:,None];P[:,2]-=.5*s.g*u*u;setpts(s.o,P,None,s.s*(1-.55*u/s.T))
def Tt():  # hundreds of volcanoes
    c=farcam((0,-4,2),(0,20,5),58);fn,gz=ioland();j=skyjup(-8,24,20,sun=(-.75,-.6,.42),power=1.7,solid=1,hz=0);z=gz(1.5,34);F=Fountain((1.5,34,z+.6),1100,13.5,.20,size=.13);F2=Fountain((-19,60,gz(-19,60)),500,11,.22,2,size=.16);pl=Plume((1.5,34.5,z+3),14,15,(1.6,5.5),(.42,.36,.30),.5,.16,(.25,0),1,.10,.5);l=bpy.data.lights.new('f','POINT');l.color=(1,.36,.08);l.shadow_soft_size=1.5;lo=link(bpy.data.objects.new('f',l));lo.location=(1.5,33,z+5);m=glow((1,.15,.015),1.9);r=np.random.default_rng(6);D=2.7
    for a,n in((-1.75,14),(-1.25,12),(-2.2,10)):
        p=V((1.5+1.3*math.cos(a),34+1.3*math.sin(a),0));q=[];d=a
        for k in range(n): d+=r.normal(0,.16);p=p+V((math.cos(d),math.sin(d),0))*1.25;q.append((p.x,p.y,gz(p.x,p.y)+.02))
        tube(q,.16,m).scale=(1,1,1)
    def up(t): F.set(t+5);F2.set(t+3);pl.set(t+4);l.energy=16000+3000*math.sin(t*19)+2000*math.sin(t*31);j(lon=-60-3*t);shotcam(c,(.4-.2*t,-3.5+.5*t,2.2),(-.4,30,9.6),t,58,(0,30,5),1.0,0,12);c.data.dof.use_dof=False
    return up,D
def U1():  # someone who should not be there
    c=farcam((0,-3,1),(0,.3,1.2),40,3.2,5);fn,gz=ioland(5,(9,48),power=3.2);j=skyjup(-9,21,20,sun=(-.75,-.6,.42),power=1.7,solid=1,hz=0);h,post=MA.suit();z=gz(0,.3);area((1.8,-1.6,2.4),(0,.3,1.4),.8,40,(1,.80,.60));F=Fountain((9,48,gz(9,48)+.4),700,11,.2,3,size=.13);D=2.0
    def up(t): F.set(t+4);h.rig.location=(.05,.3,z);h.rig.rotation_euler=(0,0,rad(-8));h.reset();h.rot('root',0,0,0);MA.sstand(h);h.spine(1,0,2);h.head(lr(-10,8,sm((t-.5)/.5)),0,lr(-22,6,sm((t-.5)/.5)));h.expr({'worry':.6,'shock':.4},eye_closure=blink(t,.5));h.apply();post();j(lon=-60-3*t);shotcam(c,(.45-.12*t,-2.45+.10*t,.95+z),(-.12,.3,1.42+z),t,50,(0,.1,1.5+z),.7,0,13);c.data.dof.aperture_fstop=9
    return up,D
def dial():
    q=MY+'geig.png'
    if not os.path.exists(q):
        im=Image.new('RGB',(1000,760),(226,220,200));d=ImageDraw.Draw(im);cx,cy=500,640
        for a0,a1,cc in((205,260,(70,150,80)),(260,300,(226,176,50)),(300,335,(206,50,40))): d.arc((cx-430,cy-430,cx+430,cy+430),a0,a1,fill=cc,width=64)
        for i in range(27): a=math.radians(205+i*5);r1=360 if i%5 else 330;d.line((cx+r1*math.cos(a)*1.0,cy+r1*math.sin(a),cx+380*math.cos(a),cy+380*math.sin(a)),fill=(40,38,34),width=5)
        d.text((cx,cy-210),'RADIATION',font=ImageFont.truetype(RG.FB,56),fill=(40,38,34),anchor='mm');d.text((770,250),'DANGER',font=ImageFont.truetype(RG.FB,38),fill=(180,34,26),anchor='mm');im.save(q)
    return q
def U2():  # the needle hits the stop
    world((.5,.42,.25),.10);yb=ground((.55,.36,.05),(.48,.31,.04),6,.004,.6,fine=200);k=plain((.05,.05,.055),.45);box(.30,.12,.34,yb,(0,.07,1.40),bev=.02,seg=4);box(.262,.012,.204,k,(0,.008,1.455),bev=.008);pic(.245,.186,dial(),(0,.0005,1.455),em=.18);[cyl(.016,.017,.022,k,(x,-.002,1.285),(90,0,0)) for x in(-.07,.07)];rl=cyl(.010,.010,.010,glow((1,.05,.02),1),(0,.004,1.285),(90,0,0));R_=rl.data.materials[0];pv=V((0,-.004,1.455-.093+.0294));nd=empty(pv);par([box(.0028,.002,.108,plain((.62,.04,.03),.4),(0,0,.052),bev=0),cyl(.007,.007,.006,k,(0,-.001,0),(90,0,0))],nd);tube([(-.10,.07,1.57),(-.10,.07,1.63),(.10,.07,1.63),(.10,.07,1.57)],.012,k);area((-.6,-.9,1.9),(0,0,1.45),.4,9,(1,.90,.74));area((.7,-.6,1.5),(0,0,1.45),.3,4,COLD);pr=ground(*IOC,3,.05);pic(6,6,winpic(),(0,-60,0));wl=pr;box(6,.1,4,wl,(0,3.0,1.2),bev=0);c=cam((0,-.6,1.45),(0,0,1.45),30,.6,4);D=1.55
    def up(t): a=lr(-62,56,sm((t+.05)/.55))+3.0*math.sin(t*47)*sm((t-.35)/.2);nd.rotation_euler=(0,rad(a),0);b=1 if math.sin(t*26)>0 else .1;R_.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=9*b;q=.0025*sm((t-.4)/.2);shotcam(c,(.03-.02*t+q*math.sin(t*61),-.66+.08*t,1.47+q*math.sin(t*73)),(0,0,1.432),t,36,(0,0,1.45),.5,0,14)
    return up,D
def V1():  # the real one: a bright dot
    stars(1.1,galaxy(150,40,50),.05);lawn_night();sunlight((.4,-1,.8),.55,COLD,18);[tree((x,y,0),6.5,i,leaves=5000) for i,(x,y) in enumerate(((-6,14),(6,16)))];RG.telescope((.40,.9,0),24,0);h=make('woman');h.rig.location=(-.20,.75,0);h.rig.rotation_euler=(0,0,rad(176));area((-2.2,-1.4,2.2),(0,.7,1.2),1.0,30,(1,.74,.48));c=farcam((0,-2.4,1.3),(0,8,4),54);d=dirn(2,24);b=ball(3000*.0017,glow((1,.90,.72),30),d*2900);g=glare(80,d*2850,(1,.88,.68),1.2,0,3.2);D=2.45
    def up(t):
        n=sm((t-.3)/.5);h.reset();h.stand(.09);h.spine(-2,0,0);h.head(-13,0,2);h.expr({'smile':1});q=h.fk('wrist.R')[1];hold(h,'R',(V(h.rig.location)+Matrix.Rotation(rad(176),3,'Z')@q).lerp(V((.12,1.22,1.80)),n),pole=(-1,.2,-.6),fingers=V((0,-.1,-1)).lerp(V((-.28,-.42,.86)),n),palm=V((1,0,0)).lerp(V((.5,-.8,-.2)),n));h.curl('R',20,12,each=[lr(20,40,n),lr(20,2,n),lr(20,66,n),lr(20,70,n),lr(20,72,n)]);h.apply();glare_power(g,1.2+.25*math.sin(t*8));shotcam(c,(.20-.08*t,-1.75+.10*t,1.35),(.10,10,4.4),t,54,(0,.8,1.5),.5,0,15);c.data.dof.use_dof=False
    return up,D
def V2():  # and far, far away
    S=(-.6,-1,.4);stars(1.1);sunlight(S,4.6);J_=jup(1.0);e=earth(.5,sun=S,atm=.8,seg=192);c=farcam((0,-4,0),(0,0,0),36);g=glare(.30,(0,0,0),(1,.86,.66),.0,0,3);D=2.4
    def up(t): k=sm(t/1.9);z=lr(3.2,130,k**2.2);J_.location=(0,z,.0+z*.045*k);J_.rotation_euler=face(-60-5*t,0);g.location=J_.location;q=sm((k-.55)/.45);g.scale=[1+7*q]*3;glare_power(g,1.0*q);e.location=(lr(-2.6,-.42,sm((t-.55)/1.2)),lr(-1.2,.2,sm((t-.55)/1.2)),-.42);e.rotation_euler=face(-90+12*t,12);spacecam(c,(0,-3.4,0),(0,0,.03),40)
    return up,D
def W():  # good old Moon
    MO.night(.8,.06);MO.garden();area((1.8,-2.6,2.6),(0,0,1.2),1.2,7,MO.MOONL);c=cam((.6,-2.6,1.3),(0,5,2.4),46,2.4,4.0);m,d,g=MO.bigmoon(4,16,90,4.2);s=sunlight(d,1.5,MO.MOONL,1.5);h=make('guy');k=make('woman');h.rig.location=(-.30,0,0);k.rig.location=(.28,.05,0);h.rig.rotation_euler=(0,0,rad(178));k.rig.rotation_euler=(0,0,rad(184));area((-3.0,.4,1.9),(0,0,1.3),.8,30,(1,.60,.28));D=3.1
    def up(t):
        for q,s in((h,1),(k,-1)): q.reset();q.stand(.085);q.spine(-2,0,0);q.head(-9,2*s,s*lr(-2,12 if s<0 else 4,sm((t-1.5)/.5)));q.expr({'smile':1})
        n=sm((t-.4)/.45);w=math.sin(t*9)*n;q=h.fk('wrist.R')[1];h.arm('R',V(q).lerp(V((-.40+.05*w,-.12,h.hgt*1.02)),n),pole=(-1,.1,-.6),fingers=V((0,-.1,-1)).lerp(V((.10+.28*w,-.02,1)),n),palm=V((1,.15,0)).lerp(V((0,-1,0)),n));h.curl('R',lr(17,5,n),lr(10,4,n),5*n);h.apply();k.apply();shotcam(c,(.30-.06*t,-3.3+.10*t,1.42),(-.02,5,2.28),t,46,(0,0,1.5),.6,0,16)
    return up,D
def X_():  # right where it is
    S=(-.95,-.55,.30);stars(1.15);sunlight(S,4.8);m=moon(.60,(-.24,0,-.58),relief=1.0,bright=1.1);e=earth(.95,(.85,6.0,1.55),sun=S,atm=1.0);c=farcam((0,-4,0),(0,0,0),36);D=4.6
    def up(t): m.rotation_euler=face(8-3*t,4);e.rotation_euler=face(-70+6*t,14);spacecam(c,(.10-.05*t,-4.3+.16*t,.0),(.02,0,.02),lr(39,37,t/D))
    return up,D
FN=dict(A=A,B=B,C=C,D=D_,E=E,F=F,G=G,H=H,I=I,J=J,K=K,L=L,M=M,N=N,O=O,P=P,Q=Q,R1=R1,R2=R2,S=Ss,T=Tt,U1=U1,U2=U2,V1=V1,V2=V2,W=W,X=X_)
SPEED=1.0
CUTS=[('A',0,0),('B',1.26,0),('C',3.36,0),('D',4.88,0),('E',6.94,0),('F',9.34,0),('G',11.66,0),('H',13.10,0),('I',15.26,0),('J',17.42,0),('K',19.60,0),('L',23.02,0),('M',25.36,0),('N',28.14,0),('O',31.98,0),('P',35.82,0),('Q',37.35,0),('R1',39.66,0),('R2',41.74,0),('S',43.10,0),('T',45.58,0),('U1',48.20,0),('U2',50.10,0),('V1',51.62,0),('V2',53.96,0),('W',56.15,0),('X',59.18,0)]
