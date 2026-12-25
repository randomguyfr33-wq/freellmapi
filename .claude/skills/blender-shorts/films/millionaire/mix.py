from snd import *
from render import cuts
C={n:a/24 for n,a,_,_ in cuts()};E_=[a/24 for _,a,_,_ in cuts()];rn=np.random.default_rng(6)
def swell(d,a,b): t=T(d);return norm(bp(nz(d),a,b))*np.sin(np.pi*t/d)**2
def flap(v=1): return v*norm(bp(nz(.07),900,5200))*np.exp(-T(.07)/.018)   # one banknote
def riffle(d,n,g=1):  # a handful of notes
    x=np.zeros(int((d+.2)*SR))
    for i in range(n): a=int(rn.random()*d*SR);c=flap(.3+.7*rn.random());x[a:a+len(c)]+=c
    return norm(x)*g
def ching():  # till bell
    x=sum(q*np.pad(tone(f0,.9,e),(int(s*SR),5760-int(s*SR))) for f0,e,s,q in((2093,.28,0,.7),(2637,.34,.07,1),(4186,.12,.07,.4)));x[:int(.06*SR)]+=.5*norm(nz(.06))[:int(.06*SR)]*np.exp(-T(.06)/.012)[:int(.06*SR)];return norm(x)
def crowd(d):  # many happy voices far away
    t=T(d);x=np.zeros(len(t))
    for i in range(14): f0=rn.uniform(210,430);w=np.sin(2*np.pi*rn.uniform(2,5)*t+rn.uniform(0,6));p=2*np.pi*np.cumsum(f0*(1+.05*w))/SR;x+=sum(np.sin(k*p+i*k)/k for k in range(1,9))*(.6+.4*np.sin(2*np.pi*rn.uniform(.6,1.8)*t+i))
    x=norm(bp(x,600,2600))+.5*norm(bp(nz(d),900,3600));return norm(x)*np.minimum(1,t/.25)*np.clip((d-t)/.4,0,1)
