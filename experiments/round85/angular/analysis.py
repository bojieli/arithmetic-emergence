from geometry import sites,base
from itertools import product
from pathlib import Path
import math,cmath,json
from array import array
K=.20890894205034952
S=37*61
def read(name,n):
    z=array('d')
    with Path(name).open('rb') as f:z.fromfile(f,n);assert not f.read()
    assert all(map(math.isfinite,z));return z
def rms(A):
    v=list(A);return math.sqrt(math.fsum(x*x for x in v)/len(v))
def absolute(X,Y):return rms(a-b for a,b in zip(X,Y))
def rad(j,w):
    x,y=sites[j]
    return .2*math.sqrt((w+30)**2+x*x+y*y)*4*math.pi*(1+.04*K)
radii=[rad(j,w) for j in range(37) for w in range(61)]
def jets(name='joint.bin',count=27):
    raw=read(name,count*4*S)
    J={};G={};sizes={}
    for j,k in enumerate(product(range(3),repeat=3)):
        if j>=count:break
        terms=[raw[4*j*S+d:4*(j+1)*S:4] for d in range(4)]
        J[k]=[math.fsum(t)*v*1e-6/40 for t,v in zip(zip(*terms[1:]),radii)]
        G[k]=[t/40 for t in terms[0][:61]]
        sizes[k]=[rms(t*v*1e-6/40 for t,v in zip(term[:61],radii)) for term in terms[1:]]
    return J,G,sizes
def finite():
    H={}
    for q in range(3):
        A=read(f'q{q}.bin',16*S)
        R={k:A[i*S:(i+1)*S] for i,k in enumerate(product((-1,1,2,4),repeat=2))}
        for a,b in product((1,2,4),repeat=2):
            H[q,(-1 if a==4 else a),(-1 if b==4 else b)]=[math.fsum((x,-y,-z,u))*v/40
                  for x,y,z,u,v in zip(R[a,b],R[a,-1],R[-1,b],R[-1,-1],radii)]
    return H
def axis_check(H,G,sizes):
    data=json.loads(Path('baseline.json').read_text())
    rows=[];base={}
    for r in data:
        q,a,b=(r[k] for k in ('q','a','b'));k=q,a,b
        if k not in H:continue
        g=r['B']
        u=[x*v for x,v in zip(r['direct'],radii)]
        odd=[x*v for x,v in zip(r['odd'],radii)] if r['odd'] else []
        pred=H[k][:61]
        base[k]=u,odd
        row=dict(q=q,a=a,b=b,Gerr=absolute(G[k],g)/rms(g),rms=rms(u),predicted=rms(pred),terms=sizes[k],
                 relative=absolute(pred,u)/rms(u),relative_odd=absolute(pred,odd)/rms(odd) if odd else None)
        rows.append(row)
    pooled=[]
    for q in (0,2):
        if (q,2,2) not in H or (1,2,2) not in H:continue
        delta=[];direct=[];odd=[]
        for a,b in product((1,2),repeat=2):
            k=q,a,b;r=1,a,b
            delta.extend(x-y for x,y in zip(H[k][:61],H[r][:61]))
            direct.extend(x-y for x,y in zip(base[k][0],base[r][0]))
            odd.extend(x-y for x,y in zip(base[k][1],base[r][1]))
        pooled.append(dict(q=q,rms=rms(direct),pred=rms(delta),relative=absolute(delta,direct)/rms(direct),
                      relative_odd=absolute(delta,odd)/rms(odd)))
    return dict(rows=rows,pooled=pooled,largest_G=max(t['Gerr'] for t in rows))
def mirror(a,b,j):
    x,y=sites[j]
    if a<0:y=-y
    if b<0:x,y=-x,-y
    return sites.index((x,y))
def mean_sites(H):
    return {k:[math.fsum(row[j*61:(j+1)*61])/61 for j in range(37)] for k,row in H.items()}
def channel(values,j,m):
    sig=0j
    for l,(x,y) in enumerate(base):
        factor=cmath.exp(-1j*math.tau*j*y/25) if m=='write' else complex(x/5,y/5)**m
        sig+=values[(j-1)*12+l+1]*factor
    return sig/12
def sample(H,q,a,b):
    row=H[q,abs(a),abs(b)]
    return [row[mirror(a,b,j)] for j in range(37)]
labels=list(product((-2,-1,1,2),repeat=2))
def sign(z):return 1 if z>0 else -1
def angular(H):
    V=mean_sites(H)
    out=[]
    for j in (1,2,3):
        floor=max(1e-14,20*max(abs(channel(sample(V,0,a,b),j,1)) for a,b in labels))
        for q,m in product((0,1,2),(0,1,2,3,4,'write')):
            values={k:channel(sample(V,q,*k),j,m) for k in labels}
            strength=[abs(z) for z in values.values()]
            visible={k:z for k,z in values.items() if abs(z)>floor}
            row=dict(q=q,ring=j,m=m,floor=floor,minimum=min(strength),maximum=max(strength),detected=len(visible),
                     y_detected=sum(abs(z.imag)>floor for z in values.values()),
                     values={str(k):[z.real,z.imag] for k,z in values.items()})
            if q:
                target=lambda a,b:a*b*pow(q,-1,5)%5
                def estimate(z):
                    angle=cmath.phase(z)*5/math.tau
                    return (3*round(2*angle) if m=='write' else round(angle))%5
                row['decisions']={str(k):dict(expected=target(*k),decoded=estimate(z) if k in visible else None) for k,z in values.items()}
                row['correct']=sum(estimate(z)==target(*k) for k,z in visible.items())
                row['signed_correct']=0
                if abs(values[1,1].imag)>floor:
                    calibration=sign(values[1,1].imag)*sign(math.sin(math.tau*target(1,1)/5))
                    row['signed_correct']=sum(abs(z.imag)>floor and calibration*sign(z.imag)==sign(math.sin(math.tau*target(*k)/5))
                                                    for k,z in values.items())
                row['fit_bound']=max(abs(sum(z/abs(z)*cmath.exp(-1j*math.tau*n*target(*k)/5) for k,z in visible.items()))/16 for n in (1,2,3,4))
            out.append(row)
    return out
