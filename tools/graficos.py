# Dibuja los retratos de MSXGRP y los sprites de SPRITE de TU cinta (araubi con Claude, 2026; MIT)
# Uso: python3 tools/graficos.py out/extraido out   (escribe graficos_*.png en out/)
import sys, os
E, O = sys.argv[1], sys.argv[2]
from PIL import Image, ImageDraw
PAL=[(0,0,0),(0,0,0),(33,200,66),(94,220,120),(84,85,237),(125,118,252),(212,82,77),(66,235,245),
     (252,85,84),(255,121,120),(212,193,84),(230,206,128),(33,176,59),(201,91,186),(204,204,204),(255,255,255)]
m=open(os.path.join(E,'MSXGRP.bin'),'rb').read()[6:]; base=0xDED0
def bloque(a):
    h=m[a-base:a-base+4]; rows,cols=h[2],h[3]; n=rows*cols*8
    pat=m[a+4-base:a+4+n-base]; col=m[a+4+n-base:a+4+2*n-base]
    im=Image.new('RGB',(cols*8,rows*8))
    for r in range(rows):
        for c in range(cols):
            for y in range(8):
                i=r*cols*8+c*8+y; p=pat[i]; f=col[i]>>4; b=col[i]&15
                for x in range(8):
                    im.putpixel((c*8+x,r*8+y),PAL[f if p&(0x80>>x) else b] if (f if p&(0x80>>x) else b) else (0,0,0))
    return im
nombres=['1','2 (Ñ.H.)','3','4','5','6','7','8','9']
ims=[bloque(0xDF30+540*i) for i in range(9)]
esc=4
hoja=Image.new('RGB',(9*(24*esc+12)+12, 88*esc+60),(40,40,40))
d=ImageDraw.Draw(hoja)
for i,im in enumerate(ims):
    hoja.paste(im.resize((24*esc,88*esc),Image.NEAREST),(12+i*(24*esc+12),12))
    d.text((12+i*(24*esc+12)+30, 88*esc+24),'A%%=%d'%(i+1),fill=(255,255,255))
hoja.save(os.path.join(O,'graficos_retratos.png'))
ex=Image.new('RGB',(3*(48*esc+20)+20,16*esc+50),(40,40,40));d=ImageDraw.Draw(ex)
for k,(a,n) in enumerate([(0xF22C,'F22C censura'),(0xF2F0,'F2F0 anim. A%=4'),(0xF334,'F334 anim. A%=0')]):
    im=bloque(a); ex.paste(im.resize((im.width*esc,im.height*esc),Image.NEAREST),(20+k*(48*esc+20),10)); d.text((20+k*(48*esc+20),16*esc+20),n,fill=(255,255,255))
ex.save(os.path.join(O,'graficos_extra.png'))
# sprites
s=open(os.path.join(E,'SPRITE.asc'),'rb').read()
sp=Image.new('RGB',(14*(16*esc+8)+8,2*(16*esc+8)+8),(40,40,40))
for k in range(28):
    b=bytes(x^0xF0 for x in s[k*32:k*32+32])
    for y in range(16):
        for x in range(16):
            q=(x//8)*16+y; bit=b[q]&(0x80>>(x%8))
            if bit:
                X=8+(k%14)*(16*esc+8)+x*esc; Y=8+(k//14)*(16*esc+8)+y*esc
                for dx in range(esc):
                    for dy in range(esc): sp.putpixel((X+dx,Y+dy),(255,255,255))
sp.save(os.path.join(O,'graficos_sprites.png'))
print('Gráficos escritos en', O)
