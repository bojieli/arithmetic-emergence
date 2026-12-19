"""CPU-only, independent magnetic-cell and stress calculations."""
from pathlib import Path
from math import sin,cos,sqrt,tau,pi,atan2,exp,asin
from itertools import product
import cmath,json,math
def cis(x):return cmath.exp(1j*x)
K0=.20890894205034952
D=1.00000926927
def diag(B):
    # Realify a small Hermitian block. Cyclic Jacobi gives paired eigenvalues.
    M=([[v.real for v in r]+[-v.imag for v in r] for r in B]+
       [[v.imag for v in r]+[v.real for v in r] for r in B])
    n=len(M)
    for _ in range(60):
        err=0.
        for i in range(n):
            for j in range(i):
                a,b,t=M[i][i],M[j][j],M[i][j]
                err=max(err,abs(t))
                if abs(t)<1e-13:continue
                theta=.5*atan2(2*t,b-a)
                c,s=cos(theta),sin(theta)
                for l in range(n):
                    if l not in (i,j):
                        x,y=M[l][i],M[l][j]
                        M[l][i]=M[i][l]=c*x-s*y
                        M[l][j]=M[j][l]=s*x+c*y
                M[i][i],M[j][j]=c*c*a+s*s*b-2*c*s*t,s*s*a+c*c*b+2*c*s*t
                M[i][j]=M[j][i]=0.
        if err<1e-11:break
    vals=sorted(M[i][i] for i in range(n))
    assert err<1e-10 and max(abs(a-b) for a,b in zip(vals[::2],vals[1::2]))<1e-9
    return vals[::2]
sites=list(product(range(5),repeat=2))
def I(x,y):return x%5*5+y%5
def operator(r,w):
    def hop(x,y,c):
        dx,dy=dict(X=(1,0),Y=(0,1),W=(0,0))[c]
        return (x+dx)%5,(y+dy)%5,cis((tau*r*x/5 if c=='Y' else w if c=='W' else 0))
    def add(row,i,z):row[i]=row.get(i,0)+z
    G=[];C=[]
    for c in 'XYW':
        for x,y in sites:
            a,b,z=hop(x,y,c)
            row={I(x,y):-1.}
            add(row,I(a,b),z);G.append(row)
    eight='XXYxyyxY XXyxYYxy XYXyxYxy XYxYXyxy'.split()
    ten='XXXYYxxyxy XXXYxYxxyy XXXyxyxxYY XXXyyxxYxY XXYYYxyxyy XXYYxYxyyy XXyyxyxYYY XXyyyxYxYY'.split()
    for word in ['XWxw','YWyw']+eight+ten:
        weight={4:1.,8:2/15,10:.005}[len(word)]
        for x,y in sites:
            row={}
            z=sqrt(weight)
            for c in word:
                j='XYW'.index(c.upper())
                if c.isupper():
                    add(row,25*j+I(x,y),z)
                    x,y,q=hop(x,y,c);z*=q
                else:
                    x,y=(x-(c=='x'))%5,(y-(c=='y'))%5
                    z*=hop(x,y,c.upper())[2].conjugate()
                    add(row,25*j+I(x,y),-z)
            C.append(row)
    vrot=[(I(-y,x),cis(-tau*r*x*y/5)) for x,y in sites]
    erot=[]
    for j in range(3):
        for x,y in sites:
            k,z=vrot[I(x,y)]
            erot.append([(25+k,z),(I(-y-1,x),-z),(50+k,z)][j])
    return G,C,vrot,erot
def rotation_basis(T,s):
    n=len(T);seen=set();vecs=[]
    for i in range(n):
        if i in seen:continue
        j=i;v=[0j]*n;q=1.
        for h in range(4):
            v[j]+=q;seen.add(j)
            j,z=T[j];q*=1j**s/z
        norm=sqrt(sum(abs(t)**2 for t in v))
        if norm>1.e-9:
            assert max(abs(z*v[j]-1j**s*v[l]) for l,(j,z) in enumerate(T))<1e-10
            vecs.append([t/norm for t in v])
    return vecs
def apply(M,v):return [sum(z*v[j] for j,z in row.items()) for row in M]
def normal(M,n):
    L=[[0j]*n for _ in range(n)]
    for row in M:
        for i,a in row.items():
            for j,b in row.items():L[i][j]+=a.conjugate()*b
    return L
