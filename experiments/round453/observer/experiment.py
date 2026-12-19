import numpy as np
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/'round443/inverse'))
from world import instrument
base=instrument('orig')
n=625
o,i,j,x,y,b=0,5,20,125,500,25
def accel(a,k,p=i,q=j):
    f=base(a)
    d=k*(a[...,p]**2-a[...,q]**2)/2
    f[...,p]-=a[...,p]*d
    f[...,q]+=a[...,q]*d
    return f

def readings(a0,k,rate,times,p=i,q=j):
    dt=1/rate
    prev=a0
    cur=prev+dt**2/2*accel(prev,k,p,q)
    ans=[]
    for s in range(1,round(max(times)*rate)+1):
        if s/rate in times:ans.append(cur[...,0]-1)
        prev,cur=cur,2*cur-prev+dt**2*accel(cur,k,p,q)
    return np.array(ans)

def initial(*pairs):
    a=np.ones(n)
    for z,v in pairs:a[z]+=v
    return a

def row_gap():
    # independent linearized test with scrambled perturbations
    rng=np.random.default_rng(453)
    def lin(u,k):
        h=1/64
        def diff(h):return (accel(1+h*u,k)-accel(1-h*u,k))/(2*h)
        return (4*diff(h/2)-diff(h))/3
    rows=[]
    for k in (0,.25):
        u=np.eye(n)[0]
        res=[u]
        for _ in range(14):
            u=lin(u,k)
            res.append(u)
        rows.append(np.array(res))
    print('moments',abs(rows[0]-rows[1]).max(),'vs magnitude',abs(rows[0]).max())

if __name__=='__main__':
    row_gap()
    for rate in [64,128]:
        for name,idx in [('o',[o]),('symmetric',[i,j]),('i',[i]),('x+',[x])]:
            a=np.array([initial(*[(z,e) for z in idx]) for e in [1/8,-1/8,1/16,-1/16,1/32,-1/32]])
            null=readings(a,0,rate,[2])[0]
            for group,p,q in [('w',i,j),('x',x,y)]:
                diff=readings(a,.25,rate,[2],p,q)[0]-null
                even=diff.reshape(3,2).mean(1)
                print(rate,name,group,'max',abs(diff).max(),'even',even,'exponents',np.log2(even[:-1]/even[1:]) if all(even) else '-')
    ts=np.array([1/8,1/4,1/2])
    a=initial((i,.125))
    test=initial((o,.12),(i,-.21),(j,.05),(x,.08),(y,.15),(b,-.06))
    for rate in (512,1024):
        dis=readings(a,.25,rate,ts)-readings(a,0,rate,ts)
        estimates=-384*dis/ts**4/(a[i]**2-a[j]**2)**2
        khat=(4*estimates[0]-estimates[1])/3
        print(rate,'diff',dis,'estimates',estimates,'extrap',khat)
        null,truth,pred=[readings(test,k,rate,[4])[0] for k in (0,.25,khat)]
        print('null truth pred rel',null,truth,pred,abs((truth-pred)/(truth-null)))
