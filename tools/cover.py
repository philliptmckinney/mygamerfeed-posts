from PIL import Image, ImageFilter, ImageChops
import numpy as np
A='/home/claude/mygamerfeed-posts/assets/'
im=Image.open(A+'brand/fb_cover_1640x624.jpg').convert('RGB')
a=np.array(im).astype(int)
bg=np.array([128,72,255])
x0,y0,x1,y1=330,178,600,470
box=a[y0:y1,x0:x1]
d=np.abs(box-bg).sum(-1)
# icon lavender ~ (165,125,255)
lav=np.array([165,125,255]); dl=np.abs(box-lav).sum(-1)
m=(d>40)&(dl>45)
mask=Image.fromarray((m*255).astype(np.uint8)).filter(ImageFilter.MaxFilter(9))
mm=np.array(mask)>0
box[mm]=bg
a[y0:y1,x0:x1]=box
im2=Image.fromarray(a.astype(np.uint8)).convert('RGBA')
src=im.convert('RGBA')
im2.paste(src.crop((1194,528,1262,562)),(383-34,218-17))
im2.paste(src.crop((192,268,256,332)),(573-32,231-32))
pose=Image.open(A+'poses/mgf_pose_merch_point_cutout.png').convert('RGBA')
al=pose.split()[3].point(lambda v:0 if v<170 else 255).filter(ImageFilter.MinFilter(7));pose.putalpha(al)
pose=pose.crop(pose.getbbox())
H=int(pose.height*0.0)
# crop at waist so bottom cut sits at y1-4
th=300; tw=int(pose.width*th/pose.height*1.0)
scale=1.0
# target: cap top at ~183, bottom crop at 466, show down to chest -> scale so top 72% of pose fits 283px
frac=0.74
newh=int(283/frac); neww=int(pose.width*newh/pose.height)
p=pose.resize((neww,newh),Image.LANCZOS).crop((0,0,neww,283))
lay=Image.new('RGBA',im2.size,(0,0,0,0))
px=600-neww+10; py=183
lay.paste(p,(px,py),p)
core=lay.split()[3]
stk=core.point(lambda v:255 if v>100 else 0).filter(ImageFilter.MaxFilter(11)).filter(ImageFilter.GaussianBlur(0.8))
# no sticker below bottom cut
arr=np.array(stk);arr[183+283-2:,:]=0;stk=Image.fromarray(arr)
w=Image.new('RGBA',im2.size,(255,255,255,0));w.putalpha(stk)
im2=Image.alpha_composite(im2,w);im2=Image.alpha_composite(im2,lay)
im2.convert('RGB').save('fb_cover_merch.jpg',quality=93)
print(neww,newh,px)
