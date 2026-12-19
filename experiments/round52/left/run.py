"""CPU tests of external gate locality and symmetry in commuting-stride graphs."""
from math import gcd,ceil,sqrt,pi,cos,sin
from collections import deque
import json
from pathlib import Path

def lengths(p,q,m):
    # All-pairs costs for left X, left Y and central translations reduce to
    # distances from the identity to three fibers by left invariance.
    def idx(x,y,z):return ((x%m)*m+y%m)*p+z%p
    step=list({1,-1,q,-q}) if q else [1,-1]
    d=[-1]*(p*m*m)
    todo=deque([0]);d[0]=0
    dest={idx(x,y,z) for x,y in [(0,0),(0,1),(1,0)] for z in range(p)}
    while todo and dest:
        i=todo.popleft()
        x,j=divmod(i,m*p);y,z=divmod(j,p)
        dest.discard(i)
        for a in step:
            for k in [idx(x+a,y,z),idx(x,y+a,z+x*a)]:
                if d[k]<0:d[k]=1+d[i];todo.append(k)
    assert not dest
    X=[d[idx(1,0,v)] for v in range(p)]
    Y=[d[idx(0,1,-v)] for v in range(p)]
    Z=[d[idx(0,0,v)] for v in range(p)]
    assert sorted(X)==sorted(Y)
    return dict(X=X,Y=Y,center=Z,unit_max=max(X),unit_mean=sum(X)/p,center_max=max(Z),unit_square=Z[1])

