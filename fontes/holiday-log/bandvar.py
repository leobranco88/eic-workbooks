import subprocess
import teens56 as t
from helpers import *
S = 0.25
def wrap(inner, h=201):
    return f'<svg width="4.2mm" height="{h}mm" viewBox="0 0 4.2 {h}" style="overflow:visible">{inner}</svg>'
def A():
    lines = ''.join(f'<line x1="0" y1="{y:.2f}" x2="4.2" y2="{y+2.4:.2f}"/>' for y in [i*1.8-2.4 for i in range(0, 118)])
    return wrap(f'<clipPath id="c"><rect x=".3" y=".3" width="3.6" height="200.4" rx="1.8"/></clipPath>'
                f'<g clip-path="url(#c)" stroke="#000" stroke-width="{S}">{lines}</g>'
                f'<rect x=".3" y=".3" width="3.6" height="200.4" rx="1.8" fill="none" stroke="#000" stroke-width="{S*1.2}"/>')
def B():
    return wrap(f'<path d="M.3,0 V172 L2.1,166 L3.9,172 V0" fill="none" stroke="#000" stroke-width="{S*1.2}"/>'
                f'<line x1="2.1" y1="1" x2="2.1" y2="163" stroke="#000" stroke-width="{S}" stroke-dasharray="1 .9"/>')
def C():
    n = 47
    return wrap(''.join(f'<circle cx="2.1" cy="{2.1+i*4.25:.2f}" r="1.75" fill="none" stroke="#000" stroke-width="{S*1.2}"/>' for i in range(n)))
CSS = ".band { display: none } .band2 { position: absolute; top: -3.5mm; right: -7.3mm; width: 4.2mm; height: 201mm }"
for k, f in (('A', A), ('B', B), ('C', C)):
    cv = cover("SUMMER 2026–27 · TEENS 5–6").replace('<div class="band"></div>', f'<div class="band2">{f()}</div>')
    out = f'/tmp/band-{k}.pdf'
    assemble([t.b1(), t.b2()], [t.b3(), t.b4()], [t.b5(), t.b6()], [t.b7()], [t.b8()], cv, out, f'/tmp/band-{k}.html', t.EXTRA + CSS)
    subprocess.run(['pdftoppm','-r','110','-f','2','-l','2','-png',out,f'/tmp/band-{k}'],check=True)
from PIL import Image
ims=[]
for k in 'ABC':
    i=Image.open(f'/tmp/band-{k}-2.png'); w,h=i.size
    ims.append(i.crop((int(w*2/3),0,w,h)))
o=Image.new('RGB',(sum(i.width for i in ims)+40,ims[0].height),'white'); x=0
for i in ims: o.paste(i,(x,0)); x+=i.width+20
o.save('band-options.png'); print(o.size)
