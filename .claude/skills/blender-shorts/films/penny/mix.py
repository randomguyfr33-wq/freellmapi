from snd import *
from render import cuts
C={n:a/24 for n,a,_,_ in cuts()};E_=[a/24 for _,a,_,_ in cuts()];rn=np.random.default_rng(4)
def clink(p=0,v=1): f0=(3150,3720,4310,4980)[p%4]*(1+.03*rn.random());return v*(tone(f0,.32,.055)+.6*tone(f0*1.52,.32,.035)+.35*tone(f0*2.11,.32,.02)+.5*click(3000,9000,.32,.004))
def pour(d,g=1,dens=70,lo=1800,hi=9000):  # a stream of coins: hiss plus many little clinks
    n=int(d*SR);t=T(d);x=np.zeros(n+SR);x[:n]+=norm(bp(nz(d),lo,hi))[:n]*.16
    for i in range(int(dens*d)): a=int(rn.random()*n);c=clink(i,.10+.22*rn.random()**2);x[a:a+len(c)]+=c
    e=np.minimum(1,np.arange(len(x))/SR/.15)*np.clip((d+.25-np.arange(len(x))/SR)/.45,0,1);return norm(x*e)*g*.62
def rumble(d): t=T(d);return norm(lp(nz(d),130))*np.minimum(1,t/.4)*np.clip((d-t)/.6,0,1)*.6
SEC=[(0,4,(45,52,57,60),(69,72,76,72),0),(4,7.17,(48,55,60,64),(72,76,79,76),1),(7.17,10.67,(41,48,53,56),(65,68,72,68),0),(10.67,12.92,(48,55,60,64),(72,76,79,84),1),(12.92,18.54,(43,50,55,58),(67,70,74,70),0),(18.54,21.67,(41,48,53,56),None,0),(21.67,27.2,(45,52,57,60),(69,72,76,72),0),(27.2,33.08,(43,50,55,59),(67,71,74,71),0),(33.08,37.33,(41,48,53,56),(65,68,72,68),0),(37.33,43.42,(38,45,50,53),(62,65,69,74),1),(43.42,46.71,(45,52,57,60),(69,72,76,72),0),(46.71,49.5,(41,48,53,57),(65,69,72,77),1),(49.5,55.71,(48,55,60,64),(72,76,79,84),1),(55.71,60.08,(38,45,50,53),(62,65,69,74),1),(60.08,65.33,(41,48,53,57),(65,69,72,77),1),(65.33,69.0,(45,52,57,60),(69,72,76,72),0)]
music(SEC)
for i,t in enumerate(E_[1:]): put(f,wh(.36,280+i%3*90,2300+i%4*260),t-.20,.13 if i%2 else .17,.3*(-1)**i)
# the case and the first penny
for s in(.02,.10): put(f,click(1500,6000,.05,.010),s,.28,.2)
put(f,thud(120,.05,.25),.74,.20);put(f,norm(bp(nz(.35),1200,5200))*np.sin(np.pi*T(.35)/.35),C['A2']+.25,.12)
for i in range(16): put(f,clink(i%2,.5*(1-i/20)),C['B1']+.02+1.0*(1-(1-i/16)**1.7),.16)
b=C['B2']
for j,(s,n) in enumerate(((.10,1),(.38,2),(.64,4),(.88,8),(1.10,14),(1.30,20))): [put(f,clink(j+q,.6),b+s+q*.012,.15/(1+.05*n),rn.uniform(-.6,.6)) for q in range(n)]
for i in range(30): put(f,click(1500,6500,.05,.008),C['C1']+.10+.028*(i%5+(i//5)*1.35),.10,rn.uniform(-.6,.6))
for s in(.42,1.05,1.55): put(f,wh(.16,700,2600),C['C2']+s,.09,.4 if s<1 else -.4)
for i in range(7): put(f,norm(bp(nz(.13),1200,5000))*np.sin(np.pi*T(.13)/.13),C['D1']+.1+i*.3,.10,rn.uniform(-.5,.5))
# cents on the table
for n,s in(('E1',.55),('E2',.12),('G1',.0),('I1',.0)): put(f,click(1400,5500,.07,.014),C[n]+s+.18,.22,.3)
put(f,clink(1),C['E1']+1.70,.26,-.2);put(f,clink(2),C['E2']+.98,.24,-.2);put(f,clink(3),C['E2']+1.08,.24,-.1)
put(f,norm(bp(nz(.45),900,3800))*np.sin(np.pi*T(.45)/.45),C['F']+.95,.06);put(f,norm(bp(nz(.45),900,3800))*np.sin(np.pi*T(.45)/.45),C['F']+1.6,.06);t=T(.7);put(f,norm(bp(nz(.7),300,1400))*np.sin(np.pi*t/.7)**2,C['F']+2.2,.07)
put(f,pour(2.0,1,34,2600,9000),C['G1']+.05,.13,.1)
for v,(p0,q,g) in enumerate(((205,.19,.10),(330,.165,.08))):  # friends giggling
    for i in range(7): d=.10;t=T(d);x=sum(np.sin(2*np.pi*p0*(1.12-.03*i)*k*t+k)/k**1.1 for k in range(1,12));x=bp(x,500,2600)+.4*bp(nz(d),1200,4000);put(f,norm(x*np.sin(np.pi*t/d)),C['G3']+.15+v*.09+i*q,g*(1-.07*i),(-.4,.4)[v])
# bucket, phone, bath
for s in(.15,.75,1.35): put(f,norm(bp(nz(.28),220,900))*np.sin(np.pi*T(.28)/.28)**2,C['H1']+s,.09)
put(f,thud(85,.12),C['H2']+1.55,.55);put(f,pour(.5,1,60),C['H2']+1.56,.12)
put(f,tone(660,.35,.10),C['H3']+1.05,.10);put(f,tone(494,.45,.14),C['H3']+1.22,.10)
put(f,pour(1.7,1,50),C['I1']+.6,.09);put(f,pour(1.2,1,60),C['I2']+.10,.14)
# it wakes up
u=C['J1'];put(f,rumble(3.2),u,.30);[put(f,thud(95,.07,.3),u+s,.30) for s in(.45,.95,1.35,1.65)];t=T(1.6);put(f,norm(np.sin(2*np.pi*np.cumsum(90+240*(t/1.6)**2)/SR))*(t/1.6)**2,C['J2']-1.6,.08)
put(f,bo(44,1.6,.5),C['J2']+.68,.75);put(f,click(400,3500,.2,.05),C['J2']+.68,.45);put(f,pour(2.9,1,150,1200,9000),C['J2']+.66,.30);put(f,pour(1.7,1,110,1200,9000),C['J3']+.05,.16)
for i in range(8): put(f,step(),C['K1']+.12+i*.41,.17,(-.3,.2)[i%2]);
put(f,pour(3.0,1,30),C['K1']+.3,.055)
put(f,pour(2.8,1,140,1200,9000),C['L'],.24);put(f,rumble(2.8),C['L'],.22)
put(f,rumble(3.4),C['M1'],.42);put(f,pour(3.2,1,170,900,9000),C['M1'],.25);put(f,bo(42,1.6,.5),C['M1']+.02,.45)
for i,k in enumerate((60,64,67,72,76,79,84)): put(m,pl(k,2.4),C['M2']+.35+i*.09,.16)
put(f,bo(48,1.6,.5),C['M2']+.02,.40)
# thirty one
put(f,wh(.3,400,3200),C['N1']+1.0,.22);put(f,thud(72,.12),C['N1']+1.28,.80);put(f,click(500,3000,.10,.02),C['N1']+1.28,.3);put(f,bo(40,1.6,.5),C['N1']+1.29,.5)
put(f,pour(1.9,1,190,800,9000),C['N2'],.32);put(f,rumble(1.95),C['N2'],.40);[put(f,step(),C['N2']+.08+i*.285,.26,(-.3,.3)[i%2]) for i in range(7)]
for i in range(10): put(f,clink(i,.8),C['O1']+.15+i*.155,.13,-.5+i*.1);put(m,pl(60+(0,2,4,5,7,9,11,12,14,16)[i],1.4),C['O1']+.15+i*.155,.12)
put(f,clink(1,.7),C['O2']+.10,.20);put(f,wh(.9,120,900),C['O2']+1.1,.16);put(f,bo(46,1.6,.5),C['O2']+1.75,.45)
for i,k in enumerate((84,79,76,72)): put(m,pl(k,2.2),67.95+i*.24,.10)
put(f,clink(0),C['P2']+.55,.16,-.3)
save()
