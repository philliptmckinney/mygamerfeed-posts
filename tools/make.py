from PIL import Image, ImageDraw, ImageFilter, ImageChops
import numpy as np, math
A='/home/claude/mygamerfeed-posts/assets/'
old=Image.open(A+'brand/profile_A_neon.png').convert('RGB')
S=800
# background gradient from left column
col=np.array(old)[:,3,:].astype(float)
bg=np.repeat(col[:,None,:],S,axis=1).astype(np.uint8)
bg=Image.fromarray(bg)
# ring
cx,cy,R=400,400,288
def ring(width,blur,alpha):
    lay=Image.new('RGBA',(S,S),(0,0,0,0))
    grad=np.zeros((S,S,4),np.uint8)
    t=np.linspace(0,1,S)[:,None]
    c1=np.array([60,220,255]);c2=np.array([255,60,200])
    rgb=(c1*(1-t)[...,None]+c2*t[...,None]).squeeze()
    grad[...,:3]=np.repeat(rgb[:,None,:],S,axis=1)
    m=Image.new('L',(S,S),0);d=ImageDraw.Draw(m)
    d.ellipse((cx-R,cy-R,cx+R,cy+R),outline=255,width=width)
    if blur:m=m.filter(ImageFilter.GaussianBlur(blur))
    m=m.point(lambda v:int(v*alpha))
    grad[...,3]=np.array(m)
    return Image.fromarray(grad,'RGBA')
img=bg.convert('RGBA')
def band(width,blur):
    m=Image.new('L',(S,S),0);ImageDraw.Draw(m).ellipse((cx-R,cy-R,cx+R,cy+R),outline=255,width=width) if False else None
    m=Image.new('L',(S,S),0);d=ImageDraw.Draw(m)
    d.ellipse((cx-R-width//2,cy-R-width//2,cx+R+width//2,cy+R+width//2),fill=255)
    d.ellipse((cx-R+width//2,cy-R+width//2,cx+R-width//2,cy+R-width//2),fill=0)
    return m.filter(ImageFilter.GaussianBlur(blur)) if blur else m
sh=band(60,14).point(lambda v:int(v*0.55))
shl=Image.new('RGBA',(S,S),(10,0,30,0));shl.putalpha(sh);img=Image.alpha_composite(img,shl)
t=np.clip((np.arange(S)-(cy-R))/(2*R),0,1)[:,None]
c1=np.array([55,200,245.]);c2=np.array([123,153,228.]);c3=np.array([245,70,200.])
rgb=np.where(t[...,None]<0.5,c1*(1-2*t)[...,None]+c2*(2*t)[...,None],c2*(2-2*t)[...,None]+c3*(2*t-1)[...,None]).squeeze()
g=np.zeros((S,S,4),np.uint8);g[...,:3]=np.repeat(rgb[:,None,:],S,axis=1).astype(np.uint8)
g[...,3]=np.array(band(24,0.8));img=Image.alpha_composite(img,Image.fromarray(g,'RGBA'))
w=Image.new('RGBA',(S,S),(0,0,0,0));ImageDraw.Draw(w).ellipse((cx-R,cy-R,cx+R,cy+R),outline=(245,230,230,255),width=3)
img=Image.alpha_composite(img,w.filter(ImageFilter.GaussianBlur(0.6)))
# mascot
import sys
pose=Image.open(A+'poses/mgf_pose_merch_%s_cutout.png'%sys.argv[1]).convert('RGBA')
al=pose.split()[3].point(lambda v:0 if v<170 else 255).filter(ImageFilter.MinFilter(7)).filter(ImageFilter.GaussianBlur(0.7));pose.putalpha(al);bb=pose.getbbox();pose=pose.crop(bb)
scale=float(sys.argv[2]) if len(sys.argv)>2 else 1.0
tw=int(560*scale); th=int(pose.height*tw/pose.width)
pose=pose.resize((tw,th),Image.LANCZOS)
x=(S-tw)//2+int(sys.argv[3]) if len(sys.argv)>3 else (S-tw)//2
y=int(sys.argv[5]) if len(sys.argv)>5 else 60
lay=Image.new('RGBA',(S,S),(0,0,0,0));lay.paste(pose,(x,y),pose)
core=lay.split()[3]
stk=core.point(lambda v:255 if v>100 else 0).filter(ImageFilter.MaxFilter(15)).filter(ImageFilter.GaussianBlur(1))
white=Image.new('RGBA',(S,S),(255,255,255,0));white.putalpha(stk)
lay=Image.alpha_composite(white,lay)
mask=Image.new('L',(S,S),0);md=ImageDraw.Draw(mask)
md.ellipse((cx-R+8,cy-R+8,cx+R-8,cy+R-8),fill=255);md.rectangle((0,0,S,cy-40),fill=255)
a=ImageChops.multiply(lay.split()[3],mask);lay.putalpha(a)
# soft shadow
sh=Image.new('RGBA',(S,S),(0,0,0,0));sh.putalpha(a.filter(ImageFilter.GaussianBlur(10)).point(lambda v:int(v*0.45)))
img=Image.alpha_composite(img,sh);img=Image.alpha_composite(img,lay)
img.convert('RGB').save(sys.argv[4] if len(sys.argv)>4 else 'pfp.png')
