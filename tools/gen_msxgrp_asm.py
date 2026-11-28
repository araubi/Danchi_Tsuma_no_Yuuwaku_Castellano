# Genera el desensamblado comentado de MSXGRP a partir de TU cinta (araubi con Claude, 2026; MIT)
# Uso: python3 tools/gen_msxgrp_asm.py out/extraido/MSXGRP.bin tools/msxgrp_cabeza.asm > out/MSXGRP.asm
# La cabecera comentada (msxgrp_cabeza.asm) es nuestra; los datos de los dibujos salen de tu cinta.
import sys
d=open(sys.argv[1],'rb').read()
hdr=d[:6]; m=d[6:]; base=0xDED0
def db(bs,ind='        '):
    out=[]
    for i in range(0,len(bs),16):
        out.append(ind+'db '+','.join('0%02Xh'%b for b in bs[i:i+16]))
    return '\n'.join(out)
L=[]
L.append(open(sys.argv[2],encoding='utf-8').read())   # cabecera y código comentados a mano
# datos de imágenes
imgs=[(0xDF30+540*i,'RETRATO%d'%(i+1)) for i in range(9)]+[(0xF22C,'CENSURA'),(0xF2F0,'ANIM_B'),(0xF334,'ANIM_A')]
pos=0xDF2D
L.append('; --- relleno sin usar tras la rutina ---\n'+db(m[pos-base:0xDF30-base]))
for k,(a,name) in enumerate(imgs):
    h=m[a-base:a-base+4]; n=2*h[2]*h[3]*8
    L.append(f'\n; {name}: fila {h[0]}, columna {h[1]} (x={h[1]*8}, y={h[0]*8}), {h[2]} filas x {h[3]} columnas de 8x8')
    L.append(f'{name}:\n        db {h[0]},{h[1]},{h[2]},{h[3]}        ; fila, columna, alto, ancho (en caracteres)')
    L.append(f'{name}_PAT:\n'+db(m[a+4-base:a+4+n//2-base]))
    L.append(f'{name}_COL:\n'+db(m[a+4+n//2-base:a+4+n-base]))
    e=a+4+n
    nxt=imgs[k+1][0] if k+1<len(imgs) else base+len(m)
    if nxt>e:
        L.append(f'; relleno ({nxt-e} bytes, restos del editor; no se usan)\n'+db(m[e-base:nxt-base]))
L.append('\n        end')
print('\n'.join(L))
