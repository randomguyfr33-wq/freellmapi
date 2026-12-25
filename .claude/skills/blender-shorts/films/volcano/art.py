import os,random
from PIL import Image,ImageDraw,ImageFont
T=os.path.expanduser(os.environ.get('SHORTS','~/shorts'))+'/tex/';F=lambda s,n='DejaVuSans-Bold.ttf':ImageFont.truetype('/usr/share/fonts/truetype/dejavu/'+n,s)
for k in(0,1):
    im=Image.new('RGB',(1200,900),(10,12,16));d=ImageDraw.Draw(im);d.rectangle((0,0,1200,110),fill=(20,40,70));d.text((40,55),'DEPARTURES',font=F(64),fill=(240,240,240),anchor='lm')
    for i,(a,b,c) in enumerate((('07:10','DENVER','A4'),('07:25','CHICAGO','B2'),('07:40','NEW YORK','A9'),('08:05','DALLAS','C1'),('08:20','TORONTO','B7'),('08:45','SEATTLE','A2'),('09:00','LONDON','C6'))): y=175+i*105;d.text((40,y),a,font=F(50,'DejaVuSansMono-Bold.ttf'),fill=(250,200,60),anchor='lm');d.text((270,y),b,font=F(50),fill=(235,235,235),anchor='lm');d.text((1160,y),('CANCELLED' if k else 'ON TIME'),font=F(46),fill=(255,60,45) if k else (90,225,120),anchor='rm')
    im.save(T+f'dep{k}.png')
im=Image.new('RGB',(1100,620),(238,234,222));d=ImageDraw.Draw(im);random.seed(3)
for i in range(1,8): d.line((0,i*78,1100,i*78),fill=(200,215,205),width=2)
for i in range(1,14): d.line((i*80,0,i*80,620),fill=(200,215,205),width=2)
for r in range(3): d.line([(x,140+r*170+random.uniform(-5,5)) for x in range(0,1100,4)],fill=(25,30,60),width=4)
im.save(T+'seis.png')
im=Image.new('RGB',(900,560),(6,14,16));d=ImageDraw.Draw(im)
for i in range(1,7): d.line((0,i*80,900,i*80),fill=(18,42,44),width=2)
d.line([(x,300+random.uniform(-5,5)) for x in range(0,900,4)],fill=(90,240,150),width=5);d.text((30,40),'GROUND  NORMAL',font=F(44),fill=(140,235,170),anchor='lm');im.save(T+'calm.png')
