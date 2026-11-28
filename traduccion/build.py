# Construye la cinta traducida de Danchi Tsuma no Yuuwaku (araubi con Claude, 2026; MIT)
# No se usa directamente: lo llama ../build.py, que prepara la carpeta de trabajo out/
# Se ejecuta con la carpeta de trabajo como directorio actual:
#   entrada: original/orig.cas, extraido/DANCHI.txt, traduccion/asm/textos.asm
#   salida:  traduccion/DanchiTsuma_ES.cas y traduccion/DANCHI_ES.txt (listado traducido)
import sys,re,os,subprocess,struct,glob
_R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0,os.path.join(_R,'tools'));sys.path.insert(0,os.path.join(_R,'traduccion'))
import tokeniza,msxbasic,cas
from textos_es import T,W
import glifos
MSG=[]            # textos castellanos (0..44 = W del fichero D)
def nuevo(es):
    if es in MSG[45:]: return MSG.index(es,45)
    MSG.append(es); return len(MSG)-1
for w in W: MSG.append(w)
assert len(MSG)==45
INLINE=set()
def U(es):
    if es in INLINE: return 'PRINT#1,"%s";'%es
    return 'Q=USR2(%d)'%nuevo(es)
# ---- reemplazos de línea hechos a mano ({U:texto} -> Q=USR2(n), {N:texto} -> n) ----
ORDENES=["Atrás","Izquierda","Derecha"]
FINES=["** Caída mortal **","** Sin vigor: fin del juego **","** Sin mente: fin del juego **","** Se acabó el tiempo **","** ¡Todo vendido! **"]
VEREDICTO=["¡Bravo! Mañana mismo te\nascienden a subjefe.",
           "¡Qué desastre, hombre!\nVuélvete a tu pueblo.",
           "¡Burro! Tú solo sabes\nperseguir faldas.",
           "¡Te voy a dar una que te\nvas a enterar!",
           "¡¿Qué haces?! ¡Largo de\naquí, que estorbas!",
           "Tsk, tsk. Estás despedido.\nMañana no vengas, en serio."]
