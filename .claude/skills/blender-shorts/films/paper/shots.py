# What if you folded a piece of paper forty-two times?
from sets import *
from money import *
from town import *
from shop import *
import space as SP_, land as LD, nature as N_
@once
def leaves():  # the side of a pile of paper: fine horizontal lines at every scale
    m,t,b=newmat('leaves');N=t.nodes;L=t.links;tc=N.new('ShaderNodeTexCoord');sp=N.new('ShaderNodeSeparateXYZ');L.new(tc.outputs['Object'],sp.inputs[0]);k=None
    for sc,w in((1,.40),(4.3,.34),(17,.26)):
        mu=N.new('ShaderNodeMath');mu.operation='MULTIPLY';mu.inputs[1].default_value=sc;mu.name='sc%g'%sc;mu['k']=sc;L.new(sp.outputs[2],mu.inputs[0]);n=N.new('ShaderNodeTexNoise');n.noise_dimensions='1D';n.inputs['Detail'].default_value=2;n.inputs['Roughness'].default_value=.8;n.inputs['Scale'].default_value=1;L.new(mu.outputs[0],n.inputs['W']);q=N.new('ShaderNodeMath');q.operation='MULTIPLY';q.inputs[1].default_value=w;L.new(n.outputs[0],q.inputs[0])
        if k is None: k=q
        else: a=N.new('ShaderNodeMath');L.new(k.outputs[0],a.inputs[0]);L.new(q.outputs[0],a.inputs[1]);k=a
    r=N.new('ShaderNodeValToRGB');E=r.color_ramp.elements;E[0].position=.36;E[0].color=(.34,.32,.28,1);E[1].position=.60;E[1].color=(.84,.82,.77,1);L.new(k.outputs[0],r.inputs[0]);L.new(r.outputs[0],b.inputs['Base Color']);b.inputs['Roughness'].default_value=.85;return m
def lines(period):  # sheets per metre look: period = height of the thinnest visible band
    for n in leaves().node_tree.nodes:
        if n.name.startswith('sc'): n.inputs[1].default_value=n['k']/(period*8)
def ream(w,d,h,loc,rz=0,top=None,wob=.0,seg=1):  # a block of stacked paper, z from 0
    me=bpy.data.meshes.new('ream');v=[];F=[];n=max(1,seg);rn=np.random.default_rng(3)
    for i in range(n+1):
        z=h*i/n;ox,oy=(wob*math.sin(i*1.7),wob*math.cos(i*2.3)) if wob else (0,0);v+=[(x*w/2+ox,y*d/2+oy,z) for x,y in((-1,-1),(1,-1),(1,1),(-1,1))]
    F=[(i*4+j,i*4+(j+1)%4,(i+1)*4+(j+1)%4,(i+1)*4+j) for i in range(n) for j in range(4)]+[(n*4,n*4+1,n*4+2,n*4+3)];me.from_pydata(v,[],F);o=obj(me,leaves(),loc,(0,0,rz));me.materials.append(top or white());me.polygons[len(F)-1].material_index=1;return o
def white(): return paint((.80,.79,.75),.85,.10,400)
class Fold:  # a sheet that keeps folding in half: pose(n,p) = n folds done, the next one p done (0..1)
    def __init__(s,w,h,th,loc=(0,0,0),rz=0,first='w'):
        s.w,s.h,s.th=w,h,th;s.e=empty(loc,(0,0,rz));s.a=box(1,1,1,white(),bev=0);s.b=box(1,1,1,white(),bev=0);s.hg=empty();s.b.parent=s.hg;par([s.a,s.hg],s.e);[q.data.materials.append(leaves()) for q in(s.a,s.b)];s.first=first
        for q in(s.a,s.b):
            for f in q.data.polygons: f.material_index=0 if abs(f.normal.z)>.5 else 1
    def size(s,n): i=(n+1)//2 if s.first=='w' else n//2;j=n-i;return s.w/2**i,s.h/2**j,s.th*2**n
    def pose(s,n,p=0):
        W,H,T=s.size(n);k=(n%2==0)==(s.first=='w');vis=p>1e-4
        if not vis: s.a.scale=(W,H,T);s.a.location=(0,0,T/2);s.b.hide_render=True;return W,H,T
        s.b.hide_render=False;c=.0
        if k: s.a.scale=(W/2,H,T);s.b.scale=(W/2,H,T);s.a.location=(-W/4*(1-p),0,T/2);s.hg.location=(W/4+(-W/4)*(1-p)*0-W/4*(1-p)+0,0,T);s.hg.location=(s.a.location.x+W/4,0,T);s.b.location=(W/4,0,-T/2);s.hg.rotation_euler=(0,-math.pi*p,0)
        else: s.a.scale=(W,H/2,T);s.b.scale=(W,H/2,T);s.a.location=(0,-H/4*(1-p),T/2);s.hg.location=(0,s.a.location.y+H/4,T);s.b.location=(0,H/4,-T/2);s.hg.rotation_euler=(math.pi*p,0,0)
        return W,H,T
    def run(s,t,T0,d=.30):  # T0 = start times of the folds
        n=0;p=0
        for q in T0:
            if t>=q+d: n+=1
            elif t>=q: p=sm((t-q)/d);break
        return s.pose(n,p)
def room(): kitchen();box(5.2,5,.05,paint((.55,.55,.50)),(0,-.6,2.72),bev=0);table((0,-.05,0),1.35,.85,.76,wood((.30,.17,.09),(.17,.085,.04),1,.32));area((-1.4,-1.2,2.0),(0,.2,1.0),.9,44,(1,.90,.78));area((1.7,-.9,1.4),(0,.5,1.0),1.4,10,(.8,.9,1));area((.5,1.45,1.9),(0,.3,1.1),1.1,52,(.85,.93,1))
DZ=.76
def folds_card(txt,loc,rz=0,s=.13,sub='FOLDS'):  # little easel card with the count
    f=sign('f_'+txt+sub.lower(),((txt,300),(sub,120,(150,40,32))),512,512,(238,234,224),(32,34,40));e=empty(loc,(0,0,rz));par([box(s+.008,.007,s+.008,plain((.05,.055,.06),.5),(0,.003,s/2),(-10,0,0),bev=.002),pic(s,s,f,(0,-.0022,s/2),(80,0,0))],e);return e
class Counter:  # card whose number jumps
    def __init__(s,vals,loc,rz=0,sz=.13,sub='FOLD'): s.C=[folds_card(str(v),loc,rz,sz,sub+'S'*(v!=1)) for v in vals];s.v=vals;s.z=loc[2]
    def show(s,i,d=9): 
        for j,c in enumerate(s.C): hid(c,j!=i)
        c=s.C[i];k=1+.18*math.exp(-d*10);c.scale=(k,k,k)
