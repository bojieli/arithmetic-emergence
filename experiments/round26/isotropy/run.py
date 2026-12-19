"""Linear TT channel of independent logarithmic plane-wave clocks."""
import math, json
from pathlib import Path
from math import sqrt,pi,sin,cos
alpha=.1
K=.25
W=sqrt(1+K*K)
Q=1.
def dot(a,b):return sum(x*y for x,y in zip(a,b))
def unit(a):
    d=sqrt(dot(a,a))
    return tuple(x/d for x in a)
def cross(a,b):return tuple(a[i-2]*b[i-1]-a[i-1]*b[i-2] for i in range(3))
phi=(1+sqrt(5))/2
axis=[(1,0,0),(0,1,0),(0,0,1)]
ico=[unit(t) for s in [-1,1] for t in [(0,1,s*phi),(1,s*phi,0),(s*phi,0,1)]]
def pair(seq):return [tuple(s*x for x in n) for n in seq for s in (-1,1)]
sets={'homogeneous':[(0,0,0)]*12,'beam':pair(axis[:1]),'cube':pair(axis),'icosahedron':pair(ico)}
def modes(seq,q):
    u=unit(cross(q,min(axis,key=lambda x:abs(dot(x,q)))))
    v=cross(q,u)
    for n in seq:
        a,b=dot(n,u),dot(n,v)
        yield K*Q*dot(n,q),((a*a-b*b)/sqrt(2),sqrt(2)*a*b)
def det(z,d):
    x=Q**2-z**2
    return x*(x-2*alpha)-4*(W*z+d)**2
def susceptibility(z,d):
    return (Q*Q-z*z)/det(z,d)
def matrix(seq,q,fn):
    x=y=t=0
    for d,(a,b) in modes(seq,q):
        f=fn(d)/len(seq)
        x+=f*a*a;y+=f*b*b;t+=f*a*b
    return [x,t,y]
def eig(m):
    x,t,y=m
    e=math.hypot(x-y,2*t)
    return [(x+y-e)/2,(x+y+e)/2]
def rates(d):
    assert det(0,d)>0 and det(Q,d)<0 and det(-Q,d)<0
    roots=[]
    for lo,hi in [(-8,-Q),(-Q,0),(0,Q),(Q,8)]:
        assert det(lo,d)*det(hi,d)<0
        for _ in range(64):
            mid=(lo+hi)/2
            if det(lo,d)*det(mid,d)<=0: hi=mid
            else: lo=mid
        root=(lo+hi)/2
        assert abs(det(root,d))<1.e-11
        roots.append(root)
    return roots
def poles(seq,q):
    rows=[]
    for d,(a,b) in modes(seq,q):
        if a*a+b*b<1.e-16:continue
        for z in rates(d)[2:]:
            deriv=-4*z*(Q**2-z*z-alpha)-8*W*(W*z+d)
            residue=(Q**2-z*z)/deriv/len(seq)
            row=next((r for r in rows if abs(r['z']-z)<1.e-10),None)
            if row is None:
                row={'z':z,'residue':[0.,0.,0.]}
                rows.append(row)
            for i,v in enumerate([a*a,a*b,b*b]):row['residue'][i]+=residue*v
    for r in rows:
        r['rank']=sum(abs(x)>1e-10 for x in eig(r['residue']))
    return sorted(rows,key=lambda x:x['z'])
def solve(z,d):
    # Driven rotating response in variables exp(i z t)*(a,b,a_t,b_t)
    a=b=p=r=0j
    t=1j*z
    def rhs(a,b,p,r):
        return (p+t*a,r+t*b,t*p-(Q**2-2*alpha)*a+2*W*r-2j*d*b+1,
                 t*r-Q**2*b-2*W*p+2j*d*a)
    h=.025
    for i in range(4800):
        y=(a,b,p,r)
        k=rhs(*y)
        l=rhs(*(x+h*u/2 for x,u in zip(y,k)))
        m=rhs(*(x+h*u/2 for x,u in zip(y,l)))
        n=rhs(*(x+h*u for x,u in zip(y,m)))
        a,b,p,r=(x+h*(u+2*v+2*w+j)/6 for x,u,v,w,j in zip(y,k,l,m,n))
    return a
def main():
    samples=[unit((cos(i*2.39996323)*sqrt(1-z*z),sin(i*2.39996323)*sqrt(1-z*z),z))
             for i in range(400) for z in [(i+.5)/200-1]]
    directions={'axis':axis[2],'diagonal':unit((1,1,1)),'generic':unit((1,2,3)),'vertex':ico[0]}
    data={}
    for name,seq in sets.items():
        iso=0. if name=='homogeneous' else 1/3
        error=max(abs(sum(n[i]*n[j] for n in seq)/len(seq)-iso*(i==j)) for i in range(3) for j in range(3))
        g=[eig(matrix(seq,q,lambda d:1)) for q in samples+list(directions.values())]
        s=[eig(matrix(seq,q,lambda d:susceptibility(0,d))) for q in samples+list(directions.values())]
        rows={}
        for key,q in directions.items():
            gram=eig(matrix(seq,q,lambda d:1))
            static=eig(matrix(seq,q,lambda d:susceptibility(0,d)))
            roots=poles(seq,q)
            assert all(abs(x)<1.e-15 for x in matrix(seq,q,lambda d:susceptibility(Q,d)))
            rows[key]=dict(gram=gram,static=static,poles=roots)
            print(name,key,gram,static,[(round(r['z'],6),r['rank']) for r in roots])
        data[name]=dict(second_error=error,gram_range=[min(x[0] for x in g),max(x[1] for x in g)],
                  static_range=[min(x[0] for x in s),max(x[1] for x in s)],directions=rows)
        print(data[name]['static_range'])
    assert max(abs(x-2/15) for x in data['icosahedron']['gram_range'])<1.e-14
    assert abs(data['cube']['directions']['axis']['gram'][0])<1.e-14
    seq=sets['icosahedron'];q=directions['generic']
    check=[]
    for z in [.3+.25j,1+.25j]:
        ode=matrix(seq,q,lambda d:solve(z,d))
        analytic=matrix(seq,q,lambda d:susceptibility(z,d))
        err=max(abs(a-b) for a,b in zip(ode,analytic))
        assert err<1e-10
        check.append(dict(z=[z.real,z.imag],response=[[x.real,x.imag] for x in ode],max_error=err))
    print(check)
    data['driven']=check
    Path('results.json').write_text(json.dumps(data,indent=2)+'\n')
if __name__=='__main__':main()
