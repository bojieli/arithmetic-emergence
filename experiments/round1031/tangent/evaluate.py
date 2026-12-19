from calibrate import *
def test(name,q):
 a=rest(q);t=np.arange(2185)
 if name in ('single','double'):
  root='1027/rate' if name=='single' else '1028/asymmetric'
  z=np.load(f'../../round{root}/{q}.npz')
  u=lambda st,w:np.sin(np.pi*np.clip((t-st)/w,0,1))**6
  b=u(240,560) if name=='single' else u(240,760)-1.25*u(580,280)
  return a,z['1'],z['-1'],E*b
 root='1008/joint' if name=='joint' else '1002/restore'
 z=np.load(f'../../round{root}/loaded_{q}_0.0625.npz')
 b=np.load('../../round'+('1008/joint' if name=='joint' else '999/common')+'/drive.npz')['b'][:len(t)]
 return a,z['1.0'],z['-1.0'],E*b
def evaluate(n):
 C=np.load(f'cal{n}.npy')
 emp=np.load('../../round1027/rate/coef.npy')
 for name in ['single','double','joint','common']:
  for sched in ['dense','random']:
   R=[]
   for q in ('lp' if name=='joint' else 'lmp'):
    k='lmp'.index(q)
    a,p,m,b=test(name,q)
    for sign,z in [(1,p),(-1,m)]:
     ix=indices(len(b),sched,1027)
     y,H,t=record(a,z,b*sign,ix)
     beta=np.vstack([np.zeros(54),C[k],emp[k]])
     delta=H[:,:54]@beta.T
     assert np.min(np.diff(y[:,None]-delta,axis=0))>0
     errs=(t[:,None]-delta)*1e6
     late=(ix>=2096)&(ix<=2176)
     v=np.stack([(errs**2).mean(0),errs[late].mean(0)])
     R.append(v)
     print(name,sched,q,sign,np.sqrt(v[0]).round(2),v[1].round(2))
   R=np.array(R)
   print('overall',name,sched,np.sqrt(R[:,0].mean(0)).round(2),abs(R[:,1]).mean(0).round(2))
if __name__=='__main__':evaluate(int(sys.argv[1]) if len(sys.argv)>1 else 4)
