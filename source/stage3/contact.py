from PIL import Image, ImageDraw, ImageFont
import glob, json
fs=sorted(glob.glob('png/s*.png'));ims=[Image.open(f).convert('RGB') for f in fs]
w,h=393,852;cols=5;pad=40;lab=50;rows=(len(ims)+cols-1)//cols
C=Image.new('RGB',(cols*w+(cols+1)*pad,rows*(h+lab)+(rows+1)*pad),(243,238,228));d=ImageDraw.Draw(C)
F=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',22)
T=[x['title'] for x in json.load(open('linkmap.json'))]
for i,im in enumerate(ims):
  im=im.resize((w,h));x=pad+(i%cols)*(w+pad);y=pad+(i//cols)*(h+lab+pad)
  d.text((x,y),T[i],fill=(28,31,59),font=F);C.paste(im,(x,y+lab))
C.save('../../assets/stage3/all-screens.png')
