exec(open('test.py').read().split('rows=[]')[0])
for ratio in (1.25,.8,1):
 q=np.load(f'patch_{ratio}.npz')['q'];r=np.load('patch_1.npz')['q']
 from scipy.interpolate import PchipInterpolator
 for j in [7,11]:
  ph=lambda q:np.unwrap(np.angle(q[:,j]-1j*q[:,j+1]))
  age=PchipInterpolator(ph(r),r[:,0],extrapolate=False)(ph(q))
  print('offset from this run',ratio,j,age[960]-240)
 for i,patch in enumerate(np.load(f'patch_{ratio}.npz')['z']):
  k=0;perm=perms[k]
  d=.005
  mid=patch[36,:,0];print('signal',ratio,i,1+np.mean(mid),np.std(mid))
  # 8 RK4 stages per half-delay propagate information ≤64 cells in 16 steps.
  # Use 8 steps on a 73-site patch against two half-sized steps per step,
  # padding with edge neighbors in the second run.
  small=obs(patch,perm,d,1)
  large=np.pad(patch,((36,36),(0,0),(0,0)),mode='edge')
  src=open('test.py').read()
  exec(src[src.index('def obs('):src.index('def spec(')].replace('def obs(','def fine(').replace('[:,:,36','[:,:,72'))
  Y=fine(large,perm,d,1,16)
  err=max(abs((small-Y).ravel()))
  A,valid,_=infer(Y*2/(F*d*d))
  assert valid and err<1e-11 and np.array_equal(A,4*np.eye(n)-8*M[np.ix_(perm,perm)])
  print('step check',err)
