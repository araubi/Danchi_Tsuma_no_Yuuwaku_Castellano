# Lee la tabla de variables simples de MSX-BASIC (volcado de VARTAB..ARYTAB)
import sys
def bcd(b):
    e=b[0]
    if e==0: return 0.0
    s=-1 if e&0x80 else 1; e=(e&0x7f)-0x40
    d=''.join('%02X'%x for x in b[1:])
    return s*float('0.'+d)*10**e
def lee(d):
    i=0;out={}
    while i<len(d):
        t=d[i]; n=(chr(d[i+1])+(chr(d[i+2]) if d[i+2] else '')); i+=3
        if t==2: out[n+'%']=int.from_bytes(d[i:i+2],'little',signed=True); i+=2
        elif t==3: out[n+'$']=(d[i],int.from_bytes(d[i+1:i+3],'little')); i+=3
        elif t==4: out[n+'!']=bcd(d[i:i+4]); i+=4
        elif t==8: out[n]=bcd(d[i:i+8]); i+=8
        else: out[n+'?%d'%t]=None; break
    return out
if __name__=='__main__':
    v=lee(open(sys.argv[1],'rb').read())
    print({k:(round(x,3) if isinstance(x,float) else x) for k,x in v.items()})
