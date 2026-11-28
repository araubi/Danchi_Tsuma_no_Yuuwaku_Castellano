# Genera docs/DanchiTsuma_solucion.pdf desde docs/SOLUCION.md (pandoc + Chromium de Playwright para Node).
# araubi con Claude, 2026; MIT
import subprocess,os,sys
D=os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),'docs')
CSS='''
@page{size:A4;margin:16mm 15mm}
body{font-family:"DejaVu Sans",sans-serif;font-size:10pt;line-height:1.4;color:#222}
h1{font-size:19pt;color:#8a1a4a;border-bottom:2px solid #8a1a4a;padding-bottom:4px}
h2{font-size:14pt;color:#8a1a4a;margin-top:18px;break-after:avoid}
h3{font-size:11.5pt;color:#444;break-after:avoid}
table{border-collapse:collapse;margin:6px 0;font-size:9pt;break-inside:avoid}
th,td{border:1px solid #bbb;padding:3px 6px;vertical-align:top}
th{background:#f3e3ea}
code,pre{font-family:"DejaVu Sans Mono",monospace;font-size:9pt}
pre{background:#f6f6f6;padding:6px;border-radius:4px;break-inside:avoid}
img{display:block;margin:6px auto;}
p img{display:inline-block;margin:4px 1%;vertical-align:top;}
img{image-rendering:pixelated;border:1px solid #999}
figure{margin:6px 0;break-inside:avoid;text-align:center}
figcaption{font-size:8.5pt;color:#555}
blockquote{border-left:3px solid #8a1a4a;margin:6px 0;padding:2px 10px;color:#444}
.galeria{display:flex;flex-wrap:wrap;gap:6px;justify-content:center}
.galeria figure{width:48%}
'''
open(D+'/_estilo.css','w').write(CSS)
subprocess.run(['pandoc',D+'/SOLUCION.md','-s','-o',D+'/_SOLUCION.html','--css','_estilo.css','--metadata','lang=es','-f','markdown+implicit_figures'],check=True,cwd=D)
js=r"""
const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage();
await p.goto('file://%s/_SOLUCION.html');await p.waitForLoadState('networkidle');
await p.pdf({path:'%s/DanchiTsuma_solucion.pdf',format:'A4',printBackground:true,displayHeaderFooter:true,
headerTemplate:'<span></span>',footerTemplate:'<div style="font-size:8px;width:100%%;text-align:center;color:#888">Danchi Tsuma no Yuuwaku · guía · <span class="pageNumber"></span>/<span class="totalPages"></span></div>',
margin:{top:'14mm',bottom:'16mm',left:'14mm',right:'14mm'}});await b.close();})();
"""%(D,D)
import tempfile
jf=os.path.join(tempfile.mkdtemp(),'pdf.js'); open(jf,'w').write(js)
subprocess.run(['node',jf],check=True)
for f in ('_SOLUCION.html','_estilo.css'): os.remove(os.path.join(D,f))
print('PDF escrito en docs/DanchiTsuma_solucion.pdf')
