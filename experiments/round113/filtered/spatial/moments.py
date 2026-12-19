"""Static CPU check of source, including exact finite spectral width on the box."""
from math import exp,fsum,tau,comb
from cmath import exp as cexp
from pathlib import Path
import json
K=.20890894205034952
C=12*(1+K)
def moments(u,apply):
    v=apply(u)
    def dot(x,y):return fsum((a.conjugate()*b).real for a,b in zip(x,y))
    return [dot(u,u),dot(u,v),dot(v,v),dot(v,apply(v))]
def predict(c):
    m,n=c['m'],c['n']
    def profile(x,b):
        t=x if x<=b//2 else x-b
        return (-1 if c['r']<0 and x%2 else 1)*exp(-.5*(.2*t/c['width'])**2)
    p=[profile(x,m) for x in range(m)]
    h=[p[x]*p[y]*c['cell'][x%5] for y in range(m) for x in range(m)]
    g=[profile(j,n)*cexp(1j*c['q']*(j if j<=n//2 else j-n)) for j in range(n)]
    tw=[cexp(1j*tau*x/5) for x in range(5)]
    def A(v):
        out=[]
        for j,a in enumerate(v):
            x=j%m;t=tw[x%5];b=j-x
            r=4*a-v[b+(x-1)%m]-v[b+(x+1)%m]-t*v[(j+m)%(m*m)]-t.conjugate()*v[(j-m)%(m*m)]
            out.append(K*r+4*a-v[b+(x-5)%m]-v[b+(x+5)%m]-v[(j+5*m)%(m*m)]-v[(j-5*m)%(m*m)])
        return out
    def B(v):return [K*(2*a-v[(j+1)%n]-v[(j-1)%n])+2*a-v[(j+5)%n]-v[(j-5)%n] for j,a in enumerate(v)]
    x=moments(h,A);z=moments(g,B)
    d=[fsum(comb(l,j)*x[j]*z[l-j] for j in range(l+1)) for l in range(4)]
    direct=.5*c['amp']**2*d[1]/(m*m*n)
    ratio=1-2*d[2]/(C*d[1])+d[3]/(C*C*d[1])
    return dict(unfiltered=direct,fraction=ratio,eigen_mean=d[1]/d[0],moments=d)
if __name__=='__main__':
    trials=json.loads(Path('results.json').read_text())
    out={}
    for k in ('weak_1_1','low_1_1','strong_1_1'):
        v=trials[k]
        q=predict(v['configuration'])
        q['source_error']=q['unfiltered']/v['first_M']-1
        q['filter_error']=q['fraction']/v['actual_fraction']-1
        assert max(abs(q['source_error']),abs(q['filter_error']))<1e-10
        out[k]=q
        print(k,q)
    Path('moments.json').write_text(json.dumps(out,indent=1)+'\n')
