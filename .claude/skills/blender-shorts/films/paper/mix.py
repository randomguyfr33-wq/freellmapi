from snd import *
from render import cuts
C={n:a/24 for n,a,_,_ in cuts()};E_=[a/24 for _,a,_,_ in cuts()];rn=np.random.default_rng(8)
def swell(d,a,b): t=T(d);return norm(bp(nz(d),a,b))*np.sin(np.pi*t/d)**2
def rustle(d=.35,g=1):  # a sheet of paper moving
    x=np.zeros(int((d+.1)*SR))
    for i in range(int(60*d)): a=int(rn.beta(2,2)*d*SR);c=norm(bp(nz(.03),1800,8200))*np.exp(-T(.03)/.007)*rn.random()**1.5;x[a:a+len(c)]+=c
    x[:int(d*SR)]+=.22*(norm(bp(nz(d),1400,6200))*np.sin(np.pi*T(d)/d)**2)[:int(d*SR)];return norm(x)*g
def crease(): return norm(bp(nz(.16),1200,7000))*np.exp(-((T(.16)-.07)/.035)**2)   # a fingernail along the fold
def fold(t0,g=1,p=0): put(f,rustle(.20),t0,.12*g,p);put(f,crease(),t0+.14,.15*g,p)
def rise(d,a=70,b=330,g=1): t=T(d);q=np.cumsum(a*(b/a)**(t/d))/SR;return (np.sin(2*np.pi*q)+.4*np.sin(4*np.pi*q)+.5*norm(bp(nz(d),200,1500))*(t/d))*(t/d)**1.2*np.clip((d-t)/.06,0,1)*g
def rumble(d): t=T(d);return norm(lp(nz(d),130))*np.minimum(1,t/.3)*np.clip((d-t)/.5,0,1)*.6
def tick(t0,i=0,g=.2): put(f,click(1500,5600,.05,.010),t0,g);put(f,tone(460*1.10**i,.16,.05),t0,g*.32)
def space(d,ks=(38,45,50,57)): t=T(d);return sum(np.sin(2*np.pi*hz(k)*t*(1+.001*np.sin(t+k))+k) for k in ks)*np.sin(np.pi*t/d)**.6
SEC=[(0,4.88,(45,52,57,60),(69,72,76,72),0),(4.88,7.33,(41,48,53,57),(65,69,72,77),1),(7.33,14,(43,50,55,59),(67,71,74,71),0),(14,17.46,(45,52,57,60),(69,72,76,72),0),(17.46,23.96,(41,48,53,57),(65,69,72,77),1),(23.96,28.62,(43,50,55,59),(67,71,74,79),1),(28.62,35.04,(45,52,57,60),(69,72,76,81),1),(35.04,38.79,(41,48,53,56),(65,68,72,68),0),(38.79,46.21,(48,55,60,64),(72,76,79,84),1),(46.21,53.12,(45,52,57,60),(69,72,76,72),0),(53.12,58.96,(41,48,53,57),(65,69,72,77),0),(58.96,62.33,(43,50,55,59),(67,71,74,79),1),(62.33,66.46,(48,55,60,64),(72,76,79,84),0)]
music(SEC)
for i,t in enumerate(E_[1:]): put(f,wh(.36,280+i%3*90,2300+i%4*260),t-.20,.12 if i%2 else .16,.3*(-1)**i)
put(f,rustle(.7),C['A1']+.25,.17);put(f,crease(),C['A1']+.98,.18)
for i,s in enumerate((.05,.24,.42,.58,.73,.87)): fold(C['A2']+s-.03,.75);tick(C['A2']+s+.15,i,.15)
for i,s in enumerate((1.10,1.32,1.52,1.75)): tick(C['A2']+s,6+i,.18)
put(f,rise(2.1,60,300),C['A2']+1.1,.13);put(f,rumble(2.1),C['A2']+1.1,.22);put(f,rise(1.6,90,420),C['A3']+.1,.10);put(f,bo(42,1.8,.6),C['A3']+1.6,.55);put(f,space(2.5),C['A3'],.016)
for i,s in enumerate((.20,.62,1.02,1.40)): fold(C['B2']+s,1);tick(C['B2']+s+.22,i*2,.17)
put(f,thud(130,.05,.2),C['C1']+.32,.32);put(f,rustle(.2),C['C1']+.28,.10);put(f,thud(150,.05,.2),C['C1']+1.55,.28)
for i in range(5): t=T(.24);put(f,norm(bp(nz(.24),500,2600)*(.4+.6*np.abs(np.sin(2*np.pi*31*t))))*np.sin(np.pi*t/.24)**2,C['D1']+.25+i*.38,.075)   # paper creaking
put(f,rustle(.4),C['D2']+.05,.14)
# it grows
for i in range(7): s=C['E']+.12+.19*i;tick(s,i,.18);put(f,rustle(.14),s,.07);put(f,thud(150-9*i,.05,.2),s+.10,.10+.03*i)
put(f,swell(.35,400,2400),C['E']+1.55,.06)
for i,s in enumerate((.12,.55,.98)): put(f,rise(.28,80+20*i,260+60*i),C['F']+s,.14);put(f,thud(88-9*i,.12),C['F']+s+.26,.45+.12*i);tick(C['F']+s,7+i,.16)
put(f,rumble(1.6),C['F']+.1,.25);put(f,rise(2.1,48,200),C['G1']+.05,.14);put(f,rumble(2.4),C['G1'],.32);put(f,swell(2.1,200,1200),C['G2'],.09);put(f,bo(46,1.6,.5),C['G2']+.62,.50)
put(f,swell(3.5,250,1500),C['H'],.09);put(f,rise(2.3,50,230),C['H']+.15,.10);put(f,bo(44,1.6,.5),C['H']+2.0,.40)
for k,(p0,g) in enumerate(((120,.03),(180,.018))): t=T(2.4);put(f,norm(lp(nz(2.4),p0*3))*np.sin(np.pi*t/2.4)**2,C['H']+.6,g)
put(f,rise(1.7,60,260),C['I']+.05,.12);put(f,space(2.7),C['I'],.018);put(f,bo(40,1.8,.6),C['I']+1.7,.45)
put(f,rustle(.8),C['J']+1.4,.09)
put(f,rise(1.9,70,380),C['K1'],.13);put(f,rumble(2.0),C['K1'],.24);put(f,space(4.4,(43,50,55,62)),C['K1'],.018);put(f,swell(.7,250,2600),C['K2']+.40,.22);put(f,bo(40,1.8,.6),C['K2']+.75,.70)
for i,k in enumerate((72,76,79,84)): put(m,pl(k,2.2),C['K2']+.9+i*.11,.13)
t=T(3.0);put(f,norm(lp(nz(3.0),220)*(1+.4*np.sin(2*np.pi*3*t)))*np.sin(np.pi*t/3.0),C['L'],.11);put(f,swell(.8,250,2600),C['L']+.95,.20);put(f,bo(42,1.8,.6),C['L']+1.35,.60)
# why not
put(f,rustle(.35),C['M1']+.15,.10)
for i in range(7): fold(C['M2']+.12+.235*i,.85);tick(C['M2']+.12+.235*i+.2,8-i,.10)
for i in range(6): put(f,rustle(.12),C['M3']+.10+.30*i,.09);put(f,thud(150-10*i,.045,.2),C['M3']+.32+.30*i,.16+.03*i)
# the record
for i in range(8): put(f,step(),C['N1']+.15+i*.42,.11,(-.2,.2)[i%2]);put(f,rustle(.40),C['N1']+i*.40,.08)
put(f,rustle(.3),C['N2']+.05,.12);put(f,thud(95,.10),C['N2']+.40,.40)
for i,k in enumerate((72,76,79,84)): put(m,pl(k,2.4),C['N2']+1.2+i*.10,.15)
put(f,swell(3.2,250,1700),C['O'],.09);put(f,rustle(1.6),C['O']+.2,.05)
put(f,rustle(.35),C['P1']+.02,.14)
for s in(.15,.85,1.55): fold(C['P2']+s,1.2)
for i,k in enumerate((72,76,79)): put(m,pl(k,2.0),C['P2']+2.0+i*.14,.10)
f*=.60;save()
