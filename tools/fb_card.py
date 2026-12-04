import sys,os,json
sys.path.insert(0,os.path.join(os.path.dirname(__file__),'reelkit'))
os.environ.setdefault('MGF_ASSETS',os.path.abspath('assets'))
import build_reel as B
from PIL import Image,ImageFilter,ImageEnhance
W,H=1080,1350
def cover_bg(path,dim=0.55,blur=0,fx=0.5):
    im=Image.open(os.path.join(B.ASSETS,path)).convert('RGB')
    s=max(W/im.width,H/im.height); im=im.resize((int(im.width*s),int(im.height*s)))
    x=int((im.width-W)*fx); y=(im.height-H)//2; im=im.crop((x,y,x+W,y+H))
    if blur: im=im.filter(ImageFilter.GaussianBlur(blur))
    return ImageEnhance.Brightness(im).enhance(1-dim).convert('RGBA')
def P(fr,sp,cx,y): fr.alpha_composite(sp,(int(cx-sp.width/2),int(y)))
def card(spec,out):
    fr=cover_bg(spec['bg'],spec.get('dim',0.55),spec.get('blur',0),spec.get('fx',0.5))
    for it in spec['items']:
        t=it['type']
        if t=='white': sp=B.outlined_text(it['text'],it.get('size',96),B.WHITE,maxw=980)
        elif t=='yellow': sp=B.outlined_text(it['text'],it.get('size',96),B.COLORS['yellow'],maxw=980)
        elif t=='pill': sp=B.pill(it['text'],it.get('size',48),maxw=980)
        elif t=='sticker': sp=B.sticker(it['text'],it.get('size',60),B.COLORS[it.get('color','red')],it.get('angle',-4))
        elif t=='img':
            sp=Image.open(os.path.join(B.ASSETS,it['path'])).convert('RGBA'); r=it['h']/sp.height; sp=sp.resize((int(sp.width*r),it['h']))
            if it.get('frame'):
                bd=Image.new('RGBA',(sp.width+16,sp.height+16),(255,255,255,255)); bd.alpha_composite(sp,(8,8)); sp=bd
        P(fr,sp,it.get('x',W//2),it['y'])
    tag=B.pill('@mygamerfeed',34); fr.alpha_composite(tag,(36,36))
    cr=B.pill(spec.get('credit','IMAGE: EPIC GAMES'),26); fr.alpha_composite(cr,(W-cr.width-36,H-cr.height-30))
    fr.convert('RGB').save(out,quality=93); print(out)
if __name__=='__main__':
    for s in json.load(open(sys.argv[1])): card(s,s['out'])
