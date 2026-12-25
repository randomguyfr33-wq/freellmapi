"""Public domain (CC0) museum scans, fetched once into ~/shorts/scans. scan(name) -> object, about 1 unit long, centred, resting on z=0."""
import os, json, gzip, urllib.request
from nature import *
SC=os.environ.get('SHORTS',os.path.expanduser('~/shorts'))+'/scans/'
# name: (id on Sketchfab / Objaverse, maker) ; all marked CC0 by their owner
IDS=dict(bat='9e3eb598',fly='15790094',beeeater='7d9d998d',bunting='aa7963bd',dove='cc36e7c5',duck='7ab7629b',raven='ec9c0ac7',owl='0e65de59',starling='2aefae6e',roller='61266984',trex='cf48487d',tristeg='e9c507f1',trioss='06cb55f9',baryonyx='3e97de2f',duel='e9fa58a7',cricket='c6477f41',ladybird='b1420100',pinscher='2d815fab',caiman='fe345a7b',iguana='217da036',allosaurus='b30bd9c9',cat='e4c8a7ec',polarbear='208c6679',dtrx='e9fa58a7',roach='f46b6930',lionskull='b7b59f40',bearskull='e01dc94d',meteor='e58bafa4',apollo='bf46ddbf',shuttle='5f7176a2',acorn='94bf085f',cone='7982178a')
BASE='https://huggingface.co/datasets/allenai/objaverse/resolve/main/'
def fetch(name):
    os.makedirs(SC,exist_ok=True);p=SC+name+'.glb'
    if os.path.exists(p): return p
    if not os.path.exists(SC+'paths.gz'): urllib.request.urlretrieve(BASE+'object-paths.json.gz',SC+'paths.gz')
    P=json.load(gzip.open(SC+'paths.gz'));k=next(u for u in P if u.startswith(IDS[name]));urllib.request.urlretrieve(BASE+P[k],p+'.part');os.rename(p+'.part',p);return p
def scan(name,size=1.0,faces=None,rot=(0,0,0),mat=None):
    n0=set(bpy.data.objects);bpy.ops.import_scene.gltf(filepath=fetch(name));new=[o for o in bpy.data.objects if o not in n0];ms=[o for o in new if o.type=='MESH'];bpy.context.view_layer.update();V_=[];F_=[];M_=[];U_=[];off=0;mats=[]
    for o in ms:
        me=o.data;M=np.array(o.matrix_world);v=np.empty(len(me.vertices)*3,np.float32);me.vertices.foreach_get('co',v);v=v.reshape(-1,3)@M[:3,:3].T+M[:3,3];V_.append(v)
    a=np.concatenate(V_);R=np.array(Euler([rad(q) for q in rot]).to_matrix());a=a@R.T;lo,hi=a.min(0),a.max(0);k=size/max(hi-lo);c=np.array([(lo[0]+hi[0])/2,(lo[1]+hi[1])/2,lo[2]]);e=empty()
    for o,v in zip(ms,V_):
        q=((v@R.T)-c)*k;me=o.data;o.parent=None;o.matrix_world=Matrix();me.vertices.foreach_set('co',q.astype(np.float32).ravel());me.update();o.parent=e
        if mat: me.materials.clear();me.materials.append(mat)
        if faces and len(me.polygons)>faces/len(ms): d=o.modifiers.new('d','DECIMATE');d.ratio=faces/len(ms)/len(me.polygons)
    for o in new:
        if o.type!='MESH': bpy.data.objects.remove(o)
    return e,ms
