import os
from PIL import Image,ImageDraw,ImageFont
T=os.path.expanduser(os.environ.get('SHORTS','~/shorts'))+'/tex/';F=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf',150)
for i in range(12): im=Image.new('RGB',(1080,264),(3,8,10));ImageDraw.Draw(im).text((540,132),f'+0.00{min(1.8,i*.17):.1f}'.replace('0.000.','0.000').replace('0.001.','0.001') if 0 else f'+{min(.0018,i*.00017):.4f} s',font=F,fill=(110,235,255),anchor='mm');im.save(T+f'ms{i}.png')
