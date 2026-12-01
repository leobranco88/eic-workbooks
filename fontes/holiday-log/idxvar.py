import sys, subprocess
import teens56 as t
import helpers
from helpers import *
V = {
'A': """
.ir::after { content: ''; flex: none; width: 5.6mm; height: 5.6mm; border: .6pt dashed #000; border-radius: 50%; margin-left: 1mm }
.inside::after { content: 'stamp here!'; float: right; font-family: 'Caveat', cursive; font-weight: 700; font-size: 12pt; transform: rotate(-3deg); margin-right: 1mm; margin-top: -1mm }
""",
'B': """
.ir { border: .7pt solid #000; border-radius: 1.2mm 4mm 4mm 1.2mm; margin: 0 0 1.05mm; padding: .6mm 2mm .6mm .9mm; border-bottom: .7pt solid #000 }
.ir .n { border-radius: 50%; min-width: 5mm; height: 5mm; line-height: 5mm; text-align: center }
""",
'C': """
.ir { border-bottom: 0 !important; position: relative }
.ir .n { position: relative; border-radius: 50%; min-width: 5mm; height: 5mm; line-height: 5mm; text-align: center }
.ir:not(:last-of-type) .n::after { content: ''; position: absolute; left: 50%; top: 100%; height: 4.4mm; border-left: .9pt dotted #000; transform: translateX(-50%) }
.inside::after { content: 'follow the trail!'; float: right; font-family: 'Caveat', cursive; font-weight: 700; font-size: 12pt; transform: rotate(-3deg); margin-top: -1mm }
""",
}
for k, css in V.items():
    out = f'/tmp/idx-{k}.pdf'
    assemble([t.b1(), t.b2()], [t.b3(), t.b4()], [t.b5(), t.b6()], [t.b7()], [t.b8()],
             cover("SUMMER 2026–27 · TEENS 5–6"), out, f'/tmp/idx-{k}.html', t.EXTRA + css)
    subprocess.run(['pdftoppm','-r','110','-f','2','-l','2','-png',out,f'/tmp/idx-{k}'],check=True)
from PIL import Image
ims=[]
for k in V:
    i=Image.open(f'/tmp/idx-{k}-2.png'); w,h=i.size
    ims.append(i.crop((int(w*2/3),int(h*.52),w-40,h)))
W=sum(i.width for i in ims)+40; H=ims[0].height
o=Image.new('RGB',(W,H),'white'); x=0
for i in ims: o.paste(i,(x,0)); x+=i.width+20
o.save('/home/claude/holiday/idx-options.png'); print(o.size)
