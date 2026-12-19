from fractions import Fraction as F
import json,math
from pathlib import Path
import model as m
m.dim=3
def add(A,B):
    V={k:A.get(k,0)+B.get(k,0) for k in set(A)|set(B)}
    return {k:v for k,v in V.items() if v}
def neg(A):return {k:-v for k,v in A.items()}
def mul(A,B):
    z={}
    for k,x in A.items():
        for j,y in B.items():z[k+j]=z.get(k+j,0)+x*y
    return {k:v for k,v in z.items() if v}
def symbol(n,N):
    k=F('0.20890894205034952')/n**2
    h=1+F('0.20890894205034952')-k
    L={0:6*(k+h),1:-3*k,-1:-3*k,5:-3*h,-5:-3*h}
    def relabel(a):
        z={}
        for i,v in L.items():
            j=i*a%N;z[j]=z.get(j,0)+v
        return {j:v for j,v in z.items() if v}
    ref=relabel(1)
    sym=[a for a in range(N) if relabel(a)==ref]
    assert sym==[1,N-1]
    a,b,c,d={0:F(1)},{},{},{0:F(1)}
    dt=F(1,25)
    f0=F(m.f(1)[0]);f1=-f0/(1+dt*f0)
    for f in (f0,f1,f1,f0):
        z=add({0:2+dt*F(f)},mul({0:-dt},L))
        a,b,c,d=add(mul(z,a),neg(c)),add(mul(z,b),neg(d)),a,b
    tr=add(a,d)
    assert add(mul(a,d),neg(mul(b,c)))=={0:F(1)}
    assert max(tr)==20 and tr[20]==(F(3,25)*h)**4
    diff=add({3*j:v for j,v in tr.items()},add(neg(mul(mul(tr,tr),tr)),mul({0:3},tr)))
    assert max(diff)==60 and diff[60]==tr[20]-tr[20]**3
    assert sum(tr.values())==2
    c2=sum(i*i*u for i,u in tr.items())/2
    b4=sum(i**4*u for i,u in tr.items())/24
    q4=72*(b4-c2**2/12)
    assert sum(i**4*u for i,u in diff.items())/24==q4
    assert sum(i*i*u for i,u in diff.items())==sum(diff.values())==0
    def trace(i):
        a,b,c,d=m.transfer(2*math.pi*i/N,n,1)
        return a+d
    def err(i):
        t=trace(i);return trace(3*i)-(t**3-3*t)
    errors=[abs(err(i)) for i in range(N//2+1)]
    series=[]
    for j in [1,8,16,32,64,128,256,512]:
        q=2*math.pi*j/N
        estimate=float(q4)*q**4
        series.append(dict(j=j,obs=err(j),pred=estimate,deviation=abs(err(j)/estimate-1)))
    return dict(n=n,N=N,c2=float(c2),q4=float(q4),series=series,commuting=sym,coefficient=float(tr[20]),obstruction=float(diff[60]),max_error=max(errors),
                mode=errors.index(max(errors)),first=errors[1],base=errors[13 if n==32 else 17])
def boolean(a):
    mask=lambda x,j:(x>>(j%7))&1
    code=lambda x,b:mask(x,-b)+2*mask(x,0)+4*mask(x,b)
    return [r for r in range(256) if all((r>>code(x,1))%2==(r>>code(x,a))%2 for x in range(128))]
if __name__=='__main__':
    data=[symbol(n,N) for n,N in [(32,20480),(48,40960)]]
    rules=[boolean(a) for a in (2,3)]
    assert rules==[[0,51,204,255]]*2
    print(data,rules)
    Path('symmetry.json').write_text(json.dumps(dict(data=data,rules=rules),indent=2)+'\n')
