"""Independent finite-channel tests of the Fourier fusion bound, no dependencies."""
import math, cmath, itertools, json
from pathlib import Path
def outer(x,y):
    return [[a*b for b in y] for a in x]
def cn(A,B):
    # Conjugate A tensor B by CNOT and trace out its control.
    V=[[A[i//2][j//2]*B[i%2][j%2] for j in range(4)] for i in range(4)]
    P=[0,1,3,2]
    return [[math.fsum(V[P[a+u]][P[b+u]] for u in (0,2)) for b in range(2)] for a in range(2)]
def norm(A):
    # Square of the sum of singular values is Frobenius squared plus twice absolute determinant.
    return math.sqrt(sum(abs(y)**2 for row in A for y in row)+2*abs(A[0][0]*A[1][1]-A[0][1]*A[1][0]))
def sub(A,B):
    return [[a-b for a,b in zip(x,y)] for x,y in zip(A,B)]
def bits():
    results=[]
    for r in [0,.02,.1,.2,.4,.5,.8,.9,.98,1]:
        x=math.sqrt(1-r*r)
        v=[math.sqrt((1+r)/2), math.sqrt((1-r)/2)]
        for label,f in [('pure',1),('partial',.41),('diagonal',0)]:
            A=[outer(p,p) for p in [v,v[::-1]]]
            for a in A:a[1][0]*=f;a[0][1]*=f
            d=norm(sub(*A))/2
            errors=[norm(sub(cn(A[i],A[j]),A[i^j]))/2 for i,j in itertools.product(range(2),repeat=2)]
            assert abs(d-r)<1e-12 and max(abs(e-d*(1-d)/2) for e in errors)<1e-12
            assert abs(norm(sub(cn(*A),A[1]))/2-max(errors))<1e-12
            results.append(dict(r=r,family=label,purity=(1+r*r+f*f*x*x)/2,error=max(errors)))
    return results
def cyclic(q,m,eta):
    # Diagonal label encoding of a mod m in a q-label alphabet, q divisible by m.
    assert q%m==0
    arr=[[(1-eta)/m+eta*(i%m==x) for x in range(m)] for i in range(q)]
    def con(a,b):
        return [sum(a[z]*b[(y-z)%m] for z in range(m)) for y in range(m)]
    def tv(a,b):
        return sum(abs(x-y) for x,y in zip(a,b))/2
    e=max(tv(con(a,b),arr[(i+j)%q]) for i,a in enumerate(arr) for j,b in enumerate(arr))
    assert abs(e-(1-1/m)*eta*(1-eta))<1e-12
    modes=[sum(abs(sum(cmath.exp(-1j*math.tau*i*k/q)*arr[i][x] for i in range(q))/q) for x in range(m)) for k in range(q)]
    assert all(d*(1-d)<=2*e+1e-12 for d in modes)
    h=(1-math.sqrt(1-8*e))/2
    H=[k for k,v in enumerate(modes) if v>.5]
    assert all((k+j)%q in H for k in H for j in H)
    n=len(H)
    assert n==(m if eta>.5 else 1)
    avg=[sum(a[x] for a in arr)/q for x in range(m)]
    pooled=[[sum(arr[i][x] for i in range(y,q,n))*n/q for x in range(m)] for y in range(n)]
    pgm=sum(sum(p[x]**2/(n*avg[x]) for x in range(m)) for p in pooled)/n
    assert pgm+1e-12>=(1+(n-1)*(1-h)**2)/n and n*pgm<=m+1e-12
    return dict(q=q,encoded=m,contrast=eta,error=e,high_modes=n,PGM=pgm)
def main():
    binary=bits()
    c=[cyclic(q,m,eta) for q in [2,6,12,24] for m in range(1,q+1) if q%m==0 for eta in [0,.02,.08,.92,.98,1]]
    print(len(binary),len(c))
    Path(__file__).with_suffix('.json').write_text(json.dumps(dict(binary=binary,cyclic=c),indent=2)+'\n')
if __name__=='__main__':main()
