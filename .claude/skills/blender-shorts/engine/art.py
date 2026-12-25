# flat art used on props (own drawings) and plain clothes textures; run from ~/shorts
from PIL import Image,ImageDraw,ImageFont,ImageFilter
import numpy as np,math,glob
D='/usr/share/fonts/truetype/dejavu/';fb=lambda s:ImageFont.truetype(D+'DejaVuSans-Bold.ttf',s);fs=lambda s:ImageFont.truetype(D+'DejaVuSerif-Bold.ttf',s);rn=np.random.default_rng(5)
def paper(w,h,c=(236,230,214)): a=np.ones((h,w,3))*c+rn.normal(0,3,(h,w,1));return Image.fromarray(a.clip(0,255).astype('uint8'))
# hand-lettering: draw text wobbly
def hand(d,x,y,s,size,col,im):
    t=Image.new('L',(900,size*2));ImageDraw.Draw(t).text((10,size//3),s,font=fb(size),fill=255);t=t.rotate(rn.uniform(-1.2,1.2),expand=0,resample=3);im.paste(Image.new('RGB',t.size,col),(x,y),t)
for i,(s,c) in enumerate([("KEYS\n???",(250,222,96)),("EAT\nLUNCH",(250,170,190)),("WHAT\nDAY\nIS IT?",(160,215,240)),("CALL\nMOM",(190,232,150)),("DID I\nEAT?",(250,222,96)),("WHY AM\nI HERE",(250,190,120))]):
    im=paper(400,400,c);y=60 if s.count('\n')==2 else 100
    for l in s.split('\n'): hand(None,30,y-20,l,72,(40,38,50),im);y+=104
    im.save(f'tex/note{i}.png')
im=paper(900,1100);d=ImageDraw.Draw(im);d.rectangle((0,0,900,210),fill=(150,38,32));d.text((450,105),'DAYS AWAKE',font=fs(96),fill=(245,238,220),anchor='mm')
cell=lambda i:(60+i%3*265,250+i//3*205)
for i in range(11): x,y=cell(i);d.rectangle((x,y,x+245,y+185),outline=(120,110,100),width=5);d.text((x+122,y+94),str(i+1),font=fb(96),fill=(50,48,50),anchor='mm')
for n in range(0,12):
    q=im.copy();e=ImageDraw.Draw(q)
    for i in range(n): x,y=cell(i);e.line((x+38,y+28,x+208,y+160),fill=(200,30,28),width=20);e.line((x+206,y+30,x+36,y+158),fill=(200,30,28),width=20)
    q.save(f'tex/cal{n}.png')
im=paper(1200,900,(238,234,222));d=ImageDraw.Draw(im);d.rectangle((0,0,1200,150),fill=(34,72,112));d.text((600,75),'SCIENCE FAIR 1964',font=fs(80),fill='white',anchor='mm');d.text((600,225),'HOW LONG CAN A',font=fb(52),fill=(40,40,46),anchor='mm');d.text((600,290),'PERSON STAY AWAKE?',font=fb(52),fill=(170,40,34),anchor='mm')
d.rectangle((90,370,540,820),outline=(60,60,66),width=5);P=[(110+i*41,790-(60+30*i+20*math.sin(i*2))*.95) for i in range(11)];d.line(P,fill=(170,40,34),width=9)
[d.ellipse((x-9,y-9,x+9,y+9),fill=(170,40,34)) for x,y in P];d.text((315,400),'TIREDNESS',font=fb(30),fill=(60,60,66),anchor='mm')
for i in range(9): d.rectangle((620,400+i*46,620+int(rn.integers(330,480)),414+i*46),fill=(120,118,116))
im.save('tex/fair.png')
im=Image.new('RGB',(700,980),(18,62,52));d=ImageDraw.Draw(im);d.rectangle((30,30,670,950),outline=(214,176,84),width=10);d.text((350,250),'WORLD',font=fs(98),fill=(226,190,98),anchor='mm');d.text((350,390),'RECORDS',font=fs(98),fill=(226,190,98),anchor='mm');pts=[(350+(150 if i%2==0 else 62)*math.sin(i*math.pi/5),680-(150 if i%2==0 else 62)*math.cos(i*math.pi/5)) for i in range(10)];d.polygon(pts,fill=(226,190,98));im.save('tex/book.png')
im=paper(1000,1300,(240,235,222));d=ImageDraw.Draw(im);d.text((500,110),'LONGEST TIME',font=fs(74),fill=(40,38,40),anchor='mm');d.text((500,200),'WITHOUT SLEEP',font=fs(74),fill=(40,38,40),anchor='mm');d.line((80,265,920,265),fill=(40,38,40),width=6)
for i in range(16): d.rectangle((90,330+i*54,90+int(rn.integers(640,820)),346+i*54),fill=(150,146,140))
im.save('tex/page.png');q=im.copy();s=Image.new('L',(1000,420));e=ImageDraw.Draw(s);e.rounded_rectangle((25,40,975,380),40,outline=255,width=20);e.text((500,140),'NO LONGER',font=fb(112),fill=255,anchor='mm');e.text((500,280),'TRACKED',font=fb(112),fill=255,anchor='mm');s=s.rotate(14,expand=1,resample=3);g=np.asarray(s).astype(float)*(rn.random(s.size[::-1])>.12);s=Image.fromarray(g.astype('uint8')).filter(ImageFilter.GaussianBlur(1));q.paste(Image.new('RGB',s.size,(190,26,24)),(500-s.size[0]//2,640-s.size[1]//2),s);q.save('tex/page2.png')
im=Image.new('RGB',(600,1200),(14,20,40));fr=Image.open('st/A_1.4.png').convert('RGB').resize((675,1200)).crop((38,0,638,1200)) if glob.glob('st/A_1.4.png') else im;d=ImageDraw.Draw(fr);d.rectangle((40,1130,560,1138),fill=(120,120,128));d.rectangle((40,1130,530,1138),fill=(250,60,50));d.ellipse((520,1123,542,1145),fill=(250,60,50));fr.save('tex/phone.png')
im=Image.new('RGB',(700,700),(244,240,230));d=ImageDraw.Draw(im)
for i in range(60): a=i*math.pi/30;r=300 if i%5 else 280;d.line((350+r*math.sin(a),350-r*math.cos(a),350+325*math.sin(a),350-325*math.cos(a)),fill=(30,30,36),width=5 if i%5 else 12)
for i in range(1,13): a=i*math.pi/6;d.text((350+232*math.sin(a),350-232*math.cos(a)),str(i),font=fb(58),fill=(30,30,36),anchor='mm')
im.save('tex/face.png')
im=Image.new('RGB',(600,1200));a=np.zeros((1200,600,3));y=np.linspace(0,1,1200)[:,None];a[...,0]=30+130*y;a[...,1]=30+30*y;a[...,2]=110-50*y;im=Image.fromarray(a.astype('uint8'));d=ImageDraw.Draw(im)
for i in range(70): x,q=rn.integers(20,580),rn.integers(20,1180);r=int(rn.integers(2,7));d.ellipse((x-r,q-r,x+r,q+r),fill=(255,226,140))
for i in range(6): d.polygon([(300,620+i*75),(345,680+i*75),(255,680+i*75)],fill=(255,205,60))
im.save('tex/pin.png')
im=Image.new('RGB',(800,600));a=np.zeros((600,800,3));a[...]=(60,18,70);im=Image.fromarray(a.astype('uint8'));d=ImageDraw.Draw(im);d.ellipse((-100,-300,900,330),fill=(170,40,60));d.text((400,95),'STAR SHOT',font=fb(92),fill=(255,214,80),anchor='mm')
for n,(p,s1,s2) in enumerate([('RANDY','48 200','51 900'),('x','96 400','51 900')]):
    q=im.copy();e=ImageDraw.Draw(q)
    for k,(nm,s) in enumerate((('RANDY',s1),('DOC',s2))): yy=290+k*140;e.text((40,yy),nm,font=fb(48),fill='white',anchor='lm');e.rounded_rectangle((330,yy-52,760,yy+52),14,fill=(16,4,14));e.text((735,yy),s,font=fb(72),fill=(120,255,120) if (n and k==0) else (255,130,70),anchor='rm')
    q.save(f'tex/score{n}.png')

# clock, night sky, garden view, framed pictures
F=next(iter(glob.glob('/usr/share/fonts/**/DejaVuSansMono-Bold.ttf',recursive=True)),None)
im=Image.new('RGB',(512,208),(6,1,1));d=ImageDraw.Draw(im);f=ImageFont.truetype(F,170);d.text((256,100),'3:07',font=f,fill=(255,40,24),anchor='mm');g=im.filter(ImageFilter.GaussianBlur(14));Image.fromarray(np.clip(np.asarray(im).astype(int)+np.asarray(g),0,255).astype('uint8')).save('tex/clock.png')
rn=np.random.default_rng(3);h,w=900,900;y=np.linspace(0,1,h)[:,None,None];a=np.array([10,18,42])*(1-y)+np.array([34,52,92])*y;a=np.repeat(a,w,1);im=Image.fromarray(a.astype('uint8'));d=ImageDraw.Draw(im)
for _ in range(240): x,q=rn.integers(0,w),rn.integers(0,700);s=rn.random();d.ellipse((x,q,x+1+s*2,q+1+s*2),fill=(200,210,235))
m=Image.new('L',(w,h));ImageDraw.Draw(m).ellipse((560,170,680,290),fill=255);gl=m.filter(ImageFilter.GaussianBlur(45));A=np.asarray(im).astype(float)+np.asarray(gl)[...,None]/255*np.array([90,105,130]);A=np.where((np.asarray(m.filter(ImageFilter.GaussianBlur(1)))[...,None]>128),np.array([238,238,222]),A);im=Image.fromarray(A.clip(0,255).astype('uint8'));d=ImageDraw.Draw(im)
for i in range(60): x=i*16;t=700+40*math.sin(i*.9)+30*math.sin(i*2.3);d.ellipse((x-40,t,x+40,t+300),fill=(8,14,20))
im.save('tex/night.png')
a=np.array([120,170,215])*(1-y)+np.array([222,232,236])*y;im=Image.fromarray(np.repeat(a,w,1).astype('uint8'));d=ImageDraw.Draw(im)
for i in range(700): x,q=rn.integers(0,w),rn.integers(430,900);r=rn.integers(14,46);c=rn.random();d.ellipse((x-r,q-r,x+r,q+r),fill=(int(60+90*c),int(100+90*c),int(45+40*c)))
im.filter(ImageFilter.GaussianBlur(5)).save('tex/garden.png')
for k in range(4):
    im=Image.new('RGB',(400,400),[(188,150,110),(96,130,140),(170,120,100),(120,140,110)][k]);d=ImageDraw.Draw(im)
    for i in range(5):
        c=[(210,120,70),(40,80,96),(230,190,130),(60,60,70),(150,70,60)][(i+k)%5];P=[(0,400)]+[(x,200+i*38+34*math.sin(x*.012*(1+i*.4)+k*2+i)) for x in range(0,401,8)]+[(400,400)];d.polygon(P,fill=c)
    im.save(f'tex/pic{k}.png')
def tee(src,out,col,ymax,mask=()):
    im=np.asarray(Image.open('data/package/assets/textures/'+src).convert('RGB')).astype(float).copy();h,w=im.shape[:2];top=np.zeros((h,w),bool);top[:int(ymax*h)]=1
    for x0,y0,x1,y1 in mask: top[int(y0*h):int(y1*h),int(x0*w):int(x1*w)]=1
    f=np.asarray(Image.fromarray(((rn.normal(0,20,(h,w))+128).clip(0,255)).astype('uint8')).filter(ImageFilter.GaussianBlur(.8))).astype(float)-128
    c=np.array(col,float)[None,None]*(1+f[...,None]*.0018);im[top]=np.broadcast_to(c,im.shape)[top];Image.fromarray(im.clip(0,255).astype('uint8')).save('tex/'+out,quality=93)
tee('outfit_male_casualsuit06.jpg','tee_white.jpg',(212,211,206),.425)
tee('outfit_male_casualsuit04.jpg','tee_red.jpg',(120,34,30),.40)
tee('outfit_male_casualsuit02.jpg','tee_green.jpg',(52,82,64),.406,[(.735,.60,1,.955)])
tee('outfit_female_casualsuit01.jpg','wtee.jpg',(188,150,70),.425,[(.72,.425,1,.87)])