MANO={
30:'OPEN"GRP:"FOROUTPUTAS#1:PRESET(8,72):PRINT#1,"Strawberry Porno Game Series":PRESET(110,96):PRINT#1,"... by KOEI":PRESET(64,144):PRINT#1,"Traduccion: araubi":PRESET(56,168):PRINT#1,"Espere. Si el casete no":PRESET(56,176):PRINT#1,"tiene remoto, pulse PLAY":CLOSE',
50:'CLEAR150,&HDDFF:BLOAD"TEXTOS",R:BLOAD"MSXGRP",&H2000:DEFUSR=&HDED8:DEFUSR2=&HDE00',
160:'CLOSE:SO=0:SB=0:SS=0:EC=0:P=0:OPEN"GRP:"FOROUTPUTAS#1:PRESET(0,0):PRINT#1,"Creando ";:COLOR8:{U:●}',
210:None, 230:None, 310:None,   # sólo cambia "{85}" -> USR2 (automático)
370:'CLS:PRESET(0,0):{U:%s}:FORI=1TO16:PRESET(0,I*8):{U:♥}:PRESET(248,I*8):{U:♥}:NEXT:PRESET(0,136):{U:%s}:DATA100,150,10,32,5,70,120,10,32,7,10,50,5,32,9,100,200,10,32,11,30,50,5,32,13,1,5,1,32,15'%('♥'*32,'♥'*32),
1710:'P=6:GOSUB 4260:GOSUB3680:GOSUB3630:GOSUB3720:{U:¡Hola!♥}:GOSUB3680:{U: Te esperaba}:GOSUB3630:GOSUB3680:GOSUB4220:GOSUB3720:{U:¡Un travelo! Jo, jo...}:GOSUB2680:GOSUB3680:GOSUB3720:{U:¡¡Socorroooo!!}:GOSUB2680:GOSUB3680',
1822:'PRESET(8,40):PRINT#1,M(0);"piso";:PRESET(0,56):COLOR7:PRINT#1,STRING$(8,"-")',
1860:'IFSO<>0THEN3390ELSETM=TM+.2!:KC=0:HL=0:HC=0:IFK<4THENQ=USR2({N:Atrás}+K-1):GOSUB3610:GOSUB2960',
2670:'PRINT#1,W(29);:GOSUB3680:I=INT(RND(1)*201+100):GOSUB3720:{U:Págame}:PRINT#1,I*100;:{U:yenes.}:M(6)=M(6)-I:GOSUB3680:GOTO2520',
3403:'CLS:PUTSPRITE0,(0,208):PRESET(0,40):I=EC',
3405:'REM',
3430:'COLOR9:Q=USR2(1000+{N:%s}+I-1):PRESET(56,72):COLOR15:{U:Pulsa la tecla CR}'%FINES[0],
3437:'IFINKEY$=""THEN3437 ELSECLS:PRESET(48,16):{U:** BALANCE DEL DÍA **}:PRESET(16,32):COLOR7:PRINT#1,USING" Cupo de hoy ...... ####  uds";IN:PRESET(16,48)',
3440:'PRINT#1,USING" Vendidas ......... ####  uds";IN-M(7):PRESET(16,64):PRINT#1,USING" Dinero inicial . ######, yen";IM*100:PRESET(16,80):PRINT#1,USING" Dinero final ... ######, yen";M(6)*100:YN=(M(6)-IM)*100/IN:COLOR9:PRESET(16,96):PRINT#1,USING" PUNTOS TOTALES ... #####";YN',
3450:'I=-(YN>=1000)-2*(YN>=800ANDYN<1000)-3*(YN>=600ANDYN<800)-4*(YN>=400ANDYN<600)-5*(YN>=200ANDYN<400)-6*(200>YN):RESTORE3490:FORJ=1TOI:READP:NEXT:COLORP:PRESET(0,112):Q=USR2({N:%s}+I-1)'%VEREDICTO[0],
3490:'CLS:PRESET(80,80):{U:ADIÓS}:GOSUB3680:GOSUB3680:NEW:END:DATA9',
3500:'DATA9,15,15,9,8',
3550:'DEL', 3555:'DEL',      # código muerto (nadie salta a 3550)
}
# mensajes que deben ir seguidos (se usan con +K-1 / +I-1)
for grupo in (ORDENES,FINES,VEREDICTO):
    base=len(MSG)
    for t in grupo: MSG.append(t)
L=tokeniza.lee_listado('extraido/DANCHI.txt')

def resuelve(t):
    t=re.sub(r'\{U:([^}]*)\}',lambda m:U(m.group(1)),t)
    t=re.sub(r'\{N:([^}]*)\}',lambda m:str(MSG.index(m.group(1))),t)
    return t
def auto(t):
    # PRINT#1,"jp"[;]  -> Q=USR2(n)
    def rep(m):
        jp=m.group(1)
        if jp=='{81}': return U('♥')
        if jp=='{84}': return U('○')
        if jp=='{85}': return U('●')
        if jp not in T: return m.group(0)
        return U(T[jp])
    t=re.sub(r'PRINT#1,"([^"]*)";?(?=:|$|ELSE)',rep,t)
    t=re.sub(r'PRINT#1,"([^"]*)$',lambda m: rep(m),t)
    # PRINT#1,W(expr)[;]  -> Q=USR2(expr)
    t=re.sub(r'PRINT#1,W\(([^()]*(?:\([^()]*\)[^()]*)*)\);?',lambda m:'Q=USR2(%s)'%m.group(1),t)
    # PRINT#1,STR$(EN);"゜";
    t=t.replace('PRINT#1,STR$(EN);"゜";','PRINT#1,STR$(EN);:'+U('º'))
    t=t.replace('"カイ >"','"piso>"')
    t=t.replace('PRINT#1,STRING$(15,"{81}")',U('♥'*15))
    return t
