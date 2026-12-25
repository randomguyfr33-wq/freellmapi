# What if everyone on Earth got a million dollars?
from sets import *
from money import *
import money
from town import *
from shop import *
import nature as N_
import space as SP_
GR=(.10,.12,.085)
@once
def _wb(nm,c1,c2,mt):  # bricks on upright walls that face the camera
    m=bricks('wall_'+nm,c1,c2,mt,.25,.085,.010,.9,.5,.008,'Object');t=m.node_tree;k=[n for n in t.nodes if n.type=='TEX_BRICK'][0];tc=[n for n in t.nodes if n.type=='TEX_COORD'][0];q=t.nodes.new('ShaderNodeMapping');q.inputs['Rotation'].default_value=(rad(-90),0,0);t.links.new(tc.outputs['Object'],q.inputs[0]);t.links.new(q.outputs[0],k.inputs['Vector']);return m
def wallbrick(nm,c1,c2,mt=(.24,.22,.20)): return _wb(nm,c1,c2,mt)
def bun_(): return stash(bundle())
def marks():  # old brown notes for the scenes in 1923, own design
    f=MY+'markbill.png'
    if not os.path.exists(f):
        W,H=1024,435;rn=np.random.default_rng(5);im=Image.new('RGB',(W,H),(206,190,152));d=ImageDraw.Draw(im);K=(74,44,28);G=(150,120,84)
        for i in range(0,W,7): d.line([(i+10*math.sin(y/19+i/40),y) for y in range(0,H,8)],fill=(188,168,126),width=2)
        for r in range(8,150,7): d.ellipse((W-250-r,H/2-r,W-250+r,H/2+r),outline=G,width=2)
        for k in range(24): a=k*math.pi/12;d.line((W-250,H/2,W-250+148*math.cos(a),H/2+148*math.sin(a)),fill=G,width=2)
        d.rectangle((14,14,W-14,H-14),outline=K,width=9);d.rectangle((32,32,W-32,H-32),outline=K,width=3);d.text((330,115),'BANKNOTE',font=FT(66,'DejaVuSerif-Bold'),fill=K,anchor='mm');d.text((330,215),'50 000 000 000',font=FT(62,'DejaVuSerif-Bold'),fill=(120,34,22),anchor='mm');d.text((330,315),'MARK',font=FT(84,'DejaVuSerif-Bold'),fill=K,anchor='mm');d.text((W-250,H/2),'50',font=FT(120,'DejaVuSerif-Bold'),fill=K,anchor='mm')
        a=np.asarray(im).astype(float)*(1+rn.normal(0,.025,(H,W,1)));Image.fromarray(a.clip(0,255).astype('uint8')).save(f)
    money.BILL='markbill.png'
def rain(n,ob,box_,seed=0,T=(-2,3),v=2.6,floor_=0,sc=None):  # bundles tumbling down gently; box_=(x0,x1,y0,y1,z)
    x0,x1,y0,y1,z=box_;return spray(n,ob,lambda r,n:np.stack([r.uniform(x0,x1,n),r.uniform(y0,y1,n),np.full(n,z)],-1),lambda r,n:np.stack([r.normal(0,.25,n),r.normal(0,.25,n),-r.uniform(v*.8,v*1.4,n)],-1),seed,T,floor_,1.2,sc)
def cashpile(c,H,R,n,seed=0,a=(0,2*math.pi),tilt=16): return livepile(c,n,bun_(),cone(H,R,.16,seed,.2),a,seed,tilt,.03,GR,0)
def scatter(n,rect_,z,seed=0,ob=None): rn=np.random.default_rng(seed);x0,x1,y0,y1=rect_;return instances(np.stack([rn.uniform(x0,x1,n),rn.uniform(y0,y1,n),z+rn.uniform(.006,.03,n)],-1),yaw(rn.uniform(0,6.3,n)),ob or bun_())
def yard(z=.10,near=1,el=40):
    sky(el,-142,sun=3.6);y=street(90);hy=y+6;house((0,hy,0));house((-15,hy,0),0,(.55,.42,.28),(.16,.08,.06),(.06,.12,.20),flip=-1);house((15.5,hy,0),0,(.30,.38,.42),flip=-1)
    box(90,6,z,soil(),(0,y+3,z/2),bev=0);lawn(-9,9,y,hy,z,240,(0,y,near*9),skip=(-2.28,-.92,y,hy));box(1.3,6,.05,bricks('path',(.40,.36,.31),(.50,.45,.39),(.20,.20,.18),.42,.21,.012,.9,.5,.012,'Object'),(-1.6,y+3,z+.0),bev=.01);treeline(hy+22);tree((-6.6,y+2.0,0),6.5,2.2,seed=1);tree((8.6,y+2.2,0),6,2.1,seed=4);hedge((3.5,hy-.7,z),3.3);return hy
def open_(h,sd,s,p,up=1): hold(h,sd,p,pole=(s,.4,-.7),fingers=(s*.35,-.75,.45*up),palm=(0,-.2,1));h.curl(sd,12,6,4)
def two(h,p,w=.10,tilt=0):  # both hands around something at p
    for sd,s in(('L',1),('R',-1)): hold(h,sd,V(p)+V((s*w,.10,-.02)),pole=(s,.5,-.7),fingers=(-s*.35,-.93,.12),palm=(-s,-.15,.25));h.curl(sd,30,16)
def talk(t,a=0,b=9,f=12): return max(0,math.sin(t*f))*(a<t<b)
# ---- the money arrives
def A1():
    hy=yard();h=make('guy');h.rig.location=(-.1,8.1,.13);h.rig.rotation_euler=(0,0,rad(6));ob=bun_();R=rain(700,ob,(-4,4,5.8,14,7.5),1,(-4,2.2),2.6);scatter(520,(-6,6,7,hy),.12,3,ob);area((-1.6,5.4,2.4),(-.1,8.1,1.5),1.4,70,(1,.93,.82));c=cam((0,-1,1.4),(0,.3,1.1),40,1.5,2.8);D=2.3;b=bundle()
    def up(t):
        R(t);h.reset();h.stand();k=sm((t-.35)/.5);h.spine(-7*k,2*math.sin(t*2),0);h.head(lr(-20,-6,sm((t-1.0)/.4)),4*math.sin(t*1.6),lr(8,-3,k));h.look(lr(-8,2,k),0)
        for sd,s in(('L',1),('R',-1)): q=V(h.rig.location)+h.rig.rotation_euler.to_matrix()@h.fk('wrist.'+sd)[1];open_(h,sd,s,q.lerp(V((-.1+s*.40,7.70,1.36+.03*math.sin(t*3+s))),k))
        h.expr({'grin':1.0*k,'shock':.7*(1-k)},mouth_open=.22+.12*talk(t),eye_opened_up=.3,eye_closure=blink(t,1.5));h.apply();u=t/D;f=face_at(h);shotcam(c,(lr(.20,-.05,u),lr(6.05,6.35,u),lr(.95,1.15,u)),(-.08,8.1,lr(1.62,1.50,u)),t,lr(54,50,u),f,1.1,lr(3,-1,u),31)
    return up,D
def A2():
    hy=yard(near=1.6);ob=bun_();R=rain(4200,ob,(-20,20,4,hy+3,15),2,(-5,2.2),3.4,sc=np.full(4200,1.9));P=[cashpile((x,hy-2.4,.05),h_,r,n,i) for i,(x,h_,r,n) in enumerate(((0,1.7,3.3,6500),(-14,1.5,3.1,5200),(14.5,1.6,3.2,5200)))];scatter(2600,(-24,24,-3.5,hy),.12,4,ob);c=cam((0,-1,1.4),(0,.3,1.1),40,2,6);D=2.0
    def up(t): R(t);g=sm(t/D);[p(lr(1.8,3.2,g),t*.1,lr(.55,1,g),lr(.6,1,g)) for p in P];k=t/D;shotcam(c,(lr(6.5,1.5,k),lr(-9.5,-8.2,k),lr(9.0,10.8,k)),(lr(.5,0,k),hy-2.5,lr(1.0,.6,k)),t,50,(0,hy-2,1),1.2,lr(-2,1,k),32)
    return up,D
def B1():  # you wake up rich
    world((.55,.62,.74),.22);wd=wood();wl=paint((.36,.33,.26));wall(4.6,2.7,wl,(2.0,-.3,0),-90,(0.55,1.45,1.0,1.25),plain((.6,.59,.55),.5));wall(4.6,2.7,wl,(0,1.32,0),0);floor(5,5,wood((.16,.08,.04),(.08,.035,.017),1,.38,'Y',.13));bed(wd=wd);stand((1.02,.92,0),wd);lamp((1.10,.98,.6));frame(.42,.42,TXT+'pic1.png',(0,1.30,1.62));soft(.68,.44,.19,fabric((.60,.62,.66)),(0,.76,.60),dent=(0,-.02,.055),seed=2)
    h=make('guy');h.rig.rotation_euler=(rad(-90),0,0);h.rig.location=(0,.74-h.eyeh.z-.05,.645);f=lambda x,y,*g:.30*np.exp(-(np.abs(x)/.62)**4-(np.abs(y)/.72)**6)*(1+.10*rough(x,y,.3,2));P=livepile((0,-.38,.53),1700,bun_(),f,(0,2*math.pi),3,18,.05,GR,0);P(.98,0);scatter(70,(-.5,.5,-1.0,-.98),.6,2);area((-1.2,-1.0,1.9),(0,.6,.7),.8,40,(1,.92,.80));area((1.7,-.9,1.8),(0,.6,.6),1.0,60,(1,.90,.74));c=cam((-.98,.12,1.05),(0,.7,.7),30,1.1,2.4);D=1.5
    def up(t):
        h.reset();k=sm((t-.30)/.30);h.spine(0,0,0);h.head(lr(6,16,k),lr(6,0,k),lr(-26,4,k));h.look(lr(0,10,k),0)
        for sd,x in(('L',1),('R',-1)):
            h.arm(sd,V((x*.36,-.22,h.hgt*.56)).lerp(V((x*.40,-.36,h.hgt*.62)),k),pole=(x,.6,-.35),fingers=(x*.15,-.95,.2),palm=(-x*.2,.2,1));h.curl(sd,lr(14,6,k),8);a=h.H['foot.'+sd];h.leg(sd,(x*.10,a.y,a.z),foot=(28,0,x*14))
        h.expr({'shock':.75*sm((t-.45)/.2)*(1-sm((t-.95)/.2)),'grin':1.0*sm((t-.95)/.2)},eye_closure=1-sm((t-.26)/.12),mouth_open=.1*k);h.apply();q=t/D;p=V((lr(-.42,-.28,q),lr(-1.15,-1.02,q),lr(1.72,1.66,q)));shotcam(c,p,(.02,.34,.66),t,46,(0,.73,.78),.7,lr(-2,1,q),33)
    return up,D
