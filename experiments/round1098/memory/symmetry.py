import numpy as np
from pathlib import Path
v=np.arange(125);x,y,z=np.unravel_index(v,(5,5,5))
perm={'H_X':((x+1)%5*25+y*5+(z+y)%5),'X':((x+1)%5*25+y*5+z),'Y':(x*25+(y+1)%5*5+z),'Z':(x*25+y*5+(z+1)%5)}
print('model H_X X Y Z diag-spread')
for name in ['native','dilation','abelian','generic','10981','10982']:
 K=np.fromfile(name+'.bin','d',125**2).reshape(125,125)
 err=[abs(K[p[:,None],p]-K).max() for p in perm.values()]
 print(name,*['%.8g'%a for a in err],np.ptp(np.diag(K)))
 if name=='abelian':assert max(err)<1e-12
