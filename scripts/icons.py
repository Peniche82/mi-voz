# Genera el ícono de la app y la pantalla de arranque: globo de diálogo blanco con corazón sobre verde azulado.
import sys, glob, os
from PIL import Image, ImageDraw
TEAL=(29,95,102,255); BG=(237,241,242,255); WHITE=(255,255,255,255)
RES="android/app/src/main/res"

def glyph(size, scale=1.0):
    """Globo de diálogo con corazón, centrado, dibujado a 4x y reducido para suavizar."""
    S=size*4; im=Image.new("RGBA",(S,S),(0,0,0,0)); d=ImageDraw.Draw(im)
    w=S*0.62*scale; h=w*0.78; x0=(S-w)/2; y0=(S-h)/2 - S*0.04*scale
    d.rounded_rectangle([x0,y0,x0+w,y0+h], radius=w*0.26, fill=WHITE)
    tx=x0+w*0.22; ty=y0+h-2
    d.polygon([(tx,ty-w*0.05),(tx+w*0.22,ty-w*0.05),(tx-w*0.04,ty+w*0.20)], fill=WHITE)
    cx=S/2; cy=y0+h*0.52; r=w*0.12
    d.ellipse([cx-2*r,cy-1.6*r,cx,cy+0.4*r], fill=TEAL); d.ellipse([cx,cy-1.6*r,cx+2*r,cy+0.4*r], fill=TEAL)
    d.polygon([(cx-1.93*r,cy-0.25*r),(cx+1.93*r,cy-0.25*r),(cx,cy+2.0*r)], fill=TEAL)
    return im.resize((size,size), Image.LANCZOS)

def rounded_bg(size):
    S=size*4; im=Image.new("RGBA",(S,S),(0,0,0,0))
    ImageDraw.Draw(im).rounded_rectangle([0,0,S-1,S-1], radius=S*0.22, fill=TEAL)
    return im.resize((size,size), Image.LANCZOS)

dens={"mdpi":1,"hdpi":1.5,"xhdpi":2,"xxhdpi":3,"xxxhdpi":4}
for name,f in dens.items():
    L=int(48*f); F=int(108*f)
    leg=rounded_bg(L); leg.alpha_composite(glyph(L)); leg.save(f"{RES}/mipmap-{name}/ic_launcher.png")
    rnd=Image.new("RGBA",(L,L),(0,0,0,0)); m=Image.new("L",(L*4,L*4),0); ImageDraw.Draw(m).ellipse([0,0,L*4-1,L*4-1],fill=255)
    rnd.paste(Image.new("RGBA",(L,L),TEAL),(0,0),m.resize((L,L),Image.LANCZOS)); rnd.alpha_composite(glyph(L)); rnd.save(f"{RES}/mipmap-{name}/ic_launcher_round.png")
    glyph(F, scale=0.72).save(f"{RES}/mipmap-{name}/ic_launcher_foreground.png")

for p in glob.glob(f"{RES}/drawable*/splash.png"):
    w,h=Image.open(p).size; im=Image.new("RGBA",(w,h),BG)
    s=int(min(w,h)*0.34); badge=rounded_bg(s); badge.alpha_composite(glyph(s)); im.alpha_composite(badge,((w-s)//2,(h-s)//2))
    im.convert("RGB").save(p)

open(f"{RES}/values/ic_launcher_background.xml","w").write('<?xml version="1.0" encoding="utf-8"?>\n<resources>\n    <color name="ic_launcher_background">#1D5F66</color>\n</resources>\n')
print("íconos listos")
