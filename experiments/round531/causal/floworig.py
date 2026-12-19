import sys
sys.path.insert(0,'../../round495/flow')
from flow import *
def orig():
    W=np.zeros((3,3,3,3))
    for i,j,k in product(range(-2,3),repeat=3):
        l=(-i-j-k+2)%5-2
        W[abs(i),abs(j),abs(k),abs(l)]+=171/32/25/(1+(i!=0))
    return W
def run():
    for label,W in [('orig',orig()),('rev',weights())]:
        H=W.sum((2,3))
        print(label,'H',H)
        L=np.diag(H.sum(1))-H
        print('decay',np.linalg.eigvals(L*loop**2/6),'finite difference',abs(jac(W)+L*loop**2/6).max())
        if label=='orig':
            assert np.allclose(H,np.ones((3,1))@np.array([[1,2,2]])*(171/160))
        for c in ([1.,.8,1.2],[1.,1.2,.8],[1,.9,1.1],[1.,1.,1.]):
            v=np.array(c)
            d=drift(v,W)
            assert np.max(abs(d-drift(v,W,n=64)))<1e-14
            x=solve_ivp(lambda t,x:drift(np.sqrt(x),W),(0,40),v*v,rtol=1e-11,atol=1e-13)
            f=np.sqrt(x.y[:,-1])
            bound=np.exp(-loop*937.5*v.max()**3/(12*125*v.min()**6))
            print('initial',c,'squared-speed drift',d,'frozen at 40',f,'contraction floor',bound)
    # Independent direct internal vertex contraction on a six-regular local star.
    # For center output z, each internal leg spans center and six neighboring triples.
    # Sample twisted offsets on each edge. Enumerate all three partner pairings.
    Q=np.exp(2j*np.pi*np.outer(np.arange(-2,3),np.arange(5))/5)/np.sqrt(5)
    for offsets in [(0,0,0,0,0,0),(0,0,1,-1,0,0),(0,0,2,-2,0,0)]:
        W=np.zeros((3,3,3,3))
        for i,j,k,l in product(range(-2,3),repeat=4):
            a,b,c,d=Q[[i+2,j+2,k+2,l+2]]
            norm=abs((a*b*c*d).sum()*3*.75)**2
            for s in offsets:
                for friend,x,y in [(b,c,d),(c,d,b),(d,b,c)]:
                    norm+=abs((a*friend*np.roll(x*y,-s)).sum()/8)**2
            W[abs(i),abs(j),abs(k),abs(l)]+=norm/(1+(i!=0))
        print('vertex error',offsets,np.max(abs(W-orig())))
        assert np.allclose(W,orig())
if __name__=='__main__':run()
