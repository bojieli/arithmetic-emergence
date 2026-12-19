from dense import V,tab,moves,X,Y
from itertools import product
from fractions import Fraction as Q
import numpy as np
q=0;walk=[]
for letter in 'XXXXYXXXXYXXXXYXXYxxxyxYY'*5:
    walk.append(q);q=moves[{'X':25,'Y':5,'x':100,'y':20}[letter],q]
assert len(set(walk))==125 and q==0
def adj(a,b):return b in moves[[X,Y,20,100],a]
assert all(adj(walk[j-1],walk[j]) for j in range(125))
B=tab[moves[walk]];r=1/(B/400)
with open('../../round741/boost/0_2.bin','rb') as f:
 L=np.fromfile(f,'i',1)[0];np.fromfile(f,'i',625);np.fromfile(f,'d',250)
 data=np.rint(np.fromfile(f,'d').reshape(L,125)*400).astype(int)
assert np.array_equal(data,B)
H=1/(sum(Q(400,k) for k in (81,169,324,484,841))/5)
assert all(tuple(sorted(row))==tuple(sorted(tab)) for row in B.T)
def checks():
 diff=[]
 for start in range(125):
    p=[walk[(start-j)%125] for j in range(125)]
    assert all(adj(p[j-1],p[j]) for j in range(125))
    assert adj(walk[(start-1)%125],p[0]) and adj(p[-1],walk[start])
    w=tab[moves[p]]
    assert np.array_equal(np.sort(w,axis=0),np.sort(B,axis=0))
    diff.extend(np.sum(w!=np.roll(B,-start,axis=0),axis=0))
 print('changed links among 125 per phase/label',min(diff),max(diff),'series speed',float(H)**.5)
 for d in [2,3]:
    for k in [256,512,1024]:
        m=k**d+1
        for i in range(d):assert (k**i*pow(k**i,-1,m))%m==1
        assert (k-1)*sum(k**i for i in range(d))<m
        print('d k m density',d,k,m,125/m)
 # inter-row mismatch lower bound
 d=[]
 for j in range(125):
    for l in range(j):
        d.append(sum((H*400/Q(int(a))-H*400/Q(int(b)))**2 for a,b in zip(tab[moves[j]],tab[moves[l]]))/125)
 assert min(d)>Q(105,100)
 print('min mean square over labels and curl coefficient d=2',float(min(d)),float(min(d)*Q(81,400)/8))
if __name__=='__main__':checks()
