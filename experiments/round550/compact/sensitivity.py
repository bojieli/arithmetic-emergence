import numpy as np
from evaluate import t,d,r,w,field
slope=lambda x:x[t]@d
root='../../round547/compact/data'
ref=np.load(f'{root}/a_0_0_rest_2_0.05_1100.npz')
uni=np.load(f'{root}/b_260_0_flat_2_0.05_1100.npz')
I=slope(ref['phi'])
def terms(path,k,N,l):
 vals=[]
 for j in [0,1,2,-2,-1]:
    a=np.load(f'{path}/b_260_{j}_{k}_2_0.05_1100.npz')
    g=field(a,0,N,l)[:,r==88][:,0]
    kin=w@((np.sqrt(1-a['v'][t]**2)-1)*(1+g))
    vals.append([slope(a['phi']-uni['phi'])/I,w@(g-field(uni,0,N,l)[:,r==88][:,0]),kin])
 return np.array(vals)*1e6
for N,l in [(64,1),(32,1),(64,2)]:
 ii=terms('data','ii',N,l)
 m=terms('data','i1',N,l)
 opp=terms(root,'opp',N,l)
 n=terms('../../round544/compact/data','minus',N,l)
 p=terms('../../round540/compact/data','mirror',N,l)
 c=(p+n-2*opp)/4
 q=(p+ii-2*m)/2
 print('N step',N,l)
 for k,a in [('real',c),('90',q),('difference',q-c)]:
    val=a@np.array([1,-1,-1])
    print(k,'raw shell kinetic',a.mean(0),'score',val.mean(),'SD',val.std())
