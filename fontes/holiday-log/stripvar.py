import subprocess, sys
import teens56 as t
from helpers import *
order=['sun','palm','flops','shades','icecream','camera','suitcase','boat','coconut','star','shell','castle']
items=''.join(f'<img src="doodles/{n}.png">' for n in order)
strip=f'<div class="strip">{items}</div>'
CSS = """
.band { display: none }
.panel.cvp { padding-right: 13.5mm }
.strip { position: absolute; top: -1mm; right: -9.5mm; width: 8mm; height: 195mm; display: flex; flex-direction: column; align-items: center; justify-content: space-between }
.strip::before { content: ''; position: absolute; left: 50%; top: 0; bottom: 0; border-left: .9pt dotted #000; transform: translateX(-50%) }
.strip img { position: relative; background: #fff; padding: 1.2mm 0.6mm; max-width: 8mm; max-height: 10mm; width: auto; height: auto; display: block; box-sizing: content-box }
"""
cv = cover("SUMMER 2026–27 · TEENS 5–6").replace('<div class="band"></div>', strip)
out='/tmp/strip.pdf'
assemble([t.b1(), t.b2()], [t.b3(), t.b4()], [t.b5(), t.b6()], [t.b7()], [t.b8()], cv, out, '/tmp/strip.html', t.EXTRA + CSS)
subprocess.run(['pdftoppm','-r','110','-f','2','-l','2','-png',out,'/tmp/strip'],check=True)
from PIL import Image
i=Image.open('/tmp/strip-2.png'); w,h=i.size; i.crop((int(w*2/3),0,w,h)).save('strip-preview.png')