def rumble(d): t=T(d);return norm(lp(nz(d),130))*np.minimum(1,t/.4)*np.clip((d-t)/.6,0,1)*.6
SEC=[(0,4.12,(48,55,60,64),(72,76,79,84),1),(4.12,8.54,(45,52,57,60),(69,72,76,72),0),(8.54,13.33,(41,48,53,57),(65,69,72,77),1),(13.33,16.33,(43,50,55,59),(67,71,74,79),1),(16.33,21.12,(45,52,57,60),None,0),(21.12,24.5,(41,48,53,56),(65,68,72,68),0),(24.5,29.46,(38,45,50,53),(62,65,69,74),1),(29.46,37.75,(43,50,55,58),(67,70,74,79),1),(37.75,40.54,(38,45,50,53),None,0),(40.54,48.71,(45,52,57,60),(69,72,76,72),0),(48.71,52.62,(41,48,53,57),(65,69,72,77),1),(52.62,56.17,(43,50,55,59),(67,71,74,71),0),(56.17,59.58,(45,52,57,60),(69,72,76,72),0),(59.58,65.31,(48,55,60,64),(72,76,79,84),0)]
music(SEC)
for i,t in enumerate(E_[1:]): put(f,wh(.36,280+i%3*90,2300+i%4*260),t-.20,.12 if i%2 else .16,.3*(-1)**i)
# rich
put(f,riffle(2.1,70),C['A1'],.10);put(f,riffle(1.8,60),C['A2'],.10);put(f,ching(),C['A2']+.10,.13);put(f,crowd(4.0),C['A1']+.1,.035)
put(f,swell(.5,200,1200),C['B1']+.05,.05);put(f,riffle(.6,16),C['B1']+.45,.09);put(f,riffle(1.2,30),C['B2']+.05,.08,-.3);put(f,crowd(1.7),C['B3'],.10)
put(f,crowd(2.2),C['C1'],.10);[put(f,step(),C['C1']+.05+i*.19,.12,rn.uniform(-.5,.5)) for i in range(11)]
put(f,thud(120,.06,.25),C['C2']+.36,.45);put(f,click(500,3600,.10,.02),C['C2']+.36,.25);put(f,riffle(.7,18),C['C2']+.40,.08);put(f,ching(),C['C3']+.25,.10,.2);[put(f,step(),C['C3']+.1+i*.36,.12) for i in range(3)]
t=T(1.2);put(f,norm(lp(sum(np.sign(np.sin(2*np.pi*np.cumsum(58+46*np.sin(np.pi*t/1.2)**2)/SR*k))/k for k in(1,2,3)),900))*np.sin(np.pi*t/1.2)**.7,C['D1']+.02,.07);put(f,click(1200,5200,.08,.016),C['D2']+.30,.3);put(f,thud(150,.05,.2),C['D2']+.30,.25)
# nobody works
t=T(4.7);put(f,(np.sin(2*np.pi*120*t)+.4*np.sin(2*np.pi*240*t))*np.minimum(1,t/.4)*np.clip((4.7-t)/.4,0,1),C['E1'],.012);put(f,swell(1.0,300,1100),C['E1']+.3,.03)
for i in range(9): put(f,click(1500,5200,.04,.008),C['E2']+.05+i*.17,.045,rn.uniform(-.3,.3))
put(f,norm(sum(np.sin(2*np.pi*q*T(1.1))*np.exp(-T(1.1)/.4) for q in(1318,2637,3951))),C['E3']+.10,.04)
put(f,rumble(1.4),C['F1'],.20);put(f,riffle(1.3,70),C['F1'],.10);[put(f,click(900,3600,.06,.014),C['F2']+q,.14,p) for q,p in((1.02,-.3),(1.12,.3))];put(f,riffle(.7,18),C['F2']+1.25,.08)
# prices
for i,s in enumerate((.55,.85,1.10,1.32,1.52,1.72)): put(f,click(1400,5600,.06,.012),C['G1']+s,.26);put(f,tone(520*1.19**i,.22,.06),C['G1']+s,.09)
put(f,ching(),C['G1']+1.73,.12);put(f,swell(.3,700,3000),C['G2']+1.02,.10);put(f,ching(),C['G2']+1.24,.17);put(f,bo(52,1.0,.35),C['G2']+1.24,.35);put(f,thud(100,.05,.2),C['G2']+1.45,.18)
put(f,rumble(1.9),C['H1'],.28);put(f,swell(1.7,120,900),C['H1']+.1,.08);put(f,bo(42,1.8,.6),C['H2']+.02,.65);put(f,swell(2.1,140,800),C['H2'],.07)
for i in range(0,65,2): s=.12+1.45*(i/65)**.75+.16;put(f,thud(82+i*.7,.05,.2),C['I1']+s,.17,rn.uniform(-.4,.4))
t=T(2.2);put(f,sum(np.sin(2*np.pi*hz(k)*t+k) for k in(43,50,55,62))*np.sin(np.pi*t/2.2),C['I2'],.022);put(f,swell(2.1,300,1600),C['I2'],.035)
# it has died before
put(f,swell(2.8,250,1100),C['J'],.06);t=T(2.6);put(m,sum(np.sin(2*np.pi*q*t)*np.exp(-t/w)*g for q,w,g in((196,1.0,1),(392.5,.7,.5),(588,.4,.3),(470,.5,.25))),C['J']+.12,.09)
for i in range(9): put(f,step(),C['K1']+.10+i*.295,.14,(-.2,.2)[i%2]);put(f,click(500,2400,.05,.010),C['K1']+.03+i*.28,.07)
for i in range(4): x=T(.16);put(f,np.sin(2*np.pi*np.cumsum(900+260*np.sin(np.pi*x/.16))/SR)*np.sin(np.pi*x/.16),C['K1']+.25+i*.62,.014)
for i in range(7): put(f,thud(150,.03,.14),C['K2']+1.30+.17*i,.22);put(f,flap(),C['K2']+1.30+.17*i,.13)
put(f,thud(160,.03,.14),C['K3']+1.22,.25);put(f,flap(),C['K3']+1.22,.18)
for i in range(6): d=.10;t=T(d);x=sum(np.sin(2*np.pi*330*(1.12-.03*i)*k*t+k)/k**1.1 for k in range(1,9));x=norm(bp(x,700,3400)+.3*bp(nz(d),1500,4600));put(f,x*np.sin(np.pi*t/d),C['K3']+1.45+i*.15,.05)
t=T(1.7);put(f,(norm(lp(nz(1.7),700))*(.55+.45*np.sin(2*np.pi*9*t))+.25*norm(bp(nz(1.7),1500,5000))*(np.sin(2*np.pi*9*t)>.6))*np.minimum(1,t/.1)*np.clip((1.7-t)/.15,0,1),C['L1'],.13)
for i in range(14): put(f,click(1800,6000,.04,.007),C['L2']+.62+i*.085,.12);put(f,tone(700*1.05**i,.10,.03),C['L2']+.62+i*.085,.03)
put(f,riffle(.5,8),C['M1']+.1,.10);[put(f,flap(),C['M2']+.10+.12*i,.24,(i-1)*.4) for i in range(3)];put(f,thud(110,.05,.2),C['M2']+.44,.22)
for i,k in enumerate((67,64,60)): put(m,pl(k,1.6),C['M2']+.75+i*.17,.10)
put(f,crowd(2.0),C['N1'],.055);put(f,riffle(1.6,24),C['N1'],.06);put(f,swell(.3,200,900),C['N2']+.12,.10);put(f,bo(46,1.3,.45),C['N2']+.34,.40);put(f,riffle(1.0,22),C['N2']+.05,.07)
# what is worth having
put(f,wh(.4,500,3000),C['O1']+.12,.12);put(f,riffle(1.3,30),C['O1']+.1,.09);put(f,flap(),C['O2']+.62,.18);put(f,swell(.5,600,2600),C['O2']+.75,.06);put(f,norm(sum(np.sin(2*np.pi*q*T(1.2))*np.exp(-T(1.2)/.42) for q in(1318,2637,3951))),C['O2']+1.35,.045)
for i,k in enumerate((72,76,79,84)): put(m,pl(k,2.4),C['O3']+.35+i*.16,.13)
save()
