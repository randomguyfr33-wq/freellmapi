# pictures for this film: stopwatch faces, gauges, tape measure -> ~/shorts/tex
import os,math
from PIL import Image,ImageDraw,ImageFont
T=os.path.expanduser(os.environ.get('SHORTS','~/shorts'))+'/tex/';F=lambda s,n='dejavu/DejaVuSans-Bold.ttf':ImageFont.truetype('/usr/share/fonts/truetype/'+n,s)
for i in range(24):
    s=round((38*60+11)*(1-(1-i/23)**2)) if i<23 else 38*60+11;im=Image.new('RGB',(944,416),(3,10,6));d=ImageDraw.Draw(im);t=f'{s//60:02d}:{s%60:02d}';d.text((472,215),t,font=F(290,'dejavu/DejaVuSansMono-Bold.ttf'),fill=(120,255,150),anchor='mm');im.save(T+f'sw{i}.png')
def dial(f,title,unit,mx,st,sub,red=None):
    n=1024;im=Image.new('RGB',(n,n),(226,220,204));d=ImageDraw.Draw(im);c=n/2;a=lambda v:math.radians(-128+256*v/mx-90)
    if red: d.arc((90,90,n-90,n-90),math.degrees(a(red[0])),math.degrees(a(red[1])),fill=(178,34,22),width=34)
    for k in range(int(mx/sub)+1):
        v=k*sub;big=v%st==0;r0,r1=(c-150 if big else c-120),c-88;q=a(v);d.line((c+r0*math.cos(q),c+r0*math.sin(q),c+r1*math.cos(q),c+r1*math.sin(q)),fill=(20,20,22),width=9 if big else 5)
        if big: d.text((c+(c-205)*math.cos(q),c+(c-205)*math.sin(q)),str(int(v)),font=F(66),fill=(20,20,22),anchor='mm')
    d.text((c,c+190),title,font=F(74),fill=(20,20,22),anchor='mm');d.text((c,c+280),unit,font=F(44),fill=(70,68,62),anchor='mm');im.save(T+f)
dial('gauge.png','°F','ROCK TEMPERATURE',400,50,10,(300,400));dial('vac.png','AIR','PERCENT',100,20,5)
w=2400;im=Image.new('RGB',(w,216),(238,196,40));d=ImageDraw.Draw(im);px=w/(.40/.0254)
for i in range(16*16):
    x=i*px/16;h=120 if i%16==0 else 80 if i%8==0 else 55 if i%4==0 else 30;d.line((x,0,x,h),fill=(15,15,15),width=5 if i%16==0 else 3)
    if i%16==0 and i: d.text((x-10,150),str(i//16),font=F(86),fill=(185,20,15) if i//16==9 else (15,15,15),anchor='rm' if 0 else 'mm')
im.save(T+'tape.png')