# ---- the question
def A1():
    room();h=make('guy');h.rig.location=(0,.64,-.42);chair((0,.80,0));F=Fold(.297,.21,.0012,(0,.02,DZ),0);c=cam((0,-1,1.4),(0,.3,1.1),40,.6,2.8);D=1.75
    def up(t):
        p=sm((t-.25)/.75);F.pose(0,p);h.reset();sit(h);h.spine(15,0,0);h.head(12-6*sm((t-1.1)/.3),0,-3);h.look(8-8*sm((t-1.1)/.25),0);a=math.pi*p;q=V((-.075*(1-p)+.0,.02,DZ));x=F.a.location.x+.075;tip=V((x+.140*math.cos(a),.0,DZ+.004+.140*math.sin(a)))
        r=sm((t-1.0)/.3);hold(h,'L',tip.lerp(V((.08,-.0,DZ+.01)),r)+V((.075,.10,.045)),pole=(1,.4,-.4),fingers=(-.62,-.70,-.30),palm=(-.3,.1,-1));h.curl('L',16,14);hold(h,'R',V((-.20,.13,DZ+.045)),pole=(-1,.4,-.5),fingers=(.70,-.70,-.12),palm=(0,0,-1));h.curl('R',12,10);h.expr({'calm':1,'smile':.5*r},eyebrows_up=.4*r,eye_closure=blink(t,1.0));h.apply();u=t/D;shotcam(c,(lr(-.10,.03,u),lr(-.86,-.76,u),lr(1.38,1.34,u)),(0,.18,lr(1.02,1.05,u)),t,47,V((0,0,DZ)).lerp(face_at(h),sm((t-1.0)/.3)),.7,lr(-2,1,u),71)
    return up,D
def A2():  # it just keeps going
    room();lines(.0011);F=Fold(.36,.27,.0009,(0,.0,DZ),14);G=ream(.045,.0338,1,(0,0,DZ),14,None,0);C=Counter([1,2,3,4,5,6,10,20,30,42],(.120,.03,DZ),-14,.095);S=[.05,.24,.42,.58,.73,.87];X=[1.10,1.32,1.52,1.75];c=cam((0,-1,1.4),(0,.3,1.1),40,.6,3.4);D=3.25;area((-.6,-.7,1.6),(0,0,.85),.3,8,(1,.9,.76))
    def up(t):
        w,h,T=F.run(t,S,.15);g=t>1.08;[setattr(q,'hide_render',bool(g or q.hide_render)) for q in(F.a,F.b)];G.hide_render=not g;k=sm((t-1.08)/2.0);H=.0576+3.8*max(0,(t-1.08)/2.1)**2.6;G.scale=(1,1,H);
        if g: G.location.z=DZ
        else: F.a.hide_render=False
        n=[q+.15 for q in S]+X[:1]+X[1:];i=max([0]+[j for j,q in enumerate(n) if t>=q]);C.show(i,t-n[i] if t>n[0] else 9);u=t/D;r=sm((t-1.0)/1.9);shotcam(c,(lr(-.05,.02,r),lr(-.62,-1.45,r),lr(1.22,1.05,r)),(.035,0,lr(.80,1.62,r)),t,lr(40,52,r),(0,0,lr(.80,1.4,r)),.5+1.5*r,lr(-3,1,u),72)
    return up,D
def tower3(R,H,loc,per): lines(per);return ream(R,R*.8,H,loc,20,None,0)
def A3():  # Earth ... Moon
    s=V((-.75,-.55,.30)).normalized();SP_.stars(1.1,SP_.galaxy(-25,35,55));e=SP_.earth(1,(0,0,0),s);e.rotation_euler=SP_.face(-40,28);SP_.moon(.27,(0,0,4.1)).rotation_euler=(rad(-60),0,0);SP_.sunlight(s,4.8);lines(.05);G=ream(.085,.07,1,(0,-.05,.985),20);c=cam((0,-1,1.4),(0,.3,1.1),40,3,22);D=2.5
    def up(t): k=sm((t-.1)/1.5);G.scale=(1,1,.02+2.86*k);u=t/D;shotcam(c,(lr(1.2,-.4,u),lr(-5.6,-8.2,sm(u)),lr(1.0,2.4,u)),(0,0,lr(.9,2.15,sm(u*1.2))),t,lr(40,44,u),None,0,lr(-8,0,u),73)
    return up,D
# ---- how it works
def B1():  # no, really
    room();h=make('friend');h.rig.location=(-.02,.64,-.42);chair((0,.80,0));g=make('guy');g.rig.location=(-.33,-.60,-.42);g.rig.rotation_euler=(0,0,rad(170));c=cam((0,-1,1.4),(0,.3,1.1),40,.6,2.2);D=1.0
    def up(t):
        h.reset();sit(h);k=sm((t-.05)/.2);h.spine(8+4*k,0,0);h.head(2+6*math.sin(t*13)*max(0,1-t*1.2),0,-9);h.look(0,-4);[ (hold(h,sd,V((-.02+s*.18,.20,DZ+.06)).lerp(V((-.02+s*.17,.10,DZ+.24)),k),pole=(s,.4,-.6),fingers=(s*.2,-.9,.3),palm=(-s*.2,-.1,1)),h.curl(sd,14,6,4)) for sd,s in(('L',1),('R',-1))];h.expr({'smile':.6},eyebrows_up=1.0*k,eye_opened_up=.4*k,mouth_open=.14*talk(t),eye_closure=blink(t,.6));h.apply();g.reset();sit(g);g.spine(4,0,0);g.apply();u=t/D;f=face_at(h);shotcam(c,(lr(.06,.0,u),lr(-.88,-.80,u),1.32),(f.x+.01,f.y,f.z-.15),t,43,f,.8,lr(1,-1,u),74)
    return up,D
def talk(t,a=0,b=9,f=12): return max(0,math.sin(t*f))*(a<t<b)
def B2():  # one, two, four, eight sheets
    world((.45,.52,.62),.2);box(3,2,.05,wood((.24,.12,.055),(.12,.055,.025),1,.30),(0,0,-.025));lines(.0026);F=Fold(.30,.22,.0022,(-.01,0,0),-24);C=Counter([1,2,4,8,16],(.088,.125,0),-14,.085,'LAYER');area((-.4,-.5,.6),(0,0,0),.22,4.2,(1,.90,.74));area((.5,.25,.35),(0,0,0),.2,3.0,(.62,.80,1));c=cam((0,-1,1.4),(0,.3,1.1),40,.4,4.5);D=2.35;S=[.20,.62,1.02,1.40]
    def up(t): w,h,T=F.run(t,S,.24);n=[q+.22 for q in S];i=sum(t>=q for q in n);C.show(i,t-n[i-1] if i else 9);u=t/D;k=sm(t/1.9);shotcam(c,(lr(-.05,.02,k),lr(-.66,-.40,k),lr(.33,.165,k)),(.026,0,lr(.020,.030,k)),t,lr(40,38,k),V((0,-.05,.01)),.2,lr(-3,2,u),75)
    return up,D
