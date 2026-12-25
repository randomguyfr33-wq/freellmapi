from setup import *
import bmesh
from mathutils import noise
rad=math.radians
def link(o): bpy.context.scene.collection.objects.link(o);return o
def _nm(b,L,h,s,d): bp=b.id_data.nodes.new('ShaderNodeBump');bp.inputs['Strength'].default_value=s;bp.inputs['Distance'].default_value=d;L.new(h,bp.inputs['Height']);L.new(bp.outputs[0],b.inputs['Normal'])
_m={}
def once(f):
    def g(*a,**k):
        q=(f.__name__,a,tuple(k.items()))
        try:
            if q in _m and getattr(_m[q],'name',1): return _m[q]
        except ReferenceError: pass
        _m[q]=f(*a,**k);return _m[q]
    return g
@once
def plain(c,r=.6,metal=0,coat=0,trans=0): m,t,b=newmat('p');b.inputs['Base Color'].default_value=(*c,1);b.inputs['Roughness'].default_value=r;b.inputs['Metallic'].default_value=metal;b.inputs['Coat Weight'].default_value=coat;b.inputs['Transmission Weight'].default_value=trans;return m
@once
def glow(c,s=1): m,t,b=newmat('g');b.inputs['Base Color'].default_value=(0,0,0,1);b.inputs['Emission Color'].default_value=(*c,1);b.inputs['Emission Strength'].default_value=s;return m
@once
def wood(a=(.20,.095,.045),d=(.085,.036,.016),s=1.0,r=.42,axis='X',planks=0):
    m,t,b=newmat('w');N=t.nodes;L=t.links;tc=N.new('ShaderNodeTexCoord');mp=N.new('ShaderNodeMapping');mp.inputs['Scale'].default_value={'X':(1.2*s,14*s,14*s),'Y':(14*s,1.2*s,14*s),'Z':(14*s,14*s,1.2*s)}[axis];L.new(tc.outputs['Object'],mp.inputs[0]);n=N.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=1.6;n.inputs['Detail'].default_value=6;n.inputs['Distortion'].default_value=.7;L.new(mp.outputs[0],n.inputs['Vector']);r_=N.new('ShaderNodeValToRGB');r_.color_ramp.elements[0].position=.32;r_.color_ramp.elements[1].position=.70;r_.color_ramp.elements[0].color=(*d,1);r_.color_ramp.elements[1].color=(*a,1);L.new(n.outputs[0],r_.inputs[0]);c=r_.outputs[0];h=n.outputs[0]
    if planks:
        bk=N.new('ShaderNodeTexBrick');mq=N.new('ShaderNodeMapping');mq.inputs['Rotation'].default_value=(0,0,0 if axis=='X' else rad(90));L.new(tc.outputs['Object'],mq.inputs[0]);L.new(mq.outputs[0],bk.inputs['Vector'])
        for k,v in(('Scale',1),('Mortar Size',.0025),('Brick Width',1.5),('Row Height',planks),('Mortar Smooth',.1),('Bias',0)): bk.inputs[k].default_value=v
        bk.inputs['Color1'].default_value=(.75,.75,.75,1);bk.inputs['Color2'].default_value=(1.15,1.1,1.05,1);bk.inputs['Mortar'].default_value=(.12,.1,.09,1);x=N.new('ShaderNodeMix');x.data_type='RGBA';x.blend_type='MULTIPLY';x.inputs['Factor'].default_value=1;L.new(c,x.inputs[6]);L.new(bk.outputs[0],x.inputs[7]);c=x.outputs[2]
    L.new(c,b.inputs['Base Color']);b.inputs['Roughness'].default_value=r;_nm(b,L,h,.12,.002);return m
