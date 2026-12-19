import numpy as np,glob,math
from pathlib import Path
rows=np.vstack([np.loadtxt(f) for f in sorted(glob.glob('f[0-9]*.log'))])
base=sum(math.gcd(i,n)==1 for n in range(4,32) for i in range(1,n//2+1))
assert rows.shape==(base*24,8)
print('A t cases fineCorrect coarseCorrect disagreement compositeCases compositeOrder minContrast')
for A in [.2,1.]:
 for t in [1,4,8,16,32,64]:
    x=rows[(rows[:,2]==A)&(rows[:,4]==t)]
    f=x[x[:,3]==.015625];c=x[x[:,3]==.03125]
    assert len(f)==len(c)==base and (f[:,:2]==c[:,:2]).all()
    m=np.array([any(int(n)%j==0 for j in range(2,int(n))) for n in f[:,0]])
    print(A,t,base,sum(f[:,1]==f[:,5]),sum(c[:,1]==c[:,5]),sum(f[:,5]!=c[:,5]),sum(m),sum(f[m,6]==f[m,0]),f[:,7].min())
