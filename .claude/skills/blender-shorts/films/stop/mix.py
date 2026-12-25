from snd import *
from render import cuts
C={n:a/24 for n,a,b,o in cuts()}
def ns(t0,d,a,b,g,fi=.15,fo=.2,p=0): x=norm(bp(nz(d),a,b));t=T(d);put(f,x*np.minimum(1,t/fi)*np.minimum(1,(d-t)/fo),t0,g,p)
def wind(t0,d,g=.2,fi=.3,fo=.2):
    t=T(d);x=norm(bp(nz(d),180,1400))*(1+.45*np.sin(2*np.pi*.8*t)+.3*np.sin(2*np.pi*2.3*t+1));put(f,x*np.minimum(1,t/fi)*np.minimum(1,(d-t)/fo),t0,g*.7,-.3);y=norm(bp(nz(d),500,3200))*(1+.5*np.sin(2*np.pi*1.3*t+2));put(f,y*np.minimum(1,t/fi)*np.minimum(1,(d-t)/fo),t0,g*.4,.4);q=300+160*np.sin(2*np.pi*.6*t)+60*np.sin(2*np.pi*1.7*t);put(f,np.sin(2*np.pi*np.cumsum(q)/SR)*np.minimum(1,t/fi)*np.minimum(1,(d-t)/fo),t0,g*.05)
def crash(t0,g=.4): put(f,thud(70,.12,.6),t0,g);ns(t0,.5,500,5000,g*.45,.005,.4);[put(f,click(900,5000,.08,.015),t0+.05+i*.06,g*.25,(-.5,.5)[i%2]) for i in range(6)]
def sea(t0,d,g=.06): t=T(d);put(f,norm(bp(nz(d),200,1600))*(.55+.45*np.sin(2*np.pi*.35*t))*np.minimum(1,t/.2)*np.minimum(1,(d-t)/.2),t0,g)
def birds(t0,d,g=.02):
    r=np.random.default_rng(int(t0*10))
    for i in range(int(d*3)): t=T(.09);put(f,np.sin(2*np.pi*(3400+900*np.sin(2*np.pi*14*t)+r.uniform(-300,500))*t)*np.sin(np.pi*t/.09),t0+float(r.random())*(d-.1),g,float(r.uniform(-.7,.7)))
