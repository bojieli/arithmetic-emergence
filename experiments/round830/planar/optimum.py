from grid import *
from ensemble import moves
from fractions import Fraction
from math import lcm
from ensemble import fast
def enumerate_loops(n):
    # All starting offsets are equivalent for a single line by right translation.
    seq=np.array(list(product(range(4),repeat=n)),int)
    p=np.zeros((len(seq),n+1),int)
    for i in range(n):p[:,i+1]=idx[seq[:,i],p[:,i]]
    loops=p[p[:,-1]==0,:-1]
    # group by empirical frequencies
    h=np.unique(np.sort(loops,axis=1),axis=0)
    z=(1/(1/T[h]).mean(axis=1)).mean(1)
    # Exact comparison using b = a²/400, a in {9,13,18,22,29}.
    a=np.rint(20*np.sqrt(T)).astype(np.int64)
    assert np.max(abs(T-a**2/400))<1e-14
    H=lcm(*(int(x)**2 for x in np.unique(a)))
    costs=(H//(a*a))[h].sum(1)
    ranks=[sum((Fraction(int(n*H),int(400*N*x)) for x in row),Fraction()) for row in costs]
    least=min(ranks)
    assert abs(float(least)-z.min())<1e-12 and ranks[z.argmin()]==least
    print('exact ties',ranks.count(least),'runner up margin',float(min(x for x in ranks if x>least)-least))
    lo=z.min()
    best=h[z.argmin()]
    paths=loops[np.all(np.sort(loops,axis=1)==best,axis=1)]
    print(n,'closed',len(loops),'counts',len(h),'optima count',np.sum(z<lo+1e-13),'Kmin',lo,'example',paths[0])
    return paths[0],lo
def align(n):
    p,k=enumerate_loops(n)
    d=1/(1/T[p]).mean(0)
    y=d[moves.T]
    isotropy=np.array([np.median(abs(np.sqrt(v)-np.sqrt(d))/np.sqrt((v+d)*.5)) for v in y])
    for label,q in [('same',0),('worst',np.argmax(isotropy)),('one-load',0)]:
        path=np.empty((2,n,n),int)
        path[0]=p[:,None]
        path[1]=moves[p,q][None,:] if label!='one-load' else np.array([0,idx[0,0]]*(n//2))[None,:]
        A,G,S=solve(n,path.ravel())
        audit(n,path.ravel(),A,S)
        assert abs(A.mean(0)[0,0]-k)<1e-10
        if label!='one-load': assert abs(A.mean(0)[1,1]-k)<1e-10
        for angle in [0,np.pi/4,np.pi/2]:
            e=np.array([np.cos(angle),np.sin(angle)])
            d1=fast(e@A@e)
            print(label,angle,'W RMS allworst',d1[3],d1[9])
        print(label,'y right translate' ,q,'K',A.mean(0).ravel(),'gap mean',gap(A.mean(0)),'median gap',np.median(gap(A)),'max gap',gap(A).max(),'speed range',np.linalg.eigvalsh(A).min()**.5,np.linalg.eigvalsh(A).max()**.5)
if __name__=='__main__':
 for n in [6,8]:align(n)
