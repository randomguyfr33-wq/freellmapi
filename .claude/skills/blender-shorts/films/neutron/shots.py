# "What if you scooped up one spoonful of a neutron star?"
from land import *
from money import instances,stash,setpts
import importlib.util
from PIL import Image,ImageDraw,ImageFont
def _load(n): q=importlib.util.spec_from_file_location(n+'sets',os.path.join(os.path.dirname(os.path.abspath(__file__)),f'../{n}/shots.py'));m=importlib.util.module_from_spec(q);q.loader.exec_module(m);return m
JU=_load('jupiter');RG,SU,MO,MA=JU.RG,JU.SU,JU.MO,JU.MA;PA=_load('paper');shotcam,hold,sit,rest,livingroom,spacecam,farcam=MO.shotcam,MO.hold,MO.sit,MO.rest,MO.livingroom,MO.spacecam,RG.farcam
COLD=(.50,.66,1.0);NB=(.50,.72,1.0);FB=RG.FB;DZ=.76
def nstar(r=1,loc=(0,0,0),power=2.2,seg=192):  # glowing blue-white ball with a cracked crust; moves with SU-style sun_time
    m,t,b=newmat('ns');T=NT(t);tc=T.n('TexCoord');mp=T.n('Mapping');T.L.new(tc.outputs['Object'],mp.inputs[0]);mp.inputs['Scale'].default_value=[1/r]*3
    n=T.n('TexNoise',noise_dimensions='4D');n.name='nz';T.L.new(mp.outputs[0],n.inputs['Vector']);n.inputs['Scale'].default_value=3.2;n.inputs['Detail'].default_value=8;n.inputs['Roughness'].default_value=.6;n.inputs['Distortion'].default_value=.8
    dn=T.n('TexNoise');T.L.new(mp.outputs[0],dn.inputs[0]);dn.inputs['Scale'].default_value=5;dn.inputs['Detail'].default_value=5;va=T.n('VectorMath',operation='MULTIPLY_ADD');T.L.new(dn.outputs['Color'],va.inputs[0]);va.inputs[1].default_value=(.34,)*3;T.L.new(mp.outputs[0],va.inputs[2]);v=T.n('TexVoronoi',feature='DISTANCE_TO_EDGE');T.L.new(va.outputs[0],v.inputs['Vector']);v.inputs['Scale'].default_value=5;cr=T.ss(v.outputs['Distance'],.0,.035,1.,0.);h=T.m('ADD',n.outputs[0],T.m('MULTIPLY',cr,.20));lw=T.n('LayerWeight');lw.inputs[0].default_value=.4;h=T.m('ADD',h,T.m('MULTIPLY',lw.outputs['Facing'],.16))
    T.L.new(T.ramp(h,(.34,(.004,.025,.24)),(.52,(.012,.13,.80)),(.68,(.10,.42,1.)),(.90,(.70,.88,1.))),b.inputs['Emission Color']);b.inputs['Base Color'].default_value=(0,0,0,1);b.inputs['Specular IOR Level'].default_value=0;T.L.new(T.m('MULTIPLY',T.ss(h,.35,.95,.30,1.5),power),b.inputs['Emission Strength']);o=globe(r,m,seg);o.location=loc;return o
def nst(o,t): sun_time(o,t)
def spoonmesh(s=1,mat=None):  # soup spoon along -y (handle towards -y), bowl centred at 0, opening up; bowl about 5 cm long at s=1
    mat=mat or plain((.62,.64,.67),.18,1);n,k=40,12;v=[];f=[]
    for sh in(0,1):
        for j in range(k+1):
            q=j/k
            for i in range(n): a=2*math.pi*i/n;x=.0165*q*math.cos(a)*(1-.10*math.sin(a));y=.026*q*math.sin(a);v.append((x,y,-.0085*(1-q**2.2)-sh*.0009))
    N=(k+1)*n
    for sh in(0,1):
        for j in range(k):
            for i in range(n): q=(sh*N+j*n+i,sh*N+j*n+(i+1)%n,sh*N+(j+1)*n+(i+1)%n,sh*N+(j+1)*n+i);f.append(q if not sh else q[::-1])
    f+=[(k*n+i,k*n+(i+1)%n,N+k*n+(i+1)%n,N+k*n+i) for i in range(n)];me=bpy.data.meshes.new('sp');me.from_pydata(v,[],f);b=obj(me,mat,smooth=True);H=[];P=[(-.024,-.0002,.0030),(-.034,.0030,.0024),(-.055,.0085,.0022),(-.090,.0100,.0026),(-.125,.0070,.0042),(-.142,.0045,.0050),(-.150,.0035,.0030)]
    vv=[];ff=[];m=14
    for y,z,w in P: vv+=[(w*math.cos(a),y,z+.0010*math.sin(a)) for a in np.linspace(0,2*math.pi,m,endpoint=False)]
    for j in range(len(P)-1): ff+=[(j*m+i,j*m+(i+1)%m,(j+1)*m+(i+1)%m,(j+1)*m+i) for i in range(m)]
    ff+=[tuple(range(m))[::-1],tuple((len(P)-1)*m+i for i in range(m))];me=bpy.data.meshes.new('hd');me.from_pydata(vv,[],ff);h=obj(me,mat,smooth=True);sb=h.modifiers.new('s','SUBSURF');sb.levels=sb.render_levels=2;e=par([b,h],empty());e.scale=[s]*3;return e
def spoon(s=1,full=1,power=2.4,mat=None):  # with its glowing load: returns (empty, blob)
    e=spoonmesh(s,mat)
    if not full: return e,None
    b=nstar(.0165,(0,0,.0005),power,96);b.scale=(.86,1.32,.52);b.parent=e;return e,b
def lamp_(loc,e=1.2,c=NB,r=.02): l=bpy.data.lights.new('nl','POINT');l.energy=e;l.color=c;l.shadow_soft_size=r;return link(bpy.data.objects.new('nl',l)),setattr(bpy.context.scene.collection.objects[-1],'location',loc)
def lampat(loc,e=1.2,c=NB,r=.02): o=lamp_(loc,e,c,r)[0];o.location=loc;return o
def fieldline(L,mat,r=.010,n=40,side=0,k=1.0):  # magnetic loop: r = L sin^2
    P=[]
    for a in np.linspace(.18,math.pi-.18,n): q=L*math.sin(a)**2;P.append((q*math.sin(a)*math.cos(side),q*math.sin(a)*math.sin(side),q*math.cos(a)*k))
    o=tube(P,r,mat);o.visible_shadow=False;return o
def beams(R=9,w=.55,p=1.2,col=(.22,.50,1)):  # two light beams along z; returns (empty, set power)
    m=bpy.data.materials.new('beam');m.use_nodes=True;T=NT(m.node_tree);T.N.remove(T.N['Principled BSDF']);tc=T.n('TexCoord');z=T.n('SeparateXYZ');T.L.new(tc.outputs['Object'],z.inputs[0]);lw=T.n('LayerWeight');lw.inputs[0].default_value=.5;f=T.m('POWER',T.m('SUBTRACT',1.,lw.outputs['Facing']),2.2);d=T.m('POWER',T.m('SUBTRACT',1.,T.m('DIVIDE',T.m('ABSOLUTE',z.outputs[2]),R)),1.6,clamp=True);P=T.n('Value');P.outputs[0].default_value=p;e=T.n('Emission');e.inputs[0].default_value=(*col,1);T.L.new(T.m('MULTIPLY',T.m('MULTIPLY',f,d),P.outputs[0]),e.inputs[1]);x=T.n('AddShader');T.L.new(T.n('BsdfTransparent').outputs[0],x.inputs[0]);T.L.new(e.outputs[0],x.inputs[1]);T.L.new(x.outputs[0],T.N['Material Output'].inputs[0]);O=[]
    for s in(-1,1): o=cyl(.10 if s>0 else w,w if s>0 else .10,R,m,(0,0,s*R/2),n=48,caps=False);o.visible_shadow=o.visible_diffuse=o.visible_glossy=False;O.append(o)
    return par(O,empty()),lambda q:setattr(P.outputs[0],'default_value',q)
