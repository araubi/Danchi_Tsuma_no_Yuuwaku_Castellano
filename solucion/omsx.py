# Control de openMSX por -control stdio y capturas leídas de la VRAM (araubi con Claude, 2026; MIT)
import subprocess,re,time,html,os
class OM:
    def __init__(s,machine='Sony_HB-20P',extra=()):
        env=dict(os.environ)
        s.p=subprocess.Popen(['xvfb-run','-a','openmsx','-machine',machine,'-control','stdio',*extra],stdin=subprocess.PIPE,stdout=subprocess.PIPE,stderr=subprocess.DEVNULL,text=True,bufsize=1)
        s.p.stdin.write('<openmsx-control>\n'); s.buf=''
        s.cmd('set renderer SDL'); s.cmd('set throttle off'); s.cmd('set power on'); s.cmd('set pause on')
    def cmd(s,c):
        s.p.stdin.write('<command>%s</command>\n'%html.escape(c)); s.p.stdin.flush()
        while True:
            l=s.p.stdout.readline()
            if not l: raise EOFError
            s.buf+=l
            m=re.search(r'<reply result="(ok|nok)">(.*?)</reply>',s.buf,re.S)
            if m:
                s.buf=s.buf[m.end():]
                r=html.unescape(m.group(2))
                if m.group(1)=='nok': raise RuntimeError(c+' -> '+r)
                return r
    def run(s,secs):
        # avanza tiempo emulado
        s.cmd('set pause on')
        s.cmd('after time %f {set pause on}'%secs)
        s.cmd('set pause off')
        while s.cmd('set pause')!='true': time.sleep(0.01)
    def peek(s,a): return int(s.cmd('peek %d'%a))
    def shot(s,f): s.cmd('screenshot -raw %s'%f)
    def quit(s):
        try: s.cmd('exit')
        except Exception: pass

MAT={}
for r,s in enumerate(["01234567","89-=\\[];","'`,./\x00AB","CDEFGHIJ","KLMNOPQR","STUVWXYZ"]):
    for b,c in enumerate(s):
        if c!='\x00': MAT[c]=(r,1<<b)
ESP={'SHIFT':(6,1),'CTRL':(6,2),'GRAPH':(6,4),'CAPS':(6,8),'CODE':(6,16),'ESC':(7,4),'BS':(7,32),'RET':(7,128),
     'SPC':(8,1),'LEFT':(8,16),'UP':(8,32),'DOWN':(8,64),'RIGHT':(8,128),' ':(8,1)}
SHIFTED={'$':'4','*':'8','!':'1','#':'3'}
def tecla(o,k,t=0.12,pausa=0.25):
    sh=False
    if k in SHIFTED: k=SHIFTED[k]; sh=True
    r,b=ESP[k] if k in ESP else MAT[k.upper()]
    if sh: o.cmd('keymatrixdown 6 1')
    o.cmd('keymatrixdown %d %d'%(r,b)); o.run(t); o.cmd('keymatrixup %d %d'%(r,b))
    if sh: o.cmd('keymatrixup 6 1')
    o.run(pausa)
PAL=[(0,0,0),(0,0,0),(33,200,66),(94,220,120),(84,85,237),(125,118,252),(212,82,77),(66,235,245),(252,85,84),(255,121,120),(212,193,84),(230,206,128),(33,176,59),(201,91,186),(204,204,204),(255,255,255)]
def vram(o):
    return bytes.fromhex(o.cmd('binary encode hex [debug read_block VRAM 0 16384]'))
def pantalla(o,f,escala=2):
    from PIL import Image
    v=vram(o); img=Image.new('RGB',(256,192))
    px=img.load()
    for row in range(24):
        for col in range(32):
            n=v[0x1800+row*32+col]; bank=(row//8)*0x800
            for l in range(8):
                p=v[bank+n*8+l]; c=v[0x2000+bank+n*8+l]
                fg=PAL[c>>4]; bg=PAL[c&15]
                for b in range(8):
                    px[col*8+b,row*8+l]=fg if p&(0x80>>b) else bg
    r1=int(o.cmd('vdpreg 1')); grande=bool(r1&2); doble=bool(r1&1)
    sat=int(o.cmd('vdpreg 5'))*128; spt=(int(o.cmd('vdpreg 6'))&7)*2048
    for i in range(31,-1,-1):
        y,x,pt,cl=v[sat+i*4:sat+i*4+4]
        if y==208:
            continue
    lista=[]
    for i in range(32):
        y,x,pt,cl=v[sat+i*4:sat+i*4+4]
        if y==208: break
        lista.append((y,x,pt,cl))
    for y,x,pt,cl in reversed(lista):
        if cl&15==0: continue
        if cl&0x80: x-=32
        y=(y+1)&255
        if y>=192 and y<=255-32: continue
        if y>192: y-=256
        n=16 if grande else 8
        if grande: pt&=0xFC
        for l in range(n):
            for b in range(n):
                q=pt*8+(l%8)+(16 if b>=8 else 0)+(8 if l>=8 else 0) if grande else pt*8+l
                p=v[spt+q]
                if p&(0x80>>(b%8)) and 0<=x+b<256 and 0<=y+l<192: px[x+b,y+l]=PAL[cl&15]
    img.resize((256*escala,192*escala),Image.NEAREST).save(f)
