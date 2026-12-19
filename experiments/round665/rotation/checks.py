from score import *
from init import *
import numpy as np
verify()
d=measurement(Path('../../round658/formation/random658_1e-05_.05.txt'))
assert abs(d[-2]-.7902490715511905)<1.e-12 and d[-1]==2200000
print('R658 check',d)
r=np.arange(16)
s=np.column_stack((r,r[::-1],np.ones_like(r)*8+r%2))
rho,tau,p,adj=ranktest(s,-r)
assert abs(rho[0]-1)<1.e-12 and abs(rho[1]+1)<1.e-12 and p[0]<.0001 and p[1]==1 and np.all(adj>=p)
print('synthetic',rho,tau,p,adj)
rows=list(csv.DictReader(open('prediction.csv')))
for row in rows:
    c=orientation(int(row['case'][-5:]))
    a=U@c
    b=abs(a)**2;g=a*a
    grad=4*U.conj().T@(a*(K@b)+a.conj()*(L@g))/25
    grad-=c*np.vdot(c,grad)
    h=1.e-6*grad/np.linalg.norm(grad)
    def val(v):return calculate(v/np.linalg.norm(v))[0]
    assert abs((val(c+h)-val(c-h))/(2.e-6)-float(row['gradient']))<1.e-7
    phase=np.arange(5)*2*np.pi/5
    Y=2*(a[:,None]*np.exp(1j*phase)).real
    Y=Y[:,[0,2,4,1,3]].reshape(-1)
    assert abs((Y**2)@M@(Y**2)/8/125-float(row['bare']))<1.e-10
    assert all(abs(val((U.conj().T@zz)/12.5)-float(row['quartic']))<1.e-10 for zz in [a[(x+1)%5*5+y]*np.exp(4j*np.pi*y/5),a[x*5+(y+1)%5]])
print('quartic gradients, bare quartic and graph translations verified')
print('ranks',*[k for k in rows[0] if k.startswith('rank_')])
print(np.round(np.corrcoef(np.array([[float(v) for k,v in r.items() if k.startswith('rank_')] for r in rows]).T),3))