def B2():  # so does your neighbour
    hy=yard();h=make('friend');h.rig.location=(-.55,9.4,.13);h.rig.rotation_euler=(0,0,rad(-6));P=cashpile((.35,9.9,.10),.95,1.35,1500,2);P(1.35,.2);Q=cashpile((-1.9,10.6,.10),.9,1.3,1100,5);Q(1.3,.1);R=rain(260,bun_(),(-3,3,8,12.5,6),3,(-3,1.4));a=bundle();b=bundle();area((-2.4,6.6,2.4),(-.5,9.4,1.4),1.4,75,(1,.93,.84));c=cam((0,-1,1.4),(0,.3,1.1),40,1.5,2.8);D=1.4
    def up(t):
        R(t);h.reset();h.stand();s_=math.sin(t*9);h.spine(-3,2*s_,0);h.head(-4,3*s_,4);h.look(0,0)
        for sd,s,o in(('L',1,a),('R',-1,b)):
            w=V((-.55+s*.34,9.24,1.96+.06*s_*s));hold(h,sd,w,pole=(s,.2,-.5),fingers=(s*.1,-.25,1),palm=(-s*.2,-1,.1));h.curl(sd,46,34);o.location=w+V((s*.010,-.055,.085));o.rotation_euler=(rad(80),rad(8*s),rad(90+8*s))
        h.expr({'grin':1.1},mouth_open=.30+.14*talk(t));h.apply();u=t/D;shotcam(c,(lr(-.10,-.30,u),lr(7.0,7.15,u),1.45),(-.42,9.4,1.45),t,50,face_at(h),1.0,lr(-2,2,u),34)
    return up,D
def crowd(W,ph=0):
    H=[];
    for n,x,y,r in W: h=make(n);h.rig.location=(x,y,.0);h.rig.rotation_euler=(0,0,rad(r));H.append(h)
    return H
def B3():  # so does everybody
    hy=yard(el=46);H=crowd((('woman',-.62,-1.9,4),('friend',.60,-1.6,-6),('doc',-.02,-1.2,0),('randy',-1.25,-.9,8),('guy',1.28,-.8,-8)));P=cashpile((0,1.2,0),1.9,4.2,8500,2);P(4.2,.1);R=rain(900,bun_(),(-4,4,-4,4,7),3,(-3,1.9));area((-2.4,-5,3.2),(0,-1.5,1.4),1.6,120,(1,.93,.84));c=cam((0,-1,1.4),(0,.3,1.1),40,2,3.5);D=1.75
    def up(t):
        R(t)
        for i,h in enumerate(H):
            j=abs(math.sin(t*5.2+i*1.3));h.reset();h.stand();h.loc=V((0,0,.035*j));h.spine(-5,3*math.sin(t*3+i),0);h.head(-8,3*math.sin(t*4+i),0)
            for sd,s in(('L',1),('R',-1)): q=V(h.rig.location);k=h.hgt/1.78;hold(h,sd,q+V((s*.36*k,-.12,(1.98+.06*j)*k)),pole=(s,.3,-.4),fingers=(s*.2,-.1,1),palm=(-s*.3,-1,0));h.curl(sd,60 if (i+(s>0))%2 else 12,30)
            h.expr({'grin':1.05},mouth_open=.30+.12*j,eye_closure=.15);h.apply()
        u=t/D;shotcam(c,(lr(-.4,.3,u),lr(-5.6,-6.2,u),lr(1.25,1.75,u)),(0,-1.4,lr(1.45,1.40,u)),t,50,(0,-1.7,1.6),1.2,lr(2,-2,u),35)
    return up,D
# ---- the first day
def notes_(n,box_,seed=0,T=(-2,2),up_=1.0,out=.5):
    x0,x1,y0,y1,z0,z1=box_;ob=stash(note(MY+money.BILL,BW,BD,bend=.010));return spray(n,ob,lambda r,n:np.stack([r.uniform(x0,x1,n),r.uniform(y0,y1,n),r.uniform(z0,z1,n)],-1),lambda r,n:np.stack([r.normal(0,.5,n) if out==.5 else r.choice([-1,1],n)*r.uniform(.35,1.1,n)*out,r.normal(0,.4,n),r.uniform(.3,1.0,n)*up_],-1),seed,T,.02,1.3)
def C1():
    livingroom();box(5.6,5,.05,paint((.50,.49,.45)),(0,-1.4,2.72),bev=0);A=make('woman');B=make('guy');A.rig.location=(-.36,-.75,0);B.rig.location=(.36,-.62,0);A.rig.rotation_euler=(0,0,rad(10));B.rig.rotation_euler=(0,0,rad(-10));S=notes_(420,(-1.2,1.2,-1.6,.2,1.2,2.3),2,(-2.4,2.2));Q=notes_(110,(-.5,.5,-1.2,-.8,1.6,2.0),7,(.25,.6),3.2);scatter(160,(-1.4,1.4,-2,-.2),.03,2);area((-1.5,-2.9,2.0),(0,-.6,1.3),1.0,75,(1,.90,.78));area((1.8,-1.6,1.9),(0,-.6,1.3),.6,46,(.95,.55,.75));area((-1.9,-.2,1.9),(0,-.6,1.3),.5,34,(.45,.65,1));c=cam((0,-1.4,1.3),(0,.5,1.2),30,1.5,2.8);D=2.25
    def up(t):
        S(t);Q(t)
        for i,h in enumerate((A,B)):
            b=abs(math.sin(t*6.5+i*.8));h.reset();h.stand();h.loc=V((.02*math.sin(t*6.5+i),0,.04*b));h.spine(-6,5*math.sin(t*6.5+i),4*math.sin(t*3));h.head(-10,6*math.sin(t*6.5+i+.5),(8,-8)[i]*math.sin(t*1.4));k=.5+.5*math.sin(t*6.5+i*2)
            for sd,s in(('L',1),('R',-1)): q=V(h.rig.location);z=h.hgt/1.78;hold(h,sd,q+V((s*(.34+.05*k),-.18,(1.78+.22*(k if s>0 else 1-k))*z)),pole=(s,.3,-.4),fingers=(s*.3,-.2,1),palm=(-s*.2,-1,.2));h.curl(sd,14,6,6)
            h.expr({'grin':1.1},mouth_open=.34+.12*b,eye_closure=.25+.3*(i==0)*b);h.apply()
        u=t/D;shotcam(c,(lr(.35,-.30,u),lr(-3.15,-2.90,u),1.35),(0,-.65,1.38),t,50,face_at(A),1.3,lr(3,-2,u),36)
    return up,D
def C2():  # I quit
    world((.5,.55,.65),.2);wl=paint((.20,.23,.27));wall(5,2.8,wl,(0,1.7,0),0,(1.0,1.5,1.0,1.3),plain((.5,.5,.48),.5));pic(5,5,TXT+'garden.png',(1.4,4.4,1.9),(90,0,0),em=2.0);wall(5,2.8,wl,(-2.2,0,0),90);floor(6,6,fabric((.10,.11,.12),300));frame(.5,.5,TXT+'pic0.png',(-.35,1.68,1.75));box(1.7,.8,.05,wood((.20,.085,.04),(.09,.034,.015),1,.25),(0,.05,.735),bev=.01);box(1.55,.62,.68,plain((.05,.05,.055),.5),(0,.1,.35))
    h=make('doc');h.rig.location=(.05,.72,-.42);chair((.05,.90,0),0,plain((.02,.02,.022),.5));f=sign('iquit',(('I QUIT!',185,(190,24,20)),),900,640,(244,242,234));p=pic(.24,.17,f,(0,0,0),(0,0,0),r=.8);g=make('guy');g.rig.location=(-.52,-.62,0);g.rig.rotation_euler=(0,0,rad(145));[box(.05,.05,.10,plain((.05,.05,.06),.4),(.45,.15,.81))];area((-1.4,-1.4,2.2),(0,.3,1.1),.9,50,(1,.92,.80));area((1.6,.6,1.9),(0,.6,1.2),.7,34,(.65,.8,1));c=cam((0,-1,1.4),(0,.3,1.1),40,.6,2.8);D=1.3
    def up(t):
        k=cl((t-.12)/.22);k=k*k;q=V((-.25,-.28,1.35)).lerp(V((.02,-.09,.763)),k);p.location=q;p.rotation_euler=(rad(lr(50,0,k)),0,rad(-6));g.reset();g.stand();g.spine(lr(4,16,k),0,0);w=sm((t-.52)/.3);hold(g,'R',(q+V((-.10,-.10,.045))).lerp(V((-.42,-.40,1.15)),w),pole=(-1,-.3,-.3),fingers=(.75,.65,-.08),palm=(.05,.1,-1));g.curl('R',10,4);g.apply()
        h.reset();sit(h);s=sm((t-.30)/.12);h.spine(8-9*s,0,0);h.head(10+4*s-12*sm((t-.8)/.3),0,8*sm((t-.8)/.3));h.look(8,0);[ (hold(h,sd,(.05+x*.22,.30,.80+.05*s),pole=(x,.5,-.5),fingers=(-x*.6,-.8,-.05),palm=(0,0,-1)),h.curl(sd,18,10)) for sd,x in(('L',1),('R',-1))];h.expr({'calm':1-s,'shock':1.0*s},eyebrows_up=.5*s,mouth_open=.12*s);h.apply();u=t/D;shotcam(c,(lr(.28,.20,u),lr(-1.10,-1.00,u),1.36),(.03,.12,.98),t,49,V((.02,-.06,.77)).lerp(face_at(h),sm((t-.45)/.25)),.5+5*math.exp(-max(0,t-.34)*9)*(t>.34),lr(-2,1,u),37)
    return up,D
def cartfull(e,n=26,seed=1,money_=0):  # things in the trolley
    rn=np.random.default_rng(seed)
    if money_: o=livepile((0,-.03,.50),900,bun_(),lambda x,y,*g:.52*np.clip(1-(np.abs(x)/.24)**6,0,1)*np.clip(1-(np.abs(y)/.36)**6,0,1)*(1+.12*rough(x,y,.2,2)),(0,2*math.pi),2,18,.06,GR,0);o(.42,0);O=[q for q in bpy.context.scene.collection.objects if q.name.startswith('inst')][-1:];return o
    G=goods()
    for i in range(n):
        o,w,h=G[int(rn.integers(8))];q=link(bpy.data.objects.new('g',o.data));q.location=(rn.uniform(-.17,.17),rn.uniform(-.34,.28),.45+.42*i/n);q.rotation_euler=(rn.normal(0,.5),rn.normal(0,.5),rn.uniform(0,6));q.parent=e