def spectrum(M,T):
    n=len(T);L=normal(M,n)
    # Compare L and T* L T in the entire basis before restriction.
    err=max(abs(L[k][l]-a.conjugate()*L[i][j]*b)
            for i,(k,a) in enumerate(T) for j,(l,b) in enumerate(T))
    assert err<1.e-10
    blocks=[]
    for s in range(4):
        V=rotation_basis(T,s)
        sparse=[[(j,z) for j,z in enumerate(v) if z] for v in V]
        mat=[[sum(L[i][j]*a.conjugate()*b for i,a in u for j,b in v)
              for v in sparse] for u in sparse]
        ev=diag(mat)
        assert min(ev)>-1e-10
        blocks.append(dict(s=s,size=len(ev),zeros=sum(t<1e-9 for t in ev),
                           positive_min=min(t for t in ev if t>1e-9)))
    return blocks,err
def tile(r,w):
    G,C,T,U=operator(r,w)
    ident=max(abs(a) for i in range(25) for a in apply(C,[row.get(i,0.) for row in G]))
    assert ident<1.e-11
    scalar,se=spectrum(G,T)
    edge,ee=spectrum(C,U)
    for v,h in zip(scalar,edge):
        if not w:v['min_positive_rest']=sqrt(v['positive_min']*D*K0)
        h['gradient_rank']=v['size']-v['zeros']
        h['flat']=h['zeros']-h['gradient_rank']
        h['positive_count']=h['size']-h['zeros']
        assert h['flat']==int(not r and not w and h['s']!=2)
    return dict(r=r,w=w,CG=ident,rotation_error=max(se,ee),scalar=scalar,edge=edge)
tiles=[tile(r,0.) for r in range(5)]+[tile(0,tau/50)]

# R128: explicit periodic lifts and exact S,B filters.
def test_bonds():
    verts=list(product(range(10),range(10),range(10),range(5)))
    def idx(x,y,w,z):return ((x%10*10+y%10)*10+w%10)*5+z%5
    def hop(x,y,w,z,n):return (idx(x+n,y,w,z),idx(x,y+n,w,z+n*x),idx(x,y,w+n,z))
    forward={n:[hop(*v,n) for v in verts] for n in (1,4,5)}
    R=[idx(-y,x,w,z-x*y) for x,y,w,z in verts]
    for n,js in forward.items():
        for i,(a,b,c) in enumerate(js):
            assert R[a]==js[R[i]][1] and js[R[b]][0]==R[i] and R[c]==js[R[i]][2]
    eps=.25
    def bond(u):
        t=K0*eps**2
        P=[sum(u[i:i+5])/5 for i in range(0,len(u),5) for _ in range(5)]
        S=P[:]
        for n,k in [(1,t),(5,1+K0-t)]:
            for i,row in enumerate(forward[n]):
                for j in row:
                    q=k*(P[i]-P[j])/(12*(1+K0))
                    S[i]-=q
                    S[j]+=q
        B=[a-b+c for a,b,c in zip(u,P,S)]
        components=[[0.]*len(u) for _ in range(3)]
        for n,k in [(1,.8*t),(4,.2*t)]:
            for i,row in enumerate(forward[n]):
                for d,j in enumerate(row):
                    q=.5*k*(B[i]-B[j])**2
                    components[d][i]+=q
                    components[d][j]+=q
        return components
    rows=[]
    for name,v in [
            ('neutral',[cos(tau*w/10)+.18*(-1)**(x+y+w) for x,y,w,z in verts]),
            ('massive_x',[sin(tau*x/5) for x,y,w,z in verts]),
            ('massive_y',[sin(tau*y/5) for x,y,w,z in verts]),
            ('charged',[cos(tau*(z+2*x+w)/5) for x,y,w,z in verts])]:
        values=bond(v)
        rotated=bond([v[i] for i in R])
        err=max(abs(rotated[a][i]-values[b][j]) for a,b in enumerate((1,0,2)) for i,j in enumerate(R))
        x,y,w=[math.fsum(u)/len(v) for u in values]
        rows.append(dict(name=name,rotation_error=err,iso=x+y+w,xx_minus_yy=x-y,axes=[x,y,w]))
        assert err<1e-13
    assert abs(rows[1]['iso']-rows[2]['iso'])<1.e-13 and abs(rows[0]['xx_minus_yy'])<1.e-13
    return rows