class Burst:  # glowing bits thrown out from one point
    def __init__(s,n,size,mat,seed=1,sub=1):
        r=np.random.default_rng(seed);d=r.normal(size=(n,3));s.d=d/np.linalg.norm(d,axis=1)[:,None];s.v=r.uniform(.35,1.,n);me=bpy.data.meshes.new('bb');bm=bmesh.new();bmesh.ops.create_icosphere(bm,subdivisions=sub,radius=1);bm.to_mesh(me);bm.free();b=obj(me,mat);stash(b);s.s=size*r.uniform(.4,1.4,n);s.o=instances(np.zeros((n,3)),np.tile([1.,0,0,0],(n,1)),b,s.s);s.o.visible_shadow=False
    def set(s,loc,R,k=1.,sq=(1,1,1)): setpts(s.o,np.array(loc)+s.d*np.array(sq)*(s.v*R)[:,None],None,s.s*k)
def A():  # a giant spoon dips into the star
    stars(1.1);o=nstar(3.0,(0,2.2,-3.35),1.5);e,b=spoon(26,1,1.9,plain((.55,.57,.60),.38,.55));c=farcam((0,-6,1),(0,0,0),40);glare(5.6,(0,3.2,-3.35),NB,.8,.52,2.6);sunlight((-.6,-1,.9),2.0,(1,.95,.9),4);lampat((0,.4,.35),500,NB,1.0);BU=Burst(160,.022,glow((.45,.72,1),9),3);D=2.8
    def up(t):
        k=t/2.4;dp=sm(t/.75);ri=sm((t-.85)/1.1);nst(o,t*.5);nst(b,t*.6);e.location=V((lr(.5,.10,dp),lr(-.7,.15,dp)-.55*ri,lr(1.55,-.33,dp)+1.55*ri));e.rotation_euler=(rad(lr(-6,38,dp)-40*ri),rad(6*math.sin(t*1.4)),rad(lr(-34,-20,ri)));b.hide_render=t<.62;q=max(0,t-.8);BU.set((0,.2,-.3+.9*q),.2+1.5*q,(t>.8)*max(0,1-q/1.5),(1,1,.8));shotcam(c,(.35-.25*t,-6.2+.25*t,1.15+.15*ri),(.02,0,.10+.25*ri),t,40,(0,0,0),.5,0,1);c.data.dof.use_dof=False
    return up,D
def star_scene(power=1.7,lines=6,tilt=(18,24,0),gl=1.0):
    stars(1.1);h=empty((0,0,0),tilt);o=nstar(1.0,(0,0,0),power);o.parent=h;c=farcam((0,-8,1),(0,0,0),40);g=glare(2.9,(0,0,0),NB,gl,.34,2.6);m=glow((.35,.62,1),1.5);F=[]
    for i in range(lines):
        for L in(1.9,2.9): q=fieldline(L,m,.008,48,i*2*math.pi/lines);q.parent=h;F.append(q)
    return c,h,o,g,F
def B():  # the star itself
    c,h,o,g,F=star_scene();b,bp=beams(9,.7,.65);b.parent=h;D=2.3
    def up(t): nst(o,t*.5);h.rotation_euler=(rad(18),rad(24),rad(100*t));spacecam(c,(.3-.2*t,-9.4+.6*t,1.0),(0,0,0),lr(42,39,t/D))
    return up,D
def table_scene(cards=1):
    PA.room();e,b=spoon(1.0,1,2.2);return e,b
def C1():  # on the kitchen table
    e,b=table_scene();l=lampat((.0,-.05,DZ+.07),1.6);e.location=(.0,-.08,DZ+.0098);e.rotation_euler=(0,0,rad(-32));c=cam((0,-.6,1.0),(0,-.08,DZ),36,.4,2.8);D=1.75
    def up(t): nst(b,t*.7);l.data.energy=1.6+.25*math.sin(t*9);a=rad(-20+13*t);shotcam(c,(.27*math.sin(a),-.08-.27*math.cos(a),DZ+.15-.02*t),(-.006,-.090,DZ+.012),t,38,(0,-.08,DZ+.005),.5,0,2);c.data.dof.aperture_fstop=5.6
    return up,D
def scr(s,sub='TONS'): return MA.screen('ns_%s.png'%s.replace(',',''),[(s,450,120,{1:210,5:190,9:140}.get(len(s),104),(255,120,50)),(sub,450,265,92,(255,190,120))],(14,9,8),(900,340))
NUM=['1','1,000','1,000,000','100,000,000','1,000,000,000']
def C2():  # the scale runs through the roof
    PA.room();w=plain((.62,.62,.61),.2,0,.8);par([box(.34,.26,.05,w,(0,0,.035),bev=.018,seg=5),box(.27,.012,.118,plain((.015,.015,.018),.12,0,1),(0,-.142,.062),(-24,0,0),bev=.006),cyl(.095,.105,.012,plain((.5,.52,.54),.25,1),(0,.02,.068))],empty((0,-.08,DZ)));N=[]
    for n in NUM: o=pic(.245,.0925,scr(n),(0,-.08-.1487,DZ+.0632),(66,0,0),em=2.0);N.append(o)
    e,b=spoon(1.0,1,2.2);l=lampat((0,-.05,DZ+.17),1.6);c=cam((0,-.6,1.0),(0,-.08,DZ),36,.5,3.2);T0=(.0,.42,.56,.70,.86);D=2.0
    def up(t):
        dn=sm(t/.36);e.location=(.005,-.055,DZ+.0745+.0098+.20*(1-dn));e.rotation_euler=(0,0,rad(-48));l.location=(0,-.06,DZ+.14+.2*(1-dn));nst(b,t*.7);i=max(j for j,q in enumerate(T0) if t>=q)
        for j,o in enumerate(N): o.hide_render=j!=i
        s=.004*math.exp(-max(0,t-.36)*3)*(t>.36);shotcam(c,(.10-.05*t+s*math.sin(t*70),-.68+.04*t,DZ+.27+s*math.sin(t*83)),(0,-.10,DZ+.078),t,56,(0,-.2,DZ+.06),.5,0,3);c.data.dof.aperture_fstop=7
    return up,D
def minimountain(r=.115,h=.16):
    m,t,b=newmat('mt');T=NT(t);g=T.n('NewGeometry');sx=T.n('SeparateXYZ');T.L.new(g.outputs['Normal'],sx.inputs[0]);tc=T.n('TexCoord');z=T.n('SeparateXYZ');T.L.new(tc.outputs['Object'],z.inputs[0]);n=T.n('TexNoise');T.L.new(tc.outputs['Object'],n.inputs[0]);n.inputs['Scale'].default_value=38;n.inputs['Detail'].default_value=8;k=T.m('ADD',T.m('MULTIPLY',z.outputs[2],5.2),T.m('ADD',T.m('MULTIPLY',sx.outputs[2],.55),T.m('MULTIPLY',n.outputs[0],.5)));T.L.new(T.mix(T.ss(k,1.02,1.12),T.mix(T.ss(T.m('ADD',z.outputs[2],T.m('MULTIPLY',n.outputs[0],.03)),.030,.050),(.035,.075,.025,1),(.13,.115,.10,1)),(.80,.84,.90,1)),b.inputs['Base Color']);b.inputs['Roughness'].default_value=.9
    q=170;x=np.linspace(-r,r,q);X,Y=np.meshgrid(x,x);d=np.hypot(X,Y)/r;rd=1-np.abs(fbm(X*26,Y*26,6,3))*1.5;Zz=h*np.clip(1-d,0,1)**1.05*(.72+.42*rd)+.012*fbm(X*70,Y*70,5,8)*np.clip(1-d,0,1);v=[tuple(p) for p in np.stack([X,Y,Zz],-1).reshape(-1,3)];K=(d<1.0);f=[(i*q+j,i*q+j+1,(i+1)*q+j+1,(i+1)*q+j) for i in range(q-1) for j in range(q-1) if K[i,j] and K[i+1,j+1] and K[i,j+1] and K[i+1,j]];me=bpy.data.meshes.new('mm');me.from_pydata(v,[],f);return obj(me,m,smooth=True)
