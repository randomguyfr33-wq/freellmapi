# "A million dollars, or one penny that doubles every day?"
from money import *
from sets import *
from town import bricks
DZ=.76
def books(loc,w,h,seed=0,rz=0):  # bookcase, front on -y
    wd=wood((.12,.06,.03),(.05,.024,.012),1,.4);e=empty(loc,(0,0,rz));rn=np.random.default_rng(seed);P=[box(.04,.30,h,wd,(s*w/2,0,h/2)) for s in(-1,1)]+[box(w,.02,h,wd,(0,.14,h/2),bev=0)];n=int(h/.38);C=[(.22,.05,.04),(.05,.10,.17),(.18,.13,.06),(.06,.12,.08),(.35,.30,.22),(.10,.09,.10),(.28,.15,.05)]
    for i in range(n+1):
        z=.05+i*(h-.08)/n;P.append(box(w,.29,.03,wd,(0,0,z)));x=-w/2+.04
        while i<n and x<w/2-.09:
            if rn.random()<.12: x+=rn.uniform(.05,.16);continue
            b=rn.uniform(.022,.052);g=rn.uniform(.20,.29);P.append(box(b*.94,.19,g,plain(C[int(rn.integers(7))],.6),(x+b/2,-.02,z+.015+g/2),(0,0,0),bev=.004));x+=b
    return par(P,e)
def office(side=0):
    world((.45,.52,.66),.16);wd=wood((.15,.07,.035),(.065,.028,.013),1,.36);wl=paint((.075,.105,.095) if not side else (.17,.15,.12));wall(5.5,2.8,wl,(0,1.95,0),0,None,wd);wall(5,2.8,wl,(-2.4,0,0),90);wall(5,2.8,wl,(2.4,0,0),-90);floor(6,6,wood((.16,.08,.04),(.08,.035,.017),1,.38,'X',.13))
    if side==0: books((-.95,1.76,0),1.25,2.4,1);books((1.05,1.76,0),1.25,2.4,2);frame(.44,.44,TXT+'pic2.png',(.05,1.93,1.78));lamp((.62,.30,DZ),1.3)
    else: door((.95,1.93,0),0,(.13,.06,.03));frame(.52,.52,TXT+'pic1.png',(-.55,1.93,1.65));books((-1.75,1.76,0),1.0,2.4,3)
    box(1.9,.86,.05,wood((.20,.085,.04),(.09,.034,.015),1,.22),(0,.10,DZ-.025),bev=.012);box(1.75,.70,.68,wood((.13,.055,.028),(.06,.024,.012),1,.4,'Z'),(0,.10,.35))
def keys(a=1,b=1,x=0,y=.4): area((x-1.3,y-1.7,2.1),(x,y,1.15),.9,46*a,(1,.90,.77));area((x+1.6,y+.7,2.0),(x,y,1.2),.6,40*b,(.55,.74,1));area((x+1.4,y-1.5,1.3),(x,y,1.1),1.2,6*a,(.8,.9,1))
def A1():  # the banker opens the case: a million in cash
    office();keys();h=make('doc');h.rig.location=(0,.72,0);C=(0,.14,DZ);e=briefcase(C,0,40);g=area((0,.05,1.25),(0,.6,1.45),.3,3,(1,.86,.55));c=cam((0,-1,1.4),(0,.3,1.1),50,1.5,3.2);D=2.7
    def up(t):
        h.reset();h.stand();o=38+70*sm((t-.02)/.75);lid(e,o);a=rad(o);n=sm((t-.95)/.4);h.spine(lr(13,3,sm(t/.8)),0,0);h.head(lr(4,-1,n),2*math.sin(t*2),3*math.sin(t*1.7));h.look(lr(5,1,n),0)
        for sd,s in(('L',1),('R',-1)):
            q=V((s*.285,C[1]+.185-.30*math.cos(a)+.11,DZ+.117+.30*math.sin(a)-.10));w=V((s*.40,.30,1.10+.02*math.sin(t*3)));hold(h,sd,q.lerp(w,n),pole=(s,.4,-.5),fingers=V((-s*.25,-.85,.45)).lerp(V((s*.55,-.75,.12)),n),palm=V((-s,-.1,0)).lerp(V((0,-.25,1)),n));h.curl(sd,lr(30,8,n),lr(18,4,n),lr(0,4,n))
        h.expr({'smile':.55+.3*n},mouth_open=.13*max(0,math.sin(t*13))*(.25<t<2.4),eyebrows_up=.35*n,eye_closure=blink(t,.5,2.05));h.apply();k=t/D;shotcam(c,(lr(-.10,.03,k),lr(-1.02,-.80,k),lr(1.46,1.42,k)),(0,.30,lr(1.19,1.23,k)),t,57,V((0,.45,1.3)),.7,0,1)
    return up,D
def A2():  # close over the bundles, he lifts one out
    office();h=make('doc');h.rig.location=(-.02,.52,0);C=(0,.14,DZ);e=briefcase(C,0,100);b=bundle((0,0,0));area((-.7,-.8,1.8),(0,.1,.85),.5,20,(1,.88,.72));area((.9,.1,1.5),(0,.1,.85),.4,10,(.6,.78,1));c=cam((0,-1,1.4),(0,.3,1.1),40,.6,3.2);D=1.4
    def up(t):
        h.reset();h.stand();h.spine(21,0,0);k=sm((t-.10)/.8);p=V((-.04,.055,DZ+.118)).lerp(V((-.02,-.03,DZ+.235)),k);b.location=p;b.rotation_euler=(rad(28*k),rad(-6*k),rad(90-32*k));hold(h,'R',p+V((-.045,.155,.045)),pole=(-1,.3,.2),fingers=(.18,-.92,-.36),palm=(.55,-.1,-.8));h.curl('R',32,26);h.apply();q=t/D;shotcam(c,(lr(-.16,-.05,q),lr(-.46,-.40,q),lr(1.17,1.12,q)),(0,.06,DZ+.13),t,40,p,.5,lr(-3,1,q),2)
    return up,D
def pennyset():
    office();area((-.45,-.35,1.25),(0,0,DZ),.22,3.6,(1,.88,.70));area((.40,.30,1.10),(0,0,DZ),.22,3.4,(.58,.76,1));area((0,.5,.95),(0,0,DZ),.3,1.2,(1,.7,.4))
def B1():  # one penny spins and falls flat
    pennyset();briefcase((-.16,.52,DZ),14,100);o=coin(shine=1.4);c=cam((0,-1,1.4),(0,.3,1.1),40,.6,3.5);D=1.4
    def up(t): settle(o,t+.12,0,0,DZ,1.05);k=t/D;shotcam(c,(lr(.045,.0,k),lr(-.165,-.125,k),DZ+lr(.055,.075,k)),(0,0,DZ+.008),t,31,(0,0,DZ+.004),.10,0,3)
    return up,D
def B2():  # 1, 2, 4, 8 ...
    pennyset();f=doubling(64,DZ);c=cam((0,-1,1.4),(0,.3,1.1),40,.6,5.6);D=1.8
    def up(t): f(t,(.10,.38,.64,.88,1.10,1.30));k=sm(t/1.6);shotcam(c,(0,lr(-.085,-.17,k),DZ+lr(.085,.235,k)),(0,.004,DZ),t,lr(30,41,k),(0,-.01,DZ),.12,lr(-6,4,t/D),4)
    return up,D
