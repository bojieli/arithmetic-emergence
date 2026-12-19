import numpy as np
from pathlib import Path
for line in open('linear.txt'):
 if 'peak ratio' not in line:continue
 tag,mode,*_,amp,v=line.split()
 p=Path(f'compact/{tag}_{mode}_C_900_1.25_0.05.npz')
 if not p.exists():continue
 x=np.load(p);pos,a=x['data'][0,:2]
 print(tag,mode,'amp observed / predicted',a[-1]/a[0],float(amp),'final x/t observed / predicted',pos[-1]/900,float(v),'retained E36',x['en'][1,-1]/x['en'][1,0])