def axial():
    # For axial neutral waves the only nonzero field-strength terms are XW,YW.
    w=tau/50
    G,C,T,U=operator(0,w)
    stiff=normal(C,75)
    k=2*sin(w/2)
    modes=[[float(j//25==i) for j in range(75)] for i in (0,1)]
    error=max(abs(sum(a*b for a,b in zip(row,v))-k*k*x)
              for v in modes for row,x in zip(stiff,v))
    div=max(abs(sum(row.get(i,0).conjugate()*x for row,x in zip(G,v))) for v in modes for i in range(25))
    assert max(error,div)<1.e-12
    def local_h(P,Dw,s,angle):
        def metric(q,a):
            x,y=q
            return .5*(math.cosh(2*a)*(x*x+y*y)+math.sinh(2*a)*((x*x-y*y)*cos(angle)+2*x*y*sin(angle)))
        return metric(P,s)+metric(Dw,-s)
    def stress(P,Dw):
        h=1e-5
        return [-(local_h(P,Dw,h,a)-local_h(P,Dw,-h,a))/(2*h) for a in (0,pi/2)]
    # Axial continuous-time lattice Hamiltonian. x,y site momenta and edge
    # differences are compared after a spatial sum, with RMS unit normalization.
    p=[sqrt(2)*cos(w*j) for j in range(50)]
    a=[sqrt(2)*sin(w*j)/k for j in range(50)]
    da=[a[(i+1)%50]-x for i,x in enumerate(a)]
    assert abs(sum(x*x for x in p)/50-1)<1e-12 and abs(sum(x*x for x in da)/50-1)<1e-12
    test=[]
    for j in range(16):
        a=tau*j/16
        pol=cos(a),sin(a)
        # Synchronous electric maximum and zero A. Magnetic comparison has unit D_w A.
        electric=stress(pol,(0.,0.))
        magnetic=stress((0.,0.),pol)
        vals=[stress(tuple(t*v for v in pol),tuple(s*v for v in pol)) for t,s in zip(p,da)]
        traveling=[sum(c)/50 for c in zip(*vals)]
        assert max(abs(x+y) for x,y in zip(electric,[cos(2*a),sin(2*a)]))<1e-9
        assert max(abs(x+y) for x,y in zip(electric,magnetic))<1e-9
        assert max(map(abs,traveling))<1e-10
        test.append(dict(angle=a,standing=electric,magnetic=magnetic,traveling=traveling))
    return dict(k=w,stiffness=k*k,frequency=k,stepped_frequency=10*asin(.1*k),Gauss=div,stiffness_error=error,stress=test)
def limit():
    # Cover all scalar fast axial harmonics. Only r=0,l=0 is massless.
    count=[0]*4
    zero=[0]*4
    mins=[float('inf')]*4
    for t in tiles[:5]:
        for v in t['scalar']:
            s=v['s']
            for j in range(5):
                count[s]+=v['size']
                if j==0:zero[s]+=v['zeros']
                lam=4*sin(pi*j/5)**2
                if j==0 or not v['zeros']:lam+=v['positive_min']
                mins[s]=min(mins[s],sqrt(D*K0*lam))
    assert count==[175,150,150,150] and zero==[1,0,0,0]
    return dict(count=count,zero=zero,min_positive=mins)
def scalar_projection():
    # Rotation character content of two temporal quadratures and of a massive doublet.
    _,_,T,_=operator(0,0)
    def weight(v):
        def rotate(x):return [u*x[j] for j,u in T]
        y=v[:]
        comps=[[0j]*25 for _ in range(4)]
        for l in range(4):
            for s in range(4):
                for i,t in enumerate(y):comps[s][i]+=t*1j**(-l*s)/4
            y=rotate(y)
        return [sum(abs(x)**2 for x in u)/sum(abs(x)**2 for x in v) for u in comps]
    a=weight([1.]*25)
    b=weight([1j]*25)
    c=weight([sin(tau*x/5)+1j*sin(tau*y/5) for x,y in sites])
    assert a==b==[1.,0.,0.,0.] and abs(c[1]+c[3]-1.)<1e-12
    return dict(real=a,imaginary=b,control=c)
out=dict(tiles=tiles,scalar=limit(),projection=scalar_projection(),bonds=test_bonds(),edge=axial())
print(out['scalar'],out['bonds'],out['edge']['Gauss'])
Path(__file__).with_name("results.json").write_text(json.dumps(out,indent=2)+'\n')
