import sys, subprocess
import numpy as np
from PIL import Image
pdf=sys.argv[1]; tag=sys.argv[2]
subprocess.run(['pdftoppm','-r','100','-png',pdf,f'/tmp/{tag}'],check=True)
mm=100/25.4
for pg in (1,2):
    g=np.array(Image.open(f'/tmp/{tag}-{pg}.png').convert('L'))
    for i in range(3):
        x0=int((i*99+7)*mm); x1=int((i*99+92)*mm)
        rows=np.where((g[:int(206*mm), x0:x1]<128).any(axis=1))[0]
        print(tag,pg,i+1,'bottom',round(rows.max()/mm,1))