class SheetCounter(Counter): pass
def C1():  # seven folds: a small notebook
    desk();lines(.0008);G=ream(.105,.074,.0128,(-.062,-.02,0),12);nb=empty((.068,-.01,0),(0,0,-9));cv=plain((.05,.16,.22),.55);par([box(.100,.140,.0012,cv,(0,0,.0007),bev=.0004),ream(.096,.136,.0104,(0,0,.0013)),box(.100,.140,.0012,cv,(0,0,.0122),bev=.0004),box(.0016,.140,.0128,cv,(-.0502,0,.0064),bev=.0004),box(.006,.1405,.0008,plain((.5,.06,.04),.5),(.036,0,.0131),bev=0)],nb);folds_card('7',(-.02,.105,0),6,.085);area((-.4,-.45,.6),(0,0,0),.22,4.4,(1,.90,.74));area((.5,.2,.35),(0,0,0),.2,2.6,(.62,.80,1));c=cam((0,-1,1.4),(0,.3,1.1),40,.4,5);D=3.45;d=[];
    def up(t):
        k=1-(1-cl((t-.05)/.30))**2;G.location=(-.062,-.02,.12*(1-k));q=1-(1-cl((t-1.25)/.32))**2;nb.location=(.068+.10*(1-q),-.01,.10*(1-q));nb.rotation_euler=(0,rad(-30*(1-q)),rad(-9));hid(nb,t<1.25);u=t/D;r=sm((t-1.7)/1.2);shotcam(c,(lr(-.09,.03,u),lr(-.52,-.42,r),lr(.23,.060,r)),(0,.0,lr(.034,.028,r)),t,lr(42,38,r),V((0,-.06,.01)),.2+.5*math.exp(-abs(t-.36)*12)+.4*math.exp(-abs(t-1.57)*12),lr(-3,1,u),76)
    return up,D
def D1():  # stuck
    room();h=make('guy');h.rig.location=(0,.64,-.42);chair((0,.80,0));lines(.0015);A=ream(.105,.09,.016,(0,0,0),0);B=ream(.105,.09,.016,(0,0,0),0);folds_card('7',(.150,.06,DZ),-14,.11);c=cam((0,-1,1.4),(0,.3,1.1),40,.6,2.6);D=2.2
    def up(t):
        h.reset();sit(h);e=.5+.5*math.sin(t*3.2);w=math.sin(t*37)*.0035+math.sin(t*23)*.002;h.spine(13+3*e,2*math.sin(t*3),0);h.head(8,3*math.sin(t*3),0);h.look(6,0);a=lr(52,72,e);p=V((w,.03,.955));A.location=p+V((-.004,0,0));B.location=p+V((.004,0,0));A.rotation_euler=(0,rad(-(90-a)+180),0);B.rotation_euler=(0,rad((90-a)),0)
        ca,sa=math.cos(rad(90-a)),math.sin(rad(90-a))
        A.rotation_euler=(rad(90),0,0) if False else (0,rad(90+(90-a)),0);B.rotation_euler=(0,rad(-(90+(90-a))),0);A.location=p+V((-.055*sa-.010,0,.052*ca));B.location=p+V((.055*sa+.010,0,.052*ca))
        for sd,s in(('L',1),('R',-1)): hold(h,sd,p+V((s*(.055*sa+.075),.085,.030)),pole=(s,.4,-.5),fingers=(-s*.35,-.80,.35),palm=(-s*.95,-.15,-.1));h.curl(sd,22,20)
        h.expr({'angry':1.0},mouth_retraction=.7,mouth_parling=.8,eye_closure=.35+.25*e,nose_compression=.5);h.apply();u=t/D;f=face_at(h);shotcam(c,(lr(.10,-.05,u),lr(-.80,-.70,u),1.26),(0,.25,lr(1.06,1.08,u)),t,45,f,1.0,lr(2,-1,u)+math.sin(t*11)*.4,77)
    return up,D
def D2():  # go on, try it
    room();h=make('guy');h.rig.location=(0,.64,-.42);chair((0,.80,0));o=note(white_tex(),.21,.297,bend=.006);c=cam((0,-1,1.4),(0,.3,1.1),40,.6,2.2);D=1.25
    def up(t):
        h.reset();sit(h);k=sm(t/.35);h.spine(8+6*k,0,0);h.head(-1,5*k,-6);h.look(0,2);w=V((-.12,.14,.98)).lerp(V((-.085,-.07,1.00)),k);hold(h,'R',w,pole=(-1,.4,-.7),fingers=(.45,-.9,-.10),palm=(.45,.1,-.9));h.curl('R',22,22);o.location=w+V((.105,-.120,-.012));o.rotation_euler=(rad(28),rad(-4),rad(-8));hold(h,'L',(.22,.20,DZ+.05),pole=(1,.5,-.5),fingers=(-.8,-.6,-.05),palm=(0,0,-1));h.curl('L',18,10);h.expr({'smile':1.0},eyebrows_up=.6*k,mouth_open=.12*talk(t,0,1.0));h.apply();u=t/D;f=face_at(h);shotcam(c,(lr(.10,.04,u),-.92,1.30),(.015,.2,1.15),t,45,f,.7,lr(-1,1,u),78)
    return up,D
def white_tex():
    f=MY+'white.png'
    if not os.path.exists(f): a=np.random.default_rng(1).normal(238,2.2,(512,512,1))+np.array([0,-1,-7]);Image.fromarray(a.clip(0,255).astype('uint8')).save(f)
    return f
