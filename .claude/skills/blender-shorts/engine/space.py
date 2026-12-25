"""Realistic planets for any film: `from space import *` in shots.py. Run engine/spacetex.py once first (setup.sh does it).
Everything is a ball of radius r (default 1). `sun` is the direction TOWARDS the sun; call sunlight(sun) once per shot.
  world((0,0,0),0) or stars()          black space, or the real star map (NASA) as the background
  e=earth(sun=S); e.rotation_euler=face(lon,lat)   turn that place towards -y (the camera side)
  moon(), mars(), sun_ball(), glare()  see each function"""
from kit import *
SP=os.environ.get('SHORTS',os.path.expanduser('~/shorts'))+'/tex/space/'
class NT:  # tiny helper for shader maths
    def __init__(s,t): s.t=t;s.N=t.nodes;s.L=t.links
    def n(s,k,**kw):
        q=s.N.new('ShaderNode'+k)
        for a,b in kw.items(): setattr(q,a,b)
        return q
    def m(s,op,*a,clamp=False):
        q=s.n('Math',operation=op,use_clamp=clamp)
        for i,x in enumerate(a): s.put(q.inputs[i],x)
        return q.outputs[0]
    def put(s,i,x):
        if hasattr(x,'is_output'): s.L.new(x,i)
        else: i.default_value=x
    def dot(s,a,b): q=s.n('VectorMath',operation='DOT_PRODUCT');s.put(q.inputs[0],a);s.put(q.inputs[1],b);return q.outputs['Value']
    def ss(s,x,a,b,c=0.,d=1.): q=s.n('MapRange',interpolation_type='SMOOTHSTEP');[s.put(q.inputs[i],v) for i,v in enumerate((x,a,b,c,d))];return q.outputs[0]
    def mix(s,f,a,b,mode='MIX'): q=s.n('Mix',data_type='RGBA',blend_type=mode);s.put(q.inputs[0],f);s.put(q.inputs[6],a);s.put(q.inputs[7],b);return q.outputs[2]
    def tex(s,f,data=False,interp='Cubic',vec=None):
        q=s.n('TexImage',interpolation=interp);q.image=bpy.data.images.load(SP+f,check_existing=True)
        if data: q.image.colorspace_settings.name='Non-Color'
        if vec is not None: s.put(q.inputs[0],vec)
        return q.outputs[0]
    def ramp(s,x,*st):
        q=s.n('ValToRGB');e=q.color_ramp.elements
        while len(e)<len(st): e.new(.5)
        for i,(p,c) in enumerate(st): e[i].position=p;e[i].color=(*c,1)
        s.put(q.inputs[0],x);return q.outputs[0]
def globe(r,mat,seg=192):  # ball with a proper map: u=0..1 is longitude -180..180, v is latitude; longitude 0 faces +x
    me=bpy.data.meshes.new('gl');v=[];f=[];uv=[];n,m=seg,seg//2
    for j in range(m+1):
        a=-math.pi/2+math.pi*j/m
        for i in range(n+1): o=-math.pi+2*math.pi*i/n;v.append((r*math.cos(a)*math.cos(o),r*math.cos(a)*math.sin(o),r*math.sin(a)))
    for j in range(m):
        for i in range(n): f.append((j*(n+1)+i,j*(n+1)+i+1,(j+1)*(n+1)+i+1,(j+1)*(n+1)+i));uv+=[(i/n,j/m),((i+1)/n,j/m),((i+1)/n,(j+1)/m),(i/n,(j+1)/m)]
    me.from_pydata(v,[],f);l=me.uv_layers.new();l.data.foreach_set('uv',[c for q in uv for c in q]);o=obj(me,mat,smooth=True);nm=np.array(v,np.float32)/r;me.normals_split_custom_set_from_vertices(nm.tolist());return o
def face(lon,lat=0,roll=0):  # rotation that brings a place (degrees east, north) to the -y side, north up
    return (Matrix.Rotation(rad(roll),3,'Y')@Matrix.Rotation(rad(lat),3,'X')@Matrix.Rotation(rad(-90-lon),3,'Z')).to_euler()
