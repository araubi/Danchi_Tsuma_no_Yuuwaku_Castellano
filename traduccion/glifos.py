# Glifos propios (códigos 80h-92h) de Danchi Tsuma no Yuuwaku en castellano.
# Letras con tilde, ñ, ¿, ¡, º, ü y los símbolos ♥ ○ ● del original, dibujados en 8x8
# al estilo de la fuente del MSX. araubi con Claude, 2026. CC BY-NC-SA 4.0.
ORDEN=['á','♥','é','í','○','●','ó','ú','ñ','Ñ','¿','¡','Á','É','Í','Ó','Ú','º','ü']
GLIFO={
  'á': bytes.fromhex('1020700878887800'),
  '♥': bytes.fromhex('6cfefefe7c381000'),
  'é': bytes.fromhex('10207088f8807000'),
  'í': bytes.fromhex('1020006020207000'),
  '○': bytes.fromhex('0078848484847800'),
  '●': bytes.fromhex('0078fcfcfcfc7800'),
  'ó': bytes.fromhex('2040006090906000'),
  'ú': bytes.fromhex('2040009090906800'),
  'ñ': bytes.fromhex('50a000a0d0909000'),
  'Ñ': bytes.fromhex('285000c8a8988800'),
  '¿': bytes.fromhex('2000204080887000'),
  '¡': bytes.fromhex('2000002020202000'),
  'Á': bytes.fromhex('10205088f8888800'),
  'É': bytes.fromhex('1020f880f080f800'),
  'Í': bytes.fromhex('1020702020207000'),
  'Ó': bytes.fromhex('1020708888887000'),
  'Ú': bytes.fromhex('1020888888887000'),
  'º': bytes.fromhex('6090600000000000'),
  'ü': bytes.fromhex('9000009090906800'),
}
CODIGO={c:0x80+i for i,c in enumerate(ORDEN)}
def tabla(): return b''.join(GLIFO[c] for c in ORDEN)
def codifica(s):
    out=bytearray()
    for ch in s:
        if ch in CODIGO: out.append(CODIGO[ch])
        elif ch=='\n': out.append(10)
        elif 32<=ord(ch)<127: out.append(ord(ch))
        else: raise ValueError('carácter sin glifo: %r en %r'%(ch,s))
    return bytes(out)