music([(0,3.43,(38,45,50,53),(62,65,69,74),1),(3.43,14.8,(48,55,60,64),(72,76,79,76),0),(14.8,18.86,(45,52,57,60),(69,72,76,72),0),(18.86,27.38,(38,45,50,53),(62,65,69,74),1),(27.38,36.89,(41,48,53,56),(65,68,72,68),1),(36.89,41.9,(37,44,49,52),(61,64,68,64),1),(41.9,48.0,(48,55,60,64),(72,76,79,76),0),(48.0,53.47,(45,52,57,60),(69,72,76,72),0),(53.47,58.94,(43,50,55,58),(67,70,74,70),0),(58.94,67.17,(48,55,60,64),(72,76,79,84),0),(67.17,71.35,(40,47,52,55),(64,67,71,67),0),(71.35,75.8,(48,55,60,64),(72,76,79,84),0)])
for i,(n,t) in enumerate(list(C.items())[1:]): put(f,wh(.40,280+i%3*90,2300+i%4*260),t-.22,.12 if i%2 else .15,.3*(-1)**i)
t=T(1.25);put(f,norm(bp(nz(1.25),120,900))*np.minimum(1,t/.3),0,.14);put(f,np.sin(2*np.pi*(62*t+10*t*t))*np.minimum(1,t/.2),0,.10);put(f,thud(42,.4,1.5),1.25,1.0);ns(1.25,.8,90,700,.25,.005,.7)
ns(C['A2']+.18,1.2,60,260,.30,.02,.8);birds(C['A2'],.3);sea(C['B1'],1.8,.07);birds(C['B1'],1.7,.01);ns(C['B2'],2.3,250,2400,.10,.3,.4);t=T(2.2);put(f,np.sin(2*np.pi*(160*t+14*np.sin(2*np.pi*.5*t)))*np.sin(np.pi*t/2.2),C['B2'],.04)
ns(C['C'],3.2,150,900,.06,.3,.3);[put(f,step(),C['C']+.15+i*.54,.22) for i in range(6)];t=T(.35);put(f,(np.sin(2*np.pi*415*t)+np.sin(2*np.pi*523*t))*np.sin(np.pi*t/.35)**.3,C['C']+1.6,.022,-.6)
birds(C['D1'],1.5,.012);put(f,thud(200,.03,.2),C['D1']+1.0,.25);ns(C['D2'],2.2,120,600,.09,.2,.2);sea(C['E'],4.0,.06);birds(C['E'],3.8,.010)
put(f,thud(40,.45,1.8),C['F1']+.55,1.1);ns(C['F1']+.55,1.7,50,280,.38,.01,.5);[put(f,click(500,3500,.10,.02),C['F1']+.6+i*.10,.22,.4*(-1)**i) for i in range(7)];wind(C['F1']+.9,1.3,.20,.6,.05)
wind(C['F2'],1.45,.34,.05,.1);wind(C['G1']+.2,2.85,.30,.3,.1);[put(f,wh(.22,600,4200),C['G2']+i*.21,.13,.7*(-1)**i) for i in range(7)]
wind(C['G3'],1.8,.16,.1,.2);ns(C['G3'],1.8,120,1100,.18,.1,.2,.3)
wind(C['H1'],2.4,.26,.2,.2);ns(C['H1'],2.4,40,180,.34,.2,.2);ns(C['H2'],1.1,200,1800,.16,.1,.1)
wind(C['I1'],5.9,.30,.05,.1);crash(C['I1']+.25,.45);crash(C['I1']+.85,.35);crash(C['I2']+.12,.45)
for s in(.35,.75,1.05,1.4,1.7,2.05,2.4): crash(C['I3']+s,.30)
crash(C['I4']+.3,.28)
t=T(5.0);put(f,norm(lp(nz(5.0),220))*np.minimum(1,t/1.0)*np.minimum(1,(5.0-t)/.3),C['J1'],.42);put(f,norm(bp(nz(5.0),300,3800))*(t/5.0)**1.1*np.minimum(1,(5.0-t)/.3),C['J1'],.24);crash(C['J2']+1.5,.45);crash(C['J2']+2.1,.35)
[put(f,click(1200,4000,.04,.008),C['K1']+i*.11,.05) for i in range(11)]
ns(C['K2'],4.6,250,1300,.05,.3,.4)
def honk(t0,g=.05,k=1.0): t=T(.38);v=np.sign(np.sin(2*np.pi*np.cumsum(330*k*(1+.12*np.sin(np.pi*t/.38)))/SR));put(f,bp(v,500,1900)*np.sin(np.pi*t/.38)**.6,t0,g)
honk(C['K2']+.7);honk(C['K2']+1.15,.04,1.2);honk(C['K3']+1.5,.06,.95)
t=T(2.1);put(f,np.sin(2*np.pi*(110*t))*np.sin(np.pi*t/2.1),C['L1'],.06);ns(C['L2'],1.6,1800,6500,.022);ns(C['L3'],1.7,250,1000,.07,.1,.3)
t=T(5.3);put(f,norm(bp(nz(5.3),90,700))*np.sin(np.pi*t/5.3),C['M1'],.20)
ns(C['N1']+.35,.7,700,3000,.07,.15,.4);t=T(2.5);put(f,np.sin(2*np.pi*(98*t+4*np.sin(2*np.pi*.4*t)))*np.sin(np.pi*t/2.5),C['N2'],.05)
[put(f,click(1800,6000,.04,.006),C['N3']+.1+i*.5,.22,.2*(-1)**i) for i in range(7)];put(f,tone(1760,.4,.12),C['N3']+2.0,.08)
def roar(t0,g): d=1.3;t=T(d);x=norm(np.sign(np.sin(2*np.pi*np.cumsum(62+26*np.sin(np.pi*t/d))/SR))*.5+nz(d)*.6);put(f,bp(x,70,1300)*np.sin(np.pi*t/d)**.7*(1+.4*np.sin(2*np.pi*21*t)),t0,g)
[put(f,thud(44,.16,.7),C['O1']+.35+i*.95,.6) for i in range(3)];birds(C['O1'],2.2,.012);roar(C['O2']+.32,.42)
sea(C['P1'],2.1,.07);birds(C['P1'],2.0,.010);birds(C['P2'],3.6,.014);put(f,thud(330,.05,.4),C['P2']+.6,.18);ns(C['P2']+.2,1.6,300,1500,.05,.4,.6)
for i,k in enumerate((72,76,79,84)): put(m,pl(k,2.2),D-1.9+i*.2,.10)
f*=0.62
save()
