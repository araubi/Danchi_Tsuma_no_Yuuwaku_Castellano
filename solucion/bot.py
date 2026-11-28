# Partida automática de Danchi Tsuma (ES) en openMSX SOLO con teclas; lee la memoria para decidir
# (nunca escribe en ella). Es la partida de ejemplo de la guía. araubi con Claude, 2026; MIT.
# Uso: python3 solucion/bot.py [DanchiTsuma_ES.cas] [máquina openMSX]   (registro y capturas en out/partida/)
# Necesita openMSX con -control stdio, xvfb-run y Pillow. Con la misma máquina la partida es reproducible.
import sys,os,time,struct,random
_D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,_D)
OUT=os.path.join(os.path.dirname(_D),'out','partida'); os.makedirs(OUT,exist_ok=True)
from omsx import OM,tecla,pantalla
CAS=os.path.abspath(sys.argv[1] if len(sys.argv)>1 else 'DanchiTsuma_ES.cas')
MAQ=sys.argv[2] if len(sys.argv)>2 else 'JPX'
o=OM(MAQ,('-cassetteplayer',CAS))
LOG=open(os.path.join(OUT,'partida.log'),'w')
def log(*a):
    print(*a,file=LOG,flush=True)
def mem(a,n): return bytes.fromhex(o.cmd('binary encode hex [debug read_block memory %d %d]'%(a,n)))
def w16(a): return int(o.cmd('peek16 %d'%a))
def cur(): return w16(0xF41C)
def bcd(v):
    e=v[0]
    if e==0: return 0.0
    s=-1 if e&0x80 else 1; e=(e&0x7f)-0x40
    return s*float('0.'+''.join('%02X'%x for x in v[1:]))*10**e