def C3():
    aisle(.97,10,3);e=trolley((0,0,0));cartfull(e,46);h=make('woman');g=make('friend');e2=trolley((.0,0,0));cartfull(e2,40,4);area((.9,-1.9,1.9),(.35,1.6,1.4),.5,46,(1,.95,.88));c=cam((0,-1,1.4),(0,.3,1.1),40,1.2,3.2);D=1.3
    def run(q,x,y,t,cart,rz):
        q.rig.location=(x,y,0);q.rig.rotation_euler=(0,0,rad(rz));walk(q,t*1.6+x,step=.40,lift=.24,arms=.1,lean=13,drop=.05);cart.location=(x,y-.78,0);cart.rotation_euler=(0,0,rad(rz*.5+2*math.sin(t*9+x)))
        for sd,s in(('L',1),('R',-1)): hold(q,sd,(x+s*.17,y-.245,1.035),pole=(s,.4,-.7),fingers=(0,-.9,-.3),palm=(0,-.1,-1));q.curl(sd,54,30)
        q.head(-6,3*math.sin(t*7),0);q.expr({'grin':1.05},mouth_open=.35+.15*math.sin(t*9));q.apply()
    def up(t): run(h,-.34,2.2-1.9*t,t,e,3);run(g,.42,3.1-2.1*t,t,e2,-3);u=t/D;shotcam(c,(lr(.10,-.05,u),-2.35-.5*u,lr(.95,1.05,u)),(.0,1.0,1.06),t,56,(-.2,1.6-1.9*t,1.3),2.2,2*math.sin(t*4),38)
    return up,D
def showroom():
    world((.35,.42,.55),.14);floor(14,14,plain((.05,.055,.06),.10,0,.3));box(14,.1,4,paint((.10,.12,.15)),(0,4.2,2),bev=0);cyl(2.75,2.75,.10,plain((.22,.23,.25),.25),(0,.4,.05),n=96)
    for x in(-2.2,0,2.2): box(1.7,.05,.10,glow((1,.93,.82),6),(x,4.1,3.0),bev=0)
    area((-3,-3.2,4.2),(0,0,.6),1.6,420,(1,.95,.88));area((3.4,1.0,3.6),(0,.4,.6),1.2,320,(.62,.78,1));area((0,-4.5,1.6),(0,0,.6),2.0,60,(.9,.95,1))
def soldsign(): 
    e=empty((0,0,0));f=sign('soldout',(('SOLD',250),('OUT',250)),900,760,(196,26,22),(250,246,236),(250,246,236));par([box(1.02,.05,.87,plain((.45,.03,.025),.4),(0,0,0),bev=.012),pic(.99,.836,f,(0,-.0265,0),r=.45)],e);return e
def sporty(e,col):  # lower roof and body, wing at the back
    bpy.context.view_layer.update();I=e.matrix_world.inverted()
    for o in [q for q in bpy.data.objects if q.parent==e]:
        if o.type=='CURVE': bpy.data.objects.remove(o);continue
        if o.type!='MESH': continue
        o.data=o.data.copy();o.data.transform(I@o.matrix_world);o.matrix_basis.identity();o.matrix_parent_inverse.identity();n=len(o.data.vertices);v=np.empty(n*3,np.float32);o.data.vertices.foreach_get('co',v);v=v.reshape(-1,3);z=v[:,2];v[:,2]=np.where(z<.95,z*.93,.8835+(z-.95)*.62);o.data.vertices.foreach_set('co',v.ravel());o.data.update()
    m=plain((.012,.012,.014),.3,0,1);par([box(1.62,.30,.028,m,(0,2.02,1.16),(-6,0,0),bev=.010,seg=3)]+[box(.025,.26,.12,m,(s*.80,2.02,1.12),bev=.006) for s in(-1,1)]+[box(.03,.09,.30,m,(s*.45,1.96,1.02),(12,0,0),bev=.006) for s in(-1,1)]+[box(1.70,.22,.03,m,(0,-2.10,.17),bev=.01)],e)
def D1():
    showroom();e,D_=N_.autocar((.55,.018,.010),'RICH 1',1.0);sporty(e,None);e.location=(0,.4,.10);c=cam((0,-1,1.4),(0,.3,1.1),40,1.5,5);D=1.35
    def up(t): u=t/D;a=rad(lr(-46,-16,sm(u*.9+.05)));e.rotation_euler=(0,0,rad(lr(12,22,u)));shotcam(c,(7.0*math.sin(a),.4-7.0*math.cos(a),lr(.75,1.05,u)),(.40,.4,lr(.70,.62,u)),t,49,(0,-1.2,.6),.6,lr(-3,0,u),39)
    return up,D
def D2():
    showroom();s=soldsign();st=[tube([(x*.35,.38,3.8),(x*.35,.38,1.62)],.012,plain((.4,.4,.42),.3,1)) for x in(-1,1)];S=empty((0,.4,3.8));par([s],S);[setattr(q,'parent',None) for q in st];h=make('guy');h.rig.rotation_euler=(0,0,rad(180));e=briefcase((0,0,0),0,0,0);c=cam((0,-1,1.4),(0,.3,1.1),40,1.5,4);D=1.8
    par(st,S)
    for q in st: q.location=(0,-.38,-3.8)
    def up(t):
        k=max(0,t-.02);sw=9*math.exp(-k*2.2)*math.cos(k*7);dr=1.9*(1-sm(k/.20));S.location=(0,.4,3.8+dr);S.rotation_euler=(rad(sw),0,0);s.location=(0,0,-2.55)
        h.rig.location=(.335,-1.75,0);h.reset();h.stand();d=sm((t-.55)/.45);h.spine(2+9*d,0,0);h.head(-10+20*d,0,8);h.loc=V((0,0,-.012*d));h.apply();w=V(h.rig.location)+h.rig.rotation_euler.to_matrix()@h.fk('wrist.R')[1];e.location=w+V((0,.02,-.52));e.rotation_euler=(rad(90),0,rad(90));u=t/D;shotcam(c,(lr(-.55,-.35,u),lr(-4.6,-4.2,u),1.35),(.05,.3,1.22),t,48,(0,.4,1.3),.8+3*math.exp(-max(0,t-.18)*7)*(t>.18),lr(2,-1,u),40)
    return up,D
# ---- nobody is working
def E1():
    aisle(.025,14,0);trolley((.42,1.2,0),200);c=cam((0,-1,1.4),(0,.3,1.1),40,1.5,4);D=1.55;note_=note(MY+'bill.png',BW,BD,(-.35,-.9,.012),(0,0,.6),.012)
    def up(t): u=t/D;shotcam(c,(lr(-.30,-.10,u),lr(-5.4,-3.9,u),lr(1.30,1.15,u)),(0,3,1.0),t,58,(.2,-.2,.8),.8,lr(-4,1,u),41)
    return up,D
def E2():
    aisle(.02,14,5);e=trolley((0,0,0));P=cartfull(e,money_=1);P.objs[1].hide_render=True;h=make('guy');h.rig.location=(0,.78,0);area((-1.0,-2.0,2.4),(0,.7,1.4),.8,40,(1,.95,.88));c=cam((0,-1,1.4),(0,.3,1.1),40,.8,2.8);D=1.75
    def up(t):
        h.reset();h.stand();k=kf(t,(0,0),(.25,1),(.70,1),(.95,-1),(1.5,-1),(1.8,0));h.spine(4,0,-6*k);h.head(1,2*k,-34*k);h.look(0,-10*k)
        for sd,s in(('L',1),('R',-1)): hold(h,sd,(s*.17,.535,1.035),pole=(s,.4,-.7),fingers=(0,-.9,-.3),palm=(0,-.1,-1));h.curl(sd,54,30)
        h.expr({'confused':.9,'worry':.4},mouth_open=.06,eye_closure=blink(t,.2,.85));h.apply();u=t/D;shotcam(c,(lr(-.22,.10,u),lr(-1.75,-1.55,u),1.45),(0,.5,1.18),t,52,face_at(h),.9,lr(1,-1,u),42)
    return up,D
def bakery(full=1,seed=0):
    world((.55,.50,.42),.18);bw=wallbrick('bake',(.40,.33,.25),(.47,.39,.30),(.30,.25,.20));box(5,.1,2.9,bw,(0,1.25,1.45),bev=0);floor(6,6,wood((.16,.08,.04),(.08,.035,.017),1,.38,'X',.12));wd=wood((.30,.17,.09),(.17,.085,.04),1,.38);bk=wood((.40,.25,.12),(.26,.15,.07),2,.7)
    for z in(1.02,1.46,1.90): box(2.6,.42,.035,wd,(0,.98,z),bev=.006);[box(.03,.36,.05,plain((.05,.045,.04),.4,1),(x,.98,z-.04),bev=.002) for x in(-1.1,0,1.1)]
    rn=np.random.default_rng(seed);M=[loafmesh(seed=i) for i in range(3)]
    for z in(1.02,1.46,1.90):
        for i in range(4):
            x=-.98+i*.65;par([box(.54,.36,.012,bk,(0,0,.006),bev=0)]+[box(.54,.012,.085,bk,(0,s*.18,.043),bev=.003) for s in(-1,1)]+[box(.012,.36,.085,bk,(s*.27,0,.043),bev=.003) for s in(-1,1)],empty((x,.96,z+.018)))
            if full:
                for j in range(3): o=link(bpy.data.objects.new('loaf',M[(i+j)%3]));o.location=(x-.16+j*.16,.95+rn.normal(0,.01),z+.045);o.rotation_euler=(rad(8),0,rad(90+rn.normal(0,5)))
                o=link(bpy.data.objects.new('loaf',M[i%3]));o.location=(x,.95,z+.13);o.rotation_euler=(0,0,rad(80+rn.normal(0,9)))
    box(2.7,.62,.96,plain((.12,.17,.16),.5),(0,-.05,.48),bev=.008);box(2.8,.70,.045,wood((.32,.19,.10),(.20,.105,.05),1,.28),(0,-.05,.98),bev=.010)
    for x in(-.8,.8): lathe([(.02,.20),(.05,.17),(.14,.02),(.145,0),(.135,.0)],plain((.05,.09,.08),.35,.2),(x,.25,2.28),40);ball(.04,glow((1,.78,.48),14),(x,.25,2.30));area((x,.25,2.27),(x,.3,1.0),.18,22,(1,.78,.52))
