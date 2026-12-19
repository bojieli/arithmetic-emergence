import sys,numpy as np
from scipy.fft import rfftn, irfftn
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
sys.path.insert(0,'../../round718/mixing')
from cell import b,indices,G,steps
B=b.mean()
table=b[indices(G)]
for name in ['init1.bin','init2.bin']:
 assert np.array_equal(np.fromfile('../../round739/aligned/'+name,'d',offset=3500).reshape(125,125),table)
def integrate(seed,n,it):
 p=np.fromfile('../../round733/bands/%s_%s.map'%(seed,n),'B').reshape(3,n,n,n)[::-1]
 left=indices(steps.values()).T
 for i in range(3):
    z=p[i].swapaxes(0,i)
    assert np.all(np.any(z[1:,...,None]==left[z[:-1]],axis=-1))
 # Gradient projection with forward difference, mean-free inverse Laplacian
 freq=np.sin(np.pi*np.arange(n)/n)**2*4
 den=freq[:,None,None]+freq[None,:,None]+freq[None,None,:n//2+1]
 den[0,0,0]=np.inf
 def gradpart(x):
    div=sum(np.roll(u,1,j)-u for j,u in enumerate(x))
    P=irfftn(rfftn(div)/den)
    return np.array([np.roll(P,-1,j)-P for j in range(3)])
 def solve(g):
    d=table[p,g]
    up=[];flux=[];res=0;pot=[]
    for k in range(3):
        e=np.zeros((3,1,1,1))
        e[k,0,0,0]=1
        y=np.zeros_like(d)
        P=np.zeros_like(d[0])
        for i in range(it):
            q=d*(e+y)
            div=sum(np.roll(u,1,j)-u for j,u in enumerate(q))
            P-=irfftn(rfftn(div)/den)/1.1525
            y=np.array([np.roll(P,-1,j)-P for j in range(3)])
        pot.append(P)
        q=d*(e+y)
        Q=q-gradpart(q)
        div=sum(np.roll(u,1,j)-u for j,u in enumerate(Q))
        res=max(res,np.max(abs(div)))
        up.append(e+y);flux.append(Q)
    def gram(x):
        y=x.reshape(3,-1)
        return y@y.T/n**3
    F=np.array(flux).mean((2,3,4))
    # Dual formula q(e)=sum_j e_j flux[j], with general mean matrix F
    lo=F+F.T-gram(np.array(flux)/np.sqrt(d))
    return lo,gram(np.array(up)*np.sqrt(d)),res,gram(np.array(pot))
 with ThreadPoolExecutor(2) as ex:
    lo,hi,res,P=zip(*ex.map(solve,range(125)))
 lo=np.mean(lo,0);hi=np.mean(hi,0)
 assert np.linalg.eigvalsh(hi-lo).min()>-1e-12
 cap=lambda A:(np.sqrt(B)-np.sqrt(A))/(np.sqrt(B)+np.sqrt(A))
 Y=np.mean(P,0)
 assert np.linalg.eigvalsh(Y).min()>0
 a=np.linalg.eigvalsh(lo)[0]
 gap=np.linalg.eigvalsh(hi-lo+(20/n)**2*Y)[-1]
 print('actual h',20/n,'chi2',Y,'max K-A',gap,'alpha limit',gap/(gap+a))
 print(seed,n,it,'maxdiv',max(res),'lower',lo,'upper',hi,'sqrtA range',np.sqrt(np.linalg.eigvalsh(lo)[0]),np.sqrt(np.linalg.eigvalsh(hi)[-1]),'cap',cap(np.linalg.eigvalsh(lo)[0]),flush=True)
if __name__=='__main__':
 print('B',B,'harmonic',1/(1/b).mean())
 for seed in [7330,7331,7332]:
    integrate(seed,64,int(sys.argv[1]))
