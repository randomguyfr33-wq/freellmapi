"""More outdoor sounds on top of snd.py: wind, sea, crash, birds, rumble, drips, fire, crowd steps. Times in film seconds."""
from snd import *
from render import cuts
C={n:a/24 for n,a,b,o in cuts()};R_=np.random.default_rng(9)
def ns(t0,d,a,b,g,fi=.15,fo=.2,p=0): x=norm(bp(nz(d),a,b));t=T(d);put(f,x*np.minimum(1,t/fi)*np.minimum(1,(d-t)/fo),t0,g,p)
def wind(t0,d,g=.2,fi=.3,fo=.2):
    t=T(d);e=np.minimum(1,t/fi)*np.minimum(1,(d-t)/fo);put(f,norm(bp(nz(d),180,1400))*(1+.45*np.sin(2*np.pi*.8*t)+.3*np.sin(2*np.pi*2.3*t+1))*e,t0,g*.7,-.3);put(f,norm(bp(nz(d),500,3200))*(1+.5*np.sin(2*np.pi*1.3*t+2))*e,t0,g*.4,.4);put(f,np.sin(2*np.pi*np.cumsum(300+160*np.sin(2*np.pi*.6*t)+60*np.sin(2*np.pi*1.7*t))/SR)*e,t0,g*.05)
def crash(t0,g=.4): put(f,thud(70,.12,.6),t0,g);ns(t0,.5,500,5000,g*.45,.005,.4);[put(f,click(900,5000,.08,.015),t0+.05+i*.06,g*.25,(-.5,.5)[i%2]) for i in range(6)]
def sea(t0,d,g=.06): t=T(d);put(f,norm(bp(nz(d),200,1600))*(.55+.45*np.sin(2*np.pi*.35*t))*np.minimum(1,t/.2)*np.minimum(1,(d-t)/.2),t0,g)
def birds(t0,d,g=.02):
    for i in range(int(d*3)): t=T(.09);put(f,np.sin(2*np.pi*(3400+900*np.sin(2*np.pi*14*t)+R_.uniform(-300,500))*t)*np.sin(np.pi*t/.09),t0+float(R_.random())*(d-.1),g,float(R_.uniform(-.7,.7)))
def gull(t0,g=.03,p=0,k=1.0): t=T(.42);put(f,bp(np.sign(np.sin(2*np.pi*np.cumsum(k*(1050-420*t/.42+60*np.sin(2*np.pi*11*t)))/SR)),700,3600)*np.sin(np.pi*t/.42)**.6,t0,g,p)
def rumble(t0,d,g=.4,fi=.4,fo=.5): t=T(d);put(f,norm(lp(nz(d),130))*np.minimum(1,t/fi)*np.minimum(1,(d-t)/fo),t0,g)
def boom(t0,g=1.0): put(f,thud(42,.45,1.8),t0,g);ns(t0,1.6,60,500,g*.35,.01,1.4)
def drips(t0,d,n,g=.08):
    for i in range(n): t=T(.12);q=R_.uniform(900,2100);put(f,np.sin(2*np.pi*(q*t+q*2.2*t*t))*np.exp(-t/.022),t0+float(R_.random())*(d-.12),g,float(R_.uniform(-.5,.5)))
def crackle(t0,d,n,g=.07):
    for i in range(n): put(f,click(1200,5200,.05,.007),t0+float(R_.random())*(d-.06),g*float(R_.uniform(.5,1.2)),float(R_.uniform(-.5,.5)))
def splash(t0,g=.2,d=1.2): t=T(d);put(f,norm(bp(nz(d),350,5200))*np.exp(-t*3.2)*np.minimum(1,t/.02),t0,g);put(f,thud(75,.12,.5),t0,g*1.6)
def whooshes(g=.13):
    for i,(n,t) in enumerate(list(C.items())[1:]): put(f,wh(.40,280+i%3*90,2300+i%4*260),t-.22,g if i%2 else g*1.25,.3*(-1)**i)
def finish(k=.65):
    import snd
    for i,q in enumerate((72,76,79,84)): put(m,pl(q,2.2),D-1.9+i*.2,.10)
    snd.f*=k;save()
