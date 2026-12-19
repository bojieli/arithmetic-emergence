from score import *
from bias import correct,debias
x=np.load(folder/'blind.npz')['raw']
c=Range()
def subfit(t,q='both'):
 choose={'both':[0,1],'inner':[0],'outer':[1]}[q]
 W=c.wave.reshape((3,680,2,2,15))[:,:,choose]
 qr=np.column_stack([w.reshape(-1,15) for w in W])
 Q,R=np.linalg.qr(qr,mode='reduced')
 z=Q.T@np.diff(t[:,choose],axis=0).ravel()*1e6
 def obj(p):
    return R@np.kron(c.weights(p[0]),c.feat(p[1:]))-z
 D=c.fit(t)[0]
 p=least_squares(obj,np.r_[D,0,0,0,0],bounds=(np.r_[250,[-np.inf]*4],np.r_[305,[np.inf]*4])).x
 return p[0]
for i,t in enumerate(x.transpose(3,0,1,2)):
 vals=np.array([subfit(t,k) for k in ('both','inner','outer')])
 print(i,'D from different spheres',*vals,'error',*(vals-truth[i]),'debias',*(debias(vals)-truth[i]))