@once
def paint(c,r=.85,st=.25,sc=180): m,t,b=newmat('pt');N=t.nodes;L=t.links;b.inputs['Base Color'].default_value=(*c,1);b.inputs['Roughness'].default_value=r;tc=N.new('ShaderNodeTexCoord');n=N.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=sc;n.inputs['Detail'].default_value=3;L.new(tc.outputs['Object'],n.inputs[0]);_nm(b,L,n.outputs[0],st,.001);return m
@once
def fabric(c,sc=900,r=.95,var=.12):
    m,t,b=newmat('f');N=t.nodes;L=t.links;tc=N.new('ShaderNodeTexCoord');n=N.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=9;n.inputs['Detail'].default_value=5;L.new(tc.outputs['Object'],n.inputs['Vector']);r_=N.new('ShaderNodeValToRGB');r_.color_ramp.elements[0].color=(*[x*(1-var) for x in c],1);r_.color_ramp.elements[1].color=(*[min(1,x*(1+var)) for x in c],1);L.new(n.outputs[0],r_.inputs[0]);L.new(r_.outputs[0],b.inputs['Base Color']);b.inputs['Roughness'].default_value=r;b.inputs['Sheen Weight'].default_value=.3;b.inputs['Specular IOR Level'].default_value=.2;v=N.new('ShaderNodeTexNoise');v.inputs['Scale'].default_value=sc;L.new(tc.outputs['Object'],v.inputs['Vector']);_nm(b,L,v.outputs[0],.35,.0008);return m
def obj(me,mat,loc=(0,0,0),rot=(0,0,0),smooth=False):
    if mat: me.materials.append(mat)
    if smooth: me.polygons.foreach_set('use_smooth',[True]*len(me.polygons))
    o=link(bpy.data.objects.new('o',me));o.location=loc;o.rotation_euler=[rad(q) for q in rot];return o
def box(w,d,h,mat,loc=(0,0,0),rot=(0,0,0),bev=.006,seg=2):
    me=bpy.data.meshes.new('b');bm=bmesh.new();bmesh.ops.create_cube(bm,size=1);bmesh.ops.scale(bm,vec=(w,d,h),verts=bm.verts);b=min(bev,w/2.1,d/2.1,h/2.1)
    if b>0: bmesh.ops.bevel(bm,geom=bm.edges[:],offset=b,segments=seg,affect='EDGES',profile=.5)
    bm.to_mesh(me);bm.free();o=obj(me,mat,loc,rot,seg>2);return o
def cyl(r1,r2,h,mat,loc=(0,0,0),rot=(0,0,0),n=40,caps=True):
    me=bpy.data.meshes.new('c');bm=bmesh.new();bmesh.ops.create_cone(bm,cap_ends=caps,segments=n,radius1=r1,radius2=r2,depth=h);bm.to_mesh(me);bm.free();o=obj(me,mat,loc,rot);
    for p in me.polygons: p.use_smooth=len(p.vertices)<5
    return o
