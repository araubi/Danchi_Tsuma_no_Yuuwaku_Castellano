#!/usr/bin/env python3
"""Saca de TU cinta original los ficheros que usan las herramientas (araubi con Claude, 2026; MIT).
Uso: python3 tools/extrae.py orig.cas out/extraido
Escribe DANCHI.txt (listado BASIC detokenizado), DANCHI.bas (bloque tokenizado), MSXGRP.bin
(bloque BLOAD con su cabecera de 6 bytes), SPRITE.asc y D.asc (ficheros ASCII de la cinta)."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import cas, msxbasic
def extrae(orig, dst):
    os.makedirs(dst, exist_ok=True)
    b = cas.bloques(open(orig, 'rb').read())
    prog = b[1]
    open(os.path.join(dst, 'DANCHI.bas'), 'wb').write(prog)
    open(os.path.join(dst, 'DANCHI.txt'), 'w', encoding='utf-8').write(
        ''.join('%d %s\n' % (ln, txt) for ln, p, raw, txt, nxt in msxbasic.listar(prog)))
    open(os.path.join(dst, 'MSXGRP.bin'), 'wb').write(b[3])
    def ascii_(bl):
        d = b''.join(bl); k = d.find(b'\x1a')
        return d if k < 0 else d[:k]
    open(os.path.join(dst, 'SPRITE.asc'), 'wb').write(ascii_(b[5:9]))
    open(os.path.join(dst, 'D.asc'), 'wb').write(ascii_(b[10:25]))
if __name__ == '__main__':
    extrae(sys.argv[1], sys.argv[2]); print('Extraído en', sys.argv[2])
