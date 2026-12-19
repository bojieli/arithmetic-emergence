from pathlib import Path
import sys
sys.path.insert(0,'../../round1249/exact')
from exact import *
for key,scale in [('21',[4/3,2/3]),('12',[2/3,4/3])]:
 root=Path(key);root.mkdir(exist_ok=True)
 sol=equilibrium(scale=np.array(scale))
 w=freq(sol)
 a,b,u=evaluate(sol,r0)
 norms=simpson(r0**2*np.array([a,b])**2,x=r0)
 print(key,sol.p,w,a[0],b[0],u[0],u[-1]*r0[-1],sol.x.size)
 print('norm',norms,'ratio',norms[0]/norms[1],'total',sum(norms),'maximum rel deviation',max(abs(norms/(target*scale)-1)))
 np.savetxt(root/'profile.txt',np.array([r0,u,a,b]).T,fmt='%.17g')
 length=L/np.sqrt(sol.p[0])
 np.savetxt(root/'params.txt',[[*w,r0[-1]*u[-1],length,B/(m2[0]*length**2)]],fmt='%.17g')