# ---- it grows
def E():  # fourteen folds: as tall as you
    livingroom();box(5.6,5,.05,paint((.50,.49,.45)),(0,-1.4,2.72),bev=0);h=make('guy');h.rig.location=(.34,-.95,0);h.rig.rotation_euler=(0,0,rad(12));lines(.012);G=ream(.42,.34,1,(-.40,-.95,.02),-8);C=Counter([7,8,9,10,11,12,13,14],(.02,-1.50,.02),-6,.20);area((-1.5,-2.9,2.1),(0,-.8,1.1),1.0,64,(1,.90,.78));area((1.8,-2.2,1.8),(0,-.8,1.1),.7,34,(.62,.78,1));c=cam((0,-1.4,1.3),(0,.5,1.2),30,1.5,3.2);D=3.5;S=[.12+.19*i for i in range(7)]
    def up(t):
        i=sum(t>=q for q in S);d=t-S[i-1] if i else 9;z=lambda n:.0128*2**n;H=lr(z(max(0,i-1)),z(i),sm(d/.15)) if i else z(0);H=min(H,1.64);G.scale=(1+.03*math.exp(-d*9),1,H);C.show(i,d);h.reset();h.stand();top=H;f=face_at(h);k=sm((t-1.55)/.35);h.head(lr(lr(24,0,sm(H/1.5)),-2,k),0,lr(32,30,k)*(1-.5*sm((t-2.6)/.3)));h.spine(3-5*k,0,0);h.look(0,12)
        if k>0: q=V(h.rig.location)+h.rig.rotation_euler.to_matrix()@h.fk('wrist.R')[1];hold(h,'R',q.lerp(V((-.13,-1.10,1.70)),k),pole=(-.6,.5,-.4),fingers=(-1,-.15,-.05),palm=(0,0,-1));h.curl('R',6,4)
        h.expr({'shock':.8*sm((H-.4)/.6)*(1-k),'smile':.8*k},eyebrows_up=.4,mouth_open=.10);h.apply();u=t/D;r=sm(t/1.5);shotcam(c,(lr(-.15,.10,u),lr(-3.8,-4.0,r),lr(.90,1.15,r)),(-.03,-.95,lr(.86,.95,r)),t,51,(0,-.95,1.2),.9+1.5*math.exp(-d*10),lr(-2,1,u),79)
    return up,D
def F():  # seventeen: taller than a house
    sky(40,-142,sun=3.6);y=street(90);hy=y+6;z=.10;house((0,hy,0));house((-15,hy,0),0,(.55,.42,.28),(.16,.08,.06),(.06,.12,.20),flip=-1);house((15.5,hy,0),0,(.30,.38,.42),flip=-1);box(90,6,z,soil(),(0,y+3,z/2),bev=0);lawn(-9,9,y,hy,z,150,(0,y,9),skip=(-2.28,-.92,y,hy));box(1.3,6,.05,bricks('path',(.40,.36,.31),(.50,.45,.39),(.20,.20,.18),.42,.21,.012,.9,.5,.012,'Object'),(-1.6,y+3,z+.0),bev=.01);treeline(hy+22);tree((-6.6,y+2,0),6.5,2.2,seed=1);tree((8.6,y+2.2,0),6,2.1,seed=4);hedge((3.5,hy-.7,z),3.3)
    lines(.09);G=ream(2.3,1.8,1,(1.55,y+2.2,z),14);h=make('guy');h.rig.location=(-.75,y-.4,.14);h.rig.rotation_euler=(0,0,rad(205));C=Counter([14,15,16,17],(-.2,1.2,0),-8,1.05);c=cam((0,-1,1.4),(0,.3,1.1),40,2,9);D=3.05;S=[.12,.55,.98]
    def up(t):
        i=sum(t>=q for q in S);d=t-S[i-1] if i else 9;q=lambda n:1.64*2**n;H=lr(q(max(0,i-1)),q(i),1-(1-cl(d/.28))**3) if i else q(0);G.scale=(1+.03*math.exp(-d*7),1,H);C.show(i,d);h.reset();h.stand();k=sm((H-1.6)/8);h.head(-30*k,0,-14);h.spine(-5*k,0,0);h.apply();u=t/D;r=sm(t/1.6);shotcam(c,(lr(-1.0,-2.2,r),lr(-3.4,-9.6,r),lr(1.3,1.6,r)),(lr(.3,.35,r),y+2,lr(1.7,6.0,r)),t,lr(50,62,r),(0,y,3),1.0+2.5*math.exp(-d*8),lr(-2,1,u),80)
    return up,D
def skyscraper(H=828,loc=(0,0,0)):  # a very tall glass tower, own design: three wings stepping back
    f=MY+'glass.png'
    if not os.path.exists(f):
        rn=np.random.default_rng(1);im=Image.new('RGB',(512,512),(176,188,198));d=ImageDraw.Draw(im)
        for j in range(32):
            for i in range(16): v=int(rn.integers(66,112));d.rectangle((i*32+3,j*16+3,i*32+29,j*16+13),fill=(v,v+14,v+30))
        im.save(f)
    m,t,b=newmat('gls');N=t.nodes;L=t.links;tc=N.new('ShaderNodeTexCoord');mp=N.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=(1/40,)*3;L.new(tc.outputs['Object'],mp.inputs[0]);a=N.new('ShaderNodeTexImage');a.image=bpy.data.images.load(f,check_existing=True);a.projection='BOX';L.new(mp.outputs[0],a.inputs[0]);L.new(a.outputs[0],b.inputs['Base Color']);b.inputs['Roughness'].default_value=.18;b.inputs['Metallic'].default_value=.35;P=[]
    for i,(h_,r) in enumerate(((.18,44),(.33,38),(.47,31),(.60,24),(.72,17),(.82,10.5),(.90,5.5),(1,1.8))): P+=[cyl(r,r*.97,H*h_,m if i<6 else plain((.6,.63,.66),.25,1),(0,0,H*h_/2),n=48 if i else 9)]
    for k in range(3):
        for h_,r in((.26,46),(.42,34),(.55,24)): a=k*2*math.pi/3+.4;P.append(cyl(17,16.5,H*h_*(1-.05*k),m,(math.cos(a)*r*.72,math.sin(a)*r*.72,H*h_*(1-.05*k)/2),n=40))
    return par(P,empty(loc))
