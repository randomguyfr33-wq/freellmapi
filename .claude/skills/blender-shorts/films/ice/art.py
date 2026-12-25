import os
from PIL import Image,ImageDraw,ImageFont
T=os.path.expanduser(os.environ.get('SHORTS','~/shorts'))+'/tex/';F=lambda s:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',s)
def ruler(f,n,step,w,h,lab):
    im=Image.new('RGB',(w,h),(236,232,220));d=ImageDraw.Draw(im)
    for i in range(n+1):
        y=h-1-i*(h-2)/n;big=i%step==0;d.line((0,y,w*(.55 if big else .30),y),fill=(20,20,22),width=9 if big else 5)
        if big and 0<i<n: d.text((w*.60,y),lab(i),font=F(int(w*.19)),fill=(190,25,18) if lab(i)=='216' else (20,20,22),anchor='lm')
    im.save(T+f)
ruler('feet.png',24,2,300,3000,lambda i:str(i*10));ruler('inch.png',24,2,260,2600,lambda i:str(i))
for t,f,c in(('1880','y1880.png',(30,60,90)),('TODAY','ynow.png',(180,30,22)),('216 FT','ft216.png',(180,30,22))): im=Image.new('RGB',(640,200),c);ImageDraw.Draw(im).text((320,100),t,font=F(120),fill=(255,255,255),anchor='mm');im.save(T+f)