def board(n=31):
    world((.5,.53,.6),.22);wall(4,2.9,paint((.30,.25,.18)),(0,0,0),0);fr=wood((.20,.10,.05),(.10,.045,.02),1,.35);box(1.02,.03,1.46,fr,(0,-.015,1.40));box(.95,.02,1.39,paint((.36,.22,.11),.95,.8,300),(0,-.026,1.40));bk=plain((.40,.045,.035),.5);O=[]
    for i in range(n):
        x=-.335+(i%5)*.1675;z=1.985-(i//5)*.183 if i<30 else .858;z+=-.045;e=empty((x if i<30 else 0,-.062,z));s=.148;par([box(s,.004,s,bk,(0,0,0),bev=.003),pic(s*.985,s*.985,daycard_tex(i+1),(0,-.0024,0),(90,0,0),r=.7)],e);O.append(e)
    area((-1.2,-1.4,2.6),(0,0,1.45),.45,34,(1,.88,.72));area((1.1,-1.5,1.6),(0,0,1.4),.6,9,(.7,.82,1));return O
def C1():  # thirty days flip over like a wave
    O=board(30);c=cam((0,-1,1.4),(0,0,1.4),40,1.6,4);D=1.75
    def up(t):
        for i,e in enumerate(O): k=sm((t-.05-.028*(i%5*1.0+i//5*1.35)-.0)/.38);e.rotation_euler=(0,0,rad(180*(1-k)));e.location.y=-.062-.085*math.sin(math.pi*k)
        k=t/D;shotcam(c,(lr(-.36,-.10,k),lr(-1.74,-1.72,k),lr(1.34,1.42,k)),(0,0,1.45),t,49,(0,-.06,1.45),.7,lr(-2.5,.5,k),5)
    return up,D
def C2():  # eyes jump between the case and the penny
    office(1);h=make('guy');h.rig.location=(.03,.72,-.42);chair((.03,.86,0));e=briefcase((-.27,.0,DZ),150,96);st=box(.075,.055,.035,fabric((.03,.03,.05),600),(.150,-.12,DZ+.0175),bev=.006,seg=3);o=coin((.150,-.12,DZ+.035+CR*.97),(80,0,8),shine=1.4);keys(1.15,1,0,.5);area((.35,-.55,1.2),(.2,-.1,.8),.2,1.8,(1,.85,.6));c=cam((0,-1,1.4),(0,.3,1.1),40,.6,2.4);D=1.85
    def up(t):
        h.reset();sit(h);k=kf(t,(0,-1),(.42,-1),(.60,1),(1.05,1),(1.22,-1),(1.55,-1),(1.72,.1));h.spine(9,0,0);h.head(9,1.5*k,-9*k*-1);h.look(9,-13*k*-1)
        for sd,s in(('L',1),('R',-1)): hold(h,sd,(s*.20+.03,.30,DZ+.045),pole=(s,.5,-.5),fingers=(-s*.75,-.65,-.05),palm=(0,0,-1));h.curl(sd,26+10*math.sin(t*9+s),12)
        h.expr({'confused':.55,'worry':.35},eye_opened_up=.4,eye_closure=blink(t,.50,1.12),mouth_open=.03);h.apply();q=t/D;f=face_at(h);shotcam(c,(lr(.02,.0,q),lr(-1.02,-.92,q),1.20),(-.005,.45,1.01),t,46,f,.6,0,6)
    return up,D
def D1():  # hugging the money
    office();h=make('guy');h.rig.location=(0,.52,-.30);keys(1,1,0,.3);rn=np.random.default_rng(3);X=[];A=[]
    for z in range(22):
        w=.33*(1-z/31);d=.15*(1-z/34);nx=max(1,int(2*w/.165));ny=max(1,int(2*d/.078))
        for i in range(nx):
            for j in range(ny): X.append(((i-(nx-1)/2)*.165+rn.normal(0,.010),.10+(j-(ny-1)/2)*.078+rn.normal(0,.006),DZ+BH/2+z*BH*1.12));A.append(rn.normal(0,.10))
    for i in range(9): a=i*.7+3.0;r=.46+.12*(i%2);X.append((r*math.cos(a)*1.1,.02+r*.55*math.sin(a),DZ+BH/2+.0009+.0005*i));A.append(rn.uniform(0,3))
    cash(X,yaw(A));fb=[bundle() for _ in range(5)];c=cam((0,-1,1.4),(0,.3,1.1),40,.6,2.6);D=2.3;top=DZ+22*BH*1.12
    def up(t):
        h.reset();s=math.sin(t*4.2);h.spine(27,1.5*s,2*s);h.head(6,16+2*s,-8);h.look(2,-4)
        for sd,q in(('L',1),('R',-1)): hold(h,sd,(q*.13+.006*s,-.075,DZ+(.155 if q>0 else .085)),pole=(q,-.25,-.35),fingers=(-q*.92,-.18,.10),palm=(-q*.1,1,0));h.curl(sd,16,10)
        for i,b in enumerate(fb): u=max(0,t*.95-.12-i*.33);x=(-.21,.24,-.10,.27,-.25)[i];z=top-.02-(i%3)*.05+.5*u-4.9*u*u;b.location=(x+(.35 if x>0 else -.35)*u,-.02-.32*u,max(DZ+.012+.011*(i%2),z));b.rotation_euler=(3.5*u if z>DZ+.03 else 0,2*u if z>DZ+.03 else 0,i*1.3+u)
        h.expr({'grin':1.0},eye_closure=.62+.38*max(0,math.sin(t*1.6)),cheek=0);h.apply();k=t/D;f=face_at(h);shotcam(c,(lr(.12,-.04,k),lr(-1.12,-.98,k),1.30),(0,.22,1.06),t,50,f,.8,lr(2,-1,k),7)
    return up,D
def ktable(who='guy',pw=1):
    kitchen();table((0,-.05,0),1.25,.75,DZ,wood((.30,.17,.09),(.17,.085,.04),1,.32));chair((0,.80,0));h=make(who);h.rig.location=(0,.64,-.42);area((.5,1.45,1.9),(0,.3,1.1),1.1,50*pw,(.85,.93,1));area((-1.5,-1.0,1.9),(0,.4,1.0),.9,34*pw,(1,.90,.78));area((1.7,-.9,1.3),(0,.5,1.0),1.4,8*pw,(.8,.9,1));return h
def lean(h,a=11): h.reset();sit(h);h.spine(a,0,0)
def armsdown(h,x=.23,y=.13):
    for sd,s in(('L',1),('R',-1)): hold(h,sd,(s*x,y,DZ+.045),pole=(s,.5,-.5),fingers=(-s*.8,-.6,-.05),palm=(0,0,-1));h.curl(sd,18,10)
def E1():  # day two: two cents
    h=ktable();f=flipcard(1,2,(.045,-.10,DZ),-9,.10);g=doubling(2,DZ,.027);[setattr(o.location,'x',o.location.x-.035) for o in g.coins];[setattr(o.location,'y',o.location.y-.19) for o in g.coins];c=cam((0,-1,1.4),(0,.3,1.1),40,.6,3.4);D=3.35;H=[(o.location.copy(),o.rotation_euler.copy()) for o in g.coins];area((-.3,-.55,1.05),(-.02,-.17,DZ),.2,1.3,(1,.88,.7))
    def up(t):
        lean(h,13);h.head(14,0,3);h.look(10,0);armsdown(h);h.expr({'calm':1,'confused':.5*sm((t-1.3)/.3)},eye_closure=blink(t,.6,2.3));h.apply();f(t,.55)
        a,b=g.coins;k=cl((t-1.45)/.26);b.hide_render=t<1.45;b.location=H[0][0].lerp(H[1][0],1-(1-k)**2)+V((0,0,.10*k*(1-k)));b.rotation_euler=(6.283*k,0,1);q=t/D;shotcam(c,(lr(-.09,-.02,q),lr(-.51,-.485,q),DZ+lr(.115,.108,q)),(lr(.012,.004,q),-.12,DZ+.043),t,47,(-.02,-.17,DZ+.01),.22,0,8)
    return up,D
def E2():  # day three: four cents, he is not impressed
    h=ktable();f=flipcard(2,3,(.075,-.11,DZ),-14,.10);P=[(-.052,-.185),(-.024,-.190),(-.040,-.163),(-.012,-.166)];O=[coin((x,y,DZ+CH/2),(0,0,i*70),shine=1.2) for i,(x,y) in enumerate(P)];area((-.3,-.55,1.05),(-.02,-.17,DZ),.2,1.3,(1,.88,.7));c=cam((0,-1,1.4),(0,.3,1.1),40,.6,2.6);D=2.35
    def up(t):
        lean(h,15);h.head(16,0,3);h.look(9,1);armsdown(h);h.expr({'confused':.9},eye_closure=blink(t,1.75),mouth_depression=.3);h.apply();f(t,.12)
        for i in(2,3): k=cl((t-.72-.1*(i-2))/.26);a=V((*P[i-2],DZ+CH/2));b=V((*P[i],DZ+CH/2));O[i].hide_render=k<=0;O[i].location=a.lerp(b,k)+V((0,0,.12*k*(1-k)));O[i].rotation_euler=(6.283*k,0,i)
        r=sm((t-1.30)/.40);F=face_at(h);p=V((lr(-.03,.0,t/D),lr(-.56,-.53,t/D),DZ+.155));fo=V((-.03,-.175,DZ)).lerp(F,r);shotcam(c,p,V((.025,-.05,DZ+.075)).lerp(V((.015,.1,DZ+.20)),sm((t-1.0)/.8)),t,lr(49,50,r),fo,.3,0,9)
    return up,D
def F():  # this looks like a terrible deal
    h=ktable();daycard(3,(.165,.0,DZ),-20,.09);P=[(-.052,-.105),(-.024,-.110),(-.040,-.083),(-.012,-.086)];O=[coin((x,y,DZ+CH/2),(0,0,i*70),shine=1.2) for i,(x,y) in enumerate(P)];c=cam((0,-1,1.4),(0,.3,1.1),40,.6,2.2);D=3.15
    def up(t):
        lean(h,19);s=kf(t,(0,0),(1.2,0),(1.7,1),(2.3,.1),(3.2,.3));h.head(6-3*s,-13,-4);h.look(9-9*sm((t-2.15)/.2),-2);h.expr({'tired':.55,'sad':.35},cheek=0,mouth_open=.10*s,eyebrows_up=.5*sm((t-2.15)/.25),eye_closure=blink(t,.5,2.1)*.8);f=face_at(h);hold(h,'R',f+V((-.070,-.010,-.232)),pole=(-.5,-.5,-1),fingers=(.10,-.10,1),palm=(.65,.70,.1));h.curl('R',38,14)
        u=kf(t,(0,0),(.55,0),(.95,1),(1.4,.15),(1.9,1),(3.2,1));tip=V((.062-.030*u,-.075,DZ+.010));hold(h,'L',tip+V((.105,.125,.050)),pole=(1,.5,-.5),fingers=(-.62,-.74,-.26),palm=(-.15,.1,-1));h.curl('L',0,16,0,(4,62,66,66));O[3].location=(-.012-.012*max(0,u-.55)/.45,-.086,DZ+CH/2);h.apply();k=t/D;shotcam(c,(lr(.10,.03,k),lr(-1.02,-.90,k),lr(1.17,1.19,k)),(.02,.25,lr(.985,.975,k)),t,lr(40,42,k),f,.6,0,10)
    return up,D
def G1():  # day ten: a jar with $5.12
    h=ktable();daycard(10,(.098,-.02,DZ),-12,.115);j=jar(512);c=cam((0,-1,1.4),(0,.3,1.1),40,.6,2.4);D=3.55;area((-.35,-.55,1.15),(0,-.05,.9),.2,2.2,(1,.88,.7))
    def up(t):
        lean(h,12);g=sm((t-1.05)/.7);w=math.sin(t*21)*.006*sm((t-1.85)/.2)*(1-sm((t-2.9)/.3));f=face_at(h);p=V((-.035,-.10,DZ)).lerp(V((-.10+w,f.y-.185,f.z-.165)),g);j.location=p;j.rotation_euler=(rad(-7*g),rad(9*g+240*w),0);hold(h,'R',p+V((-.062,.075,.045)),pole=(-1,.4,-.7),fingers=(.35,-.93,.06),palm=(.96,.26,.05));h.curl('R',34,26);hold(h,'L',(.24,.14,DZ+.045),pole=(1,.5,-.5),fingers=(-.8,-.6,-.05),palm=(0,0,-1));h.curl('L',18,10)
        h.head(lr(12,1,g),lr(0,5,g),lr(0,4,g));h.look(lr(9,3,g),lr(-3,5,g));h.expr({'confused':.9*g,'calm':1-g},eye_opened_up=.25*g,eye_closure=blink(t,.7,2.5));h.apply();r=sm((t-.95)/.75);q=t/D;shotcam(c,V((-.02,-.66,.92)).lerp(V((-.02,-.74,1.17)),r)+V((.03*q,0,0)),V((.02,-.10,DZ+.075)).lerp(V((-.01,.2,1.07)),r),t,lr(38,44,r),(p+V((0,-.04,.05))).lerp(f,.35*r),.4,0,11)
    return up,D
def tagtex(txt,w=512,h=256,c=(235,230,220),ink=(30,30,34),fs=150):
    from PIL import Image,ImageDraw,ImageFont
    f=MY+'tag_'+''.join(q if q.isalnum() else '_' for q in txt)+'.png'
    if not os.path.exists(f): im=Image.new('RGB',(w,h),c);ImageDraw.Draw(im).text((w/2,h/2),txt,font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',fs),fill=ink,anchor='mm');im.save(f)
    return f
def G3():  # the friends laugh
    livingroom();A=make('friend');B=make('woman');A.rig.location=(-.33,.42,-.40);B.rig.location=(.33,.33,-.235);B.rig.rotation_euler=(0,0,rad(-8));A.rig.rotation_euler=(0,0,rad(8));area((-1.5,-1.9,2.0),(0,.3,1.0),1.0,52,(1,.90,.78));area((1.7,-.9,1.7),(0,.3,1.0),.6,22,(.65,.78,1));c=cam((0,-1.4,1.3),(0,.5,1.2),30,1.5,2.8);D=2.05
    def up(t):
        for q,ph,w in((A,0,1),(B,1.3,-1)):
            q.reset();sit(q,.15,-.46,.40 if q is A else .235,-4);s=abs(math.sin(t*10.5+ph));g=.5+.5*math.sin(t*2.4+ph);q.spine(3+9*g+2.2*s,2*w,0);q.head(-9*g-2*s,5*w*math.sin(t*3),-3*w);q.look(2,0);q.expr({'grin':1.05},mouth_open=.26+.22*s,eye_closure=.25+.25*g)
        for sd,x in(('L',1),('R',-1)): hold(B,sd,(.36+x*.07,.01-.01*s,.94),pole=(x,.4,-.8),fingers=(-x*.9,-.1,.25),palm=(0,1,0));B.curl(sd,22,12)
        k=math.sin(t*7)*.02;hold(A,'R',(-.27+.0*k,-.17,1.05+k),pole=(-1,.2,-.9),fingers=(.16,-1,.06),palm=(.8,.1,-.5));A.curl('R',0,34,0,(3,72,80,84));hold(A,'L',(-.13,.02,.66),pole=(1,.5,-.5),fingers=(-.5,-1,-.1),palm=(0,0,-1));A.curl('L',18,10);A.apply();B.apply();u=t/D;shotcam(c,(lr(.10,-.04,u),lr(-1.80,-1.62,u),1.20),(-.02,.35,1.06),t,52,face_at(A),1.0,lr(1.5,-1,u),12)
    return up,D
def lift(tight,D):  # day sixteen: a bucket of pennies weighs as much as he does
    livingroom();box(5.6,5,.05,paint((.50,.49,.45)),(0,-1.4,2.72),bev=0);h=make('guy');h.rig.location=(0,-.62,0);b=bucket();b.location=(0,-1.05,.02);daycard(16,(.24,-1.22,.02),-16,.15);mound((-.25,-1.20,.02),.07,.012,2);area((-1.4,-2.6,1.9),(0,-.9,.6),.9,52,(1,.90,.78));area((1.6,-.4,1.8),(0,-.8,.7),.6,30,(.62,.78,1));area((.9,-2.6,.5),(0,-1,.3),.8,7,(1,.9,.8));c=cam((0,-1.4,1.3),(0,.5,1.2),30,1.5,2.6)
    def up(t):
        h.reset();e=sm((t-(.55 if not tight else -.5))/.35);w=math.sin(t*34)*.004*e+math.sin(t*23)*.003*e;h.loc=V((w,.12+.03*e,-.235+.02*e));h.rot('root',40-3*e,0,0);h.spine(27-6*e,2*math.sin(t*3)*e,0);h.head(-24-8*e,3*math.sin(t*4)*e,0)
        for sd,s in(('L',1),('R',-1)): a=h.H['foot.'+sd];h.leg(sd,(s*.21,a.y,a.z),pole=(s*.35,-1,0),foot=(0,0,s*14))
        H=bpy.data.objects[b['bail']];q=sm((t+.1)/.45) if not tight else 1;H.rotation_euler=(rad(78*(1-q)),0,0);b.rotation_euler=(0,rad(.8*math.sin(t*31)*e),0);g=V((0,-1.05,.02+.232+.172));g=V((0,-1.05-.172*math.sin(rad(78*(1-q))),.252+.172*math.cos(rad(78*(1-q)))))
        for sd,s in(('L',1),('R',-1)): hold(h,sd,g+V((s*.040,.055,.050)),pole=(s,.6,.1),fingers=(-s*.10,-.42,-.9),palm=(0,.9,-.42));h.curl(sd,64,30)
        h.look(8*(1-e),0);h.expr({'angry':1.1*e,'calm':1-e},eye_closure=.42*e,mouth_retraction=.6*e,mouth_parling=.75*e,nose_compression=.5*e,eyebrows_inner_up=.3*e);h.apply();k=t/D
        if tight: f=face_at(h);shotcam(c,(lr(-.30,-.22,k),f.y-.98,lr(.84,.88,k)),(f.x+.02,f.y,f.z-.15),t,43,f,1.4,3*math.sin(t*2),14)
        else: shotcam(c,(lr(-.16,-.05,k),lr(-2.95,-2.75,k),lr(.62,.70,k)),(.03,-.95,.66),t,51,(0,-1.13,.3),.8,0,13)
    return up,D
def H3():  # not even a new phone
    world((.80,.84,.92),.55);wall(5,2.8,paint((.62,.64,.68)),(0,2.2,0),0);floor(6,6,plain((.40,.40,.42),.25),(0,0,0));[box(1.5,.25,.03,plain((.75,.75,.74),.4),(-.9+i*1.8,2.05,z)) for i in(0,1) for z in(.9,1.3,1.7)];rn=np.random.default_rng(3)
    for i in(0,1):
        for z in(.9,1.3,1.7):
            for j in range(6): x=-1.5+i*1.8+j*.22;box(.085,.02,.17,plain([(.05,.05,.06),(.10,.22,.40),(.45,.12,.10),(.7,.7,.68)][int(rn.integers(4))],.2,0,.6),(x,2.0,z+.10),(-12,0,0),bev=.006);pic(.075,.155,TXT+'night.png',(x,1.984,z+.10),(78,0,0),em=1.2)
    [box(1.2,.04,.02,glow((1,.97,.92),6),(-.9+i*1.8,1.75,2.45),bev=0) for i in(0,1)];tw=plain((.72,.72,.70),.35);box(1.5,.62,.05,tw,(0,-.05,.94),bev=.012);box(1.4,.5,.92,plain((.60,.60,.60),.5),(0,-.02,.46));st=cyl(.045,.05,.012,plain((.05,.05,.055),.3,.5),(.02,-.10,.971));box(.02,.014,.10,plain((.05,.05,.055),.3,.5),(.02,-.085,1.02),(-14,0,0))
    ph=par([box(.078,.0085,.162,plain((.03,.03,.034),.18,.6,.6),(0,0,0),bev=.004,seg=4),pic(.073,.156,TXT+'pic1.png',(0,-.0046,0),(90,0,0),em=1.5,r=.1)],empty((.02,-.105,1.075),(-14,0,0)));par([box(.115,.004,.058,plain((.05,.05,.055),.4),(0,.003,0)),pic(.110,.055,tagtex('$999'),(0,.0003,0),(90,0,0))],empty((.115,-.17,1.0),(-24,0,-12)));h=make('guy');h.rig.location=(-.06,.46,-.10);area((-1.2,-1.4,2.3),(0,.2,1.3),1.1,44,(1,.96,.90));area((1.5,.9,2.2),(0,.4,1.4),.7,28,(.75,.86,1));c=cam((0,-1.4,1.3),(0,.5,1.2),30,1.5,2.4);D=2.1
    def up(t):
        h.reset();h.stand();n=sm((t-.85)/.4);h.spine(lr(25,12,n),0,0);h.head(lr(6,-2,n),lr(-3,6,n),lr(4,-3,n));h.look(lr(8,1,n),lr(6,-2,n))
        for sd,s in(('L',1),('R',-1)): hold(h,sd,(s*.30-.03,.18,1.01),pole=(s,.6,-.4),fingers=(-s*.5,-.85,-.05),palm=(0,0,-1));h.curl(sd,16,8)
        h.expr({'shock':.5*(1-n),'sad':.95*n},mouth_open=.05,eye_closure=blink(t,.92),mouth_compression=.4*n);h.apply();k=t/D;f=face_at(h);r=sm((t-.65)/.35);shotcam(c,(lr(.10,.0,k),lr(-1.02,-.95,k),1.32),(.015,.1,1.27),t,50,V((.05,-.12,1.07)).lerp(f,r),.5,0,15)
    return up,D
@once
def tiles(c1,c2,s=.10): return bricks('tile%.2f'%s,c1,c2,(.30,.32,.32),s,s,.004,.18,.5,.003,'Object')
def sup(a,p=4.5): c,s=math.cos(a),math.sin(a);return math.copysign(abs(c)**(2/p),c),math.copysign(abs(s)**(2/p),s)
def tubset():
    world((.70,.80,.92),.28);tw=bricks('wt',(.44,.56,.56),(.50,.62,.61),(.70,.72,.70),.15,.15,.005,.16,.5,.003,'Object');m,t,b=newmat('wallt');wl=paint((.40,.50,.49),.3);wall(4,2.7,wl,(0,1.05,0),0,(.75,1.75,.7,.9),plain((.66,.66,.63),.4));wall(4,2.7,wl,(-1.05,0,0),90);wall(4,2.7,wl,(1.45,0,0),-90)
    g=plain((.62,.66,.65),.5);[box(4,.004,.006,g,(0,1.047,.15*i),bev=0) for i in range(1,18)];[box(.006,.004,2.7,g,(-2+.15*i,1.047,1.35),bev=0) for i in range(27)];[box(.004,4,.006,g,(-1.047,0,.15*i),bev=0) for i in range(1,18)];[box(.004,.006,2.7,g,(-1.047,-2+.15*i,1.35),bev=0) for i in range(27)]
    floor(5,5,plain((.36,.33,.29),.25));pic(3,3,TXT+'garden.png',(.9,3.0,1.8),(90,0,0),em=2.0);w=plain((.74,.74,.72),.16,0,.8);V_=[];n=96;PR=[(.80,.02),(.90,.05),(.99,.30),(1.03,.52),(1.07,.555),(1.05,.575),(.98,.575),(.93,.55),(.90,.40),(.82,.14),(.70,.10),(.001,.10)]
    for r,z in PR: V_+=[(sup(2*math.pi*i/n)[0]*.40*r,sup(2*math.pi*i/n)[1]*(.86*r if r>.1 else .001),z) for i in range(n)]
    F=[(j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i) for j in range(len(PR)-1) for i in range(n)];me=bpy.data.meshes.new('tub');me.from_pydata(V_,[],F);obj(me,w,smooth=True);k=plain((.60,.62,.64),.12,1);tube([(-.10,-1.02,.55),(-.10,-1.02,.70),(-.10,-.86,.72),(-.10,-.80,.66)],.016,k)
    f=lambda x,y:.535+.075*np.exp(-((x/.26)**2+((y+.05)/.5)**2))+.012*rough(x,y,.35,4)
    def xy(q,rn): p=rn.uniform(-1,1,(q,2));p=p[(np.abs(p[:,0])**4.5+np.abs(p[:,1])**4.5)<.93];return p*(.40*.95,.86*.97)
    heap(f,xy,ext=(-.36,.36,-.80,.80),layers=4.2,tilt=24);par([box(.30,.30,.04,wood(),(0,0,.42),bev=.01)]+[box(.03,.03,.42,wood(),(x,y,.21)) for x in(-.11,.11) for y in(-.11,.11)],empty((.52,-.48,0)));daycard(20,(.50,-.50,.44),-20,.17);h=make('guy');h.rig.location=(0,.52,-.62);area((-.75,-1.3,2.1),(0,.2,.9),.7,36,(1,.93,.84));area((1.3,.6,2.2),(0,.3,.9),.6,30,(.75,.88,1));return h
def tubpose(h):
    h.reset();h.rot('root',-20,0,0);h.spine(6,0,0)
    for sd,s in(('L',1),('R',-1)): h.leg(sd,(s*.12,-.92,.86),pole=(s*.2,-.2,1),foot=(-50,0,s*8))
def I1():
    h=tubset();c=cam((0,-1.4,1.3),(0,.5,1.2),30,1.5,3.4);D=3.05
    def up(t):
        tubpose(h);h.head(6,3*math.sin(t*1.4),lr(-14,12,sm((t-1.0)/.8)));h.look(5,lr(-6,6,sm((t-.9)/.5)))
        for sd,s in(('L',1),('R',-1)): hold(h,sd,(s*.43,.02,.615),pole=(s,.5,-.3),fingers=(s*.05,-1,-.10),palm=(0,0,-1));h.curl(sd,22,10)
        h.expr({'calm':.6,'confused':.35},eye_closure=blink(t,.8,2.2));h.apply();k=sm(t/D);shotcam(c,(lr(.32,.14,k),lr(-2.20,-1.90,k),lr(1.72,1.56,k)),(.115,.05,.70),t,51,face_at(h),.6,lr(-2,0,k),16)
    return up,D
def I2():
    h=tubset();c=cam((0,-1.4,1.3),(0,.5,1.2),30,1.5,2.2);O=[coin((0,0,-5),shine=1.2,n=48) for _ in range(34)];rn=np.random.default_rng(5);R=rn.random((34,4));D=1.3
    def up(t):
        tubpose(h);n=sm((t-.25)/.3);h.spine(14,0,0);h.head(4-4*n,7*n,-4*n);h.look(9*(1-n),0);hp=V((-.055,.05,1.035));w=.012*math.sin(t*16);hold(h,'R',hp+V((-.075+w,.10,-.01)),pole=(-1,.4,-.7),fingers=(.52,-.84,-.10),palm=(.25,.05,.97));h.curl('R',24,22);hold(h,'L',(.33,.02,.64),pole=(1,.5,-.3),fingers=(-.2,-1,-.1),palm=(0,0,-1));h.curl('L',20,10)
        for i,o in enumerate(O):
            if i<12: o.location=hp+V((-.012+w+(i%4-1.5)*.013,.012+(i//4-1)*.014,.018+.002*(i%3)+.0015*(i//4)));o.rotation_euler=(R[i][0]*.5,R[i][1]*.5,i);o.hide_render=bool(i/12<cl((t-.5)/1.2));continue
            u=t-(R[i][3]*1.5-.25);o.hide_render=bool(u<0 or u>.30);o.location=hp+V((.03+(R[i][0]-.3)*.10*(1+u*3),-.02-(R[i][1]-.3)*.10*(1+u*3),.005-4.9*u*u));o.rotation_euler=(u*17+i,u*9,i)
        h.expr({'confused':.8,'sad':.45*n},mouth_compression=.4*n,eyebrows_up=.45*n,eye_closure=blink(t,.62));h.apply();f=face_at(h);shotcam(c,(lr(.14,.08,t/D),f.y-1.02,1.19),(f.x-.05,f.y,f.z-.15),t,45,f,.6,0,17)
    return up,D
def J1():  # the heap wakes up
    livingroom(1);rn=np.random.default_rng(2);N=26000;a=rn.random(N)*6.283;q=np.sqrt(rn.random(N));Q0=None;ob=stash(coin(n=40,shine=1.15));o=instances(np.zeros((N,3)),np.tile([1.,0,0,0],(N,1)),ob);jit=rn.random((N,3));kc=np.array([0,-1.35]);area((-.8,-2.4,1.0),(0,-1.35,0),.35,16,(1,.84,.62));area((.8,-.7,.9),(0,-1.35,.1),.35,14,(.45,.66,1));gl=area((0,-1.35,1.5),(0,-1.35,0),.5,0,(1,.62,.28));c=cam((0,-1.4,1.3),(0,.5,1.2),30,1.5,3.0);D=2.1
    def up(t):
        g=kf(t,(0,0),(.62,.02),(2.1,1));R=lr(.085,.50,g**1.3);H=lr(.028,.27,g**1.2);x=np.cos(a)*q*R;y=np.sin(a)*q*R;f=lambda x,y:H*np.maximum(0,1-np.sqrt(x*x+y*y+(R*.13)**2)/R*.99)+H*.10*rough(x/R,y/R,.9,3);z=f(x,y);e=.004;nr=np.stack([-(f(x+e,y)-f(x-e,y))/(2*e),-(f(x,y+e)-f(x,y-e))/(2*e),np.ones(N)],-1);Qt=quats(nr,26,np.random.default_rng(9));am=(.0010+.0035*sm(t/.7))*(1 if t>.12 else 0);ph=jit*6.28;roll=spinq(jit-.5,am*70*np.sin(t*60+ph[:,0]))
        if g>.03: roll=_q2(spinq(jit-.5,g*9*(jit[:,1]>.55)*(1-q*.4)),roll)
        setpts(o,np.stack([kc[0]+x+am*np.sin(t*71+ph[:,0]),kc[1]+y+am*np.sin(t*67+ph[:,1]),.021+np.maximum(.0008,z-jit[:,2]*.010)+am*2.2*np.abs(np.sin(t*58+ph[:,2]))],-1),_q2(roll,Qt));gl.data.energy=22*sm((t-.6)/1.0);k=t/D;shotcam(c,(lr(-.06,.06,k),lr(-1.80,-2.10,k),lr(.17,.36,k)),(0,-1.35,lr(.035,.12,k)),t,lr(34,44,k),(0,lr(-1.42,-1.62,k),.05),.4+1.6*sm(t/.8),lr(-2,2,k),18)
    return up,D
from money import _q as _q2
def tide(W,N,ob,seed=0,span=8,lump=.10,front=.55,pw=1.25):  # a sheet of coins pouring along -y between x=-W..W; f(yf,H,s): yf front line, H height, s metres rolled so far
    rn=np.random.default_rng(seed);u=span*rn.random(N)**pw;x=rn.uniform(-W,W,N);j=rn.random((N,3));o=instances(np.zeros((N,3)),np.tile([1.,0,0,0],(N,1)),ob);k=60;gx,gu=np.meshgrid(np.linspace(-W,W,24),np.linspace(0,span,k));me=bpy.data.meshes.new('under');me.from_pydata(np.stack([gx.ravel(),gu.ravel(),0*gx.ravel()],-1).tolist(),[],[(a*24+i,a*24+i+1,(a+1)*24+i+1,(a+1)*24+i) for a in range(k-1) for i in range(23)]);un=obj(me,plain((.07,.030,.016),.8,.2),smooth=True);s0=rn.normal(0,1,(N,3));sz=max(CR,(ob.dimensions.x if ob else 0)/2)
    def f(yf,H,s,base=0,ymax=99,wide=None):
        edge=lambda x:.16*np.sin(x*7/W*1.3+s*1.1)*min(1,H*2.2)+.09*np.sin(x*17/W+s*2.3)*min(1,H*2.2);h=lambda x,u:H*(1-np.exp(-np.maximum(0,u)/front))*(1+lump*rough(x,(u-s*.25)*1.0,.9,seed))
        z=h(x,u);e=.02;nr=np.stack([-(h(x+e,u)-h(x-e,u))/(2*e),-(h(x,u+e)-h(x,u-e))/(2*e),np.ones(N)],-1);Qt=quats(nr,24,np.random.default_rng(seed+1));tm=np.exp(-u/.45)+.25*(j[:,1]>.7);Qt=_q2(spinq(np.stack([-np.ones(N),s0[:,0]*.4,s0[:,1]*.4],-1),tm*s*5*(j[:,2]+.4)),Qt);y=yf+edge(x)+u;xx=x if wide is None else x*wide(y);hop=np.exp(-u/.35)*.10*H*np.abs(np.sin(s*6+j[:,0]*6.28))
        zz=base+np.maximum(.002,z-j[:,0]*sz*.9)+hop;zz=np.where(y>ymax,-9,zz);setpts(o,np.stack([xx,y,zz],-1),Qt);G=np.stack([gx.ravel(),yf+edge(gx.ravel())+gu.ravel(),base+h(gx.ravel(),gu.ravel())-sz*1.1-.004],-1)
        if wide is not None: G[:,0]*=wide(G[:,1])
        G[G[:,1]>ymax-(.36 if ymax<90 else 0),2]=-9;un.data.vertices.foreach_set('co',G.astype(np.float32).ravel());un.data.update()
    f.objs=[o,un];return f
def spray(n,ob,src,vel,seed=0,T=(0,1),floor_=0,g=9.8,sc=None):  # coins thrown through the air; src(rn,n), vel(rn,n) give arrays
    rn=np.random.default_rng(seed);p=src(rn,n);v=vel(rn,n);e=rn.uniform(T[0],T[1],n);ax=rn.normal(0,1,(n,3));w=rn.uniform(8,30,n);o=instances(np.zeros((n,3)),np.tile([1.,0,0,0],(n,1)),ob,sc)
    def f(t,ground=None):
        u=t-e;P=p+v*np.maximum(0,u)[:,None];P[:,2]-=g/2*np.maximum(0,u)**2;G=floor_ if ground is None else ground(P[:,0],P[:,1]);P[:,2]=np.where((u<=0)|(P[:,2]<G),-9,P[:,2]);setpts(o,P,spinq(ax,w*np.maximum(0,u)+e*9))
    return f
def burst():
    hall(9,False);wl=paint((.40,.30,.18));k=plain((.60,.58,.53),.5);[box(.49,.12,2.6,wl,(s*.665,4.56,1.3),bev=0) for s in(-1,1)];box(.84,.12,.52,wl,(0,4.56,2.34),bev=0);[box(.09,.03,2.1,k,(s*.465,4.485,1.05)) for s in(-1,1)];box(1.05,.035,.10,k,(0,4.48,2.13));box(2.4,3,2.6,plain((.01,.008,.007),1),(0,6.15,1.3),bev=0);m=plain((.25,.07,.05),.42);d=[box(.82,.045,2.05,m,(.41,0,1.03))]
    for x in(.21,.61):
        for z,h_ in((1.5,.72),(.55,.62)): d.append(box(.29,.012,h_,m,(x,-.024,z),bev=.01))
    d.append(ball(.03,plain((.5,.35,.12),.25,1),(.76,-.06,1.0)));return par(d,empty((-.41,4.49,0)))
def J2():  # day twenty-five: the door gives way
    dr=burst();ob=lowcoin();T=tide(.82,46000,ob,1,5,.09,1.5,1.0);ph=.80;S=spray(1000,ob,lambda r,n:np.stack([r.uniform(-.36,.36,n),np.full(n,4.35),r.uniform(.3,1.9,n)],-1),lambda r,n:np.stack([r.normal(0,.45,n),-r.uniform(1.2,4.6,n),r.uniform(-.2,2.2,n)],-1),4,(ph,ph+1.3));e=daycard(25,(.29,1.15,0),-16,.32);area((.3,-1.6,2.3),(0,2.2,.6),.8,60,(1,.86,.66));area((0,3.7,2.35),(0,3.2,0),.6,26,(1,.78,.5));c=cam((0,-1.4,1.3),(0,.5,1.2),30,1.5,3.4);D=2.1
    def up(t):
        u=max(0,t-ph);k=1-(1-cl(u/.30))**2;b=.8*math.sin(t*55)*cl((t-.15)/.4)*(t<ph);dr.rotation_euler=(0,0,rad(-(104*k)+b*.8));dr.location.y=4.49;s=u*2.9;T(4.45-s if u>0 else 4.6,.02+1.5*sm(u/.7),s,0,4.62,lambda y:np.where(y>4.35,.46,1.0));S(t,None);q=t/D;j=1.0*(t<ph)*cl((t-.15)/.4)+2.0*math.exp(-u*3)*(u>0);shotcam(c,(lr(-.18,-.10,q),lr(-1.15,-1.45,q),lr(.72,1.0,q)),(.02,3.4,lr(.95,.72,q)),t,lr(42,48,q),(0,lr(4.3,1.6,sm((t-.8)/1.0)),.6),.5+j,1.5*math.sin(t*3)*(1+j),19)
        if t>1.5: z=(t-1.5);e.location=(.29,1.15-1.2*z,.25*z);e.rotation_euler=(rad(40*z),0,rad(-16-60*z))
    return up,D
def J3():  # up to the waist
    hall();ob=lowcoin();T=tide(.82,85000,ob,2,7.2,.12,.5,1.0);h=make('guy');h.rig.location=(0,.35,0);S=spray(260,ob,lambda r,n:np.stack([r.uniform(-.6,.6,n),r.uniform(1.2,2.4,n),r.uniform(.9,1.4,n)],-1),lambda r,n:np.stack([r.normal(0,.5,n),-r.uniform(.8,3.2,n),r.uniform(.8,3.0,n)],-1),5,(-.4,2.0));area((.45,-2.3,2.2),(0,.3,1.2),.7,40,(1,.88,.72));area((-.4,2.2,2.3),(0,.4,1.3),.5,34,(.7,.82,1));c=cam((0,-1.4,1.3),(0,.5,1.2),30,1.5,2.6);D=2.1
    def up(t):
        w=math.sin(t*3.4);H=lr(.72,.98,sm(t/D));T(-2.6-.6*t,H,.9*t+2,0);S(t);h.reset();h.stand();h.loc=V((.03*w,-.05*t,.02*abs(w)));h.spine(-3+4*w,4*w,6*w);h.head(lr(14,-4,sm((t-.35)/.4)),4*w,-5*w);h.look(lr(10,1,sm((t-.35)/.3)),0)
        for sd,s in(('L',1),('R',-1)): q=math.sin(t*6+s);hold(h,sd,(s*(.44+.03*q),.18,1.34+.09*q),pole=(s,.3,-.8),fingers=(s*.25,-.35,1),palm=(-s*.15,-1,.2));h.curl(sd,14,6,4)
        h.expr({'shock':1.0,'smile':.35*sm((t-1.2)/.4)},mouth_open=.10,eye_closure=blink(t,1.05));h.apply();f=face_at(h);k=t/D;shotcam(c,(lr(-.14,.08,k),lr(-1.62,-1.42,k),1.48),(0,.3,1.16),t,50,f,1.3,2.5*w,20)
    return up,D
from town import *
def yard(z=.10,near=1):  # the house, seen from the street; returns y of its front
    sky(36,-142,sun=3.6);y=street(90);hy=y+6;house((0,hy,0));house((-15,hy,0),0,(.55,.42,.28),(.16,.08,.06),(.06,.12,.20),flip=-1);house((15.5,hy,0),0,(.30,.38,.42),flip=-1)
    box(90,6,z,soil(),(0,y+3,z/2),bev=0);lawn(-9,9,y,hy,z,240,(0,y,near*9),skip=(-2.28,-.92,y,hy));box(1.3,6,.05,bricks('path',(.40,.36,.31),(.50,.45,.39),(.20,.20,.18),.42,.21,.012,.9,.5,.012,'Object'),(-1.6,y+3,z+.0),bev=.01);treeline(hy+22);tree((-6.6,y+2.0,0),6.5,2.2,seed=1);tree((8.6,y+2.2,0),6,2.1,seed=4);hedge((3.5,hy-.7,z),3.3);return hy
def livepile(c,n,ob,f,a=(0,2*math.pi),seed=0,tilt=20,sink=.012,smooth_=1):  # coins sliding outwards on a heap that can grow: up(R, flow, *args) with height f(x,y,*args) above c
    rn=np.random.default_rng(seed);A=rn.uniform(*a,n);u0=rn.random(n);j=rn.random(n);o=instances(np.zeros((n,3)),np.tile([1.,0,0,0],(n,1)),ob);k=70;ga,gr=np.meshgrid(np.linspace(*a,k),np.linspace(0,1,k)**.7);me=bpy.data.meshes.new('under');me.from_pydata(np.zeros((k*k,3)).tolist(),[],[(q*k+i,q*k+i+1,(q+1)*k+i+1,(q+1)*k+i) for q in range(k-1) for i in range(k-1)]);un=obj(me,plain((.075,.032,.017),.8,.2),smooth=True)
    def up(R,flow,*g):
        r=R*np.sqrt((u0+flow)%1);x=r*np.cos(A);y=r*np.sin(A);z=f(x,y,*g);e=.03;nr=np.stack([-(f(x+e,y,*g)-f(x-e,y,*g))/(2*e),-(f(x,y+e,*g)-f(x,y-e,*g))/(2*e),np.ones(n)],-1);Q=quats(nr,tilt,np.random.default_rng(seed+1));setpts(o,np.stack([c[0]+x,c[1]+y,np.where(z>.012,c[2]+z-j*sink,-9)],-1),Q)
        G=gr.ravel()*R;X=G*np.cos(ga.ravel());Y=G*np.sin(ga.ravel());Z=f(X,Y,*g);un.data.vertices.foreach_set('co',np.stack([c[0]+X,c[1]+Y,c[2]+Z-sink*1.2-.012],-1).astype(np.float32).ravel());un.data.update()
    return up
def cone(H,R,lump=.10,seed=0,soft=.12): return lambda x,y,h=1,q=1:(H*h*(1-np.sqrt(x*x+y*y+(R*q*soft)**2)/(R*q)*.995)+H*h*lump*rough(x,y,R*.8,seed)*np.clip(1-np.hypot(x,y)/(R*q),0,1)**.5)
def doorgap(hy): return box(.86,.05,2.05,plain((.012,.010,.009),1),(-1.6,hy-.055,.45+1.03),bev=0)
def K1():  # the friends have had enough and walk off while the house starts to leak
    hy=yard();doorgap(hy);A=make('friend');B=make('woman');cl_=[cluster(26,.034,i) for i in range(1)][0];f=cone(1.5,3.4,.10,3);P=livepile((-1.6,hy-.05,.12),9000,cl_,f,(math.pi,2*math.pi),2);S=spray(900,lowcoin(),lambda r,n:np.stack([r.uniform(-1.95,-1.25,n),np.full(n,hy-.1),r.uniform(.9,2.2,n)],-1),lambda r,n:np.stack([r.normal(0,.5,n),-r.uniform(.6,2.6,n),r.uniform(-.2,1.4,n)],-1),4,(.4,3.2),.12);area((-2.6,3.6,2.6),(-1.0,7,1.4),1.6,60,(1,.92,.80));c=cam((0,-1,1.4),(0,.3,1.1),40,2,2.0);D=3.35
    def up(t):
        y=8.9-1.0*t;g=sm((t-.45)/2.6);P(lr(.35,3.4,g),t*.35,lr(.05,1,g),lr(.12,1,g));S(t)
        for q,x,ph,s0 in((A,-1.42,0,1),(B,-.58,.43,-1)): q.rig.location=(x,y+(.0 if q is A else .12),.13);q.rig.rotation_euler=(0,0,0);walk(q,t*.92+ph,step=.27,arms=.16,lean=2)
        k=kf(t,(0,0),(.45,0),(.85,1),(1.6,1),(2.0,0));h=sm((t-1.5)/.4);w=.05*math.sin(t*9)
        G=A.rig.location
        for sd,s in(('R',-1),('L',1)):
            p=A.fk('wrist.'+sd)[1];A.arm(sd,V(p).lerp(V((s*.40,-.24,1.18+.03*math.sin(t*3))),k),pole=(s*.5,.5,-1),fingers=V((s*.05,-.15,-1)).lerp(V((s*.65,-.70,.25)),k),palm=V((-s,.2,0)).lerp(V((0,-.1,1)),k));A.curl(sd,lr(22,8,k),10)
        A.head(-3,5*k,lr(8,-10,k));A.look(0,lr(8,0,k));A.expr({'smile':.9},mouth_open=.10*max(0,math.sin(t*12))*(t<2),eyebrows_up=.5*k,eye_closure=blink(t,1.1,2.6));B.head(lr(0,-8,h),0,-14+6*math.sin(t*2));B.look(0,-6);B.expr({'grin':.95},mouth_open=.22*h,eye_closure=.3*h+blink(t,.7));A.apply();B.apply();shotcam(c,(-1.0+.03*t,y-3.25-.05*t,1.62),(-1.02,y+.5,lr(1.28,1.32,t/D)),t,46,face_at(A),1.0,0,21)
    return up,D
def L():  # day twenty-eight: it comes out of the windows
    hy=yard();doorgap(hy);cl_=cluster(26,.034,0);lo=lowcoin();P=livepile((-1.6,hy-.05,.12),26000,cl_,cone(2.15,5.6,.10,3),(math.pi,2*math.pi),2);W=[(0,4.05),(3.3,4.05),(-3.3,4.05),(3.4,1.65)];PW=[];SP=[]
    for i,(x,z) in enumerate(W): box(1.02,.04,.62,plain((.012,.010,.009),1),(x,hy-.075,z-.33),bev=0);h=.60;f=lambda x_,y_,*g:.50*np.exp(-(x_/.40)**4)*np.clip(1+y_/.16,0,1)*1.0;livepile((x,hy-.05,z-.66),700,cl_,f,(math.pi,2*math.pi),i,tilt=24)(.5,.0);SP.append(spray(2600,lo,lambda r,n,x=x,z=z:np.stack([r.uniform(x-.45,x+.45,n),np.full(n,hy-.16),r.uniform(z-.55,z-.15,n)],-1),lambda r,n:np.stack([r.normal(0,.22,n),-r.uniform(.5,1.7,n),r.uniform(-.3,.6,n)],-1),i,(-1.2,2.8),.15,sc=np.full(2600,1.25)));PW.append(livepile((x,hy-.75,.10),5200 if i<2 else 3000,cl_,cone(.95,1.9,.10,i),(0,2*math.pi),9+i))
    SP.append(spray(3200,lo,lambda r,n:np.stack([r.uniform(-1.98,-1.22,n),np.full(n,hy-.1),r.uniform(1.4,2.4,n)],-1),lambda r,n:np.stack([r.normal(0,.6,n),-r.uniform(1.2,4.2,n),r.uniform(0,1.6,n)],-1),8,(-1,2.8),.15,sc=np.full(3200,1.2)));daycard(28,(1.05,6.9,.10),-10,.85);c=cam((0,-1,1.4),(0,.3,1.1),40,2,8);D=2.85;fd=cone(2.15,5.6,.10,3)
    def up(t):
        g=sm(t/D);P(lr(3.6,5.6,g),t*.32,lr(.72,1,g),lr(.66,1,g));[q(lr(1.0,1.9,g),t*.45,lr(.5,1,g),lr(.55,1,g)) for q in PW];[q(t) for q in SP];k=t/D;shotcam(c,(lr(.9,-.1,k),lr(-1.6,.2,k),lr(1.25,1.55,k)),(-.1,hy,lr(2.75,2.65,k)),t,lr(50,49,k),(0,hy-2,2),1.4,lr(-1.5,1,k),22)
    return up,D
def M1():  # day thirty: the mountain grows over the house
    hy=yard();doorgap(hy);daycard(30,(.0,.25,.0),-7,.76);K=[cluster(46,.042,i) for i in range(2)];F=cone(5.2,10.8,.07,5,.07);P=[livepile((0,hy-.9,.05),62000,k,F,(0,2*math.pi),i,tilt=11,sink=.02) for i,k in enumerate(K)];c=cam((0,-1,1.4),(0,.3,1.1),40,2,9);D=3.5;S=spray(2600,K[0],lambda r,n:np.stack([r.normal(0,1.6,n),r.uniform(hy-3,hy-.5,n),r.uniform(.5,3.2,n)],-1),lambda r,n:np.stack([r.normal(0,2.2,n),r.normal(-1.6,1.4,n),r.uniform(2,6.5,n)],-1),4,(-.8,3.0),.1,sc=np.full(2600,.42))
    def up(t):
        g=.42+.58*sm(t/2.6);[p(10.8*g**.62,t*.10+i*.5,g,g**.62) for i,p in enumerate(P)];S(t);k=sm(t/D);shotcam(c,(lr(-.5,-1.1,k),lr(-2.6,-6.2,k),lr(.75,1.5,k)),(0,hy-2,lr(1.9,2.9,k)),t,lr(48,50,k),(0,lr(4,hy-6,k),1.5),1.5+1.0*(t<2.6),lr(1.5,-1,k),23)
    return up,D
def peakguy(h,t,z,hy):
    h.rig.location=(0,hy-.95,z-.10);h.rig.rotation_euler=(0,0,rad(lr(10,-6,sm(t/2.5))));h.reset();h.stand();w=sm((t-.15)/.45);b=abs(math.sin(t*5.2));h.loc=V((0,0,.02*b));h.spine(-6*w,3*math.sin(t*2.6),0);h.head(-10*w,0,6*math.sin(t*2));h.look(0,0)
    for sd,s in(('L',1),('R',-1)): q=h.fk('wrist.'+sd)[1];h.arm(sd,V(q).lerp(V((s*(.42+.03*b),-.05,1.98+.06*b)),w),pole=(s,.3,-.4),fingers=V((0,0,-1)).lerp(V((s*.35,0,1)),w),palm=V((-s,0,0)).lerp(V((-s*.3,-1,.1)),w));h.curl(sd,lr(16,76,w),lr(10,40,w))
    h.expr({'grin':1.05},mouth_open=.42*w,eye_closure=.2);h.apply()
def M2():  # hero shot: from his face to the whole mountain
    hy=yard();K=[cluster(46,.042,i) for i in range(2)];F=cone(5.2,10.8,.07,5,.07);[livepile((0,hy-.9,.05),62000,k,F,(0,2*math.pi),i,tilt=11,sink=.02)(10.8,i*.5,1,1) for i,k in enumerate(K)];f1=lambda x,y,*g:F(x,y);livepile((0,hy-.9,.052),16000,lowcoin(),f1,(0,2*math.pi),7,tilt=26,sink=.004)(1.7,0);z=.05+float(F(np.zeros(1),np.zeros(1))[0]);h=make('guy');c=cam((0,-1,1.4),(0,.3,1.1),40,2,4.5);D=2.8
    def up(t):
        peakguy(h,t,z,hy);k=sm((t-.25)/2.3);d=lr(2.5,15.5,k**1.25);a=rad(lr(-14,22,k));p=V((d*math.sin(a),hy-.95-d*math.cos(a),z+lr(1.25,5.0,k)));shotcam(c,p,V((0,hy-.95,z+lr(1.42,-1.1,k))),t,lr(42,47,k),face_at(h),1.0,lr(3,0,k),24)
    return up,D
def N1():  # one more day
    O=board(31);c=cam((0,-1,1.4),(0,0,1.4),40,1.6,4);D=2.55;hit=1.28
    def up(t):
        for i,e in enumerate(O[:30]): e.rotation_euler=(rad(4*math.exp(-max(0,t-hit)*7)*math.sin((t-hit)*40+i) if t>hit else 0),0,0)
        k=cl((t-hit+.26)/.26);O[30].location=(0,lr(-.75,-.062,k*k),lr(1.02,.813,k));O[30].rotation_euler=(rad(lr(-35,0,k)),0,rad(lr(-24,0,k)));[setattr(q,'hide_render',t<hit-.26) for q in O[30].children];s=sm((t-.25)/.95);shotcam(c,(lr(.10,.0,s),lr(-2.00,-1.02,s),lr(1.45,1.02,s)),(0,0,lr(1.45,.94,s)),t,lr(48,44,s),(0,-.06,1),.6+3.2*math.exp(-max(0,t-hit)*8)*(t>hit),lr(2,-1,s),25)
    return up,D
def N2():  # ten million: a wave of pennies comes down the street
    hy=yard();cb=cluster(46,.042,1);T=tide(5.2,120000,cb,3,16,.16,1.35,1.15);e=empty((0,0,0),(0,0,-90));par(T.objs,e);h=make('guy');S=spray(1500,cb,lambda r,n:np.stack([r.uniform(4,10,n),r.uniform(-5,6,n),r.uniform(1.5,3.2,n)],-1),lambda r,n:np.stack([-r.uniform(5,9.5,n),r.normal(0,1.2,n),r.uniform(1,4.8,n)],-1),4,(-.3,1.9),.05,sc=np.full(1500,.45));c=cam((0,-1,1.4),(0,.3,1.1),40,2,4);D=1.95
    def up(t):
        x=1.9-3.6*t;T(6.2-4.5*t,3.6,4.5*t+3,.0);S(t);h.rig.location=(x,-.2,0);h.rig.rotation_euler=(0,0,rad(-90));walk(h,t*1.75+.1,step=.46,lift=.30,arms=.30,lean=15,drop=.07);u=math.sin(2*math.pi*(t*1.75+.1))
        for sd,s in(('L',1),('R',-1)): h.arm(sd,V((s*.20,-.16-.22*u*s,1.10+.16*u*s)),pole=(s*.4,1,-.5),fingers=(-s*.1,-.6,.75),palm=(-s,0,0));h.curl(sd,55,30)
        h.head(-8,2*u,lr(0,0,t));h.expr({'shock':1.1},mouth_open=.15);h.apply();shotcam(c,(x-2.75,.35,1.25),(x+1.2,-.1,1.30),t,52,face_at(h),2.6,2.5*math.sin(t*5),26)
    return up,D
def O1():  # every stack is twice the last one
    office();ob=lowcoin();X=[-.115+i*.0245 for i in range(10)];[stack(2**i,(x,0,DZ),i,ob) for i,x in enumerate(X)];area((-.7,-.8,1.7),(0,0,.95),.4,17,(1,.88,.72));area((.8,.3,1.5),(0,0,1.0),.4,16,(.58,.76,1));c=cam((0,-1,1.4),(0,.3,1.1),40,.6,4.5);D=1.95
    def up(t): k=sm(t/1.75);shotcam(c,(lr(-.13,.03,k),lr(-.17,-.98,k),lr(DZ+.045,DZ+.36,k)),(lr(-.085,.012,k),0,lr(DZ+.010,DZ+.365,k)),t,lr(34,52,k),(lr(-.09,.04,k),0,DZ+lr(.005,.2,k)),.3,lr(-3,0,k),27)
    return up,D
def O2():  # nothing ... everything
    hy=yard(near=.2);K=[cluster(46,.042,i) for i in range(2)];F=cone(5.2,10.8,.07,5,.07);[livepile((0,hy-.9,.05),62000,k,F,(0,2*math.pi),i,tilt=11,sink=.02)(10.8,i*.5,1,1) for i,k in enumerate(K)];o=coin((0,-2.6,.0),(78,0,6),shine=1.5);o.location=(0,-2.6,CR*.985);area((-.35,-2.95,.45),(0,-2.6,0),.2,1.6,(1,.92,.8));c=cam((0,-1,1.4),(0,.3,1.1),40,.6,3.2);D=3.4
    def up(t): r=sm((t-1.30)/.55);k=t/D;shotcam(c,(lr(.018,-.012,k),lr(-2.80,-2.77,k),lr(.026,.034,k)),(0,-2.6,lr(.021,.060,sm((t-.9)/1.5))),t,lr(42,50,sm((t-1.0)/1.4)),(0,lr(-2.6,2.5,r),lr(.01,2.4,r)),.06,0,28);c.data.dof.aperture_fstop=lr(3.2,11,r)
    return up,D
def P1():  # the banker leans in
    office();keys(1,1.1,0,.35);h=make('doc',hi=1);h.rig.location=(0,.62,0);c=cam((0,-1,1.4),(0,.3,1.1),40,.6,2.0);D=1.5
    def up(t):
        h.reset();h.stand();k=sm(t/1.1);h.spine(lr(6,17,k),0,0);h.head(lr(0,-9,k),lr(0,6,k),0);h.look(-1,0);n=sm((t-.55)/.3);h.expr({'smile':.55},eyebrows_left_up=.95*n,eyebrows_right_down=.25*n,eye_closure=blink(t,.35),mouth_open=.10*max(0,math.sin(t*12))*(t<1.1));h.apply();f=face_at(h);shotcam(c,(f.x+.06,f.y-lr(.80,.66,t/D),f.z+.01),(f.x,f.y,f.z-.045),t,34,f,.5,lr(0,2,k),29)
    return up,D
def P2():  # a million behind, one penny in front of you
    office();keys(1.05,1,0,.3);h=make('doc');h.rig.location=(0,.68,0);briefcase((.215,.12,DZ),-8,100);Y=-.27;box(.062,.055,.115,fabric((.03,.03,.05),600),(-.10,Y,DZ+.0575),bev=.006,seg=3);coin((-.10,Y,DZ+.115+CR*.97),(82,0,-6),shine=1.5);area((-.36,Y-.30,1.20),(-.10,Y,.88),.2,1.5,(1,.88,.68));c=cam((0,-1,1.4),(0,.3,1.1),40,.6,4.0);D=2.95
    def up(t):
        h.reset();h.stand();k=sm(t/.6);b=.010*math.sin(t*2.6);n=sm((t-1.35)/.4);h.spine(10,3*n,0);h.head(2-3*n,lr(0,-7,n),0);h.look(lr(6,1,n),0)
        hold(h,'R',V((-.30,.30,.92)).lerp(V((-.25,.17,1.035+b)),k),pole=(-1,.4,-.7),fingers=(.10,-1,-.02),palm=(.25,.02,1));h.curl('R',12,8,4)
        hold(h,'L',(.30,.42,1.262+.004*math.sin(t*2)),pole=(1,.5,-.3),fingers=(-.35,-.9,-.10),palm=(0,.1,-1));h.curl('L',lr(16,30,max(0,math.sin(t*7))*.4),10);h.expr({'smile':.75},eyebrows_up=.55*n,eye_closure=blink(t,.9,2.4),mouth_open=.10*max(0,math.sin(t*12))*(.1<t<1.2));h.apply();q=t/D;r=sm((t-1.2)/.5);shotcam(c,(lr(-.05,-.07,q),lr(-.90,-.80,q),lr(1.10,1.05,q)),(.0,.20,lr(1.105,1.075,q)),t,61,face_at(h).lerp(V((-.10,Y,DZ+.125)),r),.5,0,30)
    return up,D
FN=dict(A1=A1,A2=A2,B1=B1,B2=B2,C1=C1,C2=C2,D1=D1,E1=E1,E2=E2,F=F,G1=G1,G3=G3,H1=lambda:lift(0,2.05),H2=lambda:lift(1,1.95),H3=H3,I1=I1,I2=I2,J1=J1,J2=J2,J3=J3,K1=K1,L=L,M1=M1,M2=M2,N1=N1,N2=N2,O1=O1,O2=O2,P1=P1,P2=P2)
SPEED=1
CUTS=[('A1',0.0,0),('A2',2.667,0),('B1',4.0,0),('B2',5.375,0),('C1',7.167,0),('C2',8.875,0),('D1',10.667,0),('E1',12.917,0),('E2',16.25,0),('F',18.542,0),('G1',21.667,0),('G3',25.208,0),('H1',27.208,0),('H2',29.167,0),('H3',31.042,0),('I1',33.083,0),('I2',36.083,0),('J1',37.333,0),('J2',39.375,0),('J3',41.417,0),('K1',43.417,0),('L',46.708,0),('M1',49.5,0),('M2',52.958,0),('N1',55.708,0),('N2',58.208,0),('O1',60.083,0),('O2',62.0,0),('P1',65.333,0),('P2',66.792,0)]