def ball(r,mat,loc=(0,0,0),sc=(1,1,1),n=48):
    me=bpy.data.meshes.new('s');bm=bmesh.new();bmesh.ops.create_uvsphere(bm,u_segments=n,v_segments=64 if .03<r<.05 else n//2,radius=r);bm.to_mesh(me);bm.free();o=obj(me,mat,loc,smooth=True);o.scale=sc;return o
def lathe(pr,mat,loc=(0,0,0),n=48):
    v=[(r*math.cos(a),r*math.sin(a),z) for r,z in pr for a in [2*math.pi*i/n for i in range(n)]];f=[(i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j) for i in range(len(pr)-1) for j in range(n)];me=bpy.data.meshes.new('l');me.from_pydata(v,[],f);return obj(me,mat,loc,smooth=True)
def tube(pts,r,mat,loc=(0,0,0)):
    c=bpy.data.curves.new('t','CURVE');c.dimensions='3D';c.bevel_depth=r;c.bevel_resolution=4;s=c.splines.new('NURBS');s.points.add(len(pts)-1)
    for p,q in zip(s.points,pts): p.co=(*q,1)
    s.use_endpoint_u=True;s.order_u=3;c.materials.append(mat);o=link(bpy.data.objects.new('t',c));o.location=loc;return o
def par(ch,p):
    for c in ch: c.parent=p
    return p
def empty(loc=(0,0,0),rot=(0,0,0)): o=link(bpy.data.objects.new('e',None));o.location=loc;o.rotation_euler=[rad(q) for q in rot];return o
def pic(w,h,f,loc,rot=(90,0,0),em=0,r=.5):
    me=bpy.data.meshes.new('q');me.from_pydata([(-w/2,-h/2,0),(w/2,-h/2,0),(w/2,h/2,0),(-w/2,h/2,0)],[],[(0,1,2,3)]);l=me.uv_layers.new();[setattr(l.data[i],'uv',u) for i,u in enumerate([(0,0),(1,0),(1,1),(0,1)])];m,t,b=newmat('pic');a=t.nodes.new('ShaderNodeTexImage');a.image=bpy.data.images.load(f,check_existing=True);t.links.new(a.outputs[0],b.inputs['Base Color']);b.inputs['Roughness'].default_value=r
    if em: t.links.new(a.outputs[0],b.inputs['Emission Color']);b.inputs['Emission Strength'].default_value=em
    return obj(me,m,loc,rot)
def soft(w,d,h,mat,loc=(0,0,0),rot=(0,0,0),wr=.012,seed=0,p=3.2,dent=None):  # pillow / cushion
    me=bpy.data.meshes.new('pl');bm=bmesh.new();bmesh.ops.create_uvsphere(bm,u_segments=96,v_segments=48,radius=1)
    for v in bm.verts:
        x,y,z=v.co;q=(abs(x)**2+abs(y)**2)**.5+1e-9;a=math.atan2(y,x);s=1/((abs(math.cos(a))**5+abs(math.sin(a))**5)**.2);X=x*s;Y=y*s;Z=math.copysign(abs(z)**1.15,z)*(1-.0*q);k=noise.fractal((X*3+seed,Y*3,z),1,2,4)*wr*(1.2-abs(z)*.5);r=noise.noise((X*6+seed,Y*9,seed))*wr*.7
        X,Y,Z=X*w/2,Y*d/2,Z*h/2+(k+r)*(1 if z>0 else .3)
        if dent and z>0: Z-=dent[2]*math.exp(-((X-dent[0])**2/.012+(Y-dent[1])**2/.012))
        v.co=(X,Y,Z)
    bm.to_mesh(me);bm.free();return obj(me,mat,loc,rot,True)
def curtain(w,h,mat,loc,rot=(0,0,0),seed=0):
    n,m=130,10;v=[];
    for j in range(m+1):
        for i in range(n+1):
            x=(i/n-.5)*w;z=(j/m)*h;v.append((x,.035*math.sin(i/n*math.pi*2*w*7+math.sin(z*1.3+seed)*.5)+.015*math.sin(i*.31+seed),z))
    f=[(j*(n+1)+i,j*(n+1)+i+1,(j+1)*(n+1)+i+1,(j+1)*(n+1)+i) for j in range(m) for i in range(n)];me=bpy.data.meshes.new('cu');me.from_pydata(v,[],f);return obj(me,mat,loc,rot,True)
def wall(w,h,mat,loc,rz=0,hole=None,trim=None,t=.12):  # inner face on the -y side of the wall before rotation
    e=empty(loc,(0,0,rz));P=[]
    if hole:
        cx,cz,a,b=hole;P+=[box(cx-a/2+w/2,t,h,mat,((-w/2+cx-a/2)/2,t/2,h/2),bev=0),box(w/2-cx-a/2,t,h,mat,((w/2+cx+a/2)/2,t/2,h/2),bev=0),box(a,t,cz-b/2,mat,(cx,t/2,(cz-b/2)/2),bev=0),box(a,t,h-cz-b/2,mat,(cx,t/2,(h+cz+b/2)/2),bev=0)]
        k=plain((.62,.61,.57),.45)
        for W,H,X,Z in((a+.18,.09,0,b/2+.045),(a+.22,.05,0,-b/2-.025),(.09,b,-a/2-.045,0),(.09,b,a/2+.045,0)): P.append(box(W,.05,H,k,(cx+X,-.012,cz+Z)))
        P+=[box(.035,.04,b,k,(cx,.05,cz)),box(a,.034,.034,k,(cx,.05,cz)),box(a+.2,.14,.03,k,(cx,-.05,cz-b/2-.0))]
    else: P.append(box(w,t,h,mat,(0,t/2,h/2),bev=0))
    if trim: P.append(box(w,.02,.12,trim,(0,-.01,.06),bev=.004))
    return par(P,e)
def floor(w,d,mat,loc=(0,0,0)): return box(w,d,.05,mat,(loc[0],loc[1],loc[2]-.025),bev=0)
def door(loc,rz=0,c=(.42,.40,.36),kn=(.5,.35,.12)):
    m=plain(c,.42);f=plain((.62,.61,.57),.45);P=[box(.84,.045,2.03,m,(0,0,1.015))]
    for x in(-.2,.2):
        for z,h in((1.5,.72),(.55,.62)): P+=[box(.29,.012,h,m,(x,-.024,z),bev=.01),box(.23,.012,h-.06,m,(x,-.030,z),bev=.01)]
    P+=[ball(.03,plain(kn,.25,1),(.35,-.06,1.0)),cyl(.012,.012,.05,plain(kn,.25,1),(.35,-.035,1.0),(90,0,0)),box(.09,.07,2.06,f,(-.47,-.01,1.03)),box(.09,.07,2.06,f,(.47,-.01,1.03)),box(1.05,.08,.10,f,(0,-.012,2.10))]
    return par(P,empty(loc,(0,0,rz)))
def bed(loc=(0,0,0),w=1.45,l=2.05,sheet=(.52,.54,.58),wd=None):  # head at +y
    wd=wd or wood();sh=fabric(sheet);P=[box(w+.1,.07,1.05,wd,(0,l/2+.04,.55),bev=.02),box(w+.1,.06,.46,wd,(0,-l/2-.03,.26),bev=.02),box(.05,l,.2,wd,(-w/2-.02,0,.27)),box(.05,l,.2,wd,(w/2+.02,0,.27)),box(w-.02,l-.02,.24,sh,(0,0,.40),bev=.07,seg=5)]
    for x in(-w/2-.02,w/2+.02):
        for y in(-l/2,l/2): P.append(box(.07,.07,.3,wd,(x,y,.15)))
    return par(P,empty(loc))
def stand(loc,wd=None,rz=0):
    wd=wd or wood();k=plain((.45,.30,.10),.3,1);P=[box(.48,.42,.03,wd,(0,0,.585)),box(.44,.38,.40,wd,(0,0,.37)),box(.40,.02,.17,wd,(0,-.195,.47),bev=.008),box(.40,.02,.17,wd,(0,-.195,.27),bev=.008),ball(.014,k,(0,-.215,.47)),ball(.014,k,(0,-.215,.27))]
    for x in(-.19,.19):
        for y in(-.16,.16): P.append(box(.04,.04,.17,wd,(x,y,.085)))
    return par(P,empty(loc,(0,0,rz)))
def lamp(loc,on=0):
    m,t,b=newmat('shade');b.inputs['Base Color'].default_value=(.72,.62,.45,1);b.inputs['Roughness'].default_value=.9
    if on: b.inputs['Emission Color'].default_value=(1,.62,.28,1);b.inputs['Emission Strength'].default_value=on
    P=[lathe([(0,0),(.075,0),(.078,.012),(.03,.03),(.055,.07),(.068,.11),(.05,.17),(.018,.20),(.012,.29)],plain((.05,.12,.14),.22,0,1)),cyl(.15,.095,.2,m,(0,0,.38),caps=False)]
    e=par(P,empty(loc))
    if on: l=bpy.data.lights.new('l','POINT');l.energy=on*9;l.color=(1,.66,.36);l.shadow_soft_size=.05;o=link(bpy.data.objects.new('l',l));o.location=(0,0,.38);o.parent=e
    return e
def frame(w,h,f,loc,rz=0,c=(.05,.03,.02)): return par([box(w+.06,.03,h+.06,wood(c,(.02,.012,.008)),(0,0,0)),pic(w,h,f,(0,-.017,0))],empty(loc,(0,0,rz)))
def mug(mat=None,liquid=(.035,.014,.006)):
    m=mat or plain((.55,.53,.48),.22,0,.6);P=[lathe([(0,0),(.036,0),(.040,.004),(.041,.095),(.0395,.0975),(.037,.095),(.036,.01),(0,.008)],m),tube([(.038,0,.080),(.062,0,.083),(.073,0,.055),(.062,0,.025),(.038,0,.022)],.006,m)]
    if liquid: P.append(cyl(.0365,.0365,.001,plain(liquid,.08),(0,0,.082)))
    return par(P,empty())
def table(loc,w=1.3,d=.8,h=.75,wd=None): wd=wd or wood();return par([box(w,d,.04,wd,(0,0,h-.02),bev=.01)]+[box(.06,.06,h-.04,wd,(x*(w/2-.07),y*(d/2-.07),(h-.04)/2)) for x in(-1,1) for y in(-1,1)],empty(loc))
def cloth(w,l,mat,loc,colliders,frames=45,n=(70,95),pin=None):
    me=bpy.data.meshes.new('bl');v=[((i/n[0]-.5)*w,(j/n[1]-.5)*l,.0) for j in range(n[1]+1) for i in range(n[0]+1)];f=[(j*(n[0]+1)+i,j*(n[0]+1)+i+1,(j+1)*(n[0]+1)+i+1,(j+1)*(n[0]+1)+i) for j in range(n[1]) for i in range(n[0])];me.from_pydata(v,[],f);o=obj(me,mat,loc,smooth=True)
    for c in colliders: q=c.modifiers.new('col','COLLISION');q.settings.thickness_outer=.012;q.settings.cloth_friction=12
    c=o.modifiers.new('cl','CLOTH');s=c.settings;s.quality=5;s.mass=.35;s.bending_stiffness=1.2;s.tension_stiffness=12;s.compression_stiffness=12;s.shear_stiffness=6;s.air_damping=2.5;c.collision_settings.distance_min=.008;c.point_cache.frame_end=frames
    S=bpy.context.scene
    for i in range(1,frames+1): S.frame_set(i)
    dg=bpy.context.evaluated_depsgraph_get();new=bpy.data.meshes.new_from_object(o.evaluated_get(dg));o.modifiers.clear();o.data=new;S.frame_set(1)
    for c in colliders: c.modifiers.remove(c.modifiers['col'])
    a=o.modifiers.new('so','SOLIDIFY');a.thickness=.018;a.offset=1;b=o.modifiers.new('su','SUBSURF');b.levels=0;b.render_levels=1;return o
def solidcopy(objs):  # merged evaluated copy, for collisions
    dg=bpy.context.evaluated_depsgraph_get();R=[]
    for o in objs: m=bpy.data.meshes.new_from_object(o.evaluated_get(dg));q=link(bpy.data.objects.new('cc',m));q.matrix_world=o.matrix_world.copy();q.hide_render=True;R.append(q)
    return R
# timing helpers
cl=lambda x,a=0,b=1:min(b,max(a,x));sm=lambda t:(lambda t:t*t*(3-2*t))(cl(t));lr=lambda a,b,k:a+(b-a)*k
def kf(t,*K):
    if t<=K[0][0]: return K[0][1]
    for (a,x),(b,y) in zip(K,K[1:]):
        if t<=b: k=sm((t-a)/(b-a));return tuple(lr(p,q,k) for p,q in zip(x,y)) if isinstance(x,(tuple,list)) else lr(x,y,k)
    return K[-1][1]
def blink(t,*at): return max([0]+[math.sin(cl((t-a)/.17)*math.pi) for a in at])
def hand_cam(c,p,l,t,amt=1,roll=0,seed=0):
    w=[(noise.noise((t*.55,seed+i*7.1,.3))) for i in range(6)];p=V(p)+V(w[:3])*.012*amt;l=V(l)+V(w[3:])*.012*amt;c.location=p;q=(l-p).to_track_quat('-Z','Y');c.rotation_euler=(q@Quaternion((0,0,1),rad(roll+w[0]*.4*amt))).to_euler()
def walk(h,u,step=.30,lift=.09,wide=.09,arms=.24,lean=3,sway=0,drop=.025):
    """u = stride phase (1 per two steps); the body stays put, feet slide back under it"""
    h.reset();a=2*math.pi*u;h.loc=V(.02*math.sin(a)+sway*.03,0,-drop-.018*math.cos(2*a));h.rot('root',2,0,6*math.sin(a));h.spine(lean,sway*3-2*math.sin(a),-10*math.sin(a))
    for sd,x,ph in(('L',1,0),('R',-1,.5)):
        k=(u+ph)%1;A=h.H['foot.'+sd]
        if k<.6: q=k/.6;y=-step+2*step*q;z=0;p=lr(-14,0,cl(q/.18)) if q<.18 else (0 if q<.65 else lr(0,24,(q-.65)/.35))
        else: q=(k-.6)/.4;y=step-2*step*sm(q);z=lift*math.sin(math.pi*q)*(1-.25*q);p=lr(24,-14,sm(q))
        h.leg(sd,(x*wide+sway*.03,A.y+y,A.z+z+max(0,p)*.0012+max(0,-p)*.0006),foot=(p,0,x*7))
        g,s=h.fk('upperarm01.'+sd);l=(h.H['wrist.'+sd]-h.H['upperarm01.'+sd]).length;w=math.sin(a+(0 if sd=='L' else math.pi)+.3)
        h.arm(sd,s+V(x*.09,-.05+w*arms*1.0,-l*(.955-.05*abs(w))),fingers=(x*.05,-.18+w*.25,-1),palm=(-x,.2,0));h.curl(sd,24,12)

def face_at(h,dz=0):  # world position between the eyes
    q,p=h.fk('head');M=h.rig.rotation_euler.to_matrix();return V(h.rig.location)+M@(p+q@(h.eyeh-h.H['head'])+V((0,0,dz)))
def chair(loc,rz=0,wd=None):
    wd=wd or wood();P=[box(.42,.42,.035,wd,(0,0,.45),bev=.01)]+[box(.04,.04,.44,wd,(x*.18,y*.18,.22)) for x in(-1,1) for y in(-1,1)]+[box(.04,.035,.5,wd,(x*.18,.19,.70)) for x in(-1,1)]+[box(.40,.022,.07,wd,(0,.19,z)) for z in(.66,.78,.91)];return par(P,empty(loc,(0,0,rz)))
def sofa(loc,rz=0,c=(.10,.16,.17),w=2.1):
    m=fabric(c,500);P=[box(w,.95,.28,m,(0,0,.24),bev=.05,seg=4),box(w,.26,.72,m,(0,.40,.50),bev=.09,seg=5),box(.24,.95,.60,m,(-w/2,0,.32),bev=.09,seg=5),box(.24,.95,.60,m,(w/2,0,.32),bev=.09,seg=5)]
    for i in(-1,1): P+=[box(w/2-.14,.66,.17,m,(i*(w/4-.06),-.10,.44),bev=.06,seg=5),box(w/2-.14,.2,.46,m,(i*(w/4-.06),.25,.70),(-10,0,0),bev=.08,seg=5)]
    return par(P,empty(loc,(0,0,rz)))
def brain(loc=(0,0,0),r=.09):
    me=bpy.data.meshes.new('br');bm=bmesh.new();bmesh.ops.create_icosphere(bm,subdivisions=6,radius=1)
    for v in bm.verts:
        n=v.co.normalized();q=n*4.3;w=V((noise.noise(q*.8),noise.noise(q*.8+V((9,0,0))),noise.noise(q*.8+V((0,9,0)))))*1.5;s=abs(noise.noise(q*1.25+w));f=min(1,s/.20)**.6;gap=math.exp(-(n.x/.045)**2)*(1 if n.z>-.3 else 0);k=.915+.085*f-.19*gap;lo=1-.25*max(0,-n.z-.25);v.co=V((n.x*.80*k*lo,n.y*1.02*k*lo,n.z*.76*k))*r
    bm.to_mesh(me);bm.free();m,t,b=newmat('brain');N=t.nodes;L=t.links;g=N.new('ShaderNodeNewGeometry');rp=N.new('ShaderNodeValToRGB');rp.color_ramp.elements[0].position=.44;rp.color_ramp.elements[1].position=.56;rp.color_ramp.elements[0].color=(.26,.045,.05,1);rp.color_ramp.elements[1].color=(.62,.27,.25,1);L.new(g.outputs['Pointiness'],rp.inputs[0]);L.new(rp.outputs[0],b.inputs['Base Color']);b.inputs['Roughness'].default_value=.46;b.inputs['Coat Weight'].default_value=.12;b.inputs['Subsurface Weight'].default_value=.15;b.inputs['Subsurface Scale'].default_value=.006;b.inputs['Emission Color'].default_value=(1,.35,.25,1);b.inputs['Emission Strength'].default_value=0
    o=obj(me,m,(0,0,0),smooth=True);st=tube([(0,.01,-.5*r),(0,.10*r,-.85*r),(0,.22*r,-1.5*r)],.16*r,plain((.60,.34,.30),.4));ce=ball(.35*r,plain((.46,.19,.18),.5),(0,.60*r,-.52*r),(1.35,.85,.72))
    for v in ce.data.vertices: v.co*=1+.07*math.sin(v.co.z/r*48);e=par([o,st,ce],empty(loc));e['m']=m.name;return e,b
def label(f,w,h,loc,rot=(90,0,0),em=0): return pic(w,h,TEX+f,loc,rot,em)
TEX=MY
def pinball(loc=(0,0,0),rz=0,score=0):
    bd=plain((.30,.03,.05),.28,0,.8);ch=plain((.72,.73,.75),.16,1);P=[];til=empty((0,0,.90),(7,0,0));Q=[box(.60,1.30,.26,bd,(0,0,-.03),bev=.015),pic(.52,1.18,TEX+'pin.png',(0,0,.103),(0,0,0),em=.55),box(.035,1.30,.05,ch,(-.285,0,.125)),box(.035,1.30,.05,ch,(.285,0,.125)),box(.60,.04,.06,ch,(0,-.64,.125))]
    bm_=[]
    for x,y in((-.12,.30),(.13,.34),(0,.12),(-.17,.02),(.17,.06)): 
        g=newmat('bp');g[2].inputs['Base Color'].default_value=(.8,.08,.05,1);g[2].inputs['Emission Color'].default_value=(1,.16,.08,1);g[2].inputs['Emission Strength'].default_value=1;Q+=[cyl(.045,.045,.035,plain((.8,.78,.7),.3),(x,y,.12)),cyl(.052,.052,.012,g[0],(x,y,.142)),cyl(.026,.026,.012,ch,(x,y,.152))];bm_.append(g[2])
    fl=[]
    for s in(-1,1): e=empty((s*.135,-.42,.125));q=box(.12,.026,.026,plain((.85,.62,.08),.35),(-s*.05,0,0),bev=.012,seg=4);q.parent=e;fl.append(e);Q.append(e);Q.append(cyl(.012,.012,.03,plain((.6,.04,.04),.3),(s*.31,-.55,.0),(0,90,0)))
    bl=ball(.0145,plain((.85,.86,.88),.05,1),(0,0,.118));Q.append(bl);par(Q,til);P.append(til)
    for x in(-.26,.26):
        for y in(-.58,.58): P.append(cyl(.018,.024,.82,ch,(x,y,.41)))
    P+=[box(.66,.18,.62,bd,(0,.62,1.42),bev=.02),pic(.60,.45,TEX+f'score{score}.png',(0,.527,1.44),(90,0,0),em=1.3)];return par(P,empty(loc,(0,0,rz))),dict(ball=bl,fl=fl,bump=bm_)
def bball():
    m,t,b=newmat('bb');N=t.nodes;L=t.links;tc=N.new('ShaderNodeTexCoord');v=N.new('ShaderNodeTexVoronoi');v.inputs['Scale'].default_value=130;L.new(tc.outputs['Object'],v.inputs['Vector']);_nm(b,L,v.outputs[0],.5,.001);b.inputs['Base Color'].default_value=(.50,.15,.03,1);b.inputs['Roughness'].default_value=.6;k=plain((.012,.01,.01),.7);P=[ball(.12,m)]
    def ring(f): return tube([f(a) for a in [i*2*math.pi/40 for i in range(41)]],.0024,k)
    R=.1205;P+=[ring(lambda a:(R*math.cos(a),R*math.sin(a),0)),ring(lambda a:(R*math.cos(a),0,R*math.sin(a)))]
    for s in(-1,1): P.append(ring(lambda a:tuple(V((s*(.55+.25*math.cos(2*a)),math.cos(a)*.8,math.sin(a)*.8)).normalized()*R)))
    return par(P,empty())
def hoop(loc=(0,0,0)):
    w=plain((.72,.72,.70),.4);rd=plain((.60,.10,.03),.4);st=plain((.10,.11,.12),.5);P=[box(1.2,.03,.82,w,(0,.0,3.42),bev=.01),cyl(.06,.06,3.5,st,(0,.32,1.75)),box(.07,.34,.07,st,(0,.16,3.35)),box(.12,.12,.04,rd,(0,-.07,3.05))]
    for a,b_,x,z in((.60,.035,0,3.15),(.60,.035,0,3.57),(.035,.45,-.285,3.36),(.035,.45,.285,3.36)): P.append(box(a,.012,b_,rd,(x,-.02,z),bev=0))
    C=(0,-.36);P.append(tube([(C[0]+.228*math.cos(a),C[1]+.228*math.sin(a),3.05) for a in [i*2*math.pi/36 for i in range(37)]],.010,rd))
    for i in range(12):
        for s in(-1,1): P.append(tube([(C[0]+r*math.cos(i/12*2*math.pi+s*u),C[1]+r*math.sin(i/12*2*math.pi+s*u),3.05-z) for u,r,z in((0,.225,0),(.26,.19,.13),(.52,.15,.27),(.78,.14,.40))],.0035,plain((.75,.74,.70),.8)))
    return par(P,empty(loc))
def car(loc=(0,0,0)):  # driver's cabin, driver at x=0 looking to -y
    bk=plain((.025,.026,.03),.55);le=fabric((.055,.052,.05),350);gr=plain((.06,.062,.068),.6);P=[]
    for x in(0,.78): P+=[box(.50,.50,.16,le,(x,.05,.40),bev=.06,seg=5),box(.50,.16,.66,le,(x,.34,.74),(-14,0,0),bev=.07,seg=5),box(.27,.10,.19,le,(x,.47,1.17),(-10,0,0),bev=.045,seg=5)]
    P+=[box(1.75,.42,.20,bk,(.39,-.78,.80),bev=.07,seg=5),box(1.75,.10,.36,gr,(.39,-.62,.62),bev=.04),box(.34,.16,.06,bk,(0,-.60,.93),bev=.025,seg=4),box(.24,.9,.30,gr,(.39,-.2,.36),bev=.04),pic(.24,.09,TEX+'clock.png',(.39,-.566,.68),(90,0,0),em=1.6)]
    P+=[box(.07,2.2,.55,gr,(-.47,-.1,.52),bev=.03),box(.07,2.2,.55,gr,(1.25,-.1,.52),bev=.03),box(1.8,1.5,.05,fabric((.32,.31,.29),300),(.39,.35,1.42),bev=.02)]
    for x in(-.46,1.24): P+=[tube([(x,-.95,.86),(x+.02*(1 if x<0 else -1),-.45,1.38)],.032,bk),tube([(x,.45,.80),(x,.42,1.40)],.045,bk),tube([(x,-.45,1.39),(x,.5,1.40)],.03,bk)]
    P+=[tube([(-.46,-.45,1.39),(1.24,-.45,1.39)],.03,bk),box(.20,.03,.06,bk,(.39,-.42,1.33),bev=.015)]
    wh=empty((0,-.40,.86),(-68,0,0));R=.185;w=[tube([(R*math.cos(a),R*math.sin(a),0) for a in [i*2*math.pi/36 for i in range(37)]],.015,bk),box(.12,.09,.04,gr,(0,0,-.01),bev=.018,seg=4)]
    for a in(0,180,270): s=box(.14,.035,.014,gr,(.11*math.cos(rad(a)),.11*math.sin(rad(a)),-.008),(0,0,a));w.append(s)
    par(w,wh);P.append(wh);return par(P,empty(loc)),wh
def bokeh(n,seed,x,y,z,s=(.05,.12)):
    r=np.random.default_rng(seed);C=[(1,.62,.28),(1,.35,.2),(.6,.8,1),(1,.85,.6),(.4,1,.6)];return [ball(r.uniform(*s),glow(C[int(r.integers(5))],r.uniform(3,9)),(r.uniform(*x),r.uniform(*y),r.uniform(*z))) for _ in range(n)]
