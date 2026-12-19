from evaluate import *
def verify(w,s):
 p=read(f'long{w}.ref')[0]
 inv=PchipInterpolator(p,np.arange(len(p)),extrapolate=False)
 ages=[]
 for sign in ['','-']:
  q,_,_,r=read(f'long{w}_{s}_{sign}.001.dat')
  assert len(q)==16025
  ages.append(inv(q[:16001]))
  assert min(r[5000:])>.05
 d=(ages[0]-ages[1])/2
 assert np.isfinite(d).all()
 print(w,'prefix',max(abs(d[:8001]-run('1_.1',w,s)[0])))
 return d
for s in [200,600]:
 print(s)
 a=np.array([verify(w,s) for w in [60,70,80]])
 d=a-.001*np.arange(16001)
 for i,j in [(5000,8000),(8000,11000),(10000,13000),(13000,16000),(5000,16000)]:
  rates=1e6*(d[:,j]-d[:,i])/(j-i)
  e=np.empty((3,8001));e[:,5000:]=d[:,j-3000:j+1]
  vals=[worst(x-y) for k,x in enumerate(e) for y in e[:k]]
  print(i,j,rates,'spread',np.ptp(rates),'max pair last 3000',max(abs(z[0]) for z in vals))