def D_():  # a spoon against a mountain
    livingroom();wd=wood((.24,.13,.06),(.13,.065,.03),1,.35);box(1.9,.8,.06,wd,(0,.1,.80));br=plain((.62,.42,.16),.28,1);P0=V((0,.1,.83));par([cyl(.14,.15,.03,br,(0,0,.015)),cyl(.016,.013,.62,br,(0,0,.33)),ball(.028,br,(0,0,.655))],empty(P0));bm=empty(P0+V((0,0,.62)));par([box(.54,.022,.030,br,(0,0,0),bev=.008),ball(.018,br,(-.27,0,0)),ball(.018,br,(.27,0,0))],bm);pans=[]
    for s in(-1,1): pans.append(par([lathe([(0,-.40),(.10,-.397),(.150,-.378),(.158,-.372),(.150,-.374),(.10,-.391),(0,-.394)],br)]+[tube([(0,0,0),(.152*math.cos(a),.152*math.sin(a),-.374)],.0022,br) for a in(.5,2.6,4.7)],empty()))
    M=minimountain();e,b=spoon(2.5,1,1.7);l=lampat((.27,-.1,1.3),.8);area((-1.4,-1.7,2.4),(0,.1,1.2),.8,52,(1,.90,.78));area((1.5,-.9,1.9),(0,.1,1.2),.6,18,(.65,.78,1));c=cam((0,-1.6,1.3),(0,.1,1.15),40,1.6,3.2);D=2.15
    def up(t):
        w=-11*(1-sm((t-.15)/.55))+2.2*math.sin((t-.55)*6)*math.exp(-max(0,t-.55)*2.4)*(t>.55);bm.rotation_euler=(0,-rad(w),0);A_=rad(w);E_=[P0+V((0,0,.62))+V((s*.27*math.cos(A_),0,s*.27*math.sin(A_))) for s in(-1,1)]
        for p,d in zip(pans,E_): p.location=d
        M.location=E_[0]+V((0,0,-.392));e.location=E_[1]+V((.0,.055,-.392+.0245));e.rotation_euler=(0,0,rad(-14));l.location=E_[1]+V((0,-.02,-.29));nst(b,t*.7);shotcam(c,(.12-.06*t,-1.66+.06*t,1.36),(0,.1,1.16),t,47,(.1,0,1.1),.6,0,4)
    return up,D
def E():  # a giant star at the end of its life
    stars(1.0);s=sun_ball(1.9,(0,0,0),1.5,1.4);c=farcam((0,-9,0),(0,0,0),40);g=glare(4.6,(0,0,0),(1,.30,.08),1.3,.36,2.6,rays=.18);e=ball(.045,glow((1,.8,.5),6),(2.0,-1.0,-.9));e.hide_render=True;D=3.3
    def up(t): k=1+.035*math.sin(t*7)+.05*sm((t-1.8)/1.2)*math.sin(t*22);sun_time(s,t*.35);s.scale=[k]*3;s.rotation_euler=(0,0,.2*t);g.scale=[k]*3;glare_power(g,1.3+1.0*sm((t-2.2)/1.0));spacecam(c,(.3-.2*t,-9.6+.5*t,.4),(0,0,0),lr(44,40,t/D))
    return up,D
def F():  # boom
    stars(1.0);s=sun_ball(1.9,(0,0,0),1.5,1.4);c=farcam((0,-9,0),(0,0,0),42);fl=glare(7.5,(0,.6,0),(1,.50,.20),0,0,3.4,rays=.75);wf=glare(9,(0,-2,0),(1,.92,.82),0,0,1.2);sh=[glare(1.0,(0,.1*i,0),q,0,.62,1.1) for i,q in enumerate(((1,.26,.05),(.14,.38,1),(.90,.12,.35)))];B1=Burst(1100,.032,glow((1,.20,.03),2.2),2);B2=Burst(900,.030,glow((.16,.42,1),2.8),5);o=nstar(.10,(0,0,0),3,64);g=glare(1.0,(0,0,0),NB,0,.0,2.6);D=1.45
    def up(t):
        k=sm(t/.16);s.scale=[max(.001,1-.93*sm(t/.13))]*3;s.hide_render=t>.13;q=max(0,t-.10);R=5.2*(1-math.exp(-q*1.9));B1.set((0,0,0),R+.05,(q>0)*1.);B2.set((0,0,0),R*.72+.05,(q>0)*1.);glare_power(wf,14*k*math.exp(-max(0,t-.12)*22));glare_power(fl,k*(1.3+5*math.exp(-max(0,t-.14)*3)));fl.scale=[.55+.55*sm(q/1.0)]*3
        for i,h in enumerate(sh): h.scale=[max(.01,R*(1.10-.17*i))]*3;h.hide_render=True
        o.hide_render=t<.35;glare_power(g,1.6*sm((t-.35)/.4));spacecam(c,(.0,-9.2-.6*t,.3),(0,0,0),42)
    return up,D
def G():  # a whole Sun pressed into a dot
    stars(1.1);s=sun_ball(1.6,(0,0,0),1.7);c=farcam((0,-9,0),(0,0,0),36);g=glare(3.8,(0,1.0,0),(1,.40,.10),1.2,.38,2.8,rays=.12);o=nstar(.16,(0,0,0),3.0,96);g2=glare(1.3,(0,0,0),NB,0,.05,2.8);rm=glow((.45,.70,1),2.2);RR=[SU.ringline(1.0,r=.010,col=(.45,.70,1),s=2.0) for _ in range(4)];D=2.3
    for q in RR: q.rotation_euler=(rad(90),0,0)
    def up(t):
        k=sm((t-.35)/1.15);z=lr(1,.10,k);sun_time(s,t*.15);s.scale=[z]*3;s.hide_render=k>.97;g.scale=[z]*3;glare_power(g,1.2+1.4*k-2.6*(k>.97));o.hide_render=k<=.97;glare_power(g2,1.7*(k>.97)*(1+2.5*math.exp(-max(0,t-1.42)*7)))
        for i,q in enumerate(RR): u=(t*1.15+i/4)%1;q.scale=[lr(3.0,1.65*z+.1,u)]*3;q.hide_render=t<.2 or t>1.35
        spacecam(c,(0,-9.2+.4*t,.0),(0,0,0),lr(38,34,t/D))
    return up,D
