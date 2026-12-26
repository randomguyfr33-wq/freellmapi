# pictures for this film -> ~/shorts/tex : 1859 newspaper, card reader, lost map, control room screens
import os,math,random
from PIL import Image,ImageDraw,ImageFont,ImageFilter
T=os.path.expanduser(os.environ.get('SHORTS','~/shorts'))+'/tex/';F=lambda s,n='dejavu/DejaVuSans-Bold.ttf':ImageFont.truetype('/usr/share/fonts/truetype/'+n,s);SE='liberation/LiberationSerif-Bold.ttf';SR='liberation/LiberationSerif-Regular.ttf';random.seed(4)
W='the sky was lit with a strange red glow and people came out of their houses to look at it while lines failed and operators reported fire at many offices last night from north to south along the coast'.split()
im=Image.new('RGB',(1200,1600),(206,192,160));d=ImageDraw.Draw(im);d.text((600,95),'THE EVENING NEWS',font=F(104,SE),fill=(30,26,22),anchor='mm');d.line((50,165,1150,165),fill=(30,26,22),width=5);d.text((600,195),'SEPTEMBER 2, 1859',font=F(34,SE),fill=(40,34,30),anchor='mm');d.line((50,225,1150,225),fill=(30,26,22),width=3);d.text((600,310),'RED SKY AT NIGHT',font=F(108,SE),fill=(30,26,22),anchor='mm');d.text((600,405),'Telegraph lines on fire',font=F(56,SR),fill=(40,34,30),anchor='mm')
for c in range(4):
    x=55+c*280;y=470
    while y<1560:
        s=''
        while d.textlength(s,font=F(23,SR))<215: s+=random.choice(W)+' '
        d.text((x,y),s,font=F(23,SR),fill=(58,50,42));y+=29
        if random.random()<.06: y+=22
    if c: d.line((x-16,470,x-16,1560),fill=(90,80,66),width=2)
im.save(T+'news59.png')
def scr(f,w,h,bg,L):
    im=Image.new('RGB',(w,h),bg);d=ImageDraw.Draw(im)
    for x,y,s,t,c in L: d.text((x,y),t,font=F(s),fill=c,anchor='mm')
    im.save(T+f)
scr('card0.png',480,360,(12,40,60),[(240,120,50,'TOTAL',(200,220,230)),(240,215,86,'$24.90',(255,255,255))]);scr('card1.png',480,360,(70,8,8),[(240,130,58,'NO',(255,225,220)),(240,215,58,'CONNECTION',(255,225,220))])
im=Image.new('RGB',(700,1400),(222,220,212));d=ImageDraw.Draw(im)
for i in range(-6,16): d.line((0,i*150+40,700,i*150+240),fill=(250,250,248),width=34 if i%3 else 60);d.line((i*140,0,i*140-260,1400),fill=(250,250,248),width=30 if i%3 else 54)
d.rectangle((60,900,360,1150),fill=(168,206,150));d.polygon([(420,0),(700,0),(700,420),(560,300)],fill=(150,190,222))
for k in range(3):
    q=im.copy();e=ImageDraw.Draw(q);x,y=((350,760),(600,170),(90,1010))[k]
    for r,a in((90,(170,200,250)),(46,(255,255,255)),(36,(36,110,240))): e.ellipse((x-r,y-r,x+r,y+r),fill=a)
    e.rectangle((0,0,700,150),fill=(180,30,24) if k else (24,120,70));e.text((350,78),'GPS SIGNAL LOST' if k else 'TURN LEFT',font=F(58),fill=(255,255,255),anchor='mm');q.save(T+f'gps{k}.png')
def sunim(red):
    n=900;im=Image.new('RGB',(n,n),(4,3,3));px=im.load()
    import numpy as np
    r=np.random.default_rng(3);A=np.zeros((n,n))
    for o in range(6): m=4*2**o;A+=np.asarray(Image.fromarray((r.random((m,m))*255).astype('uint8')).resize((n,n),3)).astype(float)/255*.6**o
    A=(A-A.min())/np.ptp(A);y,x=np.mgrid[0:n,0:n];q=np.hypot(x-n/2,y-n/2)/(n*.33);I=np.where(q<1,.35+.75*np.abs(A-.5)**.6,.9*np.exp(-(q-1)*7)*(.5+A));fl=np.exp(-(((x-640)/60)**2+((y-330)/45)**2))*2.2*red;I=I+fl;c=np.stack([I*1.25,I**1.6*.75,I**3*.35],-1);return Image.fromarray((np.clip(c,0,1)*255).astype('uint8'))
for k in(0,1):
    im=sunim(k);d=ImageDraw.Draw(im);d.text((30,30),'SUN  LIVE',font=F(40),fill=(255,220,170));
    if k: d.rectangle((0,790,900,900),fill=(170,16,12));d.text((450,845),'SOLAR STORM WARNING',font=F(58),fill=(255,255,255),anchor='mm')
    im.save(T+f'sunscr{k}.png')
im=Image.new('RGB',(1000,560),(6,12,18));d=ImageDraw.Draw(im)
for i in range(1,8): d.line((0,i*70,1000,i*70),fill=(22,40,52),width=2)
P=[(x,430-60*math.sin(x*.012)-14*random.random()-(260*math.exp(-((x-800)/50)**2))) for x in range(0,1000,5)];d.line(P,fill=(90,235,160),width=6);d.text((24,20),'X-RAY FLUX',font=F(34),fill=(160,200,210));im.save(T+'flux.png')
im=Image.new('RGB',(700,1400),(10,12,18));d=ImageDraw.Draw(im);d.text((350,300),'9:41',font=F(150),fill=(235,240,245),anchor='mm');d.rounded_rectangle((210,640,490,1080),40,outline=(230,235,240),width=14);d.rectangle((300,610,400,640),fill=(230,235,240));d.rectangle((240,800,460,1050),fill=(70,220,120));d.text((350,1160),'CHARGING',font=F(56),fill=(120,235,160),anchor='mm');im.save(T+'charge.png')
# navy version of the woman's plain top (reads as clothing under the red sky)
import numpy as np
q=np.asarray(Image.open(T+'wtee.jpg').convert('RGB')).astype(float);y=(abs(q-np.array([188,150,70])).max(2)<40)[...,None]
Image.fromarray(np.where(y,q*np.array([26,38,78])/np.array([188,150,70]),q).clip(0,255).astype('uint8')).save(T+'wtee_navy.jpg',quality=93)
# control room dials: grid power
def dial(f,title,unit,mx,st,sub,red=None):
    n=1024;im=Image.new('RGB',(n,n),(226,220,204));d=ImageDraw.Draw(im);c=n/2;a=lambda v:math.radians(-128+256*v/mx-90)
    if red: d.arc((90,90,n-90,n-90),math.degrees(a(red[0])),math.degrees(a(red[1])),fill=(178,34,22),width=34)
    for k in range(int(mx/sub)+1):
        v=k*sub;big=v%st==0;r0,r1=(c-150 if big else c-120),c-88;q=a(v);d.line((c+r0*math.cos(q),c+r0*math.sin(q),c+r1*math.cos(q),c+r1*math.sin(q)),fill=(20,20,22),width=9 if big else 5)
        if big: d.text((c+(c-205)*math.cos(q),c+(c-205)*math.sin(q)),str(int(v)),font=F(66),fill=(20,20,22),anchor='mm')
    d.text((c,c+190),title,font=F(74),fill=(20,20,22),anchor='mm');d.text((c,c+280),unit,font=F(44),fill=(70,68,62),anchor='mm');im.save(T+f)
dial('power.png','POWER','PERCENT',100,20,5)
