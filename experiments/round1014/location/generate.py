import sys,numpy as np
sys.path.insert(0,'../../round962/rotor')
from same import w,T,ids
n=600000
from all import pop,links
r=np.zeros(125,int);p=0;v=[]
for _ in range(n):
 v.append(p);j=pop(r[p]);r[p]+=1;p=links[p,2*j]
assert np.array_equal(v[:len(w)],w)
np.savez('walk.npz',v=np.array(v,dtype=np.uint8),T=T,ids=ids.astype('i'))
print(T.shape,ids.shape,T.min(),T.max())
s=bytes(v)
old=np.load('../../round985/finewalk/walk.npz')['v'].tobytes()
assert s.startswith(old)
for half in (30554,32000,32500):
    i=s.find(s[32500-half:32501+half],57000-half)
    if i>=0:
        z=i+half
        print('match',half,z)
        while z+half<len(s) and s[32500+half]==s[z+half]:half+=1
        print('right edge exclusive',half)
