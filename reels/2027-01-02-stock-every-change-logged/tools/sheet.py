import sys,glob,os
from PIL import Image,ImageDraw
d=sys.argv[1]; out=sys.argv[2]; cols=int(sys.argv[3]) if len(sys.argv)>3 else 6
fs=sorted(glob.glob(d+'/*.png'),key=lambda f:float(os.path.basename(f)[1:-4]) if os.path.basename(f)[0]=='t' else 0)
w,h=270,480; rows=(len(fs)+cols-1)//cols; s=Image.new('RGB',(cols*w,rows*(h+30)),(30,30,30)); dr=ImageDraw.Draw(s)
for i,f in enumerate(fs):
    im=Image.open(f).convert('RGBA'); bg=Image.new('RGBA',im.size,(7,12,31,255)); bg.alpha_composite(im)
    x,y=(i%cols)*w,(i//cols)*(h+30); s.paste(bg.convert('RGB').resize((w,h)),(x,y+30)); dr.text((x+6,y+8),os.path.basename(f),fill=(255,255,255))
s.save(out)