def H():  # as wide as a city
    l,b=daysky(4,-70,cloud=.6,seed=8,s=.035,power=.7);m,t,bb=newmat('tw');T=NT(t);i=T.n('TexImage');i.image=bpy.data.images.load(JU.winpic(),check_existing=True);T.L.new(i.outputs[0],bb.inputs['Base Color']);bb.inputs['Roughness'].default_value=.4;T.L.new(T.mix(1.,i.outputs[0],(1,.72,.40,1),'MULTIPLY'),bb.inputs['Emission Color']);sp=T.n('SeparateColor');T.L.new(i.outputs[0],sp.inputs[0]);T.L.new(T.ss(sp.outputs[0],.6,.9,0.,1.6),bb.inputs['Emission Strength']);g=plain((.14,.15,.16),.8);r=np.random.default_rng(9);grid(-1500,1500,-200,3000,8,8,lambda X,Y:0*X,ground((.035,.037,.042),(.025,.027,.03),.05,.02))
    for x in range(-11,12):
        for y in range(0,19):
            if r.random()<.90: q=math.exp(-((x-1)/5)**2-((y-6)/5)**2);JU.tower(x*24+r.uniform(-2,2),20+y*26,r.uniform(12,17),r.uniform(12,17),r.uniform(8,20)+q*r.uniform(25,75),m,g)
    for x in range(-11,12): box(2.0,520,.05,glow((1,.55,.22),.9),(x*24+12,260,.1),bev=0)
    o=nstar(125,(0,560,212),1.5);gl=glow((0,0,0),1);c=farcam((0,-160,120),(0,300,60),50);G_=glare(330,(0,720,212),NB,.45,.30,2.6);lt=lampat((0,300,230),4.0e6,NB,60);D=2.3
    def up(t): nst(o,t*.4);z=lr(330,196,sm(t/.9));o.location=(0,560,z);G_.location=(0,720,z);shotcam(c,(18-8*t,-175+14*t,118),(0,300,lr(128,122,t/D)),t,52,None,.4,0,8);c.data.dof.use_dof=False
    return up,D
def I():  # 700 turns a second
    c,h,o,g,F=star_scene(1.6,5);b,bp=beams(9,.8,.8);bt=empty((0,0,0));bt.parent=h;b.parent=bt;b.rotation_euler=(rad(38),0,0);P=[]
    for i in range(5): q,qp=beams(9,.8,.22);q.parent=bt;q.rotation_euler=(rad(38),0,rad(-(i+1)*9));P.append(qp)
    pc=MA.screen;t1=BH_label('ns700.png','700 SPINS',1.9,.40,(0,-3.0,1.72));t2=BH_label('ns700b.png','EVERY SECOND',1.9,.27,(0,-3.0,1.40),(150,200,255));D=3.4
    def up(t):
        nst(o,t*.6);w=lr(300,2600,sm(t/1.6));a=300*t+ (w-300)*t*.5;o.rotation_euler=(0,0,rad(a));bt.rotation_euler=(0,0,rad(a));bp(.75+.2*math.sin(t*40))
        for i,q in enumerate(P): q((.36-.06*i)*sm(t/1.2))
        t1.hide_render=t<1.35;t2.hide_render=t<1.75;k=1+.25*math.exp(-max(0,t-1.35)*9);t1.scale=(k,k,k);spacecam(c,(.2-.1*t,-9.0+.3*t,.9),(0,0,-.25),lr(42,40,t/D))
    return up,D
def BH_label(f,s,w,h_,loc,col=(255,226,190),em=1.6):
    q=MY+f
    if not os.path.exists(q): im=Image.new('RGBA',(int(w*300),int(h_*300)),(0,0,0,0));ImageDraw.Draw(im).text((im.size[0]/2,im.size[1]/2),s,font=ImageFont.truetype(FB,int(h_*230)),fill=(*col,255),anchor='mm');im.save(q)
    o=pic(w,h_,q,loc,em=em);m=o.data.materials[0];t=next(n for n in m.node_tree.nodes if n.type=='TEX_IMAGE');b=m.node_tree.nodes['Principled BSDF'];m.node_tree.links.new(t.outputs['Alpha'],b.inputs['Alpha']);[m.node_tree.links.remove(l) for l in list(b.inputs['Base Color'].links)];b.inputs['Base Color'].default_value=(0,0,0,1);b.inputs['Specular IOR Level'].default_value=0;o.visible_shadow=False;return o
def J():  # the blender
    PA.room();k=plain((.05,.055,.06),.35,0,.5);st=plain((.55,.56,.58),.22,1);P0=V((0,-.10,DZ));gl,t2,b=newmat('jar');b.inputs['Base Color'].default_value=(.85,.93,.95,1);b.inputs['Roughness'].default_value=.03;lw=NT(t2);w_=lw.n('LayerWeight');w_.inputs[0].default_value=.25;lw.L.new(lw.m('ADD',.07,lw.m('MULTIPLY',w_.outputs['Facing'],.45)),b.inputs['Alpha']);B=par([lathe([(0,0),(.082,0),(.086,.010),(.080,.060),(.064,.098),(.058,.104),(0,.104)],plain((.48,.05,.04),.25,0,.8)),cyl(.013,.013,.012,st,(0,-.079,.040),(80,0,0)),lathe([(.050,.108),(.058,.112),(.078,.285),(.083,.292),(.080,.293),(.075,.285),(.055,.115)],gl),lathe([(0,.292),(.080,.292),(.080,.306),(.030,.310),(.030,.326),(0,.328)],k),tube([(.056,0,.148),(.080,0,.146),(.122,0,.160),(.128,0,.250),(.086,0,.272),(.070,0,.270)],.0075,k)],empty(P0));n,mr=72,22;th=np.linspace(0,2*np.pi,n,endpoint=False);R_=np.linspace(0,1,mr);ma,tt,bb=newmat('smo');T=NT(tt);tc=T.n('TexCoord');nn=T.n('TexNoise');T.L.new(tc.outputs['Object'],nn.inputs[0]);nn.inputs['Scale'].default_value=60;T.L.new(T.mix(T.ss(nn.outputs[0],.35,.65),(.78,.10,.10,1),(.90,.34,.24,1)),bb.inputs['Base Color']);bb.inputs['Roughness'].default_value=.18
    body=lathe([(0,.113),(.0555,.1135),(.0705,.235)],ma);f=[(j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i) for j in range(mr-1) for i in range(n)];me=bpy.data.meshes.new('vo');me.from_pydata([(0.,0.,0.)]*(n*mr),[],f);vo=obj(me,ma,smooth=True);[setattr(o,'parent',B) for o in(body,vo)];bits=[ball(.006,plain((.75,.06,.07),.3),(0,0,0),(1,.7,.8)) for _ in range(9)];c=cam((0,-.8,1.0),(0,-.1,.95),36,.6,3.2);D=1.95
    def up(t):
        a=t*40;A,Q=np.meshgrid(th,R_);X=Q*.0705*np.cos(A);Y=Q*.0705*np.sin(A);Zz=.240-.085*np.exp(-(Q/.33)**1.4)+.0045*np.sin(3*A-a*.8+6*Q)*Q+.003*np.sin(7*A+a*.5);me.vertices.foreach_set('co',np.stack([X,Y,Zz],-1).astype(np.float32).ravel());me.update()
        for i,o in enumerate(bits): q=.25+.65*((i*.37)%1);w=a*.35/(q+.2)+i*2.1;o.location=P0+V((q*.066*math.cos(w),q*.066*math.sin(w),.244-.085*math.exp(-(q/.33)**1.4)))
        s=.0012;B.location=P0+V((s*math.sin(t*170),s*math.sin(t*143),0));body.rotation_euler=(0,0,a);shotcam(c,(.20-.08*t,-.78+.04*t,DZ+.42),(0,-.1,DZ+.165),t,36,(0,-.15,DZ+.2),.8,0,10);c.data.dof.aperture_fstop=5
    return up,D
