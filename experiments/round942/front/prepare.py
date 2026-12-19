from scan import *
sys.path.insert(0,"../../round734/local")
import rotor
_,L,_,_=rotor.graph(4)
_,q=rotor.run(L,np.tile([0,2],(N,1)),np.zeros(N,int))
def fold(x):
    word=np.r_[x,0,x[::-1]]
    v=np.array([0,idx[0,0]])
    return T[moves[word[None,:],v[:,None]].ravel()]
rot=fold(moves[q,np.argmin(moves[q[0]])])
with open('words.txt','w') as f:
 for a in [tour,pal(),pal()[:251],rot,rot[:501]]:
    n=len(a)
    print('length, harmonic max, harmonic(mean inverse) ',n,np.max(1/np.sqrt((1/a).mean(0))),1/np.sqrt((1/a).mean(0)).mean())
    x=np.linspace(.0001,.12,121)
    z=np.array([1/det(np.roll(a,k,axis=0),np.r_[0,x]) for k in (range(0,125,5) if n==125 else [0])])
    score=np.min((z[:,:,0:1]-z[:,:,1:])/x**2,axis=2)
    print('score',score.max(0).min())
    for j,r in enumerate(a.T):
        print(n,j,*np.rint(400*np.roll(r,5*score[:,j].argmax())).astype(int), file=f)
