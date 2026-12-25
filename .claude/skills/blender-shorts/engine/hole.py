"""A real-looking black hole: light paths are bent the way gravity bends them (Schwarzschild), glowing disc included. `from hole import *`
  B=Hole(dist, tilt, fov, res)    works out where every ray goes once, then B.frame(t) paints the picture quickly (disc turns, hotter side brighter)
  B.plane(cam, y)                 puts that picture on a big sheet behind the scene, facing the camera; call B.frame(t) every frame"""
from land import *
from space import SP
_sk=[None]
def _sky():
    if _sk[0] is None: _sk[0]=(np.asarray(__import__('PIL.Image',fromlist=['x']).open(SP+'stars.jpg').convert('RGB')).astype(np.float32)/255)**2.2
    return _sk[0]
def _pn(x,y,ny,seed):  # smooth noise that repeats every ny cells in y
    r=np.random.default_rng(seed);G=r.random((512,ny)).astype(np.float32);xi=np.floor(x).astype(int);yi=np.floor(y).astype(int);u=x-xi;v=y-yi;u=u*u*(3-2*u);v=v*v*(3-2*v);a=G[xi&511,yi%ny];b=G[(xi+1)&511,yi%ny];c=G[xi&511,(yi+1)%ny];d=G[(xi+1)&511,(yi+1)%ny];return (a*(1-u)+b*u)*(1-v)+(c*(1-u)+d*u)*v