def sunlight(d,power=4.5,col=(1,.97,.92),ang=.53): l=bpy.data.lights.new('sun','SUN');l.energy=power;l.color=col;l.angle=rad(ang);o=link(bpy.data.objects.new('sun',l));o.rotation_euler=V(d).to_track_quat('Z','Y').to_euler();return o
def galaxy(az=0,el=30,roll=60):  # rotation for stars(): puts the bright heart of the Milky Way at az (0 = +y, 90 = +x) and el, band leaning by roll (0 = level)
    d=V((math.sin(rad(az))*math.cos(rad(el)),math.cos(rad(az))*math.cos(rad(el)),math.sin(rad(el))));s=d.cross(V((0,0,1))).normalized();u=s.cross(d);n=u*math.cos(rad(roll))+s*math.sin(rad(roll));return [math.degrees(q) for q in Matrix((d,n.cross(d),n)).to_euler()]
def stars(gain=1.0,rot=(0,0,0),floor_=0.0):  # real sky map as the world; gain about 1 beside a sunlit planet, 2 to 4 for a pure star shot
    w=bpy.data.worlds.new('w');bpy.context.scene.world=w;w.use_nodes=True;T=NT(w.node_tree);b=T.N['Background'];tc=T.n('TexCoord');mp=T.n('Mapping');mp.inputs['Rotation'].default_value=[rad(q) for q in rot];T.L.new(tc.outputs['Generated'],mp.inputs[0]);e=T.n('TexEnvironment');e.image=bpy.data.images.load(SP+('stars2.jpg' if os.path.exists(SP+'stars2.jpg') else 'stars.jpg'),check_existing=True);T.L.new(mp.outputs[0],e.inputs[0]);T.L.new(e.outputs[0],b.inputs[0]);b.inputs[1].default_value=gain;w.cycles.sampling_method='NONE'
    if floor_: h=T.n('SeparateXYZ');T.L.new(tc.outputs['Generated'],h.inputs[0]);T.L.new(T.m('MULTIPLY',gain,T.ss(h.outputs[2],-.01,.10)),b.inputs[1]);a=T.n('AddShader');c=T.n('Background');c.inputs[0].default_value=(.02,.03,.06,1);c.inputs[1].default_value=floor_;T.L.new(b.outputs[0],a.inputs[0]);T.L.new(c.outputs[0],a.inputs[1]);T.L.new(a.outputs[0],T.N['World Output'].inputs[0])
    return w
def starballs(n,seed,R=60,size=.03,cone=None,s=(4,40)):  # extra crisp stars as tiny lamps, for close star shots
    r=np.random.default_rng(seed);C=[(1,.86,.70),(.75,.85,1),(1,1,1),(1,.7,.5),(.6,.75,1)];M=[glow(c,q) for c in C for q in np.linspace(*s,3)];G={}
    for _ in range(n):
        d=V(r.normal(size=3)).normalized()
        if cone and d.angle(V(cone[0]).normalized())>rad(cone[1]): continue
        G.setdefault(int(r.integers(len(M))),[]).append((d*R,size*r.choice([.5,.7,1,1.6],p=[.5,.3,.15,.05])))
    for k,L in G.items():
        me=bpy.data.meshes.new('st');bm=bmesh.new()
        for p,q in L: bmesh.ops.create_icosphere(bm,subdivisions=1,radius=q,matrix=Matrix.Translation(p))
        bm.to_mesh(me);bm.free();obj(me,M[k])
