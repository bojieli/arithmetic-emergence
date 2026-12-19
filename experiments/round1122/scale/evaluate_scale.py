import sys
sys.path.insert(0,'../../round1120/plateau')
from evaluate import *
for c in ['1_.1','.5_.05']:
 for w in [60,70,80]:
  root=c+'_'+str(w)
  p=read('../../round1118/pulse/'+root+'.ref')[0]
  inv=PchipInterpolator(p,np.arange(len(p)),extrapolate=False)
  for mode in range(4 if c=='1_.1' else 3):
   A=[]
   for sign in ['','-']:
    f=root+'_'+str(mode)+'_'+sign+'.001.dat'
    z=np.loadtxt(f)
    assert z.shape==(8001,11)
    q=np.fft.fft(z[:,1:].reshape(8001,2,5),axis=2)[:,:,1]
    phase=-np.unwrap(np.angle(q),axis=0)
    phase-=phase[0].copy()
    ages=inv(phase).T
    assert np.isfinite(ages).all()
    A.append(ages-t)
   if mode==3:
    err=max(max(abs(a[1])) for a in A)
    print(root,'symmetry age error',err)
    assert err<1e-6
    continue
   d=(A[0]-A[1])/2-.001*t
   e=(A[0]+A[1])/2
   print(root,mode,*[round(v,6) for a,b in zip(d,e) for v in (rate(a),worst(a)[0],worst(b)[0])])
