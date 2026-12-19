import sys,glob
from PIL import Image
files=sys.argv[2:]; out=sys.argv[1]; w=270; h=480; cols=min(8,len(files)); rows=(len(files)+cols-1)//cols
sheet=Image.new('RGB',(cols*w,rows*h),(7,12,31))
for i,f in enumerate(files):
    im=Image.open(f).convert('RGBA'); bg=Image.new('RGBA',im.size,(7,12,31,255)); bg.alpha_composite(im)
    sheet.paste(bg.convert('RGB').resize((w,h),Image.LANCZOS),((i%cols)*w,(i//cols)*h))
sheet.save(out)
