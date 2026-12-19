from run import *
for fam in ('pure','mixed'):
 for w in (.394591845,.407):
  A=profile(fam,w,np.array([0.,1.]))
  X=sample(A,0)[0][...,0]
  print(fam,w,'origin acceleration difference W1',-(np.sqrt(5)/8*X*(X-X.mean(-1,keepdims=True)))[0,0,0])
  for h,S,N in ([(1,100,160),(1,200,160),(.5,200,160),(1,400,320)] if w<.4 else [(1,100,160)]):
   for k in (1,2):
    print('probe',h,S,k,*[np.load(f'traces/{fam}_{w}_{h}_140_{S}_{N}_{k}_{m}_0.npz')['y'][10,6] for m in (0,1)])
