"""CPU, Python standard library only. Wave access, symmetry checks, Bloch band edges."""
from math import pi,cos,sin,sqrt,copysign,hypot
from cmath import exp
from itertools import product
from functools import lru_cache
import json
from pathlib import Path
from math import log
B=2*pi/5
root=exp(1j*B)
def polar(k):return root**(k%5)
def lowest(eta,K,q):
    H=[[0.]*5 for i in range(5)]
    for i in range(5):
        H[i][i]=4-2*((1-eta)*cos(q)+eta*cos(q+B*i))
        H[i][(i+1)%5]=H[(i+1)%5][i]=-1. if i<4 else -K
    for _ in range(100):
        i,j=max(((u,v) for u in range(5) for v in range(u)),key=lambda p:abs(H[p[0]][p[1]]))
        if abs(H[i][j])<1.e-14:break
        a=(H[i][i]-H[j][j])/(2*H[i][j])
        t=copysign(1,a)/(abs(a)+hypot(a,1))
        c=1/sqrt(1+t*t);s=t*c
        H[i][i]+=t*H[i][j];H[j][j]-=t*H[i][j]
        H[i][j]=H[j][i]=0
        for u in range(5):
            if u==i or u==j:continue
            x,y=H[i][u],H[j][u]
            H[i][u]=H[u][i]=c*x+s*y
            H[j][u]=H[u][j]=-s*x+c*y
    assert abs(H[i][j])<1.e-12
    return min(H[i][i] for i in range(5))
def bands(eta):
    o=lowest(eta,1,0)
    x=lowest(eta,-1,0)-o
    y=lowest(eta,1,pi)-o
    for i in range(41):
        w=lowest(eta,1,i*pi/40)
        assert o-1.e-12<=w<=o+y+1.e-12
    return dict(bottom=o,width_X=x,width_Y=y,both=lowest(eta,-1,pi)-o)
def addr(x,y,z,w):return ((x%10*10+y%10)*5+z%5)*3+w%3
pts=list(product(range(10),range(10),range(5),range(3)))
def graph(eta,offset=0):
    data=[]
    for x,y,z,w in pts:
        row={}
        def add(i,c):
            if c:row[i]=row.get(i,0.)+c
        for s in [-1,1]:
            add(addr(x+s,y,z,w),1)
            add(addr(x,y,z,w+s),1)
            add(addr(x,y+s,z,w),1-eta)
            add(addr(x,y+s,z+s*(x-offset),w),eta)
        data.append(row)
    return data
def defect(G,H,P):
    worst=0
    for i,row in enumerate(G):
        rem=H[P[i]].copy()
        for j,k in row.items():rem[P[j]]=rem.get(P[j],0)-k
        worst=max(worst,sum(map(abs,rem.values())))
    return worst
def word(p,a,b,left):
    x,y,z,w=p
    for dx,dy in [(a,0),(0,b),(-a,0),(0,-b)]:
        z+=(dx*y if left else dy*x)
        x=(x+dx)%10;y=(y+dy)%10
    return addr(x,y,z,w)
@lru_cache(None)
def perm(k):
    return [addr(x+1,y,z+k*y,w) for x,y,z,w in pts]
def symmetries(eta,G):
    data={name:defect(G,G,P) for name,P in [('RX',perm(0)),('LX',perm(1)),
        ('RY',[addr(x,y+1,z+x,w) for x,y,z,w in pts]),('LY',[addr(x,y+1,z,w) for x,y,z,w in pts]),
        ('center',[addr(x,y,z+1,w) for x,y,z,w in pts])]}
    data['origin_relabel']=defect(G,graph(eta,1),perm(0))
    data['best_lift']=min(defect(G,G,perm(k)) for k in range(5))
    assert abs(data['RX']-4*eta)<1.e-12 and abs(data['LX']-4*(1-eta))<1.e-12
    assert not data['LY'] and not data['center'] and not data['origin_relabel']
    return data
def advance(u,z,G):
    return [1.72*x-y+.04*sum(c*u[j] for j,c in row.items())+(.004*x*log(x*x) if x else 0.) for x,y,row in zip(u,z,G)]
def waves(G):
    # Unit real first harmonic simultaneously at all x and y=0, w=0.
    u=[cos(B*z) if y==0 and w==0 else 0. for x,y,z,w in pts];prev=[0.]*len(u)
    table={}
    for d in range(3):
        for x in range(10):
            for sign in [-1,1]:
                table[x,sign*d]=.4*sum(u[addr(x,d*sign,z,0)]*polar(z) for z in range(5))
        prev,u=u,advance(u,prev,G)
    return table
def unit(v):return v/abs(v) if abs(v)>1.e-11 else None
def decode(z):
    if z is None:return None
    a=sorted((abs(z-polar(k)),k) for k in range(5))
    return a[0][1] if a[1][0]-a[0][0]>1.e-9 else None
def blind(left,right):
    def dft(row,k):
        return sum(v*polar(-k*j) for j,v in enumerate(row))/5
    usable=[k for k in range(-2,3) if abs(dft(left,k))>1.e-12]
    if not usable:return None
    k=max(usable,key=abs)
    return decode(unit(dft(right,k)/dft(left,k)))
def test(eta):
    G=graph(eta)
    vals=waves(G);shifted=waves(graph(eta,1))
    peak=0.;origin=0.;filtered=0.
    direct=[0]*5;hits=[0]*5;auto=[0]*5
    for (x,b),z in vals.items():
        expected=.04**abs(b)*(1-eta+eta*polar(x if b>=0 else -x))**abs(b)
        peak=max(peak,abs(z-expected))
        origin=max(origin,abs(z-shifted[(x+1)%10,b]))
    def project(x,b):
        step=polar(-b);p=1.;v=0j
        for s in range(5):
            v+=p*vals[(x+s)%10,b];p*=step
        return v/5
    for r,a,b in product(range(5),range(-2,3),range(-2,3)):
        arm=lambda i:[vals[(i+s)%10,b] for s in range(5)]
        auto[r]+=blind(arm(r),arm(r+a))==a*b%5
        v=vals[(r+a)%10,b];u=vals[r,b]
        direct[r]+=decode(unit(v*u.conjugate()))==a*b%5
        t=project(r,b);w=project(r+a,b)
        filtered=max(filtered,abs(t-(.04*eta)**abs(b)*polar(r*b)))
        label=decode(unit(w/t)) if abs(t)>1.e-12 else None
        hits[r]+=label==a*b%5
    assert max(peak,origin,filtered)<1.e-13 and sum(hits)==(125 if eta else 25)
    assert sum(auto)==(125 if eta else 45)
    return dict(eta=eta,blind=auto,**bands(eta),**symmetries(eta,G),direct=direct,filtered=hits,weakest=(.04*eta)**2,
                wave_residual=peak,origin_residual=origin,projection_residual=filtered)
def main():
    for p,a,b,left in product(pts,range(-2,3),range(-2,3),[False,True]):
        x,y,z,w=p
        assert word(p,a,b,left)==addr(x,y,z+(-1 if left else 1)*a*b,w)
    results=[test(j/20) for j in range(21)]
    for a in results:
        print(a['eta'],round(a['width_X'],6),round(a['width_Y'],6),a['direct'],sum(a['direct']),a['weakest'])
    (Path(__file__).resolve().parent/'results.json').write_text(json.dumps(results,indent=1)+'\n')
if __name__=='__main__':main()