class Hole:
    def __init__(s,dist=22,tilt=8,fov=40,res=(720,1280),roll=0,r0=2.7,r1=9.0,look=(0,0),sky=1.0,gal=(0,0,0),disc=1.0,out=0,rin=None,glow_=1.0):
        """dist in horizon radii; tilt = degrees above the disc; fov vertical; look = (right, up) degrees off centre; out=1 looks away from the hole"""
        W,H=res;s.res=res;s.sky=sky;s.disc=disc;s.r0,s.r1=r0,r1;s.gl=glow_;s.fov=fov;f=1/math.tan(rad(fov)/2);y,x=np.mgrid[0:H,0:W].astype(np.float32);x=(x+.5-W/2)/(H/2);y=(y+.5-H/2)/(H/2);d=np.stack([x/f,np.ones_like(x),y/f],-1).reshape(-1,3);d/=np.linalg.norm(d,axis=1)[:,None]
        R=np.array((Matrix.Rotation(rad(-look[0]),3,'Z')@Matrix.Rotation(rad(look[1]),3,'X')@Matrix.Rotation(rad(roll),3,'Y')),np.float32);d=d@R.T
        if out: d=d*np.array([-1,-1,1],np.float32)
        P=np.array([0,-dist,0],np.float32);k=1/math.sqrt(max(1e-4,1-1/dist));v=d.copy();v[:,0]*=k;v[:,2]*=k;n=np.array([0,-math.sin(rad(tilt)),math.cos(rad(tilt))],np.float32);e1=np.array([1,0,0],np.float32);e2=np.cross(n,e1);N=len(d);p=np.repeat(P[None],N,0);h2=(np.cross(p,v)**2).sum(1);cap=np.zeros(N,bool);s.hit=[];live=np.arange(N);far_=max(40,dist*1.6);cnt=np.zeros(N,np.int8);hr=np.zeros((3,N),np.float32);hp=np.zeros((3,N),np.float32);hd=np.zeros((3,N),np.float32)
        for it in range(420):
            q=p[live];w=v[live];r=np.linalg.norm(q,axis=1);dt=np.clip(.075*r,.012,2.5)*np.where(r<4,.7,1);dt=dt[:,None];hh=h2[live][:,None]
            ac=lambda z:-1.5*hh*z/(np.linalg.norm(z,axis=1)[:,None]**5+1e-9)
            a=ac(q);w1=w+a*dt/2;q2=q+w1*dt;w2=w1+ac(q2)*dt/2;s0=q@n;s1=q2@n;x_=(s0*s1<0)
            if disc and x_.any():
                j=np.nonzero(x_)[0];u=(s0[j]/(s0[j]-s1[j]))[:,None];z=q[j]*(1-u)+q2[j]*u;rr=np.linalg.norm(z,axis=1);o=(rr>r0)&(rr<r1);j=j[o];z=z[o];rr=rr[o];g=live[j];c=cnt[g];m=c<3;g=g[m];c=c[m];z=z[m];rr=rr[m];ph=np.arctan2(z@e2,z@e1);tg=-np.sin(ph)[:,None]*e1+np.cos(ph)[:,None]*e2;ww=w2[j][m];ww=ww/np.linalg.norm(ww,axis=1)[:,None];hr[c,g]=rr;hp[c,g]=ph;hd[c,g]=(ww*tg).sum(1);cnt[g]+=1
            p[live]=q2;v[live]=w2;r=np.linalg.norm(q2,axis=1);dead=r<1.004;esc=(r>far_)&((q2*w2).sum(1)>0);cap[live[dead]]=True;live=live[~(dead|esc)]
            if not len(live): break
        cap[live]|=np.linalg.norm(p[live],axis=1)<1.6;s.cap=cap;s.hr,s.hp,s.hd=hr,hp,hd;w=v/np.linalg.norm(v,axis=1)[:,None];M=np.array(Euler([rad(q) for q in gal]).to_matrix(),np.float32);w=w@M.T;S=_sky();sh,sw=S.shape[:2];lo=np.arctan2(w[:,1],w[:,0])/(2*np.pi)*sw+sw/2;la=(.5-np.arcsin(np.clip(w[:,2],-1,1))/np.pi)*sh-.5;x0=np.floor(lo).astype(int);y0=np.clip(np.floor(la).astype(int),0,sh-2);fx=(lo-x0)[:,None];fy=np.clip(la-y0,0,1)[:,None];G=lambda a,b:S[b,a%sw];s.bg=((G(x0,y0)*(1-fx)+G(x0+1,y0)*fx)*(1-fy)+(G(x0,y0+1)*(1-fx)+G(x0+1,y0+1)*fx)*fy)*sky;s.bg[cap]=0;s.im=s.node=None
    def frame(s,t=0,fade=1.0):
        H,W=s.res[1],s.res[0];A=np.zeros((H*W,3),np.float32);T=np.ones(H*W,np.float32)
        for c in range(3 if s.disc else 0):
            j=np.nonzero(s.hr[c]>0)[0]
            if not len(j): continue
            r,ph,mu=s.hr[c,j],s.hp[c,j],s.hd[c,j];om=1.35*r**-1.5;a=(ph-om*(t+6))/(2*np.pi);q=.55*_pn(r*3.2,a*18,18,1)+.30*_pn(r*7.5,a*40+r*.8,40,2)+.26*_pn(r*17,a*90,90,3);u=(r-s.r0)/(s.r1-s.r0);e=np.clip(u/.05,0,1)*np.clip((1-u)/.45,0,1)**1.3;b=np.sqrt(.5/np.maximum(r-1,.6));gm=np.sqrt(np.maximum(.05,1-b*b));g=np.sqrt(np.maximum(.03,1-1/r))*gm/(1+b*mu);I=(s.r0/r)**1.55*(.22+1.75*np.clip(q-.22,0,1)**1.6)*e*g**2.6;tp=np.clip((s.r0/r)**.75*g*1.5,0,1.7);C=np.stack([np.clip(.55+.75*tp,0,1.25),np.clip(.62*tp**1.45,0,1.2),np.clip(.40*tp**2.9,0,1.25)],1);al=np.clip(e*(.35+1.1*q),0,.985);A[j]+=(T[j]*I*7.5*s.disc)[:,None]*C;T[j]*=1-al
        A+=s.bg*T[:,None];A*=fade;A=A.reshape(H,W,3)
        if s.gl:
            from scipy.ndimage import gaussian_filter as gf,zoom
            L=np.maximum(A[::4,::4]-.5,0);L=L[:H//4,:W//4];B=sum(k*np.stack([gf(np.minimum(L[...,i],8),q) for i in range(3)],-1) for q,k in((3,.10),(11,.07),(34,.05)));B=zoom(B,(H/B.shape[0],W/B.shape[1],1),order=1);A+=s.gl*B[:H,:W]
        s.last=A
        if s.im:  # a fresh image every time: Cycles keeps the first picture of an image it already loaded
            q=np.ones((H,W,4),np.float32);q[...,:3]=A;old=s.node.image;im=bpy.data.images.new('hole',W,H,float_buffer=True,alpha=False);im.colorspace_settings.name='Linear Rec.709';im.pixels.foreach_set(q.ravel());im.update();s.node.image=s.im=im
            if old: bpy.data.images.remove(old)
        return A
    def plane(s,cam_,y=80,k=1.0,off=(0,0)):  # sheet at distance y from the camera, moves with it; k<1 = closer view
        W,H=s.res;h=2*y*math.tan(rad(s.fov)/2);w=h*W/H;s.im=bpy.data.images.new('hole',W,H,float_buffer=True,alpha=False);s.im.colorspace_settings.name='Linear Rec.709';me=bpy.data.meshes.new('hp');me.from_pydata([(-w/2,-h/2,0),(w/2,-h/2,0),(w/2,h/2,0),(-w/2,h/2,0)],[],[(0,1,2,3)]);l=me.uv_layers.new();[setattr(l.data[i],'uv',u) for i,u in enumerate([(0,0),(1,0),(1,1),(0,1)])];m=bpy.data.materials.new('hole');m.use_nodes=True;T=NT(m.node_tree);T.N.remove(T.N['Principled BSDF']);a=T.n('TexImage',interpolation='Cubic');a.image=s.im;s.node=a;e=T.n('Emission');T.L.new(a.outputs[0],e.inputs[0]);T.L.new(e.outputs[0],T.N['Material Output'].inputs[0]);o=obj(me,m);o.parent=cam_;o.location=(off[0],off[1],-y);o.scale=(k,k,1);o.visible_shadow=o.visible_diffuse=o.visible_glossy=False;cam_.data.clip_end=max(1000,y*3);s.o=o;return o
if __name__=='__main__':
    import time
    from PIL import Image
    t=time.time();L=[]
    for a in((22,7,40),(14,18,60),(30,3,24),(6,12,90)): b=Hole(*a,res=(360,640));L.append(b.frame(1))
    A=np.concatenate(L,1)[::-1];A=np.clip(A/(1+A*.55),0,1)**(1/2.2);Image.fromarray((A*255).astype('uint8')).save(MY+'../hole.jpg',quality=92);print(time.time()-t)
