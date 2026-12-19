exec(open('score.py').read().split('def score():')[0])
q,g,M=map(np.array,zip(*data()))
A=M[:,np.r_[:54,-1]][:,:,np.r_[:54,-1]]
for key in 'lmp':
 k='lmp'.index(key)
 source=q!=k
 vals=[]
 for lam in [1e-8,1e-6,1e-4,.01]:
  error=0
  for i in range(4):
   v=np.r_[fit(A[source&(g!=i)].mean(0),lam),-1.]
   error+=v@A[source&(g==i)].sum(0)@v
  vals.append((error,lam))
 lam=min(vals)[1]
 c=fit(A[source].mean(0),lam)
 for tag,s,a,x,b in cases('step'):
  if tag!=key:continue
  cal=np.vstack([a,np.load('extra_'+key+'.npy')])
  y,H,t=record(cal,x,b,np.arange(len(a)))
  z=np.column_stack([t,t-H[:,:54]@c])*1e6
  print(key,s,lam,((z*z).mean(0)**.5).round(2),z[-89:-8].mean(0).round(2))
