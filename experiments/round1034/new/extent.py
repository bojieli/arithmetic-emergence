import sys,numpy as np
sys.path.insert(0,'../../round791/uniform')
from init import profile,c
for tag in ['weak','mixed','pure','new412','new414']:
 _,U=profile(tag)
 r=np.arange(U.shape[-1])*.02
 W=np.clip((96-r*c)/16,0,1)
 W=W**3*(10+W*(-15+6*W))
 u=U[0]-U[0].mean((0,1),keepdims=True)
 p=(u**2).mean((0,1))*r**2
 print(tag,'rms radius',np.sqrt(np.average(r**2,weights=p)),'norm2 lost',1-p@(W**2)/p.sum(),'outer boundary amplitude',np.std(u[:,:,round(96/c/.02)])/np.std(u[:,:,0]))
