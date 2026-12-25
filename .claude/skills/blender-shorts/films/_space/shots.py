# test sheet for engine/space.py
from space import *
import sys
def wide(lon,lat,S,fov=36,d=3.4,fn=None):
    def f():
        stars(1.0);sunlight(S);e=earth(sun=S);e.rotation_euler=face(lon,lat);c=cam((0,-d,0),(0,0,0),fov)
        def up(t): e.rotation_euler=face(lon-t*4,lat)
        return up,2
    return f
def M1():
    S=(.55,-1,.25);stars(1);sunlight(S,5);m=moon();c=cam((0,-3.4,0),(0,0,0),40);return (lambda t:None),2
def M2():
    S=(1,-.12,.2);stars(1);sunlight(S,6);m=moon();c=cam((.5,-1.35,-.1),(.35,0,.1),42);return (lambda t:None),2
def R1():
    S=(.7,-1,.3);stars(1);sunlight(S,5);m=mars(sun=S);m.rotation_euler=face(-70,-8);cam((0,-3.4,0),(0,0,0),40);return (lambda t:None),2
def S1():
    stars(1);c=cam((0,-5,0),(0,0,0),46);o=sun_ball();glare(2.6,(0,.2,0),(1,.36,.08),1.3,.37,3.2,rays=.12);return (lambda t:sun_time(o,t*.1)),2
def E4():  # low over the edge
    S=(-.8,.35,.35);stars(1.4);sunlight(S);e=earth(sun=S,lights=4);e.rotation_euler=face(10,45);cam((.0,-1.22,.42),(-.15,0,1.02),50);return (lambda t:None),2
FN=dict(E1=wide(15,25,(.7,-1,.35)),E2=wide(-90,30,(-1,.05,.15)),E4=E4,M1=M1,M2=M2,R1=R1,S1=S1)
SPEED=1;CUTS=[(k,i*2,0) for i,k in enumerate(FN)]