import copy
MSG0=list(MSG)
def construye():
    global MSG
    MSG=list(MSG0)
    o=[]
    for ln,t in L:
        if ln in MANO and MANO[ln]=='DEL': continue
        if ln in MANO and MANO[ln]: t=MANO[ln]
        o.append((ln,resuelve(auto(t))))
    return o
NG=len(glifos.ORDEN); CAP=(0x2000-0x1BA0)+(0x4000-0x3B80-NG*8)
while True:
    o=construye()
    tam=sum(len(glifos.codifica(m))+1 for m in MSG)
    if tam<=CAP: break
    cand=[m for m in MSG[45+len(ORDENES)+len(FINES)+len(VEREDICTO):] if all(32<=ord(c)<127 for c in m) and m not in INLINE]
    cand.sort(key=len,reverse=True)
    INLINE.add(cand[0])
print('en línea:',sorted(INLINE))
out=[]
for ln,t in o:
    if re.search(r'[ァ-ヿ゛゜ー]|\{8[0-9A-F]\}',t): print('QUEDA JAPONÉS en',ln,t[:120])
    for s in re.findall(r'"([^"]*)"',t):
        if any(ord(c)>126 for c in s): print('NO ASCII en línea',ln,repr(s))
    out.append((ln,t))
open('traduccion/DANCHI_ES.txt','w',encoding='utf-8').write(''.join(f'{ln} {t}\n' for ln,t in out))
prog=tokeniza.tokeniza(out)
# ---- textos y glifos para la VRAM ----
blob=b''.join(glifos.codifica(m)+b'\0' for m in MSG)
gl=glifos.tabla(); NG=len(glifos.ORDEN)
CAP1=0x2000-0x1BA0; CAP2=0x4000-0x3B80-NG*8
print('mensajes',len(MSG),'bytes',len(blob),'capacidad',CAP1+CAP2)
assert len(blob)<=CAP1+CAP2
d1=blob[:CAP1]; d2=gl+blob[CAP1:]
def dbs(b):
    return '\n'.join('        db '+','.join('0%02Xh'%x for x in b[i:i+16]) for i in range(0,len(b),16))
A='traduccion/asm/'
open(A+'textos_datos.asm','w').write(f'NGLIF   equ {NG}\nLEN1    equ {len(d1)}\nLEN2    equ {len(d2)}\n')
open(A+'textos_blob.asm','w').write('DATOS1:\n'+dbs(d1)+'\nDATOS2:\n'+dbs(d2)+'\n')
r=subprocess.run(['pasmo','textos.asm','TEXTOS.bin','textos.sym'],capture_output=True,text=True,cwd=A)
if r.returncode: print(r.stdout,r.stderr); sys.exit(1)
tb=open(A+'TEXTOS.bin','rb').read()
sym=dict((l.split()[0],int(l.split()[2].rstrip('H'),16)) for l in open(A+'textos.sym') if 'EQU' in l)
print('residente hasta %04X (límite DED0), INSTALA %04X, fin %04X'%(sym['INSTALA'],sym['INSTALA'],sym['FINAL']))
assert sym['INSTALA']<=0xDED0 and sym['FINAL']<=0xF380
# ---- cinta ----
orig=cas.bloques(open('original/orig.cas','rb').read())
dfile=bytearray(b''.join(orig[10:25]))
# fichero D: W(0..44) vacíos (los textos están en la VRAM)
partes=bytes(dfile).split(b'\r\n')
nuevoD=b'\r\n'.join([b'']*45+partes[45:])
nuevoD=nuevoD+b'\x1a'*((-len(nuevoD))%256)
Dbl=[nuevoD[i:i+256] for i in range(0,len(nuevoD),256)]
hdrT=b'\xd0'*10+b'TEXTOS'
bl=[orig[0],prog+b'\0'*7,hdrT,tb]+orig[2:9]+[orig[9]]+Dbl
open('traduccion/DanchiTsuma_ES.cas','wb').write(cas.monta(bl))
print('programa',len(prog),'bytes (original 21012); cinta escrita')
