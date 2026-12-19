from floquet import *
import tempfile,struct
def prepare(M=20):
    with tempfile.TemporaryDirectory() as path:
        p=Path(path)/'mat'
        sp=spectral(M,p)
        E=[complex(x,y) for x,y in struct.iter_unpack('dd',p.read_bytes())]
    n=M*M
    u=sp['profile']['logprofile']
    carrier0=[];carrier1=[];tag=[]
    for j in range(n):
        x=m.remainder(j%M,M);y=m.remainder(j//M,M)
        carrier0.append(m.exp(-.5*a*(x*x+y*y)))
        carrier1.append(m.exp(u[j%M]+u[j//M]))
        tag.append(cmath.exp(-.5*m.hypot(a,B/2)*(x*x+y*y)-.5j*B*x*y))
    C=[]
    for j in range(n):
        C.append(sum(E[n*j+i].conjugate()*tag[i] for i in range(n)))
    def variant(predicate):
        q=[0j]*n
        for j,D in enumerate(sp['values']):
            if predicate(j,D):
                for i in range(n):q[i]+=E[n*j+i]*C[j]
        f=m.sqrt(sum(abs(z)**2 for z in tag)/sum(abs(z)**2 for z in q))
        return [z*f for z in q]
    sel=min(range(n),key=lambda i:abs(sp['values'][i]-4.332249067017078))
    profiles=[tag,variant(lambda j,D:j!=sel),variant(lambda j,D:not 4.1<D<4.5),variant(lambda j,D:j==0)]
    return carrier0,carrier1,profiles
if __name__=='__main__':
    c0,c1,T=prepare()
    with open(root/'intervention.txt','w') as f:
        print(20,file=f)
        for x in range(400):print(c0[x],c1[x],*[q for v in T for q in [v[x].real,v[x].imag]],file=f)
        for ep in [3e-5,.01]:
            for c in [1,0]:
                for j in [3,0,1,2]:
                    for v in [0,.4]:print(241,4,1200,v,ep,20,c,j,file=f)
