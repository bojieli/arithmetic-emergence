import numpy as np
import sys
sys.path.insert(0,'../../round718/mixing')
from cell import G,I,mul,steps,b,M
X=steps['X'];Y=steps['Y']
p=G[0]; visits=dict.fromkeys(G,0); seq=[];cuts=[]
for i in range(50000):
    if p==G[0] and visits[p]%4==0:
        j=visits[p]//4
        if j>=2 and [(j-k).bit_count()%2 for k in (2,1)]==[1,0]:
            cuts.append(i)
            if len(cuts)>1 and cuts[-1]-cuts[-2]==1000:break
    seq.append(p)
    d=visits[p];visits[p]+=1
    p=mul(Y if d.bit_count()%2==0 else X,p)
start,end=cuts[-2:]
assert end-start==1000
word=seq[start:end]
assert np.all(np.bincount([I[p] for p in word])==8)
labels=[(x,y,(w+x*y)%5)for x in range(5)for y in range(5) for w in range(5)]
J={g:i for i,g in enumerate(labels)}
graph=np.array([[J[mul(g,u)]for u in steps.values()]for g in labels],dtype='i')
assert np.all((graph[np.roll(np.arange(125),-25)]-graph)%125==25)
perm=[I[g] for g in labels]
D=np.eye(125)
assert np.array_equal(M[np.ix_(perm,perm)],(4*D-D[graph].sum(1))/8)
stiff=np.array([[b[I[mul(p,g)]]for p in word]for g in labels])
H=1/np.mean(1/b)
np.testing.assert_allclose(1/np.mean(1/stiff,axis=1),H,atol=1e-15)
print('block',start,end,'H',H,'speed',np.sqrt(H))
open('inputs.bin','wb').write(graph.tobytes()+stiff.tobytes()+np.array([H]).tobytes())
