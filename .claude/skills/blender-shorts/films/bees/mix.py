from snd import *
from render import cuts
C={}
for n,a,b,o in cuts(): C[n]=(a/24,b/24)
s0=lambda n:C[n][0];L=lambda n:C[n][1]-C[n][0]
X=[(0,s0('C'),(48,55,60,64),(72,76,79,84),1),(s0('C'),s0('E'),(45,52,57,60),(69,72,76,72),0),(s0('E'),s0('G'),(41,48,53,57),(65,69,72,77),1),(s0('G'),s0('I1'),(38,45,50,53),(62,65,69,65),0),(s0('I1'),s0('J'),(43,50,55,59),(67,71,74,79),1),(s0('J'),s0('L1'),(45,52,57,60),(69,72,76,72),1),(s0('L1'),s0('M1'),(48,55,60,64,67),(72,74,79,81),0),(s0('M1'),s0('N'),(38,45,50,53),(62,65,69,74),1),(s0('N'),s0('P1'),(43,50,55,59),(67,71,74,79),1),(s0('P1'),s0('Q1'),(41,48,53,56),(65,68,72,68),0),(s0('Q1'),s0('S1'),(48,55,60,64),(72,76,79,84),1),(s0('S1'),s0('T1'),(45,52,57,60),(69,72,76,81),0),(s0('T1'),D-.05,(41,48,53,57,60),(72,77,81,84),0)]
music(X)
for i,(n,a,b,o) in enumerate(cuts()[1:]): put(f,wh(.40,280+i%3*90,2300+i%4*260),a/24-.22,.12 if i%2 else .16,.3*(-1)**i)
def hum(d,q=205,dep=8):  # bee
    t=T(d);p=2*np.pi*np.cumsum(q+dep*np.sin(2*np.pi*.9*t)+dep*.6*np.sin(2*np.pi*2.3*t+1))/SR;x=sum(np.sin(k*p+k)/k**1.15 for k in range(1,9));return norm(x+.25*norm(bp(nz(d),300,1800))*(1+np.sin(p)))*np.minimum(1,t/.15)*np.minimum(1,(d-t)/.12)*(.8+.2*np.sin(2*np.pi*1.3*t))
def buzz(n,g,p=0,**k): put(f,hum(L(n)+.08,**k),s0(n)-.03,g,p)
buzz('A',.035,q=190);buzz('B',.055);put(f,-hum(.01)*0,0)
for i in range(5): put(f,click(1500,6000,.12,.035),s0('B')+.50+i*.13,.13,.6*(-1)**i)
for i,k in enumerate((88,84,79)): put(f,tone(hz(k),.7,.2),s0('B')+.62+i*.12,.05)
rn4=np.random.default_rng(9)
def birds(n,k,g):
    for i in range(k): q=rn4.uniform(2600,4200);t=T(.09);put(f,np.sin(2*np.pi*(q*t+rn4.uniform(-6000,9000)*t**2))*np.sin(np.pi*t/.09)**2,s0(n)+rn4.uniform(0,max(.1,L(n)-.15)),g,rn4.uniform(-.8,.8))
birds('C',12,.04);put(f,click(2500,8000,.06,.02),s0('C')+.2,.08);birds('D',3,.025)
buzz('E',.05,q=195);x=hum(L('F')+.1,q=215,dep=14);n_=len(x);pn=np.linspace(-1,1,n_);a=int(s0('F')*SR);x=x*.07;f[a:a+n_,0]+=x*(1-pn*.7);f[a:a+n_,1]+=x*(1+pn*.7)
for i,k in enumerate((79,84,88)): put(f,tone(hz(k),.6,.15),s0('F')+2.2+i*.08,.06)
birds('G',5,.03);t=T(1.9);put(f,norm(bp(nz(1.9),400,1800))*np.sin(np.pi*t/1.9)**2,s0('H'),.06)
for i in range(3): put(f,tone(hz((76,79,84)[i]),.6,.15),s0('I1')+.15+i*.28,.11);put(f,hum(.9,q=200+15*i)*.8,s0('I1')+.1+i*.28,.045,-.3+.3*i)
put(f,thud(60,.10,.4),s0('I1')+1.35,.3);buzz('I2',.05,q=150,dep=6)
for i in range(20): put(f,click(700,2800,.05,.012),s0('J')+.40+i*.078,.12,rn4.uniform(-.7,.7))
for n in('K1','K2','K3'):
    m_=7 if n!='K3' else 14
    for i in range(m_): put(f,click(900,3600,.045,.010),s0(n)+.20+i*(L(n)-.35)/m_,.15,rn4.uniform(-.5,.5))
birds('L1',9,.045)
for i in range(15): put(f,norm(bp(nz(.10),1500,5200))*np.sin(np.pi*T(.10)/.10),s0('L2')+.1+i*.19,.05,-.2)
for i,q in enumerate((.45,.85)): put(f,tone(1568,.7,.18)+.7*tone(2093,.7,.2),s0('M1')+q,.12);put(f,click(1500,6000,.06,.015),s0('M1')+q,.25)
put(f,thud(65,.12,.5),s0('M2')+.05,.35)
for i,k in enumerate((72,76,79,84)): put(f,tone(hz(k),.7,.2),s0('N')+1.5+i*.055,.10)
put(f,thud(120,.04,.25),s0('N')+1.5,.35)
t=T(1.0);put(f,norm(bp(nz(1.0),500,2600))*np.sin(np.pi*t)**.8,s0('O1')-.05,.09)
for i in range(60): put(f,click(3500,9000,.025,.004),s0('O2')+rn4.uniform(0,.64),.045,rn4.uniform(-.5,.5))
put(f,thud(110,.05,.3),s0('O3')+.03,.3)
t=T(2.4);put(f,norm(bp(nz(2.4),250,1100))*np.sin(np.pi*t/2.4)**.8,s0('P1')-.1,.08);birds('P2',2,.04)
for i in range(3): put(f,click(1500,5000,.05,.012),s0('P3')+.25+i*.35,.07)
buzz('Q1',.05,q=235);buzz('Q2',.035,-.5,q=160);buzz('Q2',.035,.5,q=225);buzz('Q2',.03,q=270)
put(f,click(500,2200,.08,.02),s0('R')+.45,.15);buzz('S1',.018,q=180)
tt=T(.12);put(f,np.sin(2*np.pi*(420*tt+1800*tt**2))*np.exp(-tt/.03),s0('S2')+.46,.30);put(f,tone(hz(91),.9,.25),s0('S2')+.50,.06)
x=hum(L('T1')+.1,q=215,dep=16);pn=np.linspace(-1,1,len(x));a=int(s0('T1')*SR);y=x*.085*np.exp(-pn**2*1.2);f[a:a+len(y),0]+=y*(1-pn*.7);f[a:a+len(y),1]+=y*(1+pn*.7);birds('T1',4,.025)
put(f,hum(L('T2'),q=205)[:int((L('T2')-.05)*SR)],s0('T2'),.03,.4)
t=T(.55);put(f,norm(bp(nz(.55),3000,8000))*np.sin(np.pi*t/.55)**1.2,s0('T2')+1.95,.05)
for i,k in enumerate((72,76,79,84,91)): put(m,pl(k,2.6),D-2.2+i*.18,.08)
save()