def K():  # a magnet of a star
    stars(1.0);h=empty((0,0,0),(14,-20,0));o=nstar(.85,(0,0,0),1.5);o.parent=h;c=farcam((0,-8,1),(0,0,0),42);glare(2.6,(0,0,0),(.62,.52,1),1.1,.32,2.6);M=[glow(q,s) for q,s in(((.55,.40,1),2.4),((.30,.70,1),2.2),((1,.45,.9),2.0))];F=[]
    for i in range(10):
        for j,L in enumerate((1.7,2.6,3.7)): q=fieldline(L,M[(i+j)%3],.013,52,i*2*math.pi/10);q.parent=h;F.append((q,j,i))
    D=3.4
    def up(t):
        nst(o,t*.6);h.rotation_euler=(rad(14),rad(-20),rad(34*t))
        for q,j,i in F: w=1+.05*math.sin(t*5-j*1.6+i*.7);q.scale=(w,w,1+.03*math.sin(t*6+j))
        spacecam(c,(.4-.25*t,-9.6+.5*t,.7),(0,0,0),lr(46,42,t/D))
    return up,D
def cardpic(k):  # 0 whole .. 5 blank
    q=MY+f'nscard{k}.png'
    if not os.path.exists(q):
        im=Image.new('RGB',(1012,638),(34,62,120));d=ImageDraw.Draw(im);a=np.asarray(im).astype(float);y=np.linspace(0,1,638)[:,None,None];x=np.linspace(0,1,1012)[None,:,None];a=a*(1.25-.5*y)+np.array([60,20,90])*x*.6;im=Image.fromarray(a.clip(0,255).astype('uint8'));d=ImageDraw.Draw(im);d.text((60,86),'BLIP BANK',font=ImageFont.truetype(FB,58),fill=(235,240,250),anchor='lm');d.rounded_rectangle((70,190,210,296),16,fill=(214,178,92));[d.line((70,p,210,p),fill=(150,118,50),width=4) for p in(225,261)];d.line((140,190,140,296),fill=(150,118,50),width=4);r=np.random.default_rng(3);s='0000 1234 5678 0000'
        s=''.join(ch if ch==' ' or r.random()>k/4.6 else ('?#-_'[int(r.integers(4))] if k<4 else ' ') for ch in s);d.text((66,404),s,font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf',74),fill=(238,240,246),anchor='lm')
        if k<4: d.text((66,540),'A. NYBODY',font=ImageFont.truetype(FB,46),fill=(238,240,246),anchor='lm')
        im.save(q)
    return q
def L1():  # wiped clean
    PA.room();P=[pic(.0856,.054,cardpic(i),(0,-.10,DZ+.0014),(0,0,0),r=.35) for i in range(6)];ba=box(.0856,.054,.0010,plain((.10,.14,.28),.4),(0,-.10,DZ+.0007),bev=0);ar=glow((.45,.6,1),3);W=[tube([(.052*math.cos(a)*q,-.10+.036*math.sin(a)*q,DZ+.003) for a in np.linspace(0,2*math.pi,60)],.0003,ar) for q in(1,1.3,1.7)];l=lampat((.0,-.1,DZ+.10),.6,(.55,.6,1));c=cam((0,-.4,1.0),(0,-.1,DZ),36,.3,3.2);D=1.55;e=empty()
    par(P+[ba]+W,e);mug_=0
    def up(t):
        i=min(5,int(max(0,t-.30)/.13));[setattr(o,'hide_render',j!=i) for j,o in enumerate(P)];u=max(0,t-.22);j=.0009*math.sin(t*120)*(.2<t<1.0);e.location=(j,j*.6,0);[setattr(o,'hide_render',not(.2<t<1.05)) or setattr(o,'scale',(1+.10*math.sin(t*30+k),)*2+(1,)) for k,o in enumerate(W)];l.data.energy=.3+1.8*(.2<t<1.05)*abs(math.sin(t*31));shotcam(c,(.05-.03*t,-.27+.02*t,DZ+.17),(0,-.10,DZ),t,47,(0,-.10,DZ),.4,-5,11);c.data.dof.aperture_fstop=9
    return up,D
def L2():  # from far away
    S=(-.7,-1,.4);stars(1.0);sunlight(S,4.6);e=earth(.62,(.38,0,-.62),sun=S,atm=.9,seg=192);o=nstar(.10,(-1.15,4.5,1.75),3,64);c=farcam((0,-5,0),(0,0,0),40);g=glare(.75,(-1.15,4.5,1.75),(.60,.55,1),1.6,.08,2.6);RR=[SU.ringline(1.0,r=.007,col=(.55,.50,1),s=1.7) for _ in range(6)];d=(V((.38,0,-.62))-V((-1.15,4.5,1.75)));D=2.2
    for q in RR: q.rotation_euler=d.to_track_quat('Z','Y').to_euler()
    def up(t):
        nst(o,t);e.rotation_euler=face(-95+8*t,20)
        for i,q in enumerate(RR): u=(t*.62+i/6)%1;q.location=V((-1.15,4.5,1.75))+d*u;q.scale=[.10+1.0*u]*3;q.hide_render=u>.98
        glare_power(g,1.5+.5*math.sin(t*14));spacecam(c,(.1-.06*t,-5.0+.12*t,.1),(0,0,0),lr(42,40,t/D))
    return up,D
def M1():  # it will not move
    PA.room();h=make('guy');h.rig.location=(0,.62,-.42);chair((0,.80,0));e,b=spoon(1.0,1,2.2);e.location=(.0,-.06,DZ+.0098);e.rotation_euler=(0,0,rad(180));l=lampat((0,-.09,DZ+.08),1.6);c=cam((0,-1,1.4),(0,.3,1.1),40,.6,2.6);D=2.75
    def up(t):
        k=.5+.5*math.sin(t*4.2);p=sm((t-.15)/.35);h.reset();sit(h);h.spine(14-7*k*p,0,0);w=math.sin(t*41)*.003*p;h.head(9,2*math.sin(t*3),0);h.look(8,0)
        g=V((0,.055,DZ+.028))
        hold(h,'R',g+V((-.052+w,.080,.034)),pole=(-1,.4,-.4),fingers=(.45,-.88,-.12),palm=(.35,.0,-.94));hold(h,'L',g+V((.060+w,.105,.036)),pole=(1,.4,-.4),fingers=(-.50,-.85,-.12),palm=(-.35,.0,-.94));h.curl('R',52,40);h.curl('L',52,40);nst(b,t*.7);h.expr({'angry':1.0},mouth_retraction=.7*p,mouth_parling=.8*p,eye_closure=.25+.3*k*p,nose_compression=.5*p);h.apply();f=face_at(h);shotcam(c,(.13-.05*t,-.86+.05*t,1.30),(.0,.2,1.02),t,47,f,.9,math.sin(t*9)*.4,12)
    return up,D
def M2():  # not a chance
    PA.room();h=make('guy');h.rig.location=(0,.62,-.42);chair((0,.80,0));e,b=spoon(1.0,1,2.2);e.location=(.0,-.06,DZ+.0098);e.rotation_euler=(0,0,rad(180));lampat((0,-.09,DZ+.08),1.6);c=cam((0,-1,1.4),(0,.3,1.1),36,.6,2.6);D=1.35
    def up(t):
        n=sm(t/.3);h.reset();sit(h);h.spine(4,0,0);h.head(4,0,6*math.sin(t*11)*sm((t-.2)/.2));h.look(1,0);nst(b,t*.7)
        for sd,x in(('L',1),('R',-1)): hold(h,sd,(x*.23,.16,DZ+.036),pole=(x,.5,-.5),fingers=(-x*.35,-.93,-.02),palm=(0,0,-1));h.curl(sd,14,10)
        h.expr({'sad':.5,'tired':.4,'worry':.3},mouth_open=.12*(1-n),eye_closure=blink(t,.15));h.apply();shotcam(c,(.08-.04*t,-.92+.05*t,1.32),(.0,.2,1.00),t,52,face_at(h),.7,0,13)
    return up,D
def N1():  # gravity squeezing from every side
    stars(1.0);o=nstar(1.0,(0,0,0),1.7);c=farcam((0,-8,0),(0,0,0),40);g=glare(2.6,(0,0,0),NB,1.0,.36,2.6);m=glow((1,.50,.14),3.4);A_=[]
    for i in range(10): a=i*2*math.pi/10+.31;q=par([cyl(.034,.034,.42,m,(0,0,.21),n=16),cyl(.10,0,.20,m,(0,0,-.08),(180,0,0),n=24)],empty());q.rotation_euler=(V((math.cos(a),0,math.sin(a)))).to_track_quat('Z','Y').to_euler();A_.append((q,a))
    D=2.35
    def up(t):
        k=.5+.5*math.sin(t*6.0);nst(o,t*.5);o.scale=[1-.05*k]*3;g.scale=[1-.05*k]*3
        for q,a in A_: r=1.72-.30*k;q.location=(r*math.cos(a),-.2,r*math.sin(a))
        spacecam(c,(.2-.1*t,-9.0+.3*t,.2),(0,0,0),lr(40,38,t/D))
    return up,D
def N2():  # packed shoulder to shoulder
    world((.10,.16,.30),.35);bm=ball(1,plain((.16,.34,.72),.28,0,.4));me=bpy.data.meshes.new('nb');b2=bmesh.new();bmesh.ops.create_icosphere(b2,subdivisions=3,radius=1);b2.to_mesh(me);b2.free();[setattr(p,'use_smooth',True) for p in me.polygons];q_,t_,bb=newmat('nm');bb.inputs['Base Color'].default_value=(.10,.26,.62,1);bb.inputs['Roughness'].default_value=.25;bb.inputs['Coat Weight'].default_value=.5;bb.inputs['Emission Color'].default_value=(.20,.45,1,1);bb.inputs['Emission Strength'].default_value=.22;me.materials.append(q_);bm.data=me;stash(bm);r_=.5;P=[]
    for k in range(5):
        for j in range(16):
            for i in range(-11,12): P.append((i*2*r_+(j%2)*r_+(k%2)*r_,j*1.732*r_+(k%2)*.577*r_,-k*1.633*r_))
    P=np.array(P);rn=np.random.default_rng(1);ph=rn.uniform(0,6.28,(len(P),3));io=instances(P,np.tile([1.,0,0,0],(len(P),1)),bm,np.full(len(P),r_*.99));area((-4,-3,7),(0,5,0),4,900,(1,.92,.85));area((5,8,5),(0,5,0),3,700,COLD);lampat((0,6,-1.2),500,NB,1);c=cam((0,-5,4),(0,5,0),44,8,3.2);D=2.3
    def up(t): s=1-.05*(.5+.5*math.sin(t*6));setpts(io,(P-[0,6,0])*[s,s,s]+[0,6,0]+.035*np.sin(t*38+ph),None,np.full(len(P),r_*.99*s));shotcam(c,(.8-.5*t,-3.6+.6*t,4.6-.3*t),(0,4.6,-.4),t,46,(0,3.5,0),.5,0,15)
    return up,D
def O1():  # lift a piece away
    stars(1.1);o=nstar(3.0,(0,2.4,-3.9),1.5);e,b=spoon(24,1,1.9,plain((.55,.57,.60),.38,.55));c=farcam((0,-6,1),(0,0,0),40);glare(5.6,(0,3.4,-3.9),NB,.8,.52,2.6);sunlight((-.6,-1,.9),2.0,(1,.95,.9),4);l=lampat((0,.1,1.6),420,NB,.6);g=glare(1.4,(0,0,0),(.75,.88,1),0,.0,2.2);D=2.65
    def up(t):
        k=sm(t/1.6);q=sm((t-1.0)/1.6);nst(o,t*.5);nst(b,t*(.6+5*q));w=.045*q*math.sin(t*60);e.location=V((.05+w,-.35,lr(-.55,.75,k)+w*.7));e.rotation_euler=(rad(4),rad(4*math.sin(t*2)),rad(-28));z=1+.42*q+.10*q*math.sin(t*44);b.scale=(.86*z,1.32*z,.52*z*(1+.5*q));g.location=e.location+V((0,1.6,.1));glare_power(g,2.0*q);l.location=e.location+V((0,-.2,.8));shotcam(c,(.30-.12*t,-5.6+.35*t,1.2),(.05,0,lr(.0,.62,k)),t,40,(0,0,0),.5,0,16);c.data.dof.use_dof=False
    return up,D
def O2():  # and it lets go
    stars(1.0);B1=Burst(1500,.032,glow((.10,.36,1),2.6),2,2);B2=Burst(700,.026,glow((1,.36,.06),2.8),3);c=farcam((0,-8,0),(0,0,0),44);wf=glare(9,(0,-2,0),(.88,.94,1),0,0,1.2);fl=glare(7.5,(0,.6,0),(.24,.50,1),0,0,3.2,rays=.8);D=1.2
    def up(t): R=7.5*(1-math.exp(-t*2.3))+.08;B1.set((0,0,0),R,1);B2.set((0,0,0),R*.8,1);glare_power(wf,16*math.exp(-t*24));glare_power(fl,1.5+6*math.exp(-t*3.5));fl.scale=[.6+.6*sm(t/.8)]*3;spacecam(c,(0,-8,.2),(0,0,0),lr(46,43,t/D))
    return up,D
def P1():  # seen from space
    S=(-.8,-1,.35);stars(1.0);sunlight(S,4.0);h=empty();e=earth(1.0,sun=S,atm=1.0);d=V((-.10,-1,.30)).normalized();c=farcam((0,-6,0),(0,0,0),40);fb=ball(1,glow((1,.30,.05),2.2),(0,0,0));fb.visible_shadow=False;f2=ball(1,glow((1,.72,.34),3.2),(0,0,0));G_=glare(1.,d*1.3,(1,.36,.08),0,.0,2.6);RR=[SU.ringline(1.0,r=.010,col=(1,.42,.12),s=2.0) for _ in range(3)];p=lampat(d*1.6,0,(1,.62,.30),.2);BU=Burst(420,.013,glow((1,.26,.04),3),4);D=2.0
    for q in RR: q.rotation_euler=d.to_track_quat('Z','Y').to_euler()
    def up(t):
        k=1-math.exp(-t*1.5);e.rotation_euler=face(-60+3*t,17);fb.location=d*(1-.05*k);fb.scale=[.03+.44*k]*3;f2.location=d*(1+.10*k);f2.scale=[.02+.36*k*math.exp(-t*.35)]*3;G_.scale=[.4+2.6*k]*3;glare_power(G_,.85*math.exp(-t*.3));p.data.energy=900*k
        for i,q in enumerate(RR): u=cl(t*.75-i*.16);a=u*1.9;q.location=d*math.cos(a)*1.02;q.scale=[max(.001,math.sin(a)*1.02)]*3;q.hide_render=u<=0 or u>=1
        BU.set(tuple(d*1.0),.1+2.2*k,1);s=.03*math.exp(-t*1.5);spacecam(c,(.1+s*math.sin(t*50),-6.2+.2*t,.3+s*math.sin(t*61)),(0,0,.05),40)
    return up,D
def P2():  # a second sunrise behind the hills
    l,b=daysky(8,150,cloud=.6,seed=5,s=.04,power=1.0);fn=lambda X,Y:np.maximum(0,(fbm(X*.012,Y*.012,4,7)+.1))*42*np.clip((Y-60)/90,0,1)+.16*fbm(X*.3,Y*.3,5,3);grid(-260,260,-8,420,300,300,fn,ground((.07,.10,.035),(.09,.075,.04),.4,.06));r=np.random.default_rng(3);P=np.stack([r.uniform(-7,7,40000),-3+17*r.random(40000)**1.6,np.zeros(40000)],1);blades(P,.10,grassmat(),.0035,.5,1);[tree((x,y,0),6.5,i,leaves=4000) for i,(x,y) in enumerate(((-6,15),(7,18),(-12,28)))];h=make('friend');h.rig.location=(.10,1.2,0);h.rig.rotation_euler=(0,0,rad(180));c=farcam((0,-2.6,1.4),(0,10,5),58);fb=ball(1,glow((1,.42,.10),1.9),(0,520,0));fb.visible_shadow=False;G_=glare(1.,(0,500,60),(1,.44,.12),0,.0,1.9);sl=sunlight((0,1,.30),0,(1,.66,.36),6);BU=Burst(500,2.0,glow((1,.26,.04),3),4);D=2.05
    def up(t):
        k=1-math.exp(-max(0,t-.12)*1.3);fb.location=(0,520,-40+30*k);fb.scale=[10+175*k]*3;G_.scale=[60+420*k]*3;glare_power(G_,.95*sm((t-.08)/.12));sl.data.energy=9*sm((t-.08)/.15);b.inputs[1].default_value=.04+.05*k;BU.set((0,515,0),20+300*k,(t>.15)*1.,(1,.3,1));n=sm((t-.25)/.30);h.reset();h.stand(.10);h.spine(-6*n,0,0);h.head(-4,0,-8*n);M=h.rig.rotation_euler.to_matrix();w0=V(h.rig.location)+M@h.fk('wrist.R')[1];f=face_at(h);hold(h,'R',w0.lerp(f+V((.05,.20,.07)),n),pole=(1,-.2,.1),fingers=V((0,-.1,-1)).lerp(V((-.95,.15,.25)),n),palm=V((1,0,0)).lerp(V((0,1,-.1)),n));h.curl('R',14,8);h.expr({'shock':1});h.apply();s=.03*sm((t-.6)/.3);shotcam(c,(.35-.10*t+s*math.sin(t*47),-2.3+.15*t,1.45+s*math.sin(t*59)),(.02,12,4.2),t,58,(0,1.2,1.6),.8,0,18);c.data.dof.use_dof=False
    return up,D
def group(h):
    g=empty()
    for o in(h.rig,h.helmet,h.chest): o.parent=g
    return g
def starland(power=1.3):  # standing on the star: a glowing cracked plain under a black sky
    stars(1.6,galaxy(10,34,60));m,t,b=newmat('nl');T=NT(t);tc=T.n('TexCoord');v=T.n('TexVoronoi',feature='DISTANCE_TO_EDGE');T.L.new(tc.outputs['Object'],v.inputs['Vector']);v.inputs['Scale'].default_value=.55;n=T.n('TexNoise');T.L.new(tc.outputs['Object'],n.inputs[0]);n.inputs['Scale'].default_value=1.2;n.inputs['Detail'].default_value=8;h=T.m('ADD',T.ss(v.outputs['Distance'],.0,.05,.75,0.),T.m('MULTIPLY',T.m('SUBTRACT',n.outputs[0],.32),1.1));T.L.new(T.ramp(h,(.05,(.004,.02,.14)),(.40,(.012,.12,.62)),(.85,(.12,.42,1)),(1.0,(.62,.84,1))),b.inputs['Emission Color']);T.L.new(T.ss(h,.0,1.,.20,power*1.5),b.inputs['Emission Strength']);b.inputs['Base Color'].default_value=(.02,.04,.10,1);b.inputs['Roughness'].default_value=1;b.inputs['Specular IOR Level'].default_value=0
    grid(-160,160,-10,300,240,300,lambda X,Y:.05*fbm(X*.4,Y*.4,4,2)-.0011*np.clip(Y-6,0,None)**1.6,m)
def Q1():  # coming in to land
    starland();h,post=MA.suit();g=group(h);area((2.0,-2.0,3.0),(0,.4,1.6),1.2,90,(1,.92,.82));area((0,1.5,.1),(0,.4,1.4),1.5,60,NB);c=farcam((0,-3.4,1.2),(0,.4,1.6),44,3.2,5);D=2.55
    def up(t):
        z=3.4*max(0,1-t/2.2)**1.4+.02;h.reset();h.rig.location=(0,0,0);h.rot('root',0,0,0);h.spine(4,0,0);h.head(14,0,8*math.sin(t*1.6));h.look(12,0)
        for sd,x in(('L',1),('R',-1)): q,u=h.fk('upperarm01.'+sd);h.arm(sd,u+V((x*.42,-.10,-.16+.06*math.sin(t*3+x))),pole=(x*.5,.6,-.6),fingers=(x*.6,-.4,-.2),palm=(0,-.2,-1));h.curl(sd,22,12);f=h.H['foot.'+sd];h.leg(sd,(x*.13,f.y-.03,f.z+.10*cl(z)),foot=(18*cl(z),0,x*8))
        h.expr({'worry':.7},eye_closure=blink(t,.9));h.apply();post();g.location=(0,.4,z);g.rotation_euler=(0,0,rad(12-10*t/D));shotcam(c,(.35-.15*t,-3.7+.2*t,1.0),(0,.4,1.15+.42*z),t,46,(0,.4,1.6),.6,0,19);c.data.dof.use_dof=False
    return up,D
def Q2():  # gone in less than a blink
    starland();h,post=MA.suit();g=group(h);area((2.0,-2.0,3.0),(0,.4,1.6),1.2,90,(1,.92,.82));area((0,1.5,.1),(0,.4,1.4),1.5,60,NB);c=farcam((0,-3.4,1.2),(0,.4,1.0),44,3.2,5);BU=Burst(420,.012,glow((.55,.78,1),9),6);RR=[SU.ringline(1.0,r=.012,col=(.55,.78,1),s=3.0) for _ in range(2)];fl=glare(3.0,(0,.0,.25),(.45,.68,1),0,0,1.7);wt=plain((.62,.61,.58),.5);gy=plain((.10,.105,.11),.5);PK=par([cyl(.78,.80,.014,wt,(0,0,.010),n=64),cyl(.33,.33,.006,gy,(0,.62,.020),n=48),cyl(.27,.27,.006,plain((.85,.55,.24),.15,0,1),(0,.62,.025),n=48),box(.42,.26,.006,plain((.50,.50,.48),.5),(0,.02,.020)),box(.30,.05,.006,plain((.75,.22,.04),.5),(0,-.05,.026))]+[cyl(.17,.17,.010,gy,(x,y,.010),n=32) for x,y in((-.92,.12),(.92,.12),(-.30,-.86),(.30,-.86))],empty((0,.4,.0)));PC=[o for o in PK.children];HB=[o for o in bpy.data.objects if o.type in('MESH','CURVE','CURVES') and (o.name.startswith('guy') or any(q in(h.helmet,h.chest) for q in(o.parent,)))];D=2.8
    def up(t):
        q=sm((t-1.10)/.09);u=max(0,t-1.16);h.reset();h.rig.location=(0,0,0);h.rot('root',0,0,0);MA.sstand(h);n=sm((t-.35)/.35);h.head(lr(12,-3,n),0,lr(-10,4,n));h.look(lr(8,0,n),0);h.expr({'worry':.5,'shock':.6*n},eye_closure=blink(t,.55));h.apply();post();g.location=(0,.4,.02);g.scale=(1+.75*q,1+.75*q,max(.02,1-.98*q));fz=t>=1.19;[setattr(o,'hide_render',fz) for o in HB];[setattr(o,'hide_render',not fz) for o in PC];j=1+.10*math.exp(-max(0,t-1.19)*7)*math.sin((t-1.19)*30);PK.scale=(j,j,1);BU.set((0,.35,.05),.15+2.6*(1-math.exp(-u*3)),(u>0)*max(0,1-u/1.3),(1,1,.35));glare_power(fl,3*(u>0)*math.exp(-u*9))
        for i,o in enumerate(RR): r=.2+3.2*max(0,u-.10*i);o.location=(0,.4,.05);o.scale=(r,r,1);o.hide_render=u<=.10*i or r>3.2
        s=.05*math.exp(-u*4)*(u>0);shotcam(c,(.20-.06*t+s*math.sin(t*70),-3.2+.1*t,1.15+.75*sm((t-1.15)/.5)+s*math.sin(t*83)),(0,.4,lr(1.0,.45,sm((t-1.1)/.5))),t,46,(0,.4,1.0),.6,0,20);c.data.dof.use_dof=False
    return up,D
def R1():  # phew
    MO.night(.9,.06);MO.garden();h=make('guy');c=cam((0,-1,1.6),(0,0,1.6),30,1,2.4);area((1.1,-1.0,2.2),(0,0,1.6),.8,10,MO.MOONL);area((-1.6,-.6,1.8),(0,0,1.55),.5,26,(1,.70,.42));D=2.25
    def up(t):
        h.reset();h.stand();n=sm((t-.65)/.35);w=sm((t-.15)/.4)*(1-sm((t-1.1)/.4));h.head(lr(-14,-1,n),2*n,lr(5,-2,n));h.look(lr(-8,0,n),0);h.expr({'worry':1-n,'smile':.9*n},mouth_open=.10*n*(1-sm((t-1.3)/.3)),eye_closure=blink(t,.6,1.6));p=h.fk('wrist.R')[1];f=face_at(h);h.arm('R',V(p).lerp(V((-.10,-.115,h.eyeh.z+.055)),w),pole=(-1,-.1,-.5),fingers=V((0,-.1,-1)).lerp(V((.95,.15,.20)),w),palm=V((1,0,0)).lerp(V((0,1,-.15)),w));h.curl('R',16,10);h.apply();f=face_at(h);shotcam(c,(f.x+.16,f.y-1.20+.06*t,f.z-.10),(f.x,f.y,f.z-.10),t,38,f,.7,0,21)
    return up,D
def R2():  # a very long dotted line
    S=(-.8,-.8,.5);stars(1.4,galaxy(0,12,50));sunlight(S,5);e=earth(sun=S);e.location=(-.35,0,-1.15);c=farcam((0,-6,0),(0,0,0),46);a=V((.12,.2,-.16));b_=V((1.05,60,20));m=glow((.55,.78,1),4);dt=[];o=nstar(.9,b_,3,64);g=glare(5.2,b_-V((0,1.2,0)),NB,1.6,.10,2.6);D=2.6
    for i in range(34): u=(i/34)**2.4;q=ball(.020+.16*u,m,a.lerp(b_,u));q.visible_shadow=False;dt.append((q,i/34))
    def up(t):
        e.rotation_euler=face(-95-5*t,25);nst(o,t)
        for q,u in dt: s=sm((t*.85-.10-u*.9)/.15);q.scale=[max(.001,s)]*3
        glare_power(g,1.6+.5*math.sin(t*12));spacecam(c,(.0,-5.4+.3*t,.25),(.05,0,.10),46)
    return up,D
def icecream(c):
    m,t,b=newmat('ice');T=NT(t);tc=T.n('TexCoord');n=T.n('TexNoise');T.L.new(tc.outputs['Object'],n.inputs[0]);n.inputs['Scale'].default_value=190;n.inputs['Detail'].default_value=6;T.L.new(T.mix(T.ss(n.outputs[0],.3,.7),tuple(q*.82 for q in c)+(1,),(*c,1)),b.inputs['Base Color']);b.inputs['Roughness'].default_value=.55;bp=T.n('Bump');bp.inputs['Strength'].default_value=.9;bp.inputs['Distance'].default_value=.0022;T.L.new(n.outputs[0],bp.inputs['Height']);T.L.new(bp.outputs[0],b.inputs['Normal']);return m
def S1():  # a better spoonful
    PA.room();bw=lathe([(0,0),(.030,0),(.034,.006),(.060,.034),(.074,.060),(.076,.062),(.073,.062),(.058,.038),(.030,.012),(0,.010)],plain((.16,.34,.46),.2,0,.7),(0,-.06,DZ));C_=[(.82,.62,.48),(.36,.17,.09),(.80,.36,.42)];S_=[meta([(0,0,0,.030),(.014,.006,-.010,.020),(-.015,.004,-.010,.020),(.002,-.016,-.010,.020),(.0,.014,.006,.018)]+[(.020*math.cos(a),.020*math.sin(a),-.016+.003*math.sin(a*3),.008) for a in np.linspace(0,6.0,11)],icecream(q),.0028) for q in C_]
    for o,p in zip(S_,((-.028,-.075,DZ+.062),(.030,-.070,DZ+.060),(.0,-.030,DZ+.068))): o.location=p
    e=spoonmesh(1.0);sc=meta([(0,0,.004,.0135),(.004,.008,.004,.011),(-.004,-.008,.004,.011)],icecream(C_[0]),.0022);sc.parent=e;c=cam((0,-.5,1.0),(0,-.06,DZ+.05),36,.4,2.8);D=1.75
    def up(t): k=sm(t/1.0);e.location=V((.012,-.095,lr(DZ+.092,DZ+.175,k)));e.rotation_euler=(rad(lr(-20,-4,k)),0,rad(38));shotcam(c,(.14-.05*t,-.46+.03*t,DZ+.23),(0,-.07,lr(DZ+.075,DZ+.115,k)),t,38,(0,-.09,DZ+.12),.5,0,22);c.data.dof.aperture_fstop=5.6
    return up,D
def S2():  # sweet
    SU.park(seed=6);SU.bench((0,.25,0));h=make('guy');h.rig.location=(0,.22,-.405);cn=SU.cone();c=cam((0,-1.5,1.2),(0,.2,1.1),34,1.5,2.6);D=3.1
    def up(t):
        h.reset();sit(h,.14,-.44,.41,-5);h.spine(3,0,0);n=sm((t-.9)/.35);h.head(lr(7,1,n),3*n,lr(-10,2,n));h.look(lr(6,0,n),lr(-8,1,n));rest(h,.23,-.33,.62);p=V((-.13,-.10,1.02));cn.location=p;cn.rotation_euler=(rad(10),rad(6),0);hold(h,'R',p+V((-.058,.070,.012)),pole=(-1,.35,-.8),fingers=(.55,-.80,.22),palm=(.80,.55,-.05));h.curl('R',58,30);wk=blink(t,.5);h.expr({'smile':.65+.35*n},eyebrows_up=.45*n,eye_closure=wk);h.apply();shotcam(c,(.12-.04*t,-1.42+.09*t,1.22),(-.02,.2,1.09),t,36,face_at(h),.7,0,23)
    return up,D
FN=dict(A=A,B=B,C1=C1,C2=C2,D=D_,E=E,F=F,G=G,H=H,I=I,J=J,K=K,L1=L1,L2=L2,M1=M1,M2=M2,N1=N1,N2=N2,O1=O1,O2=O2,P1=P1,P2=P2,Q1=Q1,Q2=Q2,R1=R1,R2=R2,S1=S1,S2=S2)
SPEED=1.0
CUTS=[('A',0,0),('B',2.70,0),('C1',4.84,0),('C2',6.46,0),('D',8.38,0),('E',10.31,0),('F',13.60,0),('G',14.96,0),('H',17.18,0),('I',19.41,0),('J',22.78,0),('K',24.59,0),('L1',27.90,0),('L2',29.18,0),('M1',31.34,0),('M2',33.98,0),('N1',35.25,0),('N2',37.50,0),('O1',39.83,0),('O2',42.46,0),('P1',43.54,0),('P2',45.58,0),('Q1',47.65,0),('Q2',50.14,0),('R1',52.93,0),('R2',55.10,0),('S1',57.63,0),('S2',59.26,0)]
