"""CPU only, standard library Python 3. Enumerate closed faces and diagonalize their exact magnetic cells."""
import cmath,math,json
from collections import Counter
from pathlib import Path
from math import pi,tau,sin,cos,sqrt,asin
def canon(w):return min(v[i:]+v[:i] for v in (w,w[::-1].swapcase()) for i in range(len(w)))
def walk(n):
    def step(w,x,y,z):
        if abs(x)+abs(y)>n-len(w):return
        if len(w)==n:
            if not z%5 and w[-1]!=w[0].swapcase():yield (w,z)
            return
        for a,dx,dy in zip('XYxy',(1,0,-1,0),(0,1,0,-1)):
            if w and w[-1]==a.swapcase():continue
            yield from step(w+a,x+dx,y+dy,z+x*dy)
    return list(step('',0,0,0))
words={n:walk(n) for n in (2,4,6,8,10)}
eight=sorted({canon(w) for w,z in words[8]})
ten=sorted({canon(w) for w,z in words[10] if z})
assert len(eight)==4 and len(ten)==8 and all(not words[n] for n in (2,4,6))
assert all(canon(w) in eight for w in ('YxyXYXyx','XYxYXyxy'))
faces=[('XWxw',1.),('YWyw',1.)]+[(w,2/15) for w in eight]+[(w,1/200) for w in ten]
def at(a):return cmath.exp(1j*a)
def mat(r,kx,ky,kw,face_list):
    # X shifts the x-index on a magnetic cell, Y includes a clock phase.
    p=5 if r else 1
    G=[[0j]*p for _ in range(3*p)]
    phase=[[at(kx),at(ky+tau*r*x/5),at(kw)] for x in range(p)]
    for x in range(p):
        for j,a in enumerate(phase[x]):
            G[x+j*p][(x+(j==0))%p]+=a
            G[x+j*p][x]-=1
    C=[]
    for word,b in face_list:
        for x0 in range(p):
            x=x0;v=complex(sqrt(b));row=[0j]*(3*p)
            for letter in word:
                j='XYW'.index(letter.upper())
                if letter.isupper():
                    row[x+j*p]+=v
                    v*=phase[x][j]
                    x=(x+(j==0))%p
                else:
                    x=(x-(j==0))%p
                    v*=phase[x][j].conjugate()
                    row[x+j*p]-=v
            C.append(row)
    return G,C
def multiply(A,B):
    return [[sum(a*b for a,b in zip(row,col)) for col in zip(*B)] for row in A]
def adj(A):return [[v.conjugate() for v in row] for row in zip(*A)]
def normmax(A):return max(abs(x) for row in A for x in row)
def stiffness(C):return multiply(adj(C),C)
def spectrum(A):
    # Eigenvalues of the doubled real representation, diagonalized by cyclic Jacobi sweeps.
    H=[[z.real for z in v]+[-z.imag for z in v] for v in A]+[[z.imag for z in v]+[z.real for z in v] for v in A]
    n=len(H)
    for sweep in range(80):
        maxoff=0
        for i in range(n):
            for j in range(i+1,n):
                a,b,h=H[i][i],H[j][j],H[i][j]
                maxoff=max(maxoff,abs(h))
                if abs(h)<1e-13:continue
                th=math.atan2(2*h,b-a)/2
                s,c=sin(th),cos(th)
                for k in range(n):
                    if k!=i and k!=j:
                        u,v=H[k][i],H[k][j]
                        H[k][i]=H[i][k]=c*u-s*v
                        H[k][j]=H[j][k]=s*u+c*v
                H[i][i],H[j][j]=a*c*c+b*s*s-2*h*s*c,b*c*c+a*s*s+2*h*s*c
                H[i][j]=H[j][i]=0.
        if maxoff<1.e-12:break
    assert maxoff<1e-11
    vals=sorted(H[j][j] for j in range(n))
    assert all(abs(a-b)<1e-9 for a,b in zip(vals[::2],vals[1::2]))
    return vals[::2]
def predicted(x,y,w,beta=.4,gamma=1):
    h=4*(sin(x/2)**2+sin(y/2)**2)
    z=4*sin(w/2)**2
    def weight(u,v):
        return abs(1+at(u)+at(2*u)+at(v)+at(u+v))**2/25
    F=sum(weight(a*u,b*v) for a in (-1,1) for b in (-1,1) for u,v in ((x,y),(y,x)))/8
    return h+z,z+h*(beta*(h-16*sin(x/2)**2*sin(y/2)**2/3)+gamma*F)
