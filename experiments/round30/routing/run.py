"""Static uniform ring with local instruction cells and a mobile carrier."""
import math, cmath, json, itertools
from pathlib import Path
from functools import lru_cache

# F = first product, B = reset flag at the end of each second-stage scan.
# Signs are unary input bits. The program contains no answer.
def program(p,a,b,c):
    out=[]
    for j in range(p):
        for i in range(p):
            out.extend([('F',i<a,j<b),('F',1,1)])
    for j in range(p):
        for i in range(2*p):
            out.append(('B' if i==2*p-1 else 'S',i%2==0,j<c))
    return out

def hop(p,s,cell,back=False,disabled=False):
    w,z,f=s
    kind,x,y=cell
    n=2*p
    if kind=='I':return s
    if kind=='F':
        direction=1 if x and y else -1
        return (w-direction if back else w+direction)%n,z,f
    if back:
        f^=(kind=='B')
        w=(w+1)%n
    else:
        f^=(w==0)
    direction=1 if x and y and (f or disabled) else -1
    z=(z-direction if back else z+direction)%n
    if back:
        f^=(w==0)
    else:
        w=(w-1)%n
        f^=(kind=='B')
    return w,z,f

start=(0,0,1)
def original(p,a,b,c):
    # Independent transcription of round 29 block actions.
    x=y=0
    outputs=[]
    for left,right in ((a,b),(None,c)):
        if left is None:left=outputs[0]
        accum=0
        for sign in (1,-1):
            for k in range(p-1):
                x=(x+sign*int(k<left))%p
            for k in range(p-1):
                if k<right:
                    y=(y+sign)%p
                    accum=(accum+sign*x)%p
        assert x==y==0
        outputs.append(accum)
    return tuple(outputs)

def logic(p):
    for cell in itertools.product(("F","B","S","I"),range(2),range(2)):
        for s in itertools.product(range(2*p),range(2*p),range(2)):
            assert hop(p,hop(p,s,cell),cell,True)==s
    hits=blind=0
    for a,b,c in itertools.product(range(p),repeat=3):
        u=v=start
        tape=program(p,a,b,c)
        for t,cell in enumerate(tape):
            u=hop(p,u,cell)
            v=hop(p,v,cell,disabled=True)
            if t+1==2*p*p:assert u==(2*(a*b%p),0,1)
        target=2*(a*b%p),2*(a*b*c%p),1
        assert original(p,a,b,c)==(target[0]//2,target[1]//2)
        hits+=u==target
        blind+=v==target
        for cell in reversed(tape):u=hop(p,u,cell,True)
        assert u==start
    assert hits==p**3
    return dict(p=p,hits=hits,disabled=blind)

@lru_cache(None)
def phases(n,sign):
    return [cmath.exp(sign*2j*math.pi*k/n) for k in range(n//2)]
def fft(x,sign=-1):
    n=len(x)
    if n==1:return list(x)
    a,b=fft(x[::2],sign),fft(x[1::2],sign)
    c=[w*y for w,y in zip(phases(n,sign),b)]
    return [u+v for u,v in zip(a,c)]+[u-v for u,v in zip(a,c)]

def layout(p):
    D=4*p*p
    sigma=D**(1/3)
    r=math.ceil(6*sigma)
    N=1<<(2*(D+2*r)-1).bit_length()
    L=(N//2-D)//2
    return N,L,sigma,r
def packet(N,sigma,r,mode):
    out=[0j]*N
    for j in range(-r,r+1):
        if mode=='point' and j:continue
        out[j]=math.exp(-.25*(j/sigma)**2)*((-1j)**(j%4) if mode=='right' else 1.)
    scale=math.sqrt(sum(abs(x)**2 for x in out))
    return [x/scale for x in out]
def propagate(u,t):
    N=len(u)
    v=[z*cmath.exp(-2j*t*math.cos(2*math.pi*k/N)) for k,z in enumerate(fft(u))]
    return [x/N for x in fft(v,1)]
def transport(p):
    N,L,sigma,r=layout(p)
    d=4*p*p
    row=dict(p=p,D=d,N=N,L=L,sigma=sigma,r=r,T=N/4,carrier_modes=8*p*p*N)
    for mode in ('point','flat_phase','right'):
        v=packet(N,sigma,r,mode)
        for delta in ((0.,.02,.05) if mode=='right' else (0.,)):
            y=propagate(v,(1+delta)*N/4)
            assert abs(sum(abs(t)**2 for t in y)-1)<1e-10
            pr=math.fsum(abs(y[k])**2 for k in range(L+d,N-L-d+1))
            row[mode+('_late'+str(delta) if delta else '')]=dict(plateau=pr,outside=max(0.,1-pr))
    assert row['right']['plateau']>.99
    return row

def full():
    # Compare a coordinate-space expansion of the actual Hamiltonian, including
    # inverse propagation, to scalar ring propagation and the decoded product.
    p=2
    N,L,sigma,r=layout(p)
    tape=[('I',0,0)]*L+program(p,1,1,1)+[('I',0,0)]*L
    tape+=tape[::-1]
    data=[]
    u=start
    for j,cell in enumerate(tape):
        data.append(u)
        u=hop(p,u,cell,j>=N//2)
    assert u==start
    initial=packet(N,sigma,r,'right')
    x={(j,start):z for j,z in enumerate(initial) if z}
    for _ in range(N//4):
        v=x.copy()
        for order in range(1,26):
            y={}
            for (j,s),z in v.items():
                for l,edge,back in (((j+1)%N,j,False),((j-1)%N,(j-1)%N,True)):
                    key=l,hop(p,s,tape[edge],back^(edge>=N//2))
                    y[key]=y.get(key,0)-1j*z/order
            for key,z in y.items():x[key]=x.get(key,0)+z
            v=y
    expected=propagate(initial,N/4)
    err=math.sqrt(sum(abs(x.get((j,data[j]),0)-z)**2 for j,z in enumerate(expected))+
        sum(abs(z)**2 for (j,s),z in x.items() if s!=data[j]))
    assert err<1e-10
    return err

result=dict(truth=[logic(p) for p in (2,3,5,8,12)],
    transport=[transport(p) for p in (2,3,5,8,12,24,48,96)],full_error=full())
Path(__file__).with_name('results.json').write_text(json.dumps(result,indent=2)+'\n')
print(result['truth'],result['full_error'])
for r in result['transport']: print(r['p'],r['N'],r['L'],r['point']['plateau'],r['flat_phase']['plateau'],r['right']['outside'],r['right_late0.05']['outside'])
