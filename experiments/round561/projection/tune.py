from develop import *
from once import *
for reader in [empirical,projected]:
    c=Once(reader)
    for b in [None,(-.5,-.25),(-.44,-.28),(-.42,-.34),(-.39,-.36)]:
        for real in [False,True]:
            results=[]
            for s,d,L,R in samples():
                for j in range(5):
                    l,r,_,_=c.run(s[:,:,j],d[:,:,j],j,band=b,real=real)
                    results.append(max(abs(l-L),abs(r-R)))
            print(reader.__name__,b,real,max(results),np.mean(results))
