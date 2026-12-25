from snd import *
from render import cuts
C={n:a/24 for n,a,_,_ in cuts()};E_=[a/24 for _,a,_,_ in cuts()];rn=np.random.default_rng(11)
def swell(d,a,b): t=T(d);return norm(bp(nz(d),a,b))*np.sin(np.pi*t/d)**2
def crowd(d,hi=1.0,n=16,flat=0):  # many voices; hi=2 for children
    t=T(d);x=np.zeros(len(t))
    for i in range(n): f0=rn.uniform(150,330)*hi;w=np.sin(2*np.pi*rn.uniform(2,5)*t+rn.uniform(0,6));p=2*np.pi*np.cumsum(f0*(1+.05*w))/SR;x+=sum(np.sin(k*p+i*k)/k for k in range(1,9))*(.6+.4*np.sin(2*np.pi*rn.uniform(.6,1.8)*t+i))
    x=norm(bp(x,500,2600))+.5*norm(bp(nz(d),800,3600));return norm(x)*np.minimum(1,t/.2)*np.clip((d-t)/.3,0,1)
def land(n=26,sp=.07,g=1):  # a lot of feet hitting the ground, not quite together
    x=np.zeros(int(.7*SR))
    for i in range(n): a=int(abs(rn.normal(0,sp))*SR);c=step(.4+.6*rn.random());x[a:a+len(c)]+=c[:max(0,len(x)-a)]
    y=thud(62,.12,.6);x[:len(y)]+=2.2*y;return norm(x)*g
def rumble(d): t=T(d);return norm(lp(nz(d),130))*np.minimum(1,t/.2)*np.clip((d-t)/.5,0,1)*.6
def horn(f0,d=.5,g=1): t=T(d);return norm(bp(sum(np.sign(np.sin(2*np.pi*f0*q*t)) for q in(1,1.26)),300,3000))*np.minimum(1,t/.02)*np.clip((d-t)/.05,0,1)*g
def scratch(d,f0=47): t=T(d);return norm(bp(nz(d),2200,7600))*np.abs(np.sin(np.pi*f0/3*t))**2*np.minimum(1,t/.1)*np.clip((d-t)/.1,0,1)
def space(d,ks=(38,45,50,57)): t=T(d);return sum(np.sin(2*np.pi*hz(k)*t*(1+.001*np.sin(t+k))+k) for k in ks)*np.sin(np.pi*t/d)**.6
SEC=[(0,4.04,(45,52,57,60),(69,72,76,72),1),(4.04,6.58,(41,48,53,56),(65,68,72,68),0),(6.58,11.29,(48,55,60,64),(72,76,79,76),1),(11.29,17.12,(43,50,55,59),(67,71,74,71),0),(17.12,20.46,(45,52,57,60),None,0),(20.46,24.04,(41,48,53,57),(65,69,72,69),0),(24.04,26.5,(38,45,50,57),(69,74,77,81),0),(26.5,32,(43,50,55,58),(67,70,74,70),0),(32,36.08,(48,55,60,64),(72,76,79,76),0),(36.08,43.08,(41,48,53,57),(65,69,72,77),1),(43.08,45.46,(43,50,55,59),None,0),(45.46,49.42,(38,45,50,53),(62,65,69,74),1),(49.42,56.12,(45,52,57,60),(69,72,76,81),1),(56.12,59.38,(41,48,53,57),(65,69,72,69),0),(59.38,65.37,(48,55,60,64),(72,76,79,76),0)]
music(SEC)
for i,t in enumerate(E_[1:]): put(f,wh(.36,280+i%3*90,2300+i%4*260),t-.20,.11 if i%2 else .15,.3*(-1)**i)
put(f,crowd(2.1),C['A1'],.08);put(f,crowd(2.0),C['A2'],.09);put(f,land(),C['A2']+1.16,.55)
put(f,bo(40,1.8,.6),C['B1']+.80,.65);put(f,swell(1.3,150,1800),C['B1']+.35,.20);put(f,space(2.5),C['B1'],.016);t=T(1.4);put(f,np.sin(2*np.pi*np.cumsum(210*np.exp(-t*1.1))/SR)*np.exp(-t/.5),C['B1']+.82,.10)
put(f,swell(1.9,180,1400),C['C1']-.1,.22);put(f,rumble(1.7),C['C1'],.22);[put(f,step(),C['C2']+.02+i*.085,.10+.05*rn.random(),rn.uniform(-.7,.7)) for i in range(20)];put(f,crowd(1.7),C['C2'],.05)
put(f,space(1.3,(50,57,62)),C['C3'],.02);put(f,swell(.35,700,3200),C['C3']+.32,.10);put(f,thud(180,.05,.2),C['C3']+.68,.35);put(m,pl(88,1.4),C['C3']+.70,.12)
put(f,swell(.4,300,1200),C['D1']+.35,.06);put(f,crowd(1.8),C['D1'],.05);put(f,thud(120,.06,.25),C['D2']+.30,.35);put(f,swell(1.6,250,1500),C['D3']+.1,.10)
# three, two, one
for i,n in enumerate(('E2','E3','E4')): put(f,tone(660,.30,.10),C[n]+.02,.12);put(f,thud(90,.08,.3),C[n]+.02,.35)
t=T(2.2);put(f,norm(bp(nz(2.2),200,1600))*(t/2.2)**2,C['E2'],.10);put(f,crowd(.9),C['E5'],.16);put(f,swell(.8,500,3200),C['E5']-.05,.20);put(f,tone(880,.5,.22),C['E5']+.02,.12)
put(f,land(40,.05),C['F1']+.0,1.0);put(f,bo(38,1.8,.6),C['F1']+.01,.75);put(f,rumble(1.2),C['F1']+.02,.5)
for i in range(5): t=T(.12);put(f,norm(np.sin(2*np.pi*4300*t)*np.sin(2*np.pi*38*t))*np.sin(np.pi*t/.12),C['F1']+.72+i*.15,.016,.4)   # a cricket
for i in range(4): put(f,norm(bp(nz(.10),1800,5200))*np.sin(np.pi*T(.10)/.10),C['F2']+.2+i*.17,.045,.2)
put(f,space(2.6,(57,64,69,76)),C['G'],.018);[put(f,tone(1500+240*i,.4,.10),C['G']+.15+i*.21,.022,rn.uniform(-.5,.5)) for i in range(10)];put(f,swell(.5,900,4200),C['G']+.98,.10);put(f,click(1800,6000,.05,.01),C['G']+1.40,.3)
put(f,thud(56,.22,.9),C['H1']+.62,.85);t=T(1.6);put(f,norm(sum(np.sin(2*np.pi*q*t)*np.exp(-t/w) for q,w in((523,.5),(1377,.3),(2210,.2))))*(1+.3*np.sin(2*np.pi*5*t)),C['H1']+.62,.07);put(f,crowd(1.8,1.9),C['H2'],.035);[put(f,step(.5),C['H2']+.05+i*.11,.05,rn.uniform(-.4,.4)) for i in range(16)]
t=T(.86);put(f,norm(bp(np.sign(np.sin(2*np.pi*np.cumsum(195+22*np.sin(2*np.pi*4*t))/SR)),300,4200))*(.35+.65*t/.86)*np.clip((.86-t)/.03,0,1),C['I1'],.075,.3);put(f,swell(4.0,200,1100),C['I1'],.05)
t=T(1.5);put(f,sum(np.sin(2*np.pi*q*t)/k for q,k in((87,1),(174,1.6),(262,2.2),(110,1.3)))*np.minimum(1,t/.12)*np.clip((1.5-t)/.3,0,1),C['I2']+.15,.10)
# they tried it
put(f,norm(bp(nz(.4),1400,6200))*np.sin(np.pi*T(.4)/.4)**2,C['J']+.05,.15);put(f,thud(150,.05,.2),C['J']+.42,.25)
put(f,crowd(5.0,1.9),C['K1'],.10);[put(f,step(.6+.4*rn.random()),C['K1']+1.2+i*.043,.11,rn.uniform(-.7,.7)) for i in range(86)];[put(f,tone(980,.12,.05),C['K2']+s,.10) for s in(.37,1.09)];t=T(.7);put(f,norm(np.sin(2*np.pi*2900*t+6*np.sin(2*np.pi*26*t))+.3*bp(nz(.7),2400,5200))*np.minimum(1,t/.02)*np.clip((.7-t)/.1,0,1),C['K1']+.72,.035)
put(f,scratch(2.3,38),C['L']+.05,.045);put(f,click(1500,4000,.05,.01),C['L']+1.1,.10)
for n,per,p0,D_ in(('M1',.86,.80-.12,2.0),('N2',.80,.76-.10,2.05)):
    t0=p0
    while t0<D_: put(f,land(34,.045),C[n]+t0,.75);put(f,bo(40,1.0,.3),C[n]+t0,.45);t0+=per
