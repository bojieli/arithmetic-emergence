from fitrate import *
def rest(q):
 a=np.load(f'../../round1002/restore/loaded_{q}_0.0625.npz')['0.0']
 return np.vstack([a,np.load(f'../../round1027/rate/extra_{q}.npy')])
def calibration(q,n=8):
 a=rest(q)
 M=np.zeros((2,55,55))
 # Central differences through the whole feature map retain phase curvature.
 for seed in range(n):
  z=np.load(f'{q}{seed}.npz')
  p,y=[z[key][:,z['cl']] for key in ['p','y']]
  b=z['b']
  A=a[:len(b)]
  d=.00002
  for sched in ['dense','random']:
   ix=indices(len(A),sched,2300+seed)
   def obs(e):
    r,H,t=record(a,A+e*p+e**2*y,e*b,ix)
    return np.column_stack([H[:,:54],t])
   o=obs(0)
   v,w=obs(d),obs(-d)
   lin=(v-w)*E/(2*d)
   even=((v-o)+(w-o))*(E/d)**2/2
   M[0]+=lin.T@lin/len(ix)
   M[1]+=even.T@even/len(ix)
 B=np.array([fit(X,1e-6) for X in (M[0],M.sum(0))])
 print(q,np.linalg.norm(B,axis=1),np.sqrt(M[:,-1,-1]/(2*n)))
 return B
if __name__=='__main__':
 n=int(sys.argv[1]) if len(sys.argv)>1 else 4
 np.save('cal'+str(n)+'.npy',np.stack([calibration(q,n) for q in 'lmp']))