def digits(y,q):
    t=ceil(sqrt(q));hi,lo=divmod(y,q)
    return [(1,lo%t),(t,lo//t),(q,hi%t),(q*t,hi//t)]
def circuits(p,q):
    t=ceil(sqrt(q));budget=1
    for k,b in enumerate((1,t,q,q*t)):
        A=max(digits(y,q)[k][1] for y in range(p))
        if A:budget+=2*(A+(b if b<q else b//q))
    def gate(x,y,z,axis):
        # Row-controlled shears X^a Y^b X^-a Y^-b or their axis swap.
        for k in range(4):
            if axis==0:
                b,a=digits(y,q)[k]
                x=(x+a)%p;y=(y+b)%p;z=(z+x*b)%p
                x=(x-digits((y-b)%p,q)[k][1])%p
                y=(y-b)%p;z=(z-x*b)%p
            else:
                b,a=digits(x,q)[k]
                y=(y+a)%p;z=(z+x*a)%p;x=(x+b)%p
                a=digits((x-b)%p,q)[k][1]
                y=(y-a)%p;z=(z-x*a)%p;x=(x-b)%p
        return ((x+1)%p,y,z) if axis==0 else (x,(y+1)%p,(z+x)%p)
    for x in range(p):
        for y in range(p):
            assert gate(x,y,0,0)==((x+1)%p,y,y)
            assert gate(x,y,0,1)==(x,(y+1)%p,0)
            u=(x,y,0)
            for a in (0,1):u=gate(*u,a)
            # Undo the two left gates in path order using their exact inverses.
            X,Y,Z=u
            assert ((X-1)%p,(Y-1)%p,(Z-Y)%p)==(x,y,p-1)
    return budget

def move(s,axis,left,n,p):
    x,y,z=s
    if axis==0:return ((x+n)%p,y,(z+(n*y if left else 0))%p)
    return (x,(y+n)%p,(z+(0 if left else x*n))%p)
def low(p,q):
    # Invariant lifted vectors constant on right-stride orbits, center phase exp(2πi/p).
    c=p//gcd(p,q)
    phase=[complex(cos(2*pi*z/p),sin(2*pi*z/p)) for z in range(p)]
    v={}
    for i in range(c):
        for j in range(c):
            for z,w in enumerate(phase):v[(i*q%p,j*q%p,z)]=w/(c*sqrt(p))
    def push(v,axis,left,n):
        return {move(k,axis,left,n,p):x for k,x in v.items()}
    def proj2(v):
        # Average all right long translates and take overlap with original.
        u=0j
        for i in range(c):
            for j in range(c):
                for xyz,val in v.items():
                    k=move(move(xyz,0,False,i*q,p),1,False,j*q,p)
                    u+=val.conjugate()*v.get(k,0)/(c*c)
        return u.real
    gains=[];mean=0j
    for left in [True,False]:
        u=v
        for axis,n in [(0,1),(1,1),(0,-1),(1,-1)]:
            u=push(u,axis,left,n)
            gains.append(proj2(u))
        target=1 if left else -1
        assert max(abs(u[i]-phase[target]*x) for i,x in v.items())<1.e-12
    err=max(abs(a-b) for a,b in zip(gains,[1,1,1,1,0,0,0,1]))
    assert err<1e-10
    return dict(projected_powers=gains,error=err)
def stencil(p,q):
    g=gcd(p,q);c=p//g;B=2*pi/p
    m=q if c>2 else 1
    def f(pos):
        x,y,z=pos
        phase=B*((z-x*(y-y%g))%p)
        return cos(phase)*(1+x%g/g)+sin(phase)*((y%g)/g-.3)
    def read(pos,axis,k):
        b=move(pos,1-axis,False,k,p)
        b=move(b,axis,False,-1,p)
        if c==2:b=move(b,1-axis,False,-k,p)
        return f(b)
    err=0;gain=0;err2=0
    for x in range(p):
        for y in range(p):
            for z in [0,1]:
                pos=(x,y,z)
                for axis in [0,1]:
                    target=f(move(pos,axis,True,-1,p))
                    b=B*(y if axis==0 else x)
                    w0=cos(b);w1=sin(b)/(2*sin(B*m))
                    gain=max(gain,abs(w0)+2*abs(w1))
                    rec=w0*read(pos,axis,0)+w1*(read(pos,axis,-m)-read(pos,axis,m))
                    err=max(err,abs(rec-target))
                    for j in [0,1]:
                        for t in range(3):err2=max(err2,abs(f(move(pos,j,False,t*q,p))-f(pos)))
    assert max(err,err2)<1.e-11
    # No shorter read can distinguish zero and this low sine vector.
    start=(0,1,0);seen={start}
    def witness(pos):
        x,y,z=pos
        if (x+1)%g or (y-1)%g:return 0.
        return sin(B*((z+y-1)%p))
    radius=2 if c>2 else 3
    for _ in range(radius-1):
        seen.update({move(pos,j,False,t,p) for pos in seen for j in [0,1] for t in [1,-1,q,-q]})
    assert max(abs(witness(pos)) for pos in seen)<1.e-12
    assert abs(witness(move(start,0,True,-1,p)))>.01
    return dict(radius=radius,max_row_sum=gain,max_error=err,invariance=err2,smaller_ball=len(seen))
def main():
    rows=[]
    for p,q in [(4,2),(8,4),(9,3),(12,6),(16,4),(25,5),(36,6),(49,7),(64,8)]:
        assert q*q%p==0 and q%p!=0
        A=lengths(p,q,p);S=lengths(p,0,p)
        budget=circuits(p,q)
        assert budget>=A['unit_max']
        c=p//gcd(p,q)
        extra=lengths(p,q,4*p) if p<=16 else None
        r=dict(p=p,q=q,center_order=c,unit_preserving_rectangle_gcd=gcd(c*c,p),
               stencil=stencil(p,q),low=low(p,q),hop=A,length=S,row_circuit_hops=budget,larger=extra)
        rows.append(r)
        print(p,q,A['unit_max'],round(A['unit_mean'],4),A['center_max'],A['unit_square'],S['unit_max'],S['center_max'],budget,extra and extra['unit_max'],r['stencil'],flush=True)
    (Path(__file__).resolve().parent/'results.json').write_text(json.dumps(rows,indent=1)+'\n')
if __name__=='__main__':main()
