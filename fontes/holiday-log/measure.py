import sys, io, contextlib
sys.argv=['x','/tmp/_m.pdf']
with contextlib.redirect_stdout(io.StringIO()):
    import build as B
from weasyprint import HTML
import subprocess, numpy as np
from PIL import Image
mm=100/25.4
css=B.CSS+'@page{size:99mm 400mm}.blk.grow{flex:0 0 auto!important}.polar{flex:0 0 auto!important}.polar .pin{height:60mm}.panel{position:static!important;height:auto!important}'
for name in ['b1','b2','b3','b4','b5','b6','b7','b8','b10']:
    h=f'<html><head><meta charset="utf-8"><style>{css}</style></head><body><div class="panel p2">{getattr(B,name)()}</div></body></html>'
    HTML(string=h,base_url='.').write_pdf('/tmp/_b.pdf')
    subprocess.run(['pdftoppm','-r','100','-png','-f','1','-l','1','/tmp/_b.pdf','/tmp/_b'],check=True)
    im=np.array(Image.open('/tmp/_b-1.png').convert('L'))
    rows=np.where((im[:, int(7*mm):int(92*mm)]<128).any(axis=1))[0]
    print(name, round((rows.max()-8*mm)/mm,1),'mm')