for q in (.36,1.18): put(f,land(24,.05),C['M2']+q,.55);put(f,bo(42,1.0,.3),C['M2']+q,.45);[put(f,click(1800,6500,.04,.006),C['M2']+q+.05+.4*rn.random(),.07*rn.random()+.02,rn.uniform(-.5,.5)) for _ in range(26)];t=T(.35);put(f,norm(np.sin(2*np.pi*2350*t)*(1+np.sin(2*np.pi*34*t)))*np.exp(-t/.12),C['M2']+q+.03,.035)
# the show: a plain beat of our own
for i in range(9): put(f,thud(58,.10,.35),C['N1']+.05+i*.5,.42);put(f,click(3500,9000,.05,.012),C['N1']+.30+i*.5,.08)
put(f,crowd(4.6),C['N1'],.13);put(f,scratch(2.1,47),C['N3']+.02,.10);put(f,rumble(2.1),C['N3'],.42);put(f,thud(80,.12),C['N3']+1.36,.45)
put(f,space(3.2),C['O'],.018);put(f,swell(3.1,150,900),C['O'],.04)
# the way home
put(f,rumble(5.8),C['P1'],.16)
for s,q,d,g,p in((.25,392,.45,.055,-.4),(.95,349,.6,.045,.5),(1.35,440,.18,.05,.1),(1.60,440,.35,.05,.1),(3.0,330,.7,.05,-.5),(3.5,415,.3,.04,.4),(4.3,370,.5,.05,.2),(4.7,466,.25,.04,-.3),(5.1,392,.6,.045,.5)): put(f,horn(q,d),C['P1']+s,g,p)
t=T(.8);put(f,norm(bp(nz(.8),300,1800))*np.sin(np.pi*t/.8)**2,C['P2']+.95,.06)
f*=.52;save()
