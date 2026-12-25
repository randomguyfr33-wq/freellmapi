import numpy as np, os
from PIL import Image, ImageFilter
Image.MAX_IMAGE_PIXELS=None
p=os.path.expanduser('~/shorts/tex/space/')
y,cb,cr=Image.open(p+'stars.jpg').convert('YCbCr').split()
L=np.asarray(y).astype(np.float32);bl=np.asarray(y.resize((2048,1024),Image.BOX).filter(ImageFilter.GaussianBlur(4)).resize(y.size,Image.BICUBIC)).astype(np.float32);k=np.clip((L-bl-35)/50,0,1)
def f(c):
    s=np.asarray(c.resize((1024,512),Image.BOX).filter(ImageFilter.GaussianBlur(14)).resize(c.size,Image.BICUBIC)).astype(np.float32);return Image.fromarray((s*(1-k)+np.asarray(c)*k).clip(0,255).astype('uint8'))
Image.merge('YCbCr',(y,f(cb),f(cr))).convert('RGB').save(p+'stars2.jpg',quality=95,subsampling=0)
