from pathlib import Path
import sys
import numpy as np
from scipy.linalg import eigvalsh
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/'round718/mixing'))
from cell import M
h=.4; B=.95; n=4; l=len(M)
G=np.diff(np.eye(n+2),axis=0)[:,1:-1]/h
a=1+.5*h*np.arange(-3,5,2)
lam,V=np.linalg.eigh(M)
U=V[:,1:]
S=(U*np.sqrt(lam[1:]))
T=G.T@G
for s in [.5,1.1]:
 x=1+s*h*np.arange(-3,5,2)/2
 H=B*np.kron(T,np.eye(l))+np.kron(np.diag(x*x),M)
 C=s*np.kron(G.T,S)
 W=np.kron(np.eye(n+1),S.T@S)
 A=H-s*s*np.kron(T,np.eye(l)-np.ones((l,l))/l)
 slow=eigvalsh(A)
 L=lam[1]
 from scipy.linalg import eigh
 crit=np.sqrt(B+eigvalsh(L*np.diag(x*x),T)[0])
 print('slope',s,'fixed x threshold',crit,'min effective',slow[0],'negative count',(slow<0).sum())
 for om in [32,128,512]:
    full=eigvalsh(np.block([[H,om*C],[om*C.T,om*om*W]]))
    diff=np.max(abs(full[:len(slow)]-slow))
    print('Omega',om,'min full',full[0],'negative count',(full<0).sum(),'slow spectrum max error',diff,'scaled',om*om*diff)
    assert (full<0).sum()==(slow<0).sum()
    assert (slow[0]<0)==(s>crit)