def E3():
    bakery(0);pricetag((-.17,-.24,1.0025),(80,0,10),.20,.11,'bread',(('BREAD',165),),(238,232,216));area((-1.3,-1.6,2.1),(0,.4,1.2),.8,36,(1,.90,.76));P=[];rn=np.random.default_rng(3);cr=crust();[P.append(ball(.0035*rn.uniform(.5,1.4),cr,(.05+rn.normal(0,.06),-.20+rn.normal(0,.035),1.005))) for _ in range(26)];hat=par([lathe([(.0,.0),(.098,.0),(.100,.075),(.10,.08)],fabric((.72,.72,.70),700),n=64),soft(.27,.27,.17,fabric((.74,.74,.72),700),(0,0,.135),wr=.010,seed=3)],empty((.19,-.12,1.003),(0,0,10)));c=cam((0,-1,1.4),(0,.3,1.1),40,.7,3.2);D=1.75
    def up(t): u=t/D;shotcam(c,(lr(.35,.12,u),lr(-1.75,-1.45,u),lr(1.48,1.40,u)),(0,.35,1.30),t,50,(0,-.15,1.05) if t<.7 else V((0,-.15,1.05)).lerp(V((0,.9,1.4)),sm((t-.7)/.5)),.6,lr(2,-1,u),43)
    return up,D
# ---- more money, the same stuff
def F1():
    world((.30,.36,.46),.18);floor(16,16,plain((.045,.05,.055),.2));box(16,.1,7,paint((.10,.13,.14)),(0,5,3.5),bev=0);P=cashpile((0,.6,0),2.1,3.0,7500,2);R=rain(1300,bun_(),(-1.8,1.8,-1.2,2.4,5.5),3,(-2.2,1.4),3.4);h=make('guy');h.rig.location=(-.36,-2.7,0);h.rig.rotation_euler=(0,0,rad(172));area((-3.4,-4.2,4),(0,0,1),1.4,330,(1,.92,.80));area((3.6,-1,3.5),(0,.4,1),1.1,260,(.60,.78,1));c=cam((0,-1,1.4),(0,.3,1.1),40,1.5,4);D=1.35
    def up(t): R(t);g=sm(t/1.3);P(lr(2.1,3.0,g),t*.18,lr(.62,1,g),lr(.7,1,g));h.reset();h.stand();h.head(-16,0,-8);h.spine(-4,0,0);h.apply();u=t/D;shotcam(c,(lr(.55,.25,u),lr(-5.6,-6.0,u),lr(1.1,1.5,u)),(0,-.4,lr(1.25,1.45,u)),t,50,(0,-1,1.3),1.0,lr(-2,1,u),44)
    return up,D
def F2():  # one loaf, four rich people
    world((.45,.52,.6),.2);s=shelfmat();box(2.6,.5,.03,s,(0,.1,1.0),bev=.004);box(2.6,.5,.03,s,(0,.1,1.52),bev=.004);box(2.6,.03,2.6,plain((.40,.41,.40),.5),(0,.36,.65),bev=0);box(2.6,.5,.03,s,(0,.1,.50),bev=.004);box(2.6,.008,.05,plain((.62,.50,.10),.5),(0,-.155,.50),bev=0);box(2.6,.008,.05,plain((.62,.50,.10),.5),(0,-.155,1.0),bev=0);[box(.07,.004,.036,plain((.75,.75,.72),.5),(x,-.161,1.0),bev=0) for x in(-.62,-.22,.18,.58)];loaf((0,.04,1.015),8,1,1.15);area((-1.0,-1.5,2.1),(0,0,1.05),.6,30,(1,.92,.80));area((1.2,-1.1,1.3),(0,0,1.05),.5,12,(.65,.8,1));area((0,-.2,1.49),(0,.05,1.0),.35,5,(1,.93,.82))
    H=[];B=[]
    for n,x,y,rz in(('guy',-.37,-.74,166),('friend',.39,-.78,194)): h=make(n);h.rig.location=(x,y,-.28);h.rig.rotation_euler=(0,0,rad(rz));H.append(h)
    B=[bundle() for _ in range(2)];c=cam((0,-1,1.4),(0,.3,1.1),40,.6,3.2);D=2.25
    def up(t):
        for i,h in enumerate(H):
            s=(-1,1)[i];g=1-sm((t-.42-.08*i)/.55);h.rig.location.x=s*.38+s*.75*g;k=sm((t-.98-.08*i)/.30);j=math.sin(t*17+i)*.006*k;h.reset();h.stand();h.spine(6+8*k,0,0);sd='R' if i==0 else 'L';w=V((s*(.46+.75*g),-.52,.98)).lerp(V((s*.190+j,.0,1.085)),k);hold(h,sd,w,pole=(s*.6,-.6,-.5),fingers=(-s*.93,.35,-.10),palm=(-s*.12,.2,-1));h.curl(sd,lr(10,40,sm((t-1.18)/.15)),18)
            sd2='L' if i==0 else 'R';q=sm((t-1.2-.12*i)/.3);w2=V((s*(.55+.75*g),-.60,1.05)).lerp(V((s*.36,-.42,1.20)),q);hold(h,sd2,w2,pole=(s*.5,-.6,-.5),fingers=(-s*.75,.62,.15),palm=(-s*.3,.2,-1));h.curl(sd2,42,28);B[i].location=w2+V((-s*.095,.05,-.018));B[i].rotation_euler=(0,0,rad(-s*35));h.apply()
        u=t/D;shotcam(c,(lr(.10,-.05,u),lr(-1.00,-2.20,sm((t-.15)/1.0)),lr(1.20,1.62,sm((t-.15)/1.0))),(0,.03,lr(1.07,1.10,u)),t,lr(40,44,u),(0,-.02,1.08),.5+1.2*(t>.95),lr(-2,1,u),45)
    return up,D
# ---- prices
def G1():  # the price spins up
    bakery(0,1);T_=['$4','$9','$25','$60','$140','$300','$700'];loaf((-.075,-.08,1.003),12,1);e=empty((.125,-.235,1.003),(0,0,-10));W,H=.155,.10;m=plain((.05,.05,.06),.5);par([box(W+.006,.004,H+.006,m,(0,0,H/2+.01),bev=.0015),box(.08,.05,.008,m,(0,.01,.004),bev=.002)],e);Q=[pic(W,H,sign('pr%d'%i,((q,250),),700,452,(248,214,60) if i<4 else (236,70,44),(24,24,26) if i<4 else (255,250,240)),(0,-.0032,H/2+.01)) for i,q in enumerate(T_)];par(Q,e);area((-.7,-1.1,1.6),(0,-.1,1.05),.3,9,(1,.90,.76));area((.9,-.6,1.4),(0,-.1,1.05),.3,6,(.65,.8,1));c=cam((0,-1,1.4),(0,.3,1.1),40,.6,3.2);D=2.3;S=[.0,.55,.85,1.10,1.32,1.52,1.72]
    def up(t):
        i=max(j for j,s in enumerate(S) if t>=s or j==0);[setattr(q,'hide_render',j!=i) for j,q in enumerate(Q)];d=t-S[i] if i else 9;k=.80+.045*i+.14*math.exp(-d*11);e.scale=(k,k,k);e.rotation_euler=(0,rad(6*math.exp(-d*9)*math.sin(d*50)),rad(-10));u=t/D;shotcam(c,(lr(-.02,.05,u),lr(-1.36,-1.26,u),lr(1.24,1.20,u)),(.022,-.12,lr(1.075,1.085,u)),t,38,(.10,-.2,1.06),.3+.35*i*math.exp(-d*8),lr(2,-2,u),46)
    return up,D
def G2():  # hundreds of dollars for a burger
    kitchen_=diner();h=make('guy');h.rig.location=(0,.60,-.42);lathe([(0,0),(.075,0),(.115,.010),(.118,.014),(.075,.006),(0,.005)],plain((.72,.72,.70),.2,0,.6),(-.045,-.10,.76),64);burger((-.045,-.10,.766),1.12);q=empty((.085,-.235,.76),(0,0,-10));W,H=.105,.068;m=plain((.05,.05,.06),.5);par([box(W+.006,.004,H+.006,m,(0,0,H/2+.01),bev=.0015)],q);a=pic(W,H,sign('b5',(('$5',280),),700,452,(248,214,60),(24,24,26)),(0,-.0032,H/2+.01));b=pic(W,H,sign('b480',(('$480',250),),700,452,(236,70,44),(255,250,240)),(0,-.0032,H/2+.01));par([a,b],q);area((-.5,-.8,1.4),(0,-.1,.8),.25,5,(1,.88,.70));c=cam((0,-1,1.4),(0,.3,1.1),40,.6,2.8);D=2.8
    def up(t):
        f=t>1.16;a.hide_render=bool(f);b.hide_render=not f;k=cl((t-1.02)/.28);q.rotation_euler=(0,0,rad(-16+360*sm(k)));q.scale=[1+.15*sm(k)]*3;s=sm((t-1.25)/.18);h.reset();sit(h);h.spine(lr(10,2,s),0,0);h.head(lr(9,3,s),0,lr(0,-5,s));h.look(lr(6,12,s),lr(0,-4,s))
        for sd,x in(('L',1),('R',-1)): hold(h,sd,V((x*.20,.12,.80)).lerp(V((x*.27,.20,.93)),s),pole=(x,.5,-.5),fingers=V((-x*.8,-.6,-.05)).lerp(V((x*.2,-.5,.8)),s),palm=V((0,0,-1)).lerp(V((-x*.2,-1,0)),s));h.curl(sd,18,10)
        h.expr({'smile':.8*(1-s),'shock':1.15*s},mouth_open=.22*s,eye_closure=blink(t,.5));h.apply();u=t/D;r=sm((t-1.35)/.3);shotcam(c,(lr(-.08,.03,u),lr(-.90,-.83,u),lr(1.03,1.06,u)),(.025,.05,lr(.92,.95,u)),t,47,V((.05,-.14,.82)).lerp(face_at(h),r),.4+2*math.exp(-max(0,t-1.16)*8)*f,lr(-2,1,u),47)
    return up,D
def diner():
    world((.42,.50,.60),.18);wall(5,2.8,paint((.36,.10,.07)),(0,1.7,0),0,None,plain((.5,.48,.42),.5));box(5,.03,1.0,plain((.50,.48,.42),.35),(0,1.62,.5),bev=0);wall(5,2.8,paint((.36,.10,.07)),(-2.2,0,0),90);floor(6,6,plain((.12,.11,.10),.3));box(1.5,.75,.045,plain((.50,.47,.40),.25,0,.3),(0,.03,.7375),bev=.015,seg=3);box(1.52,.77,.02,plain((.6,.6,.62),.2,1),(0,.03,.735),bev=.008);box(1.5,.28,1.05,fabric((.05,.16,.17),500),(0,1.12,.55),bev=.10,seg=5);frame(.5,.5,TXT+'pic2.png',(-.55,1.66,1.78));frame(.5,.5,TXT+'pic3.png',(.45,1.66,1.78))
    area((-1.4,-1.3,2.1),(0,.4,1.1),.9,44,(1,.90,.76));area((1.6,.3,1.9),(0,.5,1.1),.7,36,(.60,.78,1));cyl(.030,.034,.13,plain((.50,.03,.02),.3,0,.4),(-.24,.12,.825))
