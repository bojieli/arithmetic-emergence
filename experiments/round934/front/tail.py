from common import *
sys.path.insert(0,'../../round734/local')
import rotor
_,L,_,_=rotor.graph(4)
_,q=rotor.run(L,np.tile([0,2],(N,1)),np.zeros(N,int))
def test(X,lev):
    word=np.r_[X,0,X[::-1]]
    v=np.array([0,idx[0,0]])
    for j in range(lev):
        v=moves[word[None,:],v[:,None]].ravel()
    h=period/len(v)
    positive=[];negative=[];s=[];b0=.45
    for g in range(N):
        w=1/np.sqrt(T[v,g]);s.append(1/w.mean())
        z=h*(np.cumsum(w/w.mean())-np.arange(1,len(w)+1))
        positive.append(z.max());negative.append(z.min())
    B=(max(positive)-min(negative))/2
    rt=max(s)
    for beta in [1.,10.,100.,1/np.sqrt(B)]:
        xx=beta*h*rt/(2*b0)
        cap=rt*np.sinh(xx)/xx+2*np.sinh(beta*B)/beta
        print(len(v),h,rt,B,beta,cap)
for i in [1,2]:
    test(tourpath[:,0],i)
    test(moves[q,np.argmin(moves[q[0]])],i)