def freq(x):return 10*asin(sqrt(max(x,0))/10)
def check():
    err=ident=0.
    maxev=0
    for i in range(10):
        for j in range(10):
            for k in range(9):
                xyz=tau*i/10,tau*j/10,tau*k/9
                G,C=mat(0,*xyz,faces)
                ident=max(ident,normmax(multiply(C,G)))
                for gamma,B in [(0,C[:6]),(1,C)]:
                    expected=sorted([0.,*predicted(*xyz,gamma=gamma)])
                    actual=spectrum(stiffness(B))
                    err=max(err,max(abs(a-b) for a,b in zip(expected,actual)))
                    maxev=max(maxev,max(actual))
    return dict(neutral_error=err,identity=ident,largest=maxev)
def charged():
    minval=100;maxval=0;ident=0;gap=100;count=0;product=0
    for r in range(1,5):
        for i in range(2):
            for j in range(2):
                for k in range(9):
                    G,C=mat(r,tau*i/10,tau*j/10,tau*k/9,faces)
                    ident=max(ident,normmax(multiply(C,G)))
                    v=spectrum(stiffness(C))
                    assert max(map(abs,v[:5]))<1e-10 and v[5]>1e-8
                    if k==0:
                        v0=v[5:]
                        gap=min(gap,spectrum(stiffness(C[:30]))[5])
                    pred=[q+4*sin(pi*k/9)**2 for q in v0]
                    product=max(product,max(abs(a-b) for a,b in zip(v[5:],pred)))
                    minval=min(minval,v[5])
                    maxval=max(maxval,v[-1])
                    count+=1
    return dict(representative_blocks=count,multiplicity=5,minval=minval,maxval=maxval,identity=ident,vertical_shift_error=product,eight_only_min=gap)
def scaling():
    samples=[]
    for m in (10,20,40,80,160,320,640):
        for label,vec in [('axis',(1,0,0)),('diagonal',(1,1,0)),('tilt',(1,1,1)),('vertical',(0,0,1))]:
            xyz=[tau*j/m for j in vec]
            k=sqrt(sum(x*x for x in xyz))
            pol,tor=predicted(*xyz)
            single=predicted(*xyz,gamma=0)[1]
            off=predicted(*xyz,beta=.5)[1]
            wrong=predicted(*xyz,gamma=2)[1]
            samples.append(dict(m=m,direction=label,k=k,first=freq(pol)/k,second=freq(tor)/k,
                            shortest=freq(single)/k,eight_perturbed=freq(off)/k,ten_doubled=freq(wrong)/k))
    return samples
unclosed=normmax(multiply(*reversed(mat(1,0,0,0,[('XYxy',1.)]))))
out=dict(eight=eight,ten=ten,words={k:dict(Counter(z for w,z in v)) for k,v in words.items()},
         fake_square_error=unclosed,neutral=check(),charged=charged(),dispersion=scaling())
print(out['neutral'],out['charged'],out['fake_square_error'])
print([w for w in out['dispersion'] if w['direction']=='axis'])
assert out['neutral']['neutral_error']<1e-9 and out['charged']['identity']<1e-10 and unclosed>1
def apply(M,x):
    return [sum(a*b for a,b in zip(row,x)) for row in M]
def inner(x,y):return sum(a.conjugate()*b for a,b in zip(x,y)).real
def dynamic(r,k):
    G,C=mat(r,*k,faces)
    L=stiffness(C)
    def vector(n):return [complex(cos(.27*j),sin(.57*j+.2)) for j in range(n)]
    now=vector(len(G))
    vel=apply(adj(C),vector(len(C)))
    old=[x-.2*v-.02*u for x,v,u in zip(now,vel,apply(L,now))]
    divergence=energy_error=0
    for i in range(301):
        rate=[5*(x-y) for x,y in zip(now,old)]
        divergence=max(divergence,max(map(abs,apply(adj(G),rate))))
        energy=.5*(inner(rate,rate)+inner(old,apply(L,now)))
        if not i:start=energy
        energy_error=max(energy_error,abs(energy/start-1))
        old,now=now,[2*x-y-.04*u for x,y,u in zip(now,old,apply(L,now))]
    assert divergence<1e-10 and energy_error<1e-10
    return dict(r=r,k=k,max_div=divergence,relative_energy=energy_error)
out['dynamic']=[dynamic(r,[tau/10,tau/10,tau/9]) for r in (0,1,2)]
def velocity(x,delta):
    def om(t):return freq(predicted(t,0.,0.)[1])
    return (om(x+delta)-om(x-delta))/(2*delta)
out['finite_group']=[dict(k=x,velocity=[velocity(x,h) for h in [1.e-4,1.e-5,1.e-6]]) for x in [.02,.5,1.,1.5,2.,2.5]]
print(out['dynamic'],out['finite_group'])
Path(__file__).with_name('results.json').write_text(json.dumps(out,indent=2)+'\n')
