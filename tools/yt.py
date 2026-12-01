from PIL import Image, ImageFilter
import numpy as np
A='/home/claude/mygamerfeed-posts/assets/'
k=1.548; ox,oy=3,236
T=lambda x,y:(int(x*k+ox),int(y*k+oy))
im=Image.open('/mnt/user-data/uploads/images/youtube_banner_live.jpg').convert('RGB')
a=np.array(im).astype(int); bg=np.array([128,72,255]); lav=np.array([165,125,255])
(x0,y0),(x1,y1)=T(330,178),T(600,470)
box=a[y0:y1,x0:x1]
m=(np.abs(box-bg).sum(-1)>40)&(np.abs(box-lav).sum(-1)>45)
mm=np.array(Image.fromarray((m*255).astype(np.uint8)).filter(ImageFilter.MaxFilter(13)))>0
box[mm]=bg; a[y0:y1,x0:x1]=box
im2=Image.fromarray(a.astype(np.uint8)).convert('RGBA'); src=im.convert('RGBA')
# restore icons from clean copies elsewhere
rb=src.crop((1916-50,1082-25,1916+50,1082+25)); cx,cy=T(383,218); im2.paste(rb,(cx-50,cy-25))
ai=src.crop((350-50,700-50,350+50,700+50)); cx,cy=T(573,231); im2.paste(ai,(cx-50,cy-50))
pose=Image.open(A+'poses/mgf_pose_merch_point_cutout.png').convert('RGBA')
al=pose.split()[3].point(lambda v:0 if v<170 else 255).filter(ImageFilter.MinFilter(7));pose.putalpha(al)
pose=pose.crop(pose.getbbox())
H=int(283*k); newh=int(H/0.74); neww=int(pose.width*newh/pose.height)
p=pose.resize((neww,newh),Image.LANCZOS).crop((0,0,neww,H))
px,py=T(600+10,183); px-=neww
lay=Image.new('RGBA',im2.size,(0,0,0,0)); lay.paste(p,(px,py),p)
stk=lay.split()[3].point(lambda v:255 if v>100 else 0).filter(ImageFilter.MaxFilter(15)).filter(ImageFilter.GaussianBlur(1))
arr=np.array(stk); arr[py+H-2:,:]=0; stk=Image.fromarray(arr)
w=Image.new('RGBA',im2.size,(255,255,255,0)); w.putalpha(stk)
im2=Image.alpha_composite(im2,w); im2=Image.alpha_composite(im2,lay)
im2.convert('RGB').save('yt_banner_merch.jpg',quality=93)
im2.convert('RGB').crop((300,380,1900,1060)).resize((800,340)).save('ytz.jpg')
