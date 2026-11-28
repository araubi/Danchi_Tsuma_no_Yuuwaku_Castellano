#!/usr/bin/env python3
"""Monta la cinta traducida de Danchi Tsuma no Yuuwaku a partir de la cinta ORIGINAL (no incluida).
Uso: python3 build.py [orig.cas] [DanchiTsuma_ES.cas]
La cinta original debe ser la de SHA-1 038e9a56baa747530fb0c44e23838973fc6c4703.
Hace falta Python 3 y el ensamblador pasmo (comprobado con la 0.5.3).
Deja en out/ los ficheros extraídos de tu cinta y el listado traducido (DANCHI_ES.txt).
araubi con Claude, 2026. Licencia MIT."""
import sys, os, shutil, hashlib, subprocess
R = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(R, 'tools'))
import extrae
ORIG_SHA1 = '038e9a56baa747530fb0c44e23838973fc6c4703'
a = sys.argv[1:] + ['orig.cas', 'DanchiTsuma_ES.cas'][len(sys.argv[1:]):]
orig, dest = os.path.abspath(a[0]), os.path.abspath(a[1])
h = hashlib.sha1(open(orig, 'rb').read()).hexdigest()
if h != ORIG_SHA1:
    sys.exit('La cinta %s tiene SHA-1 %s y debe ser %s' % (a[0], h, ORIG_SHA1))
out = os.path.join(R, 'out')
os.makedirs(os.path.join(out, 'original'), exist_ok=True)
os.makedirs(os.path.join(out, 'traduccion', 'asm'), exist_ok=True)
shutil.copy(orig, os.path.join(out, 'original', 'orig.cas'))
shutil.copy(os.path.join(R, 'traduccion', 'asm', 'textos.asm'), os.path.join(out, 'traduccion', 'asm'))
extrae.extrae(orig, os.path.join(out, 'extraido'))
subprocess.run([sys.executable, os.path.join(R, 'traduccion', 'build.py')], cwd=out, check=True)
shutil.copy(os.path.join(out, 'traduccion', 'DanchiTsuma_ES.cas'), dest)
print('Escrito', a[1], hashlib.sha1(open(dest, 'rb').read()).hexdigest())
