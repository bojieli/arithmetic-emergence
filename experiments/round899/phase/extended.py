from score import *
z=np.load('../../round902/roundtrip/pilot1.0_0.125.npz')
def age1(a,y):
 def mode(x):return x.reshape(len(x),25,5)@np.exp(4j*np.pi*np.arange(5)/5)/5
 a,y=mode(a),mode(y)
 ip=lambda a,b:np.sum(a[:-1].conj()*b[1:],axis=1)
 ref=ip(a,a)
 ph=np.r_[0,np.cumsum(np.angle(ref))]
 b=a[:721]
 dp=np.r_[0,np.cumsum(np.imag((ip(b,y)+ip(y,b))/ref[:720]))]
 return dp*CubicSpline(ph,np.arange(len(a)))(ph[:721],1)
for j in range(5):
 v=np.load(f'shift{j}.npz')
 assert abs(v['A']-z['A'][:721]).max()<1e-11
 y=1e6*(age1(z['A'][:,1],v['Y'][:,3])-age1(z['A'][:,0],v['Y'][:,1]))
 if j==0: print('difference vs R902',abs(y-1e6*(z['R'][1,0,1,:721]-z['R'][0,0,1,:721])).max())
 x=(age(j,'m',1)-age(j,'l',1))*1e6
 print(j,'corrected prediction',slopes(y),'error',slopes(y-x))