def air(r,sun,col=(.22,.50,1.0),dusk=(.75,.34,.20),power=1.25,thick=.0075,haze=.28,top=1.035,parent=None):  # thin glowing atmosphere
    m=bpy.data.materials.new('air');m.use_nodes=True;T=NT(m.node_tree);T.N.remove(T.N['Principled BSDF']);g=T.n('NewGeometry');c=T.dot(g.outputs['Normal'],g.outputs['Incoming']);b=T.m('MULTIPLY',top,T.m('SQRT',T.m('MAXIMUM',0.,T.m('SUBTRACT',1.,T.m('MULTIPLY',c,c)))))
    ins=T.m('ADD',T.m('MULTIPLY',T.m('POWER',b,26.),.62),T.m('MULTIPLY',T.m('POWER',b,5.),haze*.25));out=T.m('EXPONENT',T.m('DIVIDE',T.m('SUBTRACT',1.,b),thick));k=T.m('LESS_THAN',b,1.);a=T.m('ADD',T.m('MULTIPLY',k,ins),T.m('MULTIPLY',T.m('SUBTRACT',1.,k),out));a=T.m('MULTIPLY',a,T.ss(b,top,top-.012))
    s=T.n('CombineXYZ');s.name='sun';s.label='sun';d=V(sun).normalized()
    for i in range(3): s.inputs[i].default_value=d[i]
    l=T.dot(g.outputs['Normal'],s.outputs[0]);day=T.ss(l,-.20,.30);e=T.n('Emission');T.L.new(T.mix(T.ss(l,-.10,.12),(*dusk,1),(*col,1)),e.inputs[0]);T.L.new(T.m('MULTIPLY',T.m('MULTIPLY',a,day),power),e.inputs[1]);x=T.n('AddShader');tr=T.n('BsdfTransparent');T.L.new(tr.outputs[0],x.inputs[0]);T.L.new(e.outputs[0],x.inputs[1]);y=T.n('MixShader');T.L.new(g.outputs['Backfacing'],y.inputs[0]);T.L.new(x.outputs[0],y.inputs[1]);T.L.new(tr.outputs[0],y.inputs[2]);T.L.new(y.outputs[0],T.N['Material Output'].inputs[0])
    o=globe(r*top,m,256);o.visible_shadow=False;o.parent=parent;o['aim']='sun';return o
def setsun(nodes,d):  # move the sun direction inside earth / air / mars materials
    d=V(d).normalized()
    for o in nodes:
        for m in o.data.materials:
            q=m.node_tree.nodes.get('sun')
            if q: 
                for i in range(3): q.inputs[i].default_value=d[i]
def earth(r=1,loc=(0,0,0),sun=(1,-.6,.3),clouds=.92,lights=2.2,atm=1.0,tint=None,ice=0,seg=256):
    """returns an empty to turn and move; e['cloud'], e['air'], e['ground'] name the parts"""
    m,t,b=newmat('earth');T=NT(t);c=T.tex('earth.jpg');w=T.tex('water.png',True,'Linear');sea=T.ss(w,.35,.65);c=T.mix(sea,T.mix(1.,c,(1.25,1.18,1.05,1),'MULTIPLY'),T.mix(.55,c,(.006,.028,.075,1)))
    if tint: c=T.mix(1.,c,(*tint,1),'MULTIPLY')
    f=T.n('Value');f.name='ice';f.outputs[0].default_value=ice;c=T.mix(f.outputs[0],c,(.62,.72,.80,1));T.L.new(c,b.inputs['Base Color']);T.L.new(T.m('SUBTRACT',.88,T.m('MULTIPLY',sea,.50)),b.inputs['Roughness']);b.inputs['Specular IOR Level'].default_value=.35
    bp=T.n('Bump');bp.inputs['Strength'].default_value=.6;bp.inputs['Distance'].default_value=.004*r;T.L.new(T.tex('topo.png',True),bp.inputs['Height']);T.L.new(bp.outputs[0],b.inputs['Normal'])
    g=T.n('NewGeometry');s=T.n('CombineXYZ');s.name='sun';d=V(sun).normalized();dn=T.n('TexNoise');dt=T.n('TexCoord');T.L.new(dt.outputs['Object'],dn.inputs[0]);dn.inputs['Scale'].default_value=170/r;dn.inputs['Detail'].default_value=4;dn.inputs['Roughness'].default_value=.75
    for i in range(3): s.inputs[i].default_value=d[i]
    L=T.m('MULTIPLY',T.m('MULTIPLY',T.tex('lights.png',True),T.ss(dn.outputs[0],.36,.66,.05,1.9)),T.ss(T.dot(g.outputs['Normal'],s.outputs[0]),.06,-.10));q=T.m('MULTIPLY',L,lights);q.node.name='lights';b.inputs['Emission Color'].default_value=(1,.62,.26,1);T.L.new(q,b.inputs['Emission Strength'])
    e=empty(loc);o=globe(r,m,seg);o.parent=e;e['ground']=o.name
    if clouds:
        m2,t2,b2=newmat('cloud');T=NT(t2);a=T.tex('clouds.png',True);b2.inputs['Base Color'].default_value=(.80,.82,.85,1);b2.inputs['Roughness'].default_value=1;b2.inputs['Specular IOR Level'].default_value=0;T.L.new(T.m('MULTIPLY',T.m('POWER',a,1.35),clouds),b2.inputs['Alpha']);bp=T.n('Bump');bp.inputs['Strength'].default_value=.8;bp.inputs['Distance'].default_value=.006*r;T.L.new(a,bp.inputs['Height']);T.L.new(bp.outputs[0],b2.inputs['Normal']);k=globe(r*1.006,m2,seg);k.parent=e;e['cloud']=k.name
    if atm: k=air(r,sun,power=1.25*atm);k.parent=e;e['air']=k.name
    return e
