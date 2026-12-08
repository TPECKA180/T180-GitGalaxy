"""Build official product-only PNG preview and icon assets (Pillow required)."""
from __future__ import annotations
from pathlib import Path
import math, random
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "assets" / "brand"
OUT.mkdir(parents=True, exist_ok=True)
FONT = Path("C:/Windows/Fonts/segoeui.ttf")
FONT_BOLD = Path("C:/Windows/Fonts/seguisb.ttf")
if not FONT_BOLD.exists():
    FONT_BOLD = Path("C:/Windows/Fonts/segoeuib.ttf")

def font(size: int, bold=False):
    path = FONT_BOLD if bold else FONT
    return ImageFont.truetype(str(path), size)

def logo(size: int, light=False):
    scale = 2
    n = size * scale
    bg = (245, 248, 255, 255) if light else (5, 9, 22, 255)
    fg = (24, 39, 68, 255) if light else (238, 244, 255, 255)
    image = Image.new("RGBA", (n, n), bg)
    d = ImageDraw.Draw(image)
    cx = cy = n // 2
    d.ellipse((cx-n*.34, cy-n*.13, cx+n*.34, cy+n*.13), outline=(141, 174, 231, 210), width=max(2, n//90))
    d.ellipse((cx-n*.27, cy-n*.08, cx+n*.27, cy+n*.08), outline=(255, 198, 111, 190), width=max(2, n//115))
    r=n*.095
    d.ellipse((cx-r,cy-r,cx+r,cy+r),fill=(255,201,119,255))
    d.ellipse((cx-r*.48,cy-r*.48,cx+r*.48,cy+r*.48),fill=(255,244,218,255))
    for angle,rad,color in [(math.radians(28),.34,(196,220,255,255)),(math.radians(208),.27,(255,238,205,255))]:
        x=cx+math.cos(angle)*n*rad; y=cy+math.sin(angle)*n*rad*.38; pr=n*.035
        d.ellipse((x-pr,y-pr,x+pr,y+pr),fill=color)
    return image.resize((size,size),Image.Resampling.LANCZOS)

for theme in ("dark", "light"):
    for size in (512,256,128,64):
        logo(size, theme=="light").save(OUT / f"logo-{theme}-{size}.png", optimize=True)

# Social preview: abstract product art, explicitly separate from user-generated galaxies.
W,H=2560,1280
base=Image.new("RGB",(W,H),(5,8,19)); pix=base.load()
for y in range(H):
    for x in range(W):
        dx=(x-W*.34)/(W*.7); dy=(y-H*.48)/(H*.9); glow=max(0,1-math.sqrt(dx*dx+dy*dy))
        pix[x,y]=(int(5+11*glow),int(8+12*glow),int(19+30*glow))
d=ImageDraw.Draw(base,"RGBA")
rng=random.Random(180)
for _ in range(500):
    x=rng.randrange(W); y=rng.randrange(H); r=rng.choice([1,2,3]); a=rng.randrange(45,170)
    d.ellipse((x-r,y-r,x+r,y+r),fill=(195,215,255,a))
cx,cy=int(W*.34),int(H*.51)
for idx,(rx,ry,col) in enumerate([(470,180,(141,174,231,105)),(360,138,(141,174,231,125)),(260,100,(255,207,138,120))]):
    d.ellipse((cx-rx,cy-ry,cx+rx,cy+ry),outline=col,width=3)
d.ellipse((cx-110,cy-110,cx+110,cy+110),fill=(255,190,102,255))
d.ellipse((cx-72,cy-72,cx+72,cy+72),fill=(255,225,164,255))
for angle,r,rr,col in [(35,360,26, (204,226,255,255)),(138,260,17,(255,228,184,255)),(305,470,21,(213,228,255,255))]:
    a=math.radians(angle); px=cx+math.cos(a)*r; py=cy+math.sin(a)*r*.38
    d.ellipse((px-rr,py-rr,px+rr,py+rr),fill=col)
d.rounded_rectangle((W-1050,210,W-125,1070),radius=50,fill=(10,16,32,175),outline=(116,145,197,75),width=2)
d.text((W-930,310),"T180",font=font(76,True),fill=(255,205,126,255))
d.text((W-930,425),"GitGalaxy",font=font(104,True),fill=(239,244,255,255))
d.line((W-930,575,W-275,575),fill=(255,205,126,200),width=4)
d.text((W-930,645),"Your code. Your stars.",font=font(42),fill=(198,211,237,255))
d.text((W-930,725),"Your universe.",font=font(42),fill=(198,211,237,255))
d.text((W-930,900),"A living galaxy from real GitHub history",font=font(27),fill=(155,173,207,255))
preview=base.resize((1280,640),Image.Resampling.LANCZOS)
preview.save(OUT/"social-preview.png",optimize=True)
