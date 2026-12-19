import numpy as np,sys
sys.path.insert(0,'../../round815/disorder')
from bridge import calc,fast,T
data=[]
for row in open('paths.txt').readlines()[1:]:
 t=row.split()
 l,i,k,p,m,s=map(int,t[:6])
 if (l,k,p)!=(125,6,0) or i>=16 or (m,s) not in ((0,0),(0,100),(1,100)):continue
 path=np.frombuffer(bytes.fromhex(t[-1]),'u1')
 state=0 if not s else m+1
 for h in (0,.02,.04):
    a=T[path]
    x=calc(a,h) if h else [*fast(1/(1/a).mean(0))[:9],np.inf]
    data.append([i,state,h,*x])
    print(i,state,h,x[3],flush=True)
np.savetxt('finite.txt',data,header='seed state h neutral coherent independent Wrms Wmax cohRate sepRate dephase coherence gap')
