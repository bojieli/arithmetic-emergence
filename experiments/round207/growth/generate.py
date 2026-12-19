"""Generate aggregate point-observer data. Physical parameters stay in key.json."""
from math import cos,sin,pi,tau,gcd,exp,fsum
import sys,cmath,json,random
from array import array
sys.path.insert(0,'../../round117/species')
from eig import solve,put

times=(1,4,16,64,256)
k0=.20890894205034952
def heat(L,m):
    # Magnetic period n for each central character, with k_x folded by cyclic y shifts.
    kinds=[(1,0)]
    if m==5:kinds.append((k0/64,1+k0-k0/64))
    acc=[[[0.]*5 for parity in (0,1)] for _ in kinds]
    for r in range(m//2+1):
        multiplicity=1 if r==0 or 2*r==m else 2
        n=m//gcd(r,m)
        for i in range(2*L//n):
            x=pi*i/L
            for j in range(L//n):
                y=tau*j/L
                if n==1:vals=[4-2*cos(x)-2*cos(y)]
                else:
                    a=array('d',[0.])*(2*n*n)
                    ph=cmath.exp(1j*y)
                    for t in range(n):
                        put(a,n,t,t,4-2*cos(x-tau*r*t/m))
                        put(a,n,t,(t+1)%n,-ph)
                        put(a,n,t,(t-1)%n,-ph.conjugate())
                    vals,_=solve(a,n)
                for h,(k,w) in enumerate(kinds):
                    long=4*w*(sin(2.5*x)**2+sin(2.5*y)**2)
                    row=acc[h][i%2]
                    for v in vals:
                        p=exp(-max(0,k*v+long))*1.
                        weight=multiplicity*n
                        for t in range(5):
                            row[t]+=p*weight
                            p*=p;p*=p
    for h,(k,w) in enumerate(kinds):
        # A W winding contributes a phase (-1)^i in the sheared case.
        line=[]
        for q in (0,.5):
            vals=[4*(k*sin(pi*(j+q)/L)**2+w*sin(5*pi*(j+q)/L)**2) for j in range(L)]
            line.append([fsum(exp(-t*v) for v in vals)/L for t in times])
        base=acc[h]
        for d,wrap in [(2,0),(3,0),(3,1),(4,0),(4,1)]:
            out=[]
            for t in range(5):
                value=fsum(base[p][t]*(line[p*wrap][t] if d>2 else 1) for p in (0,1))
                out.append(value/(2*L*L*m)*(line[0][t] if d==4 else 1))
            assert all(a>=b-1e-13 for a,b in zip(out,out[1:]))
            assert out[-1]*(2*m*L**d)>1-1e-10
            yield d,wrap,h,out

rows=[list(map(int,line.split())) for line in open('balls.txt')]
cache={}
for L,m,*_ in rows:
    if (L,m) not in cache:
        cache[L,m]={(d,g,h):row for d,g,h,row in heat(L,m)}
random.Random(207).shuffle(rows)
keys=[];signals=[];weighted=[]
for L,m,d,g,diam,size,*b in rows:
    keys.append(dict(L=L,m=m,d=d,wrap=g,diameter=diam,size=size))
    signals.append(dict(B=b,P=cache[L,m][d,g,0]))
    weighted.append(cache[L,m].get((d,g,1)))
for name,items in [('key',keys),('signals',signals),('weighted',weighted)]:
    with open(name+'.json','w') as out:json.dump(items,out,indent=1)