def vars_():
    vt=w16(0xF6C2); at=w16(0xF6C4); st=w16(0xF6C6)
    m=mem(vt,st-vt); d={}; i=0; n=at-vt
    while i<n:
        t=m[i]; nm=m[i+1:i+3].rstrip(b'\0').decode('latin1'); v=m[i+3:i+3+t]
        if t==2: d[nm]=struct.unpack('<h',v)[0]
        elif t in (4,8): d[nm]=bcd(v)
        i+=3+t
    while i<len(m):
        t=m[i]; nm=m[i+1:i+3].rstrip(b'\0').decode('latin1'); ln=struct.unpack('<H',m[i+3:i+5])[0]
        body=m[i+5:i+5+ln]; nd=body[0]; dims=[struct.unpack('<H',body[1+2*k:3+2*k])[0] for k in range(nd)]
        data=body[1+2*nd:]
        if t==2: d['A_'+nm]=(dims[::-1] if False else dims,[struct.unpack('<h',data[2*k:2*k+2])[0] for k in range(len(data)//2)])
        i+=5+ln
    return d
def arr(d,nm,*idx):
    dims,data=d['A_'+nm]
    # MSX: primer índice varía más rápido; dims en orden de declaración inverso o directo -> todos los nuestros cuadran
    sz=[x for x in dims]
    # dims guardadas al revés (último índice primero)
    sz=sz[::-1]
    off=0;mul=1
    for k,i in enumerate(idx):
        off+=i*mul; mul*=sz[k]
    return data[off]
def dirvar(nombre):
    vt=w16(0xF6C2); at=w16(0xF6C4); m=mem(vt,at-vt); i=0; n=(nombre+'\0')[:2].encode('latin1')
    while i<len(m):
        t=m[i]
        if m[i+1:i+3]==n: return vt+i+3
        i+=3+t
def espera(lineas,maxs=600):
    for i in range(maxs):
        if cur() in lineas:
            o.run(0.2)
            if cur() in lineas: return cur()
        o.run(0.5)
    raise RuntimeError('no llega a %s (está en %d)'%(lineas,cur()))
n_shot=[0]
def foto(nombre):
    pantalla(o,os.path.join(OUT,'%03d_%s.png')%(n_shot[0],nombre),escala=1); n_shot[0]+=1
def foto(nombre,espera=0.8):
    o.run(espera); pantalla(o,os.path.join(OUT,'%03d_%s.png')%(n_shot[0],nombre),escala=2); n_shot[0]+=1
def arranca():
    o.run(3); o.cmd('type "cload\\r"')
    for i in range(400):
        o.run(2)
        if cur()!=65535 or 'Ok' in '': pass
        if w16(0xF6C2)>0x8100 and cur()==65535 and i>20: break
    o.cmd('type "run\\r"')
    espera([490],900)          # intro "Pulsa la tecla CR."
    foto('intro'); tecla(o,'RET')
    espera([480],300)
    # ruleta: para cada valor, pulsar ESPACIO cuando XX esté cerca del objetivo
    objetivos=[150,120,50,100,50,1]   # vigor, mente, ahorros(x1000), cupo, ardor, matones
    for k,obj in enumerate(objetivos):
        espera([480],100)
        d=vars_(); ev=d['EV']; sv=d['SV']; me=d['ME']; dirXX=dirvar('XX')
        obj2=max(sv,min(ev-me,obj))-me if k<5 else ev-me
        prev=None
        for i in range(3000):
            xx=int(o.cmd('peek16 %d'%dirXX))
            if xx==obj2 and prev!=xx: break
            prev=xx
            o.run(0.004)
        tecla(o,' ',t=0.1,pausa=0.8)
        if vars_()['SV']==sv and k<5:
            log('reintento',k); tecla(o,' ',t=0.1,pausa=0.8)

    o.run(1); foto('ruleta'); d=vars_(); log('ruleta',d['A_M'][1][4:9],'DF',d.get('DF'))
def info():
    d=vars_(); M=d['A_M'][1]
    return d,M

# ---------------- juego ----------------
TECLA={'atras':'DOWN','izq':'LEFT','der':'RIGHT','avanza':'UP'}
def orden(k,pausa=0.3):
    tecla(o,k,t=0.08,pausa=pausa)
PROMPT=[1835,5110,2570,2610,3110,3120,3000,3002,3005,3010,3030,3040,3435,3437,3455,2100,2120,5200,5210]
def estado():
    d=vars_(); M=d['A_M'][1]; return d,M
def espera_prompt(maxs=900):
    for i in range(maxs):
        c=cur()
        if c in PROMPT:
            o.run(0.15)
            if cur()==c or cur() in PROMPT: return cur()
        o.run(0.3)
    raise RuntimeError('sin prompt, línea %d'%cur())
def numero(n):
    for ch in str(n): orden(ch,0.2)
    orden('RET',0.3)
def DN(M):
    I,J=M[2],M[3]
    if I==1: return 1 if J==2 else 7
    if I==3: return 2 if J==2 else 6
    return {2:3,3:4,0:5}.get(J)
def plan(tr0,J):
    """¿Pulsar ahora? Busca k pulsaciones seguidas desde ya o tras esperar, y el clímax en el pico."""
    best=None; mejor_w0=None
    for w in range(0,J):            # pasos de espera antes de empezar
        for k in range(0,J-w):
            tr=tr0; ok=True
            for j in range(J):
                if w<=j<w+k: tr*=1.14
                if tr>=46.4: ok=False; break
                tr+=0.2
            if not ok or tr*1.14<47: continue
            sc=abs(int(tr*1.14*0.81)-43)
            if w==0 and k>0 and (mejor_w0 is None or sc<mejor_w0): mejor_w0=sc
            if best is None or sc<best[0] or (sc==best[0] and w<best[1]): best=(sc,w,k)
    if best is None: return tr0*1.14+0.2*J<47
    if best[1]==0: return best[2]>0
    return mejor_w0 is not None and mejor_w0<=2
def curva():
    """Curva de placer en lazo cerrado: pulsar CR (x1,14) mientras no nos pasemos de ~46,6
    antes del pico; en el pico (XX=440+EN) pulsar una vez más para el clímax."""
    d,M=estado(); en=int(d['EN']); target=440+en
    if target%2: target-=1
    log('curva EN',en,'pico XX',target)
    tr_obj=46.57
    pulsos=[]; ultimo=None
    for it in range(40000):
        d=vars_(); xx=d['XX']
        if xx<384 or xx>=496:
            log('  fin de bucle en línea',cur(),'XX',xx); break
        d=vars_(); xx=d['XX']; kc=d['KC']; tr=d['TR']
        if kc==1: break
        if xx==ultimo: o.run(0.004); continue
        ultimo=xx
        quedan=(target-xx)//2          # pasos que faltan hasta el pico
        if xx>=target: pulsar = tr*1.14>=47
        else: pulsar = plan(tr,quedan)
        if pulsar:
            o.cmd('keymatrixdown 7 128')
            for q in range(300):
                o.run(0.003)
                if cur() in (3005,3130,5000,5010,3620,3650): break
                d2=vars_()
                if d2['XX']!=xx or d2['KC']==1: log('  pulsación perdida en',xx); break
            o.cmd('keymatrixup 7 128')
            o.run(0.04)
            pulsos.append((xx,round(tr,2)))
    d=vars_()
    log('  pulsos',pulsos)
    log('  clímax YN',d.get('YN'),'HC',round(d.get('HC',0),2),'(pico',target,')')
    foto('curva_fin',0.3)
    visto=False
    for i in range(400):
        c=cur()
        if c==3080: visto=True
        if visto and c==3690: break
        o.run(0.05)
    foto('curva_nota',0.3)

# ---------------- bucle de partida ----------------
def pulsa(k,maxs=1.5):
    """Pulsa una tecla en un aviso y espera a que el programa la recoja."""
    c0=cur()
    r,b=__import__('omsx').ESP[k] if k in __import__('omsx').ESP else __import__('omsx').MAT[k.upper()]
    o.cmd('keymatrixdown %d %d'%(r,b))
    t=0; salio=False
    while t<maxs:
        o.run(0.01); t+=0.01
        if cur()!=c0: salio=True; break
    o.run(0.05); o.cmd('keymatrixup %d %d'%(r,b)); o.run(0.1)
    if not salio: log('  ¡ojo! la tecla',k,'no se recogió en',c0)
def accion(k,nota=''):
    espera_prompt()
    pulsa(k)
    p=espera_prompt()
    if p in (3435,3437,3455): log(k,nota,'-> FIN DE PARTIDA'); raise StopIteration
    d,M=estado()
    log('%-6s %-14s -> lín %4d  piso %d x%2d y%d dir%d  vigor %3d mente %3d yen %5d cupo %3d ardor %3d  hora %s SB %s DP %s'%(
        k,nota,p,M[0],M[1],M[2],M[3],M[4],M[5],M[6],M[7],M[8],hora(d),d.get('SB'),d['A_DP'][1][M[0]]))
    return p,d,M
def hora(d):
    tm=d['TM']; return '%d:%02d'%(int(tm)//60,int(tm)%60)
def gira(dobj):
    d,M=estado(); df=(dobj-M[3])%4
    if df==1: accion('RIGHT','derecha')
    elif df==3: accion('LEFT','izquierda')
    elif df==2: accion('DOWN','atrás')
def maton():
    """Si el matón corta el paso, ponerse de cara y pegarle hasta tumbarlo."""
    for vuelta in range(30):
        d,M=estado()
        if d.get('SB')!=1 or d.get('SO',0)!=0: return
        dp=d['A_DP'][1][M[0]]
        if dp==5: return
        gira(3 if M[2]==2*dp-1 else 1)
        if vuelta==0: foto('maton_p%d'%M[0])
        accion('7','pegar')
    log('  matón sin tumbar')
def avanza_a(y):
    for i in range(6):
        maton()
        d,M=estado()
        if M[2]==y: return
        gira(3 if y>M[2] else 1)
        maton(); d,M=estado()
        gira(3 if y>M[2] else 1)
        accion('UP','avanza')
stats={'ventas':0,'rechazos':0,'curvas':[],'puertas':0,'vacias':0}
def prompt_numero(n):
    for ch in str(n): pulsa(ch,0.6)
    pulsa('RET')
    return espera_prompt()
def en_cuarto(usar_sexo=False):
    d,M=estado(); f=M[0]; dn=d['DN']
    foto('cuarto_%d%02d'%(f,dn))
    k='8' if usar_sexo else '5'
    espera_prompt(); pulsa(k); p=espera_prompt()
    for paso in range(30):
        d,M=estado()
        if p==1835 and d.get('SO',0)==0:
            break
        if p==5110:      # precio
            nb=d.get('NB',0)
            precio=700 if cur_regateo[0]==0 else 350
            cur_regateo[0]+=1
            log('  precio ofrecido',precio,'(la clienta aceptaba hasta',d.get('EN'),')')
            p=prompt_numero(precio)
            if cur_regateo[0]==1: foto('regateo')
            continue
        if p==2570:
            log('  invitación, ángulo',d.get('EN')); foto('invitacion')
            pulsa('RET'); p=espera_prompt(); continue
        if p==2610:
            en=d.get('EN'); v=max(0,-(-(90-en)//5)); 
            log('  ángulo',en,'-> gasto vigor',v)
            pulsa('RET'); p=espera_prompt()
            if p==5110: p=prompt_numero(v)
            if p==5110: p=prompt_numero(0)
            continue
        if p in (3435,3437,3455): return
        if p in (3000,3002,3005,3010,3030,3040,3110,3120):
            d=vars_()
            if d.get('KC')==1 or d.get('XX',0)>=496:
                p=espera_prompt(); continue
            if not guardado[0]:
                o.cmd('savestate '+os.path.join(OUT,'curva')); guardado[0]=True
            curva(); o.run(2); d2,_=estado(); 
            p=espera_prompt(); d2,M2=estado()
            stats['curvas'].append(d2.get('SO')); log('  CURVA: puntuación',d2.get('SO'))
            foto('tras_curva'); continue
        if p==1835: 
            log('  ¿sigo dentro? SO',d.get('SO')); pulsa('5'); p=espera_prompt(); continue
        log('  aviso desconocido',p); pulsa('RET'); p=espera_prompt()
    cur_regateo[0]=0
cur_regateo=[0]
guardado=[False]
def puerta(dirp,usar_sexo=False):
    """Llamar (hasta 4), saludar (hasta 4) y abrir."""
    gira(dirp); d,M=estado(); dn=d['DN']; f=M[0]
    tipo=arr(d,'L',f,dn,1)
    stats['puertas']+=1
    if tipo in (6,7,8):
        log('  puerta %d%02d: inquilino hostil (%d), me la salto'%(f,dn,tipo)); return
    if f==3 and dn==4: log('  váter'); return
    for i in range(4):
        p,d,M=accion('2','llamar')
        if d.get('HL')==1: foto('contesta_%d%02d'%(f,dn)); break
    if d.get('HL')!=1: stats['vacias']+=1; log('  nadie abre'); return
    for i in range(4):
        p,d,M=accion('3','saludar')
        if d.get('HL')==2: foto('pasa_%d%02d'%(f,dn)); break
    if d.get('HL')!=2: log('  no deja pasar'); return
    p,d,M=accion('4','abrir')
    if d.get('SO')!=1: log('  no he entrado'); return
    v0=M[6]; c0=M[7]
    en_cuarto(usar_sexo)
    d,M=estado(); log('  resultado puerta %d%02d: yen %+d  cupo %+d'%(f,dn,M[6]-v0,M[7]-c0))
    if M[7]<c0: stats['ventas']+=1
def maquina(n=2):
    """Ir a la escalera del 1º y comprar Barritas (+40 vigor)."""
    for i in range(n):
        d,M=estado(); gira(1)
        espera_prompt(); pulsa(' '); p=espera_prompt()
        if i==0: foto('maquina')
        if p in (5200,5210):
            pulsa('6'); p=espera_prompt()
            if p in (5200,5210):   # agotado: probar Pan y luego salir
                log('  barrita agotada'); pulsa('2'); p=espera_prompt()
                if p in (5200,5210): pulsa('RET'); p=espera_prompt(); pulsa('RET'); p=espera_prompt()
        d,M=estado(); log('  máquina: vigor',M[4],'yen',M[6])
def acaba():
    d,M=estado(); return d.get('EC',0)!=0 or cur() in (3435,3437,3455)
def baja_a_1():
    avanza_a(1)
    while estado()[1][0]>1:
        gira(1); accion('1','bajar')
        avanza_a(1)
def sube():
    avanza_a(1); gira(1); accion('0','subir')
if __name__=='__main__':
    arranca()
    pulsa('RET'); espera_prompt(); foto('juego')
    d,M=estado(); log('inicio M',M)
    log('L1 por planta',[[arr(d,'L',f,r,1) for r in range(1,8)] for f in range(1,8)])
    log('L3',[[arr(d,'L',f,r,3) for r in range(1,8)] for f in range(1,8)])
    log('DP',d['A_DP'][1])
    sexo_cada=3
    try:
        maquina(2)
        n=0
        for piso in range(1,8):
            log('==== piso',piso)
            if piso>1: sube()
            maton()
            for y,dirs in ((1,(2,0)),(3,(2,0)),(5,(2,0,3))):
                avanza_a(y)
                for dp in dirs:
                    if acaba(): raise StopIteration
                    d,M=estado()
                    if M[4]<60:
                        f=M[0]; yy=M[2]; baja_a_1(); maquina(2)
                        while estado()[1][0]<f: sube()
                        avanza_a(yy)
                    n+=1
                    puerta(dp, usar_sexo=(n%sexo_cada==0 and M[8]>=30))
                    maton()
    except StopIteration: pass
    except Exception as e:
        import traceback; log('EXC',traceback.format_exc())
    log('stats',stats)
    for i in range(60):
        if cur() in (3435,3437): break
        o.run(1)
    foto('final',2)
    if cur() in (3435,3437):
        pulsa('RET')
        for i in range(200):
            if cur()==3455: break
            o.run(0.1)
        foto('balance',1)
    try: d,M=estado()
    except Exception: d,M={},[]
    log('FIN EC',d.get('EC'),'M',M,'IM',d.get('IM'),'IN',d.get('IN'),'hora',hora(d))
    o.quit()
