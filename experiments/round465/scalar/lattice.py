from bound import *
from itertools import combinations_with_replacement
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import spsolve
def test(h,L,B=2,a=.005):
    P,sol=bound(B,a,32,1e-8)
    nodes=[x for x in combinations_with_replacement(range(L),3) if sum(x)%2==0 and x[0]**2+x[1]**2+x[2]**2<L*L]
    N=len(nodes)
    ix={x:i for i,x in enumerate(nodes)}
    n=np.array(nodes)
    R=np.linalg.norm(n,axis=1)*h
    e=np.array([[1,1,0],[1,-1,0],[1,0,1],[1,0,-1],[0,1,1],[0,1,-1]])
    nbr=np.sort(abs(n[:,None,:]+np.vstack([e,-e])[None,:,:]),axis=2).reshape(-1,3)
    d=np.linalg.norm(nbr,axis=1)*h
    j=np.array([ix.get(tuple(x),N) for x in nbr])
    b=j==N
    i=np.repeat(np.arange(N),12)
    p=np.arange(N)
    vol=(2*h**3/(4*np.pi))*2**np.sum(n!=0,axis=1)*np.where(n[:,0]==n[:,2],1,np.where((n[:,0]==n[:,1])|(n[:,1]==n[:,2]),3,6))
    f,fp,g,gp=sol.sol(R*np.sqrt(a))
    u=f*a;s=g*a
    w2=P[3]**2
    A=P[0]
    D=1/(4*h*h)
    def row(q):return q.reshape(N,12).sum(axis=1)
    def Jact(x):
        return (vol*x).sum()
    for it in range(9):
        uj=np.r_[u,0][j]
        sj=np.r_[s,0][j]; sj[b]=-A/d[b]
        G=np.exp(B*(s[i]+sj))*D
        du=uj-u[i]
        m=np.exp(2*s)
        src=m*u*u+B*.5*row(G*du**2)
        c=Jact(src)
        R1=-row(G*du)+(m-w2)*u
        R2=-D*row(sj-s[i])+src
        res=np.r_[R1,R2,u[0]-a,A-c]
        if max(abs(res))<1.e-12:break
        entries=[]
        def add(q,r,v):entries.append(np.broadcast_arrays(q,r,v))
        def addj(q,r,v,offset):
            add(q[~b],r[~b]+offset,v[~b])
            if offset:add(q[b],2*N+1,-v[b]/d[b])
        add(p,p,row(G)+m-w2)
        addj(i,j,-G,0)
        add(p,N+p,2*m*u-B*row(G*du))
        addj(i,j,-B*G*du,N)
        add(p,2*N,-u)
        add(p+N,p,2*m*u-B*row(G*du))
        addj(i+N,j,B*G*du,0)
        add(p+N,N+p,12*D+2*m*u*u+.5*B*B*row(G*du**2))
        addj(i+N,j,-D+.5*B*B*G*du**2,N)
        add(2*N,0,1.)
        add(2*N+1,p,-vol*(2*m*u-B*row(G*du)))
        addj(i*0+2*N+1,j,-vol[i]*B*G*du,0)
        add(2*N+1,p+N,-vol*(2*m*u*u+.5*B*B*row(G*du**2)))
        addj(i*0+2*N+1,j,-vol[i]*.5*B*B*G*du**2,N)
        add(2*N+1,2*N+1,1.)
        x,y,v=[np.concatenate([np.atleast_1d(col) for col in group]) for group in zip(*entries)]
        mat=coo_matrix((v,(x,y)),shape=(2*N+2,)*2).tocsc()
        dz=spsolve(mat,-res)
        u+=dz[:N];s+=dz[N:2*N];w2+=dz[-2];A+=dz[-1]
    assert it<8 and min(u)>-1e-12
    E=Jact(w2*u*u-.5*s*src)
    print(h,L,N,it,max(abs(res)),A,np.sqrt(w2),s[0],A/P[0]-1,A/E-1,flush=True)
if __name__=='__main__':
    print('h L orbit_count updates max_res A omega s0 A/A_cont−1 A/E−1')
    for h,L in [(10,16),(5,32),(2.5,64),(5,40),(2.5,80)]:test(h,L)