def citytown(R,hole,seed=1):
    import importlib.util as iu;s=iu.spec_from_file_location('mil',os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','millionaire','shots.py'));m=iu.module_from_spec(s);s.loader.exec_module(m);m.city(seed,R,hole)
def G1():  # twenty-three: past the tallest building on Earth
    sky(33,-140,sun=3.6,clouds=.6);citytown(1500,120,1);skyscraper(828,(-70,30,0));lines(5);G=ream(95,78,1,(85,-10,0),22);c=cam((0,-1,1.4),(0,.3,1.1),40,2,22);c.data.clip_end=30000;D=2.5
    def up(t): k=sm((t-.10)/2.0)**1.4;H=lr(20,839,k);G.scale=(1,1,H);u=t/D;a=rad(lr(-26,-10,u));r=lr(760,1180,sm(u));shotcam(c,(r*math.sin(a),-r*math.cos(a),lr(60,330,sm(u))),(8,0,lr(210,400,sm(u))),t,lr(54,50,u),None,0,lr(-3,0,u),81)
    return up,D
def G2():  # its top slides past the needle
    sky(30,-120,sun=3.6,clouds=.6);citytown(1400,120,1);skyscraper(828,(-46,24,0));lines(3.2);G=ream(95,78,1,(62,-6,0),22);c=cam((0,-1,1.4),(0,.3,1.1),40,2,22);c.data.clip_end=30000;D=2.2
    def up(t): k=sm((t-.05)/1.3);H=lr(700,872,k);G.scale=(1,1,H);u=t/D;shotcam(c,(lr(-90,-150,u),lr(-300,-330,u),lr(925,975,u)),(6,0,lr(790,800,u)),t,46,None,0,lr(3,-2,u),82)
    return up,D
def everest(z0=0,s=1.0):  # snow mountain; 1 unit = 100 m, top at 88.5
    def f(X,Y):
        def peak(x0,y0,H,R,a0,sd):  # three-sided pyramid with gullies that run down each face
            wx=X-x0;wy=Y-y0;q=np.clip(np.hypot(wx,wy)/30,0,1);wx=wx+q*11*LD.fbm(X/46,Y/46,3,sd);wy=wy+q*11*LD.fbm(X/46,Y/46,3,sd+1);D_=[];G_=[]
            for k in range(3): a=rad(a0+120*k+(0,14,-10)[k]);D_.append(wx*np.cos(a)+wy*np.sin(a));G_.append(-wx*np.sin(a)+wy*np.cos(a))
            D_=np.array(D_);k=D_.argmax(0);d=D_.max(0);g=np.take_along_axis(np.array(G_),k[None],0)[0];gu=1-np.abs(LD.fbm(g/11+k*7.3,d/75,4,sd+2))*2;return H*np.clip(1-d/R,0,1.02)**1.18+gu*5.5*np.clip(d/16,0,1)*np.clip(1-d/R,0,1)**.5
        h=np.maximum.reduce([peak(0,0,88.5,74,-100,3),peak(80,40,60,62,-80,13),peak(-92,34,54,66,-115,23),peak(-20,120,48,80,-90,33)]);return h+1.6*LD.fbm(X/5,Y/5,4,8)*np.clip(np.hypot(X,Y)/14,.05,1)+z0
    m,t,b=newmat('ev');T=SP_.NT(t);g=T.n('NewGeometry');sx=T.n('SeparateXYZ');T.L.new(g.outputs['Normal'],sx.inputs[0]);tc=T.n('TexCoord');n=T.n('TexNoise');T.L.new(tc.outputs['Object'],n.inputs[0]);n.inputs['Scale'].default_value=.22;n.inputs['Detail'].default_value=9;n.inputs['Roughness'].default_value=.7;k=T.ss(T.m('ADD',sx.outputs[2],T.m('MULTIPLY',T.m('SUBTRACT',n.outputs[0],.5),.70)),.52,.60);T.L.new(T.mix(k,(.055,.052,.055,1),(.80,.85,.93,1)),b.inputs['Base Color']);b.inputs['Roughness'].default_value=.85;bp=T.n('Bump');bp.inputs['Strength'].default_value=.7;bp.inputs['Distance'].default_value=.9;T.L.new(n.outputs[0],bp.inputs['Height']);T.L.new(bp.outputs[0],b.inputs['Normal']);return LD.grid(-230,230,-150,260,520,460,f,m)
def H():  # twenty-seven: higher than Everest
    sky(28,-130,sun=4.0,clouds=0);everest();N_.cloudsea(18,14000,16,6,(.62,.74,.92),(300,2600),760,.05,3.0);lines(5);G=ream(13,11,1,(40,-46,0),24);c=cam((0,-1,1.4),(0,.3,1.1),40,2,22);c.data.clip_end=30000;J_=N_.jet((0,0,0),.055);D=3.7
    def up(t): k=sm((t-.15)/2.3);H=lr(30,134,k);G.scale=(1,1,H);J_.location=(lr(95,-70,t/D),-80,112);J_.rotation_euler=(0,0,rad(-90));u=t/D;a=rad(lr(-20,8,u));r=lr(250,330,sm(u));shotcam(c,(r*math.sin(a),-r*math.cos(a),lr(64,104,sm(u))),(10,0,lr(62,84,sm(u))),t,46,None,0,lr(-3,1,u),83)
    return up,D
def I():  # thirty folds: space
    s=V((-.70,-.35,.42)).normalized();SP_.stars(1.2,SP_.galaxy(15,30,40));R=63.7;e=SP_.earth(R,(0,0,-R),s,seg=512);e.rotation_euler=(rad(-52),0,rad(40));SP_.sunlight(s,4.6);lines(.028);G=ream(.36,.30,1,(0,0,-.1),24);c=cam((0,-1,1.4),(0,.3,1.1),40,2,22);c.data.clip_end=900;D=2.8
    def up(t): k=sm((t-.05)/1.7);H=lr(.4,3.2,k);G.scale=(1,1,H);u=t/D;shotcam(c,(lr(-1.5,.7,u),lr(-6.4,-6.8,u),lr(2.5,3.7,sm(u))),(0,0,lr(.8,2.1,sm(u))),t,52,None,0,lr(-9,2,u),84)
    return up,D
def J():  # one thin sheet
    room();h=make('guy');h.rig.location=(0,.64,-.42);o=note(white_tex(),.21,.297,bend=.004,n=30);m=o.data.materials[0];b=m.node_tree.nodes['Principled BSDF'];b.inputs['Transmission Weight'].default_value=0;b.inputs['Subsurface Weight'].default_value=.0;c=cam((0,-1,1.4),(0,.3,1.1),40,.5,2.6);D=3.75
    def up(t):
        k=sm((t-1.45)/.8);h.reset();sit(h);h.spine(9,0,0);h.head(4,0,-10*k);h.look(2,lr(0,-5,k));w=V((-.055,.045,1.115));q=lr(0,86,k);hold(h,'R',w+V((-.040,.085,-.04)),pole=(-1,.4,-.7),fingers=(.45,-.80,.36),palm=(.60,.30,-.45));h.curl('R',34,30);hold(h,'L',(.24,.18,DZ+.05),pole=(1,.5,-.5),fingers=(-.8,-.6,-.05),palm=(0,0,-1));h.curl('L',18,10)
        o.rotation_euler=(rad(86),0,rad(q));o.location=w+V((.095*math.cos(rad(q))+.012,.095*math.sin(rad(q))-.075-.10*k*0,.055));h.expr({'calm':1,'smile':.3*k},eyebrows_up=.4*k,eye_closure=blink(t,1.2,2.8));h.apply();u=t/D;f=face_at(h);shotcam(c,(lr(.06,-.03,u),lr(-.82,-.62,u),1.22),(.02,.2,1.16),t,44,V((0,-.03,1.17)).lerp(f,.15),.6,lr(-2,1,u),85)
    return up,D
# ---- to the Moon and past it
def K1():
    s=V((-.55,-.70,.28)).normalized();SP_.stars(1.5,SP_.galaxy(-10,55,30));e=SP_.earth(1,(0,0,0),s);e.rotation_euler=SP_.face(20,30);SP_.moon(.27,(-.52,.6,9.5)).rotation_euler=(rad(-70),0,0);SP_.sunlight(s,4.8);SP_.starballs(500,3,60,.028);lines(.06);G=ream(.10,.085,1,(0,-.05,.985),20);c=cam((0,-1,1.4),(0,.3,1.1),40,3,22);D=2.05
    def up(t): k=sm(t/1.9)**1.1;H=lr(.8,7.6,k);G.scale=(1,1,H);z=.985+H;u=t/D;shotcam(c,(lr(1.6,.75,u),lr(-3.8,-3.3,u),z-lr(.3,1.0,u)),(-.05,0,z-lr(.35,-.25,u)),t,44,None,1.5,lr(7,-5,u),86)
    return up,D
def K2():  # right past the Moon
    s=V((-.80,-.62,.18)).normalized();SP_.stars(1.5,SP_.galaxy(35,30,60));m=SP_.moon(1.0,(-.55,.5,0));m.rotation_euler=SP_.face(12,6);SP_.sunlight(s,5.0);SP_.starballs(500,5,60,.03);lines(.075);G=ream(.22,.18,1,(.50,-.55,-6),20);c=cam((0,-1,1.4),(0,.3,1.1),40,3,22);e=SP_.earth(.30,(1.9,9,-5.6),s);D=2.45
    def up(t): k=cl((t-.15)/1.15);H=lr(3.6,13.5,k*k*(3-2*k));G.scale=(1,1,H);u=t/D;shotcam(c,(lr(.35,-.05,u),lr(-5.2,-4.5,u),lr(-.55,.25,u)),(.02,0,lr(-.10,.12,u)),t,41,None,.6+2.5*math.exp(-abs(t-.75)*4),lr(-6,4,u),87)
    return up,D
def Lsun():
    SP_.stars(1.6,SP_.galaxy(-30,20,70));SP_.starballs(500,6,60,.03);c=cam((0,-1,1.4),(0,.3,1.1),40,3,22);S=SP_.sun_ball(1.25,(-.55,1.4,0),1.7);SP_.glare(3.6,(-.55,1.35,0),(1,.55,.22),1.0,.30,2.4);l=bpy.data.lights.new('p','POINT');l.energy=5200;l.color=(1,.66,.36);l.shadow_soft_size=1.0;o=link(bpy.data.objects.new('p',l));o.location=(-.55,-.2,.0);area((3,-6,2),(0,0,0),2,140,(.6,.75,1));lines(.075);G=ream(.22,.18,1,(.60,-.75,-6),20);D=3.05
    def up(t): SP_.sun_time(S,t*.10);k=cl((t-.45)/1.5);H=lr(4.0,13.5,k*k*(3-2*k));G.scale=(1,1,H);u=t/D;shotcam(c,(lr(-.15,.30,u),lr(-5.6,-5.0,u),lr(-.6,.35,u)),(.05,0,lr(-.10,.10,u)),t,44,None,.6+2.0*math.exp(-abs(t-1.35)*4),lr(6,-4,u),88)
    return up,D
# ---- why you can't
def M1():
    room();h=make('guy');h.rig.location=(0,.64,-.42);chair((0,.80,0));lines(.0015);A=ream(.052,.037,.020,(0,0,0),18);c=cam((0,-1,1.4),(0,.3,1.1),40,.6,2.4);D=1.95
    def up(t):
        h.reset();sit(h);k=sm((t-.85)/.35);h.spine(10-3*k,0,0);h.head(lr(9,2,k),lr(-5,9,k),lr(4,0,k));h.look(lr(8,0,k),0);p=V((-.05,-.01,1.07+.012*math.sin(t*3)));A.location=p;A.rotation_euler=(rad(20),rad(12*math.sin(t*2.5)),rad(18+30*t));hold(h,'R',p+V((-.055,.115,-.035)),pole=(-1,.4,-.7),fingers=(.42,-.88,.20),palm=(.35,.12,.9));h.curl('R',26,22,2);q=V((.20,.16,DZ+.06)).lerp(V((.105,.35,1.345)),k);hold(h,'L',q,pole=(1,.1,-.6),fingers=V((-.7,-.7,0)).lerp(V((-.55,.15,.8)),k),palm=V((0,0,-1)).lerp(V((-.8,.1,-.5)),k));h.curl('L',lr(16,46,k),16);h.expr({'confused':1.0},mouth_open=.03,eye_closure=blink(t,.6));h.apply();u=t/D;f=face_at(h);shotcam(c,(lr(-.08,.05,u),lr(-.86,-.78,u),1.27),(.02,.25,1.17),t,43,V(p).lerp(f,k),.6,lr(1,-1,u),89)
    return up,D
def M2():  # the sheet runs out
    world((.45,.52,.62),.2);box(3,2,.05,wood((.24,.12,.055),(.12,.055,.025),1,.30),(0,0,-.025));lines(.0024);F=Fold(.42,.594,.0008,(0,0,0),0,'h');dash=[];area((-.6,-.5,.9),(0,0,0),.3,9,(1,.90,.74));area((.6,.4,.6),(0,0,0),.3,6,(.62,.80,1));ln=plain((.62,.05,.035),.5)
    fr=[par([box(w_,.0022,.0006,ln,(0,s*h_/2,.0004),bev=0) for s in(-1,1)]+[box(.0022,h_,.0006,ln,(s*w_/2,0,.0004),bev=0) for s in(-1,1)],empty()) for w_,h_ in((.42,.594),)];c=cam((0,-1,1.4),(0,.3,1.1),40,.6,5);D=1.95;S=[.12+.235*i for i in range(7)]
    def up(t): F.run(t,S,.21);u=t/D;k=sm(u);shotcam(c,(lr(-.03,.02,u),lr(-.52,-.46,k),lr(.94,.80,k)),(0,.0,0),t,46,None,.3,lr(-3,3,u),90)
    return up,D
def M3():  # half, half, half
    world((.45,.52,.62),.2);box(3,2,.05,wood((.24,.12,.055),(.12,.055,.025),1,.30),(0,0,-.025));lines(.0011);area((-.5,-.6,.8),(0,0,0),.25,7,(1,.90,.74));area((.6,.3,.5),(0,0,0),.25,5,(.62,.80,1));X=[(-.060,.140),(.098,.135),(-.098,-.012),(-.004,-.012),(.062,-.004),(.112,-.006)];R=[]
    for i,(x,y) in enumerate(X): n=i;w=.19/2**((n+1)//2);h_=.135/2**(n//2);R.append((ream(w,h_,.0005*2**n,(x,y,0),(4,-5,3,-4,6,-3)[i]),x,y))
    c=cam((0,-1,1.4),(0,.3,1.1),40,.5,5.6);D=3.1
    def up(t):
        for i,(o,x,y) in enumerate(R): k=1-(1-cl((t-.10-.30*i)/.24))**2;o.location=(x,y,.14*(1-k));o.rotation_euler=(rad(24*(1-k)),0,o.rotation_euler.z);o.hide_render=bool(t<.10+.30*i)
        u=t/D;r=sm((t-1.6)/1.2);shotcam(c,V((lr(-.03,.02,u),-.50,.62)).lerp(V((.105,-.20,.110)),r),V((0,.030,0)).lerp(V((.080,.0,.004)),r),t,lr(45,42,r),None,.25,lr(-3,2,u),91)
    return up,D
# ---- the record
def student(): return make('woman',age=19,tex={'female_casualsuit01':'wtee_student.jpg'},hair=('ponytail01',(.16,.085,.045)))
def longsheet(W,y0,y1,z,x=0,n=400,amp=.006,mat=None):
    ys=np.linspace(y0,y1,n);v=[];rn=np.random.default_rng(3);ph=rn.uniform(0,6,4)
    for y in ys: a=sum(math.sin(y*k+p) for k,p in zip((2.1,5.3,9.7,17.0),ph))*amp/2;v+=[(x-W/2+.01*math.sin(y*1.3),y,z+.004+max(0,a)),(x+W/2+.01*math.sin(y*1.3),y,z+.004+max(0,a*.7+.001))]
    me=bpy.data.meshes.new('ls');me.from_pydata(v,[],[(2*i,2*i+1,2*i+3,2*i+2) for i in range(n-1)]);return obj(me,mat or white(),smooth=True)
def N1():  # a very long corridor and a very long sheet
    hall(26,True);[bpy.data.objects.remove(o) for o in []];sh=longsheet(.50,-12.5,11.5,.012);a=student();a.rig.location=(0,-2.1,0);a.rig.rotation_euler=(0,0,rad(180));area((0,-5.4,2.3),(0,-2,.6),.7,60,(1,.90,.76));area((0,-1.0,2.4),(0,-2.2,.8),.5,34,(1,.88,.72));c=cam((0,-1,1.4),(0,.3,1.1),40,1.5,3.4);D=3.35;rl=par([cyl(.085,.085,.50,white(),(0,0,0),(0,90,0),64)],empty((0,-1.45,.10)))
    def up(t):
        y=-2.6+1.15*t;a.rig.location=(0,y,0);walk(a,t*.95,step=.26,lift=.08,arms=.05,lean=30,drop=.10);a.head(-6,0,0);rl.location=(0,y+.66,.10);rl.rotation_euler=(-t*9,0,0)
        for sd,s in(('L',1),('R',-1)): hold(a,sd,(-s*.20*-1*-1,y+.50,.30),pole=(-s,-.6,.1),fingers=(0,.55,-.8),palm=(0,.8,.5));a.curl(sd,18,12)
        for i,v in enumerate(sh.data.vertices[0:0]): pass
        a.apply();u=t/D;shotcam(c,(lr(.42,.20,u),y-2.7,lr(1.25,1.45,u)),(0,y+1.4,.62),t,56,(0,y,.6),1.0,lr(3,-1,u),92)
    return up,D
def N2():  # twelve folds
    hall(14,True);lines(.006);G=ream(.80,.55,.38,(0,0,.012),4);a=student();a.rig.location=(0,.62,0);C=folds_card('12',(.30,-.42,.012),-14,.26);area((-.5,-1.9,2.2),(0,0,.5),.6,46,(1,.90,.76));area((.6,-1.6,1.4),(0,.2,.9),.5,16,(.7,.82,1));c=cam((0,-1,1.4),(0,.3,1.1),40,1.2,3.0);D=2.55
    def up(t):
        k=sm((t-.10)/.30);r=sm((t-1.15)/.35);a.reset();a.stand();a.loc=V((0,.10,-.30*(1-r)));a.rot('root',34*(1-r),0,0)
        for sd,s in(('L',1),('R',-1)): h_=a.H['foot.'+sd];a.leg(sd,(s*.16,h_.y,h_.z),pole=(s*.4,-1,0),foot=(0,0,s*14))
        a.spine(26*(1-r)-4*r,0,0);a.head(-16*(1-r)-3*r,0,0);b=.02*math.sin(t*15)*(1-r)
        for sd,s in(('L',1),('R',-1)): hold(a,sd,V((s*.22,.08,.445+b+.10*(1-k))).lerp(V((s*.44,.45,1.72+.03*math.sin(t*9))),r),pole=(s,.4,-.3),fingers=V((-s*.2,-1,-.05)).lerp(V((s*.2,-.1,1)),r),palm=V((0,0,-1)).lerp(V((-s*.3,-1,0)),r));a.curl(sd,lr(6,62,r),lr(6,34,r))
        a.expr({'grin':1.0*r,'worry':.4*(1-r)},mouth_open=.30*r,eye_closure=blink(t,.7));a.apply();G.scale=(1,1,lr(1.10,1,k)+.02*math.exp(-abs(t-.42)*12));u=t/D;q=sm((t-1.0)/.5);shotcam(c,(lr(-.15,.08,u),lr(-2.35,-2.75,q),lr(.95,1.15,q)),(.03,.15,lr(.72,1.0,q)),t,52,(0,.2,.7),.9,lr(-2,1,u),93)
    return up,D
def O(): # four thousand feet of paper, right down the street and out of town
    sky(38,-150,sun=3.6);y=street(1600);[house((-120+i*15.5,y+6,0),0,((.62,.64,.62),(.55,.42,.28),(.30,.38,.42))[i%3],((.10,.10,.11),(.16,.08,.06))[i%2],((.30,.05,.04),(.06,.12,.20))[i%2],flip=(-1)**i,garage=False) for i in range(26)] if False else None
    H0=house((0,y+6,0));H1=house((15.5,y+6,0),0,(.55,.42,.28),(.16,.08,.06),(.06,.12,.20),flip=-1);H2=house((31,y+6,0),0,(.30,.38,.42));X=[H0,H1,H2];bpy.context.view_layer.update();ch=lambda e:[q for q in bpy.data.objects if q.parent==e]
    for k in range(3,30):
        s=X[k%3];p=empty((k*15.5,y+6,0));[setattr(link(bpy.data.objects.new('c',q.data)),'name','c') for q in []]
        for q in ch(s): n=link(bpy.data.objects.new('hc',q.data));n.matrix_local=q.matrix_local;n.parent=p
    for k in range(-1,28):
        s=X[(k+1)%3];p=empty((k*15.5+6,-y-6,0),(0,0,180))
        for q in ch(s): n=link(bpy.data.objects.new('hc',q.data));n.matrix_local=q.matrix_local;n.parent=p
    for s in(-1,1): box(1600,6,.10,soil(),(0,s*(y+3),.05),bev=0)
    for k in range(16): tree((8+k*26,y+2.2,0),6,2.0,seed=k%4) if k<5 else None
    S_=longsheet(1.5,-60,1160,.004,n=1600,amp=.05);S_.rotation_euler=(0,0,rad(-90));S_.location=(0,-1.9,.004);h=student();h.rig.location=(1.2,.1,0);h.rig.rotation_euler=(0,0,rad(84));c=cam((0,-1,1.4),(0,.3,1.1),40,3,14);c.data.clip_end=4000;D=3.4
    def up(t): h.reset();h.stand();k=sm((t-.2)/.4);[ (hold(h,sd,V(h.rig.location)+V((.06,-s*.30*-1,1.06)),pole=(-.4,s,-.6),fingers=(.4,s*.9,.2),palm=(.4,-.2,1)),h.curl(sd,12,6)) for sd,s in(('L',1),('R',-1))] if False else None;h.head(-4,0,0);h.apply();u=sm(t/D);shotcam(c,(lr(-3.6,-11,u),lr(-2.6,-1.6,u),lr(1.7,13.5,u)),(lr(9,44,u),lr(-1.3,-.6,u),lr(.9,.0,u)),t,lr(54,50,u),None,.8,lr(-3,0,u),94)
    return up,D
# ---- your turn
def P1():
    room();h=make('guy');h.rig.location=(0,.64,-.42);chair((0,.80,0));o=note(white_tex(),.297,.21,bend=.005,n=30);c=cam((0,-1,1.4),(0,.3,1.1),40,.6,2.4);D=1.5
    def up(t):
        k=sm(t/.35);h.reset();sit(h);h.spine(9,0,0);h.head(0,4*math.sin(t*2),0);h.look(0,0);w=V((0,.02,lr(.94,1.055,k)));o.location=w+V((0,-.045,.02));o.rotation_euler=(rad(80),0,0)
        for sd,x in(('L',1),('R',-1)): hold(h,sd,w+V((x*.165,.055,-.055)),pole=(x,.4,-.8),fingers=(-x*.35,-.55,.75),palm=(-x*.45,-.85,-.1));h.curl(sd,40,32)
        h.expr({'grin':.8},eyebrows_up=.6,mouth_open=.14*talk(t,0,1.3),eye_closure=blink(t,.9));h.apply();u=t/D;f=face_at(h);shotcam(c,(lr(.08,-.02,u),lr(-.92,-.84,u),1.30),(0,.25,1.15),t,43,f.lerp(V((0,0,1.07)),.3),.6,lr(1.5,-1,u),95)
    return up,D
def P2():  # and it starts again
    room();h=make('guy');h.rig.location=(0,.64,-.42);chair((0,.80,0));F=Fold(.297,.21,.0011,(0,-.02,DZ),0);folds_card('?',(.172,.045,DZ),-14,.11);c=cam((0,-1,1.4),(0,.3,1.1),40,.6,2.8);D=2.65;S=[.15,.85,1.55]
    def up(t):
        F.run(t,S,.42);h.reset();sit(h);h.spine(17,0,0);e=sm((t-2.0)/.3);h.head(13-14*e,0,0);h.look(9-9*e,0);n=sum(t>=q for q in S);q=S[n-1] if n else 0;p=sm((t-q)/.42) if n else 0;a=math.pi*p;W=.297/2**((n+1)//2) if n%2 else .297/2**(n//2)
        tip=V((.075*math.cos(a)+.02,-.02,DZ+.012+.07*math.sin(a)));hold(h,'L',tip+V((.085,.105,.045)),pole=(1,.4,-.4),fingers=(-.62,-.72,-.30),palm=(-.3,.1,-1));h.curl('L',18,16);hold(h,'R',(-.165,.11,DZ+.045),pole=(-1,.4,-.5),fingers=(.72,-.68,-.14),palm=(0,0,-1));h.curl('R',14,12);h.expr({'smile':.5+.5*e},eyebrows_up=.6*e,eye_closure=blink(t,1.2));h.apply();u=t/D;r=sm((t-1.9)/.4);shotcam(c,(lr(-.09,.02,u),lr(-.80,-.74,u),lr(1.32,1.30,u)),(.01,.12,lr(.96,1.03,sm(u))),t,46,V((0,-.02,DZ)).lerp(face_at(h),r),.5,lr(-2,1,u),96)
    return up,D
FN=dict(A1=A1,A2=A2,A3=A3,B1=B1,B2=B2,C1=C1,D1=D1,D2=D2,E=E,F=F,G1=G1,G2=G2,H=H,I=I,J=J,K1=K1,K2=K2,L=Lsun,M1=M1,M2=M2,M3=M3,N1=N1,N2=N2,O=O,P1=P1,P2=P2)
SPEED=1
CUTS=[('A1',0.0,0),('A2',1.667,0),('A3',4.875,0),('B1',7.333,0),('B2',8.333,0),('C1',10.583,0),('D1',14.0,0),('D2',16.208,0),('E',17.458,0),('F',20.958,0),('G1',23.958,0),('G2',26.458,0),('H',28.625,0),('I',32.292,0),('J',35.042,0),('K1',38.792,0),('K2',40.792,0),('L',43.167,0),('M1',46.208,0),('M2',48.125,0),('M3',50.042,0),('N1',53.125,0),('N2',56.458,0),('O',58.958,0),('P1',62.333,0),('P2',63.833,0)]