def moon(r=1,loc=(0,0,0),relief=1.0,bright=1.0,glow_=0):  # the face we see is longitude 0: face(0,0). glow_ > 0 = a full moon in a night sky that shines by itself (node 'lit')
    m,t,b=newmat('moon');T=NT(t);cv=T.n('Gamma');T.L.new(T.tex('moon.jpg'),cv.inputs[0]);cv.inputs[1].default_value=1.55;c=T.mix(1.,cv.outputs[0],(2.1*bright,2.06*bright,2.0*bright,1),'MULTIPLY');T.L.new(c,b.inputs['Base Color']);b.inputs['Roughness'].default_value=1;b.inputs['Specular IOR Level'].default_value=0;bp=T.n('Bump');bp.inputs['Strength'].default_value=1;bp.inputs['Distance'].default_value=.075*relief*r;T.L.new(T.tex('moon_h.png',True),bp.inputs['Height']);T.L.new(bp.outputs[0],b.inputs['Normal']);
    if glow_: k=T.n('Value');k.name='lit';k.outputs[0].default_value=glow_;T.L.new(c,b.inputs['Emission Color']);T.L.new(k.outputs[0],b.inputs['Emission Strength'])
    o=globe(r,m,256);o.location=loc;o.rotation_euler=face(0,0);return o
def mars(r=1,loc=(0,0,0),sun=(1,-.6,.3),atm=1.0):  # Valles Marineris is about face(-70,-8), Olympus Mons (-134,18)
    m,t,b=newmat('mars');T=NT(t);T.L.new(T.mix(1.,T.tex('mars.jpg'),(1.12,.76,.60,1),'MULTIPLY'),b.inputs['Base Color']);b.inputs['Roughness'].default_value=1;b.inputs['Specular IOR Level'].default_value=.05;bp=T.n('Bump');bp.inputs['Strength'].default_value=1;bp.inputs['Distance'].default_value=.05*r;T.L.new(T.tex('mars_h.png',True),bp.inputs['Height']);T.L.new(bp.outputs[0],b.inputs['Normal']);e=empty(loc);o=globe(r,m,256);o.parent=e;e['ground']=o.name
    if atm: k=air(r,sun,(.95,.55,.34),(.45,.55,.9),.55*atm,.010,.25,1.035);k.parent=e;e['air']=k.name
    return e