# ---- eight quadrillion
def city(seed=0,R=900,hole=300):  # blocks with windows, metres
    f=MY+'windows.png'
    if not os.path.exists(f):
        rn=np.random.default_rng(1);im=Image.new('RGB',(512,512),(112,118,126));d=ImageDraw.Draw(im)
        for j in range(16):
            for i in range(16): v=int(rn.integers(34,74));d.rectangle((i*32+6,j*32+7,i*32+26,j*32+27),fill=(v,v+10,v+22))
        im.save(f)
    m,t,b=newmat('win');Nn=t.nodes;L=t.links;tc=Nn.new('ShaderNodeTexCoord');mp=Nn.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=(1/56,)*3;L.new(tc.outputs['Object'],mp.inputs[0]);a=Nn.new('ShaderNodeTexImage');a.image=bpy.data.images.load(f,check_existing=True);a.projection='BOX';L.new(mp.outputs[0],a.inputs[0]);oi=Nn.new('ShaderNodeObjectInfo');mx=Nn.new('ShaderNodeMix');mx.data_type='RGBA';mx.blend_type='MULTIPLY';mx.inputs['Factor'].default_value=1;r=Nn.new('ShaderNodeValToRGB');E=r.color_ramp.elements;E[0].color=(.55,.48,.40,1);E[1].color=(.75,.85,1,1);q=E.new(.5);q.color=(.9,.86,.8,1);L.new(oi.outputs['Random'],r.inputs[0]);L.new(a.outputs[0],mx.inputs[6]);L.new(r.outputs[0],mx.inputs[7]);L.new(mx.outputs[2],b.inputs['Base Color']);b.inputs['Roughness'].default_value=.35
    rn=np.random.default_rng(seed);g=64;n=int(R/g)
    for i in range(-n,n+1):
        for j in range(-n,n+1):
            x,y=i*g,j*g
            if abs(x)<hole and abs(y)<hole or math.hypot(x,y)>R: continue
            h=float(np.clip(18+90*rn.random()**2.5*(1.6-math.hypot(x,y)/R)+(rn.random()<.05)*rn.uniform(60,160),14,260));w,d_=rn.uniform(30,48,2);o=box(1,1,1,m,(x+rn.normal(0,3),y+rn.normal(0,3),h/2),bev=0);o.data.transform(__import__('mathutils').Matrix.Diagonal((w,d_,h,1)))
    box(2*R+5000,2*R+5000,1,plain((.10,.115,.10),.95),(0,0,-.5),bev=0)
def H1():  # at the foot of a wall of money
    sky(38,-150,sun=3.4);box(200,60,.1,asphalt(),(0,0,-.05),bev=0);m=cashwall();m.node_tree.nodes[m['map']].inputs['Scale'].default_value=(1/1.15,)*3;box(120,40,120,m,(0,26,60),bev=0);scatter(260,(-6,6,2.5,5.8),0,3);h=make('guy');h.rig.location=(0,1.6,0);h.rig.rotation_euler=(0,0,rad(172));c=cam((0,-1,1.4),(0,.3,1.1),40,2,8);D=1.95
    def up(t): h.reset();h.stand();k=sm(t/1.4);h.spine(-6*k,0,0);h.head(-26*k,0,6);h.apply();u=t/D;shotcam(c,(lr(.55,.40,u),lr(-1.9,-2.6,u),lr(1.3,.55,u)),(0,4,lr(1.5,6.2,sm(u))),t,lr(48,62,u),(0,2,1.7),.9,lr(-2,0,u),48)
    return up,D
def H2():  # the cube would be 450 metres wide
    sky(34,-140,sun=3.6,clouds=.5);city(1,1500,300);m=cashwall();m.node_tree.nodes[m['map']].inputs['Scale'].default_value=(1/62,)*3;box(454,454,454,m,(0,0,227),bev=2);c=cam((0,-1,1.4),(0,.3,1.1),40,2,22);c.data.clip_end=20000;D=2.3
    def up(t): u=sm(t/D*.9+.05);a=rad(lr(-38,-14,u));r=lr(1050,1500,u);shotcam(c,(r*math.sin(a),-r*math.cos(a),lr(120,470,u)),(0,0,lr(235,190,u)),t,lr(50,46,u),(0,-227,200),0,lr(-2,0,u),49)
    return up,D
