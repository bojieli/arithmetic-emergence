from sample import *
def curves(p,X,t,steps=2):
 word=np.r_[X,0,X[::-1]]
 b=T[word]
 n=len(word)
 g=np.zeros((len(t),125,2,2))
 f=np.broadcast_to(np.eye(2),g.shape).copy()
 for r in (1/b):
    g+=f[:,:,0,:,None]*f[:,:,0,None,:]
    f[:,:,1]-=t[:,None,None]*f[:,:,0]
    g+=r[None,:,None,None]*f[:,:,1,:,None]*f[:,:,1,None,:]
    f[:,:,0]+=t[:,None,None]*r[None,:,None]*f[:,:,1]
 for m in range(2,steps+1):
    g1=np.zeros_like(g)
    f1=np.broadcast_to(np.eye(2),g.shape).copy()
    for i in word:
       g1+=f1.swapaxes(2,3)@g[:,moves[i]]@f1
       f1=f[:,moves[i]]@f1
    g,f=g1,f1
    d2=np.sqrt(np.linalg.det(g))/n**m
    print(n,m,'avg speed bound',np.max(1/d2.mean(1)),np.min(1/d2.mean(1)),t[(1/d2.mean(1)).argmax()])
    print('at zero',np.max(1/d2[0]),1/d2[0].mean())
    print('min avg growth',np.min((d2[1:].mean(1)-d2[0].mean())/t[1:]**2))
    print('min individual growth',np.min((d2[1:]-d2[0])/t[1:,None]**2))
    print('min avg vs c',np.min(d2[1:].mean(1)-1/c))
    print('tail',1/d2.mean(1)[::20])
if __name__=='__main__':
 sys.path.insert(0,'../../round734/local')
 import rotor
 _,L,_,_=rotor.graph(4)
 _,q=rotor.run(L,np.tile([0,2],(N,1)),np.zeros(N,int))
 for x in [tourpath[:,0],moves[q,np.argmin(moves[q[0]])]]:
    curves(None,x,np.linspace(0,.0006,241))
