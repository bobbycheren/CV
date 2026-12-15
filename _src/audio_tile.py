import numpy as np, sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter
W,H=640,828; S=768; DUR=1876.56
F='/tmp/tile/'
gold=(214,173,62); gold_dim=(120,104,62); white=(250,247,238); soft=(196,206,220)
# background: navy radial gradient with dark edges
y,x=np.mgrid[0:H,0:W]
d=np.sqrt(((x-W*0.5)/W)**2+((y-H*0.38)/H)**2)
c0=np.array([22,72,112]); c1=np.array([5,22,38])
t=np.clip(d/0.75,0,1)[...,None]
bg=(c0*(1-t)+c1*t)
noise=np.random.default_rng(1).normal(0,2.2,(H,W,1))
img=Image.fromarray(np.clip(bg+noise,0,255).astype('uint8'))
dr=ImageDraw.Draw(img)
dr.rectangle([18,18,W-19,H-19],outline=gold,width=2)
dr.rectangle([26,26,W-27,H-27],outline=(gold[0],gold[1],gold[2]),width=1)
def font(n,s): return ImageFont.truetype(F+n,s)
def ctext(yy,txt,f,fill,spacing=0):
    if spacing:
        widths=[dr.textlength(ch,font=f) for ch in txt]; tw=sum(widths)+spacing*(len(txt)-1)
        xx=(W-tw)/2
        for ch,w in zip(txt,widths): dr.text((xx,yy),ch,font=f,fill=fill); xx+=w+spacing
    else:
        tw=dr.textlength(txt,font=f); dr.text(((W-tw)/2,yy),txt,font=f,fill=fill)
ctext(70,"ORAL ARGUMENT",font('cmu-roman.ttf',30),gold,spacing=7)
dr.line([(W/2-40,122),(W/2+40,122)],fill=gold,width=2)
# play button with glow
cx,cy,r=W//2,268,92
glow=Image.new('L',(W,H),0); ImageDraw.Draw(glow).ellipse([cx-r-24,cy-r-24,cx+r+24,cy+r+24],fill=110)
glow=glow.filter(ImageFilter.GaussianBlur(26))
img=Image.composite(Image.new('RGB',(W,H),gold),img,glow); dr=ImageDraw.Draw(img)
dr.ellipse([cx-r,cy-r,cx+r,cy+r],fill=gold)
dr.ellipse([cx-r+6,cy-r+6,cx+r-6,cy+r-6],outline=(240,210,120),width=2)
tri=[(cx-28,cy-44),(cx-28,cy+44),(cx+48,cy)]
dr.polygon(tri,fill=(10,40,66))
ti=font('cmu-italic.ttf',62)
ctext(400,"United States",ti,white); ctext(468,"v. Collins",ti,white)
ctext(560,"Sixth Circuit · April 28, 2016",font('cmu-roman.ttf',28),soft)
# waveform
raw=np.fromfile(F+'env.raw',dtype='<i2').astype(float)
N=96; x0,x1=60,W-60; base=680; hmax=36
seg=np.array_split(np.abs(raw),N); amp=np.array([np.sqrt((s**2).mean()) for s in seg]); amp=(amp/np.percentile(amp,98))**1.6
bw=(x1-x0)/N
for i,a in enumerate(amp):
    h=max(3,min(1,a)*hmax); xx=x0+i*bw
    col=gold if (i+0.5)/N*DUR>=S else gold_dim
    dr.rounded_rectangle([xx+1,base-h,xx+bw-2,base+h],radius=2,fill=col)
mx=x0+S/DUR*(x1-x0)
dr.line([(mx,base-hmax-14),(mx,base+hmax+6)],fill=white,width=2)
fs=font('cmu-roman.ttf',22)
lab="My argument, 12:48"; dr.text((mx+8,base-hmax-22),lab,font=fs,fill=white)
ctext(H-92,"Listen  ·  31 minutes",font('cmu-roman.ttf',26),gold,spacing=1)
img.resize((320,414),Image.LANCZOS).save(sys.argv[1],'WEBP',quality=92)
img.save('/tmp/tile/preview.png')