def I1():  # one year of everything, against sixty-five of them
    world((.40,.48,.60),.22);floor(60,60,plain((.05,.055,.065),.16,0,.2));box(60,.1,30,paint((.09,.12,.15)),(0,14,15),bev=0);m=cashwall();m.node_tree.nodes[m['map']].inputs['Scale'].default_value=(1/.55,)*3;g=plain((.62,.36,.07),.25,1);a=box(.94,.94,.94,g,(-1.75,0,.47),bev=.02);f=sign('oneyear',(('EVERYTHING WE',78),('MAKE IN A YEAR',78)),900,260,(238,234,222),(28,32,40));pic(1.30,.375,f,(-1.75,-.62,.19),(80,0,0));f2=sign('mill',(('A MILLION EACH',88),),900,260,(238,234,222),(28,32,40));pic(1.30,.375,f2,(.75,-.62,.19),(80,0,0));B=[]
    for i in range(65): x=.25+(i%5%2)*1.0;B.append((i,box(.94,.94,.94,m,(0,0,0),bev=.02)))
    pos=[(.25+(i%2)*1.0,(i//2%2)*1.0,(i//4)+.47) for i in range(65)];area((-6,-9,9),(0,0,5),2.4,2600,(1,.92,.80));area((7,-4,8),(1,0,6),2,1900,(.6,.78,1));c=cam((0,-1,1.4),(0,.3,1.1),40,2,8);D=2.1
    def up(t):
        for i,o in B: s=.12+1.45*(i/65)**.75;k=cl((t-s)/.16);x,y,z=pos[i];o.location=(x,y,z+(1-k)**2*1.6);o.hide_render=bool(k<=0)
        k=sm((t-.15)/1.6);shotcam(c,(lr(-.6,-.9,k),lr(-6.6,-23,k),lr(1.6,6.2,k)),(lr(-.4,-.2,k),0,lr(1.0,8.2,k)),t,lr(46,50,k),(0,0,3),1.0,lr(-1.5,.5,k),50)
    return up,D
def I2():  # everything the whole world makes
    s=V((-.65,-.60,.35)).normalized();SP_.stars(1.0,SP_.galaxy(20,30,50));e=SP_.earth(1,(0,0,0),s);SP_.sunlight(s,4.6);ob=stash(bundle());rn=np.random.default_rng(3);n=900;A=rn.uniform(0,6.283,n);r=rn.uniform(1.45,2.0,n);z=rn.normal(0,.035,n);S=np.full(n,.62);o=instances(np.zeros((n,3)),np.tile([1.,0,0,0],(n,1)),ob,S);ax=rn.normal(0,1,(n,3));w=rn.uniform(-1.5,1.5,n);c=cam((0,-1,1.4),(0,.3,1.1),40,2,11);D=2.3;T_=empty((0,0,0),(14,-16,0));o.parent=T_
    def up(t): setpts(o,np.stack([r*np.cos(A+t*.35),r*np.sin(A+t*.35),z],-1),spinq(ax,w*t+A));u=t/D;e.rotation_euler=SP_.face(-60-9*t,16);shotcam(c,(lr(.5,-.2,u),lr(-6.0,-5.2,u),lr(1.3,1.0,u)),(0,0,0),t,46,(0,-1,0),0,lr(-3,2,u),51)
    return up,D
# ---- money has died before
def J():
    world((.20,.26,.36),.30);gr=soil();box(60,60,.1,gr,(0,0,-.05),bev=0);lawn(-3.2,3.2,-2.2,4.5,0,330,(0,-.6,3.2));st=bricks('grave',(.30,.31,.31),(.36,.37,.36),(.30,.30,.30),9,9,.001,.9,.9,.03,'Object')
    def slab(w,h,loc,rz=0):
        n=28;p=[(-w/2,0)]+[(-w/2*math.cos(math.pi*i/n),h-w/2+w/2*math.sin(math.pi*i/n)) for i in range(n+1)]+[(w/2,0)];d=.075;v=[(x,-d,z) for x,z in p]+[(x,d,z) for x,z in p];k=len(p);F=[tuple(range(k)),tuple(range(2*k-1,k-1,-1))]+[(i,i+k,(i+1)%k+k,(i+1)%k) for i in range(k)];me=bpy.data.meshes.new('gs');me.from_pydata(v,[],F);me.validate();o=obj(me,st,loc,(rn_.normal(0,3),rn_.normal(0,3),rz));bv=o.modifiers.new('b','BEVEL');bv.width=.012;bv.segments=3;bv.limit_method='ANGLE';return o
    rn_=np.random.default_rng(4);slab(.86,1.16,(0,0,0)).rotation_euler=(rad(-2),0,0);f=sign('rip',(('R.I.P.',170),('MONEY',150),('1923 · 2008',84)),700,620,(150,152,150),(38,40,42),None,'DejaVuSerif-Bold');im=Image.open(f).convert('L').point(lambda v:255 if v<95 else 0);Image.merge('RGBA',[Image.new('L',im.size,v) for v in(26,28,30)]+[im]).save(MY+'ripa.png');p=pic(.70,.62,MY+'ripa.png',(0,-.083,.66),(88,0,0),r=.9);t_=p.data.materials[0].node_tree;ti=[q for q in t_.nodes if q.type=='TEX_IMAGE'][0];t_.links.new(ti.outputs['Alpha'],t_.nodes['Principled BSDF'].inputs['Alpha'])
    for i in range(9): slab(.7,.8+.2*(i%3)*.5,((i%3-1)*2.2+(.7 if i//3%2 else -.5),2.2+(i//3)*1.8,0),rn_.normal(0,9))
    for x,y,s_ in((-3.4,7,3),(3.8,8,5),(.6,10.5,7)): tree((x,y,0),6.5,2.0,seed=s_)
    P=cashpile((0,-.42,0),.26,.62,170,3);P(.62,0);W=[note(MY+'bill.png',BW,BD,bend=.014) for _ in range(9)];area((-2.6,-2.6,3.0),(0,0,.7),.8,95,(.62,.76,1));area((1.6,1.6,1.8),(0,0,.8),.5,60,(1,.72,.42));area((-.5,-2.4,.7),(0,0,.6),.5,9,(1,.88,.7));b=box(9,9,2.2,None,(0,1.6,1.1),bev=0);m=bpy.data.materials.new('fog');m.use_nodes=True;n=m.node_tree;n.nodes.clear();o_=n.nodes.new('ShaderNodeOutputMaterial');vs=n.nodes.new('ShaderNodeVolumeScatter');vs.inputs['Density'].default_value=.045;n.links.new(vs.outputs[0],o_.inputs[1]);b.data.materials.append(m);c=cam((0,-1,1.4),(0,.3,1.1),40,1.2,3.5);D=2.85
    def up(t):
        for i,q in enumerate(W): u=t*.55+i*.37;x=(u*1.5+i*.6)%4.4-2.2;q.location=(x,-.5+.5*math.sin(i*2.1)-.25*(i%3),.25+.32*abs(math.sin(u*2.3+i))+.05*i);q.rotation_euler=(u*3+i,u*4.1,u*2+i)
        u=t/D;shotcam(c,(lr(-.42,.12,u),lr(-2.75,-2.15,u),lr(.55,.80,u)),(0,0,lr(.72,.70,u)),t,44,(0,-.1,.7),.8,lr(-2.5,1,u),52)
    return up,D
def barrow():
    m=plain((.07,.10,.09),.45);wd=wood((.22,.12,.06),(.12,.06,.03),1,.6);e=empty();v=[(-.24,-.42,.36),(.24,-.42,.36),(.24,.30,.36),(-.24,.30,.36),(-.34,-.62,.66),(.34,-.62,.66),(.34,.40,.66),(-.34,.40,.66)];me=bpy.data.meshes.new('t');me.from_pydata(v,[],[(3,2,1,0),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)]);o=obj(me,m);s=o.modifiers.new('s','SOLIDIFY');s.thickness=.014;P=[o]
    def rod(a,b,r,mt): a,b=V(a),V(b);q=cyl(r,r,(b-a).length,mt,n=12);q.location=(a+b)/2;q.rotation_euler=(b-a).to_track_quat('Z','Y').to_euler();P.append(q)
    for s in(-1,1): rod((s*.17,-.98,.20),(s*.345,.34,.56),.021,wd);rod((s*.345,.33,.557),(s*.30,1.02,.86),.021,wd);rod((s*.24,.28,.40),(s*.27,.36,.02),.017,m);rod((s*.18,-.92,.20),(s*.02,-.92,.20),.013,m)
    w=empty((0,-.92,.20));par([lathe([(.165,-.03),(.20,-.028),(.20,.028),(.165,.03),(.165,-.03)],m,n=48)]+[box(.33,.02,.02,wd,(0,0,0),(0,0,i*45),bev=0) for i in range(4)],w);w.rotation_euler=(0,rad(90),0);P.append(w);par(P,e);e['wheel']=w.name;return e
def K1():  # Germany, 1923
    marks();world((.52,.56,.62),.55);cb=bricks('cobble',(.16,.155,.15),(.24,.23,.22),(.07,.065,.06),.17,.12,.018,.9,1.0,.02,'Object');box(40,40,.1,cb,(0,0,-.05),bev=0);C=[((.32,.16,.10),(.40,.21,.13)),((.42,.36,.26),(.50,.43,.32)),((.26,.22,.20),(.33,.28,.25))];dk=plain((.045,.05,.05),.3);fr=plain((.34,.32,.27),.6)
    for i in range(6):
        x=-9+i*3.7;h=7+(i*37%5)*.5;box(3.68,3,h,wallbrick('w%d'%(i%3),*C[i%3]),(x,5.2,h/2),bev=0);box(3.72,.25,.16,fr,(x,3.68,3.1),bev=.01);box(1.7,.06,1.75,dk,(x+.55,3.69,1.45),bev=0);box(.95,.06,2.25,wood((.13,.06,.03),(.07,.03,.015),1,.5,'Z'),(x-1.1,3.69,1.13),bev=.01);[box(.09,.10,1.95,fr,(x+.55+q*.9,3.68,1.45),bev=.005) for q in(-1,0,1)]
        for z in(4.2,6.0):
            for q in(-.9,.9): box(.95,.06,1.3,dk,(x+q,3.69,z),bev=0);box(1.1,.12,.08,fr,(x+q,3.66,z-.70),bev=.005);box(.05,.08,1.3,fr,(x+q,3.67,z),bev=0);box(.95,.08,.05,fr,(x+q,3.67,z+.15),bev=0)
    box(40,1.5,.14,bricks('pv',(.26,.25,.24),(.33,.32,.30),(.12,.12,.11),.6,.6,.012,.8,.6,.012,'Object'),(0,2.95,.07),bev=.01);h=make('doc');k=fabric((.055,.05,.045),500);hat=par([lathe([(.0,.108),(.060,.105),(.088,.085),(.098,.03),(.100,.0),(.150,-.006),(.158,.006),(.152,.012),(.102,.012)],k,n=64),cyl(.1012,.1012,.026,plain((.02,.018,.016),.5),(0,0,.022),n=64)],empty());e=barrow();P=livepile((0,-.10,.70),900,bun_(),lambda x,y,*g:.36*np.exp(-(x/.19)**4-(y/.30)**4)*(1+.10*rough(x,y,.2,2)),(0,2*math.pi),3,18,.05,GR,0);P(.295,0);par(P.objs,e);P.objs[1].hide_render=True;F_=notes_(2,(-.3,.3,-.4,.4,-60,-59),5,(-1,2.4),1.4);area((-3,-4.5,4.2),(0,0,1.1),1.8,240,(1,.93,.82));area((3.6,-1,3.2),(0,0,1.1),1.4,120,(.72,.84,1));c=cam((0,-1,1.4),(0,.3,1.1),40,1.5,3.2);D=2.6
    def up(t):
        x=1.5-.85*t;h.rig.location=(x+.30,.10,0);h.rig.rotation_euler=(0,0,rad(-62));walk(h,t*.85,step=.24,lift=.07,arms=.05,lean=11);R=h.rig.rotation_euler.to_matrix();e.location=V(h.rig.location)+R@V((0,-1.27,.05));e.rotation_euler=(rad(-1.5),rad(1.2*math.sin(t*9)),rad(-62));bpy.data.objects[e['wheel']].rotation_euler=(-t*4.2,0,0) if False else (0,rad(90),0)
        for sd,s in(('L',1),('R',-1)): h.arm(sd,V((s*.305,-.235,.950)),pole=(s,.5,-.2),fingers=(0,-.35,-.93),palm=(-s,0,0));h.curl(sd,62,34)
        h.head(3,0,-10);h.look(2,-6);h.expr({'tired':.6,'sad':.35},eye_closure=blink(t,.9));h.apply();q,p=h.fk('head');M=(R.to_4x4()@q.to_matrix().to_4x4());hat.location=V(h.rig.location)+R@(p+q@(V((0,h.eyeh.y+.085,h.eyeh.z+.062))-h.H['head']));hat.rotation_euler=(M.to_3x3()@__import__('mathutils').Euler((rad(-7),0,0)).to_matrix()).to_euler();F_(t)
        u=t/D;shotcam(c,(x-1.05+.25*u,lr(-3.4,-3.1,u),1.30),(x-.14,.0,lr(1.02,1.05,u)),t,50,face_at(h),1.0,lr(1,-1,u),53)
    return up,D
def K2():  # a loaf for billions
    marks();bakery(0,2);loaf((-.02,-.13,1.003),14,2,1.05);e=empty((.0,.14,1.055),(0,0,-3));wd=wood((.20,.11,.055),(.11,.055,.027),1,.5);f=sign('mark',(('BREAD',150),('200 000 000 000',90,(255,226,120)),('MARK',120)),1000,560,(28,32,30),(232,230,220),None,'DejaVuSerif-Bold');par([box(.50,.02,.29,wd,(0,0,.155),(-8,0,0),bev=.004),pic(.465,.26,f,(0,-.0125,.156),(82,0,0),r=.85)],e);area((-.7,-1.2,1.75),(0,-.1,1.08),.3,10,(1,.88,.70));area((.9,-.7,1.4),(0,-.1,1.05),.3,6,(.65,.8,1));c=cam((0,-1,1.4),(0,.3,1.1),40,.6,3.6);D=3.1;B=bundle();n=7;S=[bundle() for _ in range(n)]
    def up(t):
        for i,b in enumerate(S): k=cl((t-1.15-.17*i)/.15);x,y=(-.105,.110)[i%2],-.265;b.location=(x+.004*math.sin(i*5),y+.004*math.cos(i*3),1.0025+BH/2+(i//2)*BH*1.03+.16*(1-k)**1.5);b.rotation_euler=(0,0,rad((8,-6)[i%2]+3*math.sin(i*2)));b.hide_render=bool(k<=0)
        B.location=(0,0,-50);u=t/D;shotcam(c,(lr(-.10,.05,u),lr(-1.20,-1.08,u),lr(1.27,1.23,u)),(.0,-.03,1.115),t,45,(.0,-.06,1.10),.4,lr(-2,1,u),54)
    return up,D
def K3():  # towers of worthless cash
    marks();world((.52,.56,.62),.35);cb=bricks('cobble',(.16,.155,.15),(.24,.23,.22),(.07,.065,.06),.17,.12,.018,.9,1.0,.02,'Object');box(40,40,.1,cb,(0,0,-.05),bev=0);box(14,.4,5,wallbrick('w1',(.32,.16,.10),(.40,.21,.13)),(0,3.4,2.5),bev=0);box(14,.2,.3,plain((.24,.23,.22),.8),(0,3.15,.15),bev=.01)
    h=make('randy',age=10,height=.5,muscle=.4,weight=.45,outfit='male_casualsuit06',tex={'male_casualsuit06':'tee_navy.jpg'});h.rig.location=(.19,.10,0);h.rig.rotation_euler=(0,0,rad(-48));ob=bun_();X=[];A=[];n=66
    for z in range(n):
        for j in range(2):
            for i in range(2): a=(z%2)*math.pi/2;x,y=(i-.5)*BW*1.02,(j-.5)*BD*1.05;X.append((-.22+x*math.cos(a)-y*math.sin(a)+.004*math.sin(z*3+i),-.12+x*math.sin(a)+y*math.cos(a)+.004*math.cos(z*5+j),BH/2+z*BH*1.03));A.append(a+.03*math.sin(z*7+i+j))
    X+=[(-.62+.17*(i%2),.35+.08*(i//2%2),BH/2+(i//4)*BH*1.03) for i in range(44)];A+=[.2+.04*math.sin(i*3) for i in range(44)];cash(X,yaw(A));top=n*BH*1.03;b=bundle();area((-2.6,-3.4,3.2),(0,0,.8),1.4,150,(1,.92,.80));area((2.6,-1.2,2.4),(0,0,.8),1,70,(.7,.83,1));c=cam((0,-1,1.4),(0,.3,1.1),40,1.2,3.2);D=2.65;z=h.hgt
    def up(t):
        h.reset();h.stand();k=sm((t-.35)/.7);r=sm((t-1.35)/.4);p=V((-.02,-.06,.62)).lerp(V((-.22,-.12,top+BH/2+.05*(1-sm((t-1.05)/.2)))),k);b.location=p;b.rotation_euler=(0,0,rad(lr(-30,4,k)));h.spine(6,0,0);h.head(lr(12,3,k)-6*r,0,-4+lr(0,34,r));h.look(4,0)
        for sd,s in(('L',1),('R',-1)): d=V((.79,.0,0))*0+V((.075 if s>0 else .02,.085 if s>0 else -.105,.0));w=p+(V((.060,.110,.012)) if s<0 else V((.060,-.120,.012)));g=V((.12*s+.38,-.34,.62)).lerp(V((.38+s*.2,-.02,.60)),1);hold(h,sd,w.lerp(V((.16+.17*s,.02-.19*s,z*1.17+.03*math.sin(t*14))),r),pole=(s*.3+.5,.6,-.6),fingers=V((-1,-.35 if s>0 else .15,-.05)).lerp(V((.1*s,-.15*s,1)),r),palm=V((.1,-.9*s,-.4)).lerp(V((-.5,-.9,0)),r));h.curl(sd,lr(24,60,r),lr(14,34,r))
        h.expr({'grin':1.0*max(.35,r)},mouth_open=.18*r,eye_closure=blink(t,.5,2.0));h.apply();u=t/D;shotcam(c,(lr(-.30,-.10,u),lr(-2.25,-2.0,u),lr(.55,.85,u)),(.01,0,lr(.68,.78,u)),t,48,(-.05,-.1,.6),.8,lr(-1.5,1,u),55)
    return up,D
# ---- a hundred trillion
def L1():  # hot off the press
    world((.38,.44,.52),.18);floor(8,8,plain((.09,.095,.10),.4));box(8,.1,4,paint((.12,.15,.16)),(0,3,2),bev=0);gm=plain((.05,.12,.11),.4,.2);st=plain((.55,.56,.58),.18,1);[box(.10,1.5,1.05,gm,(s*.62,.35,.62),bev=.03,seg=3) for s in(-1,1)];R=[cyl(.125,.125,1.14,st,(0,y,z),(0,90,0),64) for y,z in((-.15,1.0),(.16,.86),(.42,1.02))]+[cyl(.05,.05,1.14,plain((.06,.03,.02),.3),(0,-.15,1.19),(0,90,0),48)];tp=trillion();W,H=.29,.14;V_=[];F=[];U=[];path=[(1.2,1.05),(.42,.88),(.16,1.0),(-.15,.86),(-.45,.80),(-1.3,.74)];Ln=2.9;ny=80
    ys=np.interp(np.linspace(0,1,ny),np.linspace(0,1,6),[p[0] for p in path]);zs=np.interp(np.linspace(0,1,ny),np.linspace(0,1,6),[p[1] for p in path]);from_=np.concatenate([[0],np.cumsum(np.hypot(np.diff(ys),np.diff(zs)))])
    me=bpy.data.meshes.new('web');me.from_pydata([(x,ys[i],zs[i]) for i in range(ny) for x in(-.44,.44)],[],[(2*i,2*i+1,2*i+3,2*i+2) for i in range(ny-1)]);ul=me.uv_layers.new();m,t,b=newmat('web');a=t.nodes.new('ShaderNodeTexImage');a.image=bpy.data.images.load(tp,check_existing=True);tc=t.nodes.new('ShaderNodeTexCoord');mp=t.nodes.new('ShaderNodeMapping');t.links.new(tc.outputs['UV'],mp.inputs[0]);t.links.new(mp.outputs[0],a.inputs[0]);t.links.new(a.outputs[0],b.inputs['Base Color']);b.inputs['Roughness'].default_value=.6
    for l in me.loops: i,s=divmod(l.vertex_index,2);ul.data[l.index].uv=(s*3,-from_[i]/H*-1*-1)
    o=obj(me,m,smooth=True);area((-1.6,-2.0,2.4),(0,0,.95),.6,60,(1,.90,.74));area((1.7,-.6,2.0),(0,0,.95),.6,50,(.60,.80,1));c=cam((0,-1,1.4),(0,.3,1.1),40,.8,3.0);D=1.85
    def up(t): mp.inputs['Location'].default_value=(0,-t*1.15/H*-1,0);[(setattr(r,'rotation_mode','ZYX'),setattr(r,'rotation_euler',(0,rad(90),t*9*(-1)**i))) for i,r in enumerate(R)];u=t/D;shotcam(c,(lr(-.34,.12,u),lr(-1.75,-1.55,u),lr(1.36,1.28,u)),(0,-.25,.90),t,46,(0,-.55,.82),.8,lr(3,-2,u),56)
    return up,D
def L2():  # count the zeros
    desk();o=note(trillion(),bend=.004);o.location=(0,0,.009);[setattr(q,'location',(.004*i-.01,.006*i+.004,.0015*i-.002)) or setattr(q,'rotation_euler',(0,0,rad(3*i-7))) for i,q in enumerate([note(trillion(),bend=.003) for _ in range(4)])];area((-.4,-.3,.5),(0,0,0),.25,4.2,(1,.90,.74));area((.5,.2,.35),(0,0,0),.2,2.0,(.65,.8,1));c=cam((0,-1,1.4),(0,.3,1.1),40,.4,4);D=2.35
    def up(t): k=sm((t-.15)/1.0);r=sm((t-1.25)/.8);shotcam(c,V((lr(-.030,.045,k),-.075,.060)).lerp(V((.0,-.20,.235)),r),V((lr(-.022,.045,k),.006,.004)).lerp(V((0,.004,0)),r),t,lr(38,50,r),V((lr(-.02,.045,k),.006,.006)).lerp(V((0,0,.005)),r),.12,lr(-5,1,u_(t,D)),57)
    return up,D
def u_(t,D): return t/D
def M1():  # delighted
    diner();h=make('guy');h.rig.location=(0,.60,-.42);o=note(trillion(),bend=.006);c=cam((0,-1,1.4),(0,.3,1.1),40,.6,2.6);D=2.05
    def up(t):
        h.reset();sit(h);s=math.sin(t*8);h.spine(7,2*s,0);k=sm((t-1.15)/.35);h.head(lr(6,-2,k),2*s,3);h.look(lr(9,1,k),0);w=V((0,.15+.02*k,lr(1.07,.985,k)));o.location=w+V((0,-.045,.055));o.rotation_euler=(rad(84),0,rad(2*s))
        for sd,x in(('L',1),('R',-1)): hold(h,sd,w+V((x*.105,.045,-.062)),pole=(x,.4,-.8),fingers=(-x*.42,-.45,.80),palm=(-x*.35,-.92,-.1));h.curl(sd,44,34)
        h.expr({'grin':1.1,'shock':.25*(1-k)},eye_opened_up=.35,mouth_open=.24+.12*talk(t),eye_closure=blink(t,1.05));h.apply();u=t/D;shotcam(c,(lr(.10,-.04,u),lr(-.88,-.74,u),1.22),(0,.25,lr(1.19,1.20,u)),t,40,face_at(h).lerp(o.location,.5),.6,lr(2,-1,u),58)
    return up,D
def tenart():
    f=MY+'ten.png'
    if not os.path.exists(f):
        a=np.asarray(Image.open(MY+'bill.png').convert('RGB'));im=Image.fromarray(np.median(a.reshape(-1,3)[::97],axis=0).astype('uint8').reshape(1,1,3)).resize((1200,int(1200*BD/BW)));d=ImageDraw.Draw(im);w,h=im.size;G=(40,72,46)
        for i in range(18): d.ellipse((w/2-60-i*16,h/2-40-i*11,w/2+60+i*16,h/2+40+i*11),outline=(142,164,136),width=3)
        d.rectangle((16,16,w-16,h-16),outline=G,width=8);[d.text(p,'10',font=FT(120,'DejaVuSerif-Bold'),fill=G,anchor='mm') for p in((130,105),(w-130,105),(130,h-105),(w-130,h-105))];d.text((w/2,h/2),'TEN BUCKS',font=FT(96,'DejaVuSerif-Bold'),fill=G,anchor='mm');im.save(f)
    return f
def M2():  # ... worth three tens
    desk();o=note(trillion(),bend=.004);o.location=(0,.062,.006);T_=[note(tenart(),BW*.92,BD*.92,bend=.004) for _ in range(3)];eq=pic(.030,.030,sign('eq',(('=',420),),400,400,(236,228,206),(170,30,24)),(0,.0065,.0015),(0,0,0));area((-.4,-.4,.55),(0,0,0),.25,5.2,(1,.90,.74));area((.5,.3,.4),(0,0,0),.2,2.4,(.65,.8,1));c=cam((0,-1,1.4),(0,.3,1.1),40,.4,5);D=1.65
    def up(t):
        for i,q in enumerate(T_): k=cl((t-.28-.26*i)/.16);q.location=((i-1)*.022,-.056-.009*i,.006+.0075*i+.10*(1-k)**1.6);q.rotation_euler=(rad(18*(1-k)),0,rad((-9,3,12)[i]));q.hide_render=bool(k<=0)
        u=t/D;shotcam(c,(lr(-.03,.02,u),lr(-.21,-.19,u),lr(.36,.34,u)),(0,-.002,0),t,44,None,.25+.5*math.exp(-abs(t-.44)*9),lr(-3,2,u),59)
    return up,D
# ---- so nobody is rich
def N(face=0):
    def f():
        hy=yard(el=44);W=(('woman',-.86,-1.55,8),('guy',-.02,-1.8,0),('friend',.84,-1.5,-8)) if not face else (('guy',0,-1.8,0),('woman',-.92,-1.1,10),('friend',.95,-1.0,-10));H=crowd(W);E=[briefcase((x,y-.36,1.0),rz,94) for n,x,y,rz in W];area((-2.4,-5,3.0),(0,-1.5,1.4),1.6,120,(1,.93,.84));c=cam((0,-1,1.4),(0,.3,1.1),40,1.5,2.8);D=2.3 if not face else 1.25
        def up(t):
            for i,(h,e,w) in enumerate(zip(H,E,W)):
                h.reset();h.stand();s=sm((t-(1.35 if not face else .05)-.10*i)/.35);b=math.sin(t*3+i)*.006;k=h.hgt/1.78;z=(1.02 if not face else .90)*k+b;h.spine(-2+4*s,0,0);h.head(-3+5*s,0,(1,-1,1)[i]*(24 if i!=0 or not face else 12)*s*math.sin(1.2+t*1.4));h.look(0,(8,-8,8)[i]*s);p=V((w[1],w[2]-.36,z));R=h.rig.rotation_euler.to_matrix();p=V(h.rig.location)+R@V((0,-.40,z));e.location=p;e.rotation_euler=(0,0,h.rig.rotation_euler.z)
                for sd,x in(('L',1),('R',-1)): h.arm(sd,V((x*.205,-.235,z-.045)),pole=(x,.5,-.7),fingers=(-x*.25,-1,.0),palm=(0,0,1));h.curl(sd,16,8)
                h.expr({'grin':1.0*(1-s),'confused':.8*s,'sad':.45*s},mouth_open=.14*(1-s)+.04*s,eye_closure=blink(t,.4+i*.3));h.apply()
            u=t/D
            if not face: shotcam(c,(lr(-.25,.15,u),lr(-5.7,-5.2,u),1.62),(0,-1.7,1.20),t,50,(0,-1.8,1.5),1.0,lr(-1.5,1,u),60)
            else: q=face_at(H[0]);shotcam(c,(lr(.10,.0,u),lr(-3.45,-3.1,u),1.80),(q.x,q.y,q.z-.10),t,38,q,.8,lr(1.5,-1,u),61)
        return up,D
    return f
# ---- it only works if there is something to buy
def O1():  # money isn't magic
    world((.20,.16,.30),.16);floor(8,8,wood((.10,.05,.03),(.05,.022,.012),1,.3,'X',.14));cu=fabric((.26,.020,.030),500,.9,.05);curtain(5,3.0,cu,(0,1.5,.05),(0,0,0),3);k=fabric((.012,.012,.014),700,.55);box(.9,.55,.76,fabric((.09,.03,.14),600),(0,0,.38),bev=.02);z=.76;lathe([(.165,.0),(.170,.006),(.112,.010),(.104,.020),(.112,.155),(.108,.156),(.100,.02),(0,.02)],k,(0,-.02,z),72);cyl(.1105,.1125,.030,plain((.35,.03,.04),.5),(0,-.02,z+.040),n=72,caps=False)
    h=make('doc');h.rig.location=(0,.62,0);b=bundle();N2=notes_(46,(-.05,.05,-.05,.05,.95,1.0),3,(.72,1.25),2.2,1.5);area((-1.0,-1.6,2.4),(0,.3,1.1),.6,48,(1,.90,.74));area((1.5,.9,2.2),(0,.5,1.3),.5,60,(.62,.45,1));wn=par([cyl(.007,.007,.30,plain((.015,.015,.017),.25,0,.6)),cyl(.0074,.0074,.04,plain((.75,.74,.70),.3),(0,0,.13)),cyl(.0074,.0074,.04,plain((.75,.74,.70),.3),(0,0,-.13))],empty());c=cam((0,-1,1.4),(0,.3,1.1),40,.6,3.0);D=1.55
    def up(t):
        N2(t);h.reset();h.stand();k=sm((t-.45)/.4);h.spine(11-5*k,0,0);h.head(7-6*k,3*math.sin(t*3),0);h.look(7-6*k,0);p=V((0,-.02,lr(.84,1.20,k)));b.location=p+V((0,-.015,.03));b.rotation_euler=(0,rad(82),rad(90+5*math.sin(t*6)));hold(h,'R',p+V((-.045,.075,.085)),pole=(-1,.3,.1),fingers=(.32,-.55,-.77),palm=(.55,-.3,-.4));h.curl('R',34,26);w=V((.33,.12,1.16+.05*math.sin(t*7)));hold(h,'L',w,pole=(1,.4,-.7),fingers=(-.55,-.65,.35),palm=(-.3,.2,-1));h.curl('L',56,34);wn.location=w+V((-.10,-.11,.06));wn.rotation_euler=(rad(38+12*math.sin(t*7)),rad(-42),0)
        h.expr({'smile':.9},eyebrows_up=.6*k,mouth_open=.15*k+.08*talk(t));h.apply();u=t/D;shotcam(c,(lr(-.12,.05,u),lr(-1.55,-1.38,u),1.32),(.03,.15,1.14),t,46,V((0,-.05,.95)).lerp(face_at(h),sm((t-.7)/.3)),.7,lr(-2,1,u),62)
    return up,D
def O2():  # one note for one warm loaf
    bakery(1,3);B=make('woman',tex={'female_casualsuit01':'wtee_white.jpg'} if os.path.exists(MY+'wtee_white.jpg') else {'female_casualsuit01':'wtee.jpg'});B.rig.location=(.10,.56,.0);G=make('guy');G.rig.location=(-.47,-.76,0);G.rig.rotation_euler=(0,0,rad(150));L=loaf((0,0,0),0,1,1.05);n=note(MY+'bill.png',BW,BD,bend=.006);area((-1.4,-1.7,2.2),(.1,.4,1.3),.8,44,(1,.90,.76));area((1.7,-.9,1.7),(.1,.4,1.2),.6,16,(.70,.82,1));c=cam((0,-1,1.4),(0,.3,1.1),40,.7,2.8);D=2.6
    def up(t):
        k=sm((t-.15)/.6);p=V((.08,.20,1.18)).lerp(V((.02,-.10,1.15)),k);L.location=p-V((0,0,.02));L.rotation_euler=(0,0,rad(6));B.reset();B.stand();B.spine(6+8*k,0,0);B.head(1,3*math.sin(t*2),8);B.look(1,2);kz=0
        for sd,s in(('L',1),('R',-1)): hold(B,sd,p+V((s*.135,.075,-.045)),pole=(s,.4,-.7),fingers=(-s*.55,-.80,.05),palm=(-s*.25,.0,1));B.curl(sd,22,12)
        B.expr({'smile':1.0},mouth_open=.10*talk(t,0,1.6),eye_closure=blink(t,1.0));B.apply();w=V((-.40,-.55,1.08)).lerp(V((-.27,-.37,1.19)),sm((t-.7)/.5));G.reset();G.stand();G.spine(4,0,0);G.head(2,0,-8);hold(G,'R',w,pole=(-.6,.3,-1),fingers=(.10,-.98,.10),palm=(.45,0,-1));G.curl('R',24,34,each=(20,26,30,34));G.apply();M=G.rig.rotation_euler.to_matrix();q=lambda b:V(G.rig.location)+M@V(G.fk(b)[1]);f=M@V((.10,-.98,.0));n.location=q('finger2-3.R').lerp(q('finger1-3.R'),.55)+f*.062+V((0,0,-.012));n.rotation_euler=(rad(18),0,math.atan2(f.y,f.x));u=t/D;shotcam(c,(lr(.42,.26,u),lr(-1.85,-1.62,u),1.47),(-.06,.12,1.25),t,50,face_at(B),.7,lr(-1.5,1,u),63)
    return up,D
def O3():  # the only thing worth having
    bakery(1,4);L=loaf((.045,-.13,1.012),16,1,1.05);box(.44,.26,.018,wood((.36,.21,.11),(.22,.12,.06),1,.45),(.045,-.13,1.0115),bev=.006);L.location.z=1.021;B=[bundle((-.215+.012*i,-.13+.01*i,1.003+BH/2+i*BH*1.03),(0,0,rad(20+5*i))) for i in range(3)];[setattr(b,'rotation_euler',(0,0,rad(24+6*i))) for i,b in enumerate(B)];area((-.6,-1.0,1.7),(0,-.1,1.05),.25,9,(1,.86,.66));area((.7,.25,1.5),(0,-.1,1.06),.22,8,(1,.80,.55));S=[]
    m=bpy.data.materials.new('steam');m.use_nodes=True;t_=m.node_tree;b=t_.nodes['Principled BSDF'];t_.nodes.remove(b);tr=t_.nodes.new('ShaderNodeBsdfTransparent');em=t_.nodes.new('ShaderNodeEmission');em.inputs[0].default_value=(1,.94,.86,1);em.inputs[1].default_value=.55;mx=t_.nodes.new('ShaderNodeMixShader');tc=t_.nodes.new('ShaderNodeTexCoord');mp=t_.nodes.new('ShaderNodeMapping');ns=t_.nodes.new('ShaderNodeTexNoise');ns.inputs['Scale'].default_value=3.2;ns.inputs['Detail'].default_value=3;ns.inputs['Distortion'].default_value=1.2;gr=t_.nodes.new('ShaderNodeTexGradient');gr.gradient_type='SPHERICAL';ms=t_.nodes.new('ShaderNodeMapping');ms.inputs['Location'].default_value=(-1,-1,0);ms.inputs['Scale'].default_value=(2,2,1);L_=t_.links;L_.new(tc.outputs['UV'],mp.inputs[0]);L_.new(mp.outputs[0],ns.inputs[0]);L_.new(tc.outputs['UV'],ms.inputs[0]);L_.new(ms.outputs[0],gr.inputs[0]);r=t_.nodes.new('ShaderNodeMapRange');r.inputs[1].default_value=.48;r.inputs[2].default_value=.80;L_.new(ns.outputs[0],r.inputs[0]);mu=t_.nodes.new('ShaderNodeMath');mu.operation='MULTIPLY';L_.new(r.outputs[0],mu.inputs[0]);L_.new(gr.outputs[1],mu.inputs[1]);L_.new(mu.outputs[0],mx.inputs[0]);L_.new(tr.outputs[0],mx.inputs[1]);L_.new(em.outputs[0],mx.inputs[2]);L_.new(mx.outputs[0],t_.nodes['Material Output'].inputs[0]);p=pic(.30,.36,MY+'bill.png',(0,-.10,1.28),(90,0,0));p.data.materials.clear();p.data.materials.append(m);c=cam((0,-1,1.4),(0,.3,1.1),40,.5,3.0);D=1.75
    def up(t): mp.inputs['Location'].default_value=(.1*t,-.55*t,.2*t);u=t/D;shotcam(c,(lr(.10,-.02,u),lr(-1.12,-.98,u),lr(1.30,1.25,u)),(-.005,-.10,1.10),t,42,(0,-.16,1.07),.35,lr(2,-1,u),64)
    return up,D
FN=dict(A1=A1,A2=A2,B1=B1,B2=B2,B3=B3,C1=C1,C2=C2,C3=C3,D1=D1,D2=D2,E1=E1,E2=E2,E3=E3,F1=F1,F2=F2,G1=G1,G2=G2,H1=H1,H2=H2,I1=I1,I2=I2,J=J,K1=K1,K2=K2,K3=K3,L1=L1,L2=L2,M1=M1,M2=M2,N1=N(0),N2=N(1),O1=O1,O2=O2,O3=O3)
SPEED=1
CUTS=[('A1',0.0,0),('A2',2.208,0),('B1',4.125,0),('B2',5.542,0),('B3',6.833,0),('C1',8.542,0),('C2',10.75,0),('C3',12.125,0),('D1',13.333,0),('D2',14.583,0),('E1',16.333,0),('E2',17.792,0),('E3',19.458,0),('F1',21.125,0),('F2',22.375,0),('G1',24.5,0),('G2',26.667,0),('H1',29.458,0),('H2',31.292,0),('I1',33.542,0),('I2',35.542,0),('J',37.75,0),('K1',40.542,0),('K2',43.083,0),('K3',46.125,0),('L1',48.708,0),('L2',50.417,0),('M1',52.625,0),('M2',54.583,0),('N1',56.167,0),('N2',58.417,0),('O1',59.583,0),('O2',61.083,0),('O3',63.625,0)]
