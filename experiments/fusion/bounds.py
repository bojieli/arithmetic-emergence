"""Explicit exact-branch optimization at the first odd copy budget and hard-slice checks."""
from pathlib import Path
import json,math,cmath
def threshold(q):
    r=q//2
    z=lambda n:cmath.exp(1j*math.tau*(n%q)/q)
    a=[1]
    for k in range(r+1,q):
        a=[x-z(k)*y for x,y in zip([0]+a,a+[0])]
    g=[sum(u*z(i*j) for i,u in enumerate(a)) for j in range(q)]
    v=[math.sqrt(math.comb(r,i)/2**r) for i in range(r+1)]
    row=[[],[]]
    for i in range(r+1):
        for j in range(r+1):
            row[0].append(a[i]*a[j]*z(i*j)/v[i]/v[j])
            row[1].append(g[i]*g[j]*z(-i*j)/q/v[i]/v[j])
    h,l=[sum(abs(x)**2 for x in t) for t in row]
    cross=sum(x.conjugate()*y for x,y in zip(*row))
    norm2=(h+l+math.hypot(h-l,2*abs(cross)))/2
    p=[]
    for i in range(q):
        s=[]
        for j in range(q):
            vec=[v[x]*v[y]*z(i*x+j*y) for x in range(r+1) for y in range(r+1)]
            x,y=[sum(b*c for b,c in zip(t,vec))/math.sqrt(norm2) for t in row]
            assert abs(y-z(i*j)*x)<2e-12
            s.append(abs(x)**2+abs(y)**2)
        p.append(s)
    hard=p[r]
    assert max(hard)-min(hard)<2e-12 and max(hard)<=2**(1-r)+1e-12
    vals=sum(p,[])
    return dict(q=q,r=r,worst=min(vals),best=max(vals),hard=hard[0],mean=sum(vals)/q**2,ratio=norm2/(h+l))
def filtertest(q,r):
    p=[sum(math.comb(r,i) for i in range(j,r+1,q))/2**r for j in range(q)]
    k=q//2
    overlap=2*sum(math.sqrt(p[i]*p[(i+k)%q]) for i in range(q))
    tail=4*math.sqrt(2)*math.exp(-k*k/(4*r))
    pc=(q*min(p))**2
    guess=(sum(map(math.sqrt,p))**2/q)
    assert pc<=guess**2+1e-12 and pc<=overlap+1e-12 and overlap<=tail+1e-12
    return dict(q=q,r=r,guess=guess,exact_both=pc,overlap=overlap,tail=tail)
data=dict(first=[threshold(q) for q in range(3,28,2)],
          filters=[filtertest(q,r) for q in range(3,36) for r in sorted({q//2,q-1,q,2*q,q*q//4,q*q})])
Path('bounds.json').write_text(json.dumps(data,indent=2)+'\n')
for x in data['first']: print(x['q'],x['worst'],x['hard'],x['mean'])