def sun_ball(r=1,loc=(0,0,0),power=2.0,scale=1.0):  # churning surface; o['w'] style animation: sun_time(o,t)
    m,t,b=newmat('sun_s');T=NT(t);tc=T.n('TexCoord');mp=T.n('Mapping');T.L.new(tc.outputs['Object'],mp.inputs[0]);mp.inputs['Scale'].default_value=[scale/r]*3
    def nz(sc,det,di): n=T.n('TexNoise',noise_dimensions='4D');n.name='nz';T.L.new(mp.outputs[0],n.inputs['Vector']);n.inputs['Scale'].default_value=sc;n.inputs['Detail'].default_value=det;n.inputs['Distortion'].default_value=di;n.inputs['Roughness'].default_value=.62;return n.outputs[0]
    v=T.n('TexVoronoi',voronoi_dimensions='4D',feature='SMOOTH_F1');v.name='nz';T.L.new(mp.outputs[0],v.inputs['Vector']);v.inputs['Scale'].default_value=34;gr=T.m('SUBTRACT',1.,T.m('MULTIPLY',v.outputs['Distance'],.9));big=nz(2.6,8,1.3);mid=nz(11,6,.6);h=T.m('ADD',T.m('MULTIPLY',big,.75),T.m('ADD',T.m('MULTIPLY',mid,.35),T.m('MULTIPLY',gr,.22)))
    g=T.n('LayerWeight');g.inputs[0].default_value=.35;h=T.m('SUBTRACT',h,T.m('MULTIPLY',g.outputs['Facing'],.10));c=T.ramp(h,(.46,(.42,.03,.002)),(.60,(1,.15,.008)),(.72,(1,.34,.03)),(.86,(1,.72,.26)));T.L.new(c,b.inputs['Emission Color']);b.inputs['Base Color'].default_value=(0,0,0,1);b.inputs['Specular IOR Level'].default_value=0;T.L.new(T.m('MULTIPLY',T.ss(h,.45,.95,.35,1.7),power),b.inputs['Emission Strength']);o=globe(r,m,192);o.location=loc;return o
def sun_time(o,t):
    for n in o.data.materials[0].node_tree.nodes:
        if n.name.startswith('nz'): n.inputs['W'].default_value=t
def glare(r,loc,col=(1,.72,.38),power=1.0,core=.0,fall=2.6,cam_=None,rays=0):  # soft round glow that always faces the camera; core = share of r left clear
    m=bpy.data.materials.new('glare');m.use_nodes=True;T=NT(m.node_tree);T.N.remove(T.N['Principled BSDF']);tc=T.n('TexCoord');ln=T.n('VectorMath',operation='LENGTH');T.L.new(tc.outputs['Object'],ln.inputs[0]);d=T.m('DIVIDE',ln.outputs['Value'],r);x=T.m('DIVIDE',T.m('SUBTRACT',d,core),1-core);a=T.m('POWER',T.m('SUBTRACT',1.,T.m('MINIMUM',1.,T.m('MAXIMUM',0.,x))),fall)
    if rays: sx=T.n('SeparateXYZ');T.L.new(tc.outputs['Object'],sx.inputs[0]);an=T.m('ARCTAN2',sx.outputs[1],sx.outputs[0]);n=T.n('TexNoise',noise_dimensions='2D');cx=T.n('CombineXYZ');T.L.new(T.m('MULTIPLY',T.m('COSINE',an),6.),cx.inputs[0]);T.L.new(T.m('MULTIPLY',T.m('SINE',an),6.),cx.inputs[1]);T.L.new(cx.outputs[0],n.inputs[0]);a=T.m('MULTIPLY',a,T.ss(n.outputs[0],.25,.75,1-rays,1+rays))
    e=T.n('Emission');e.name='em';e.inputs[0].default_value=(*col,1);P=T.n('Value');P.name='power';P.outputs[0].default_value=power;T.L.new(T.m('MULTIPLY',a,P.outputs[0]),e.inputs[1]);s=T.n('AddShader');T.L.new(T.n('BsdfTransparent').outputs[0],s.inputs[0]);T.L.new(e.outputs[0],s.inputs[1]);T.L.new(s.outputs[0],T.N['Material Output'].inputs[0])
    me=bpy.data.meshes.new('g');me.from_pydata([(-r,-r,0),(r,-r,0),(r,r,0),(-r,r,0)],[],[(0,1,2,3)]);o=obj(me,m,loc);o.visible_shadow=o.visible_diffuse=o.visible_glossy=False;c=o.constraints.new('TRACK_TO');c.target=cam_ or bpy.context.scene.camera;assert c.target,'make the camera before glare()';c.track_axis='TRACK_Z';c.up_axis='UP_Y';o['m']=m.name;return o
def glare_power(o,p): bpy.data.materials[o['m']].node_tree.nodes['power'].outputs[0].default_value=p
