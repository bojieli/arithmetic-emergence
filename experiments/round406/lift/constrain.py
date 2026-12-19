exec(open('hess.py').read().split("for label in")[0])
def count(H,h,e,u=None):
 R=np.zeros((25,25));cnt=0;v=np.zeros(25);s=-1
 for i,b in enumerate(H):
  A=b+(2/h**2-e)*I-R/h**4
  cnt+=np.sum(np.linalg.eigvalsh(A)<0)
  R=np.linalg.inv(A)
  if u is not None:
   y=u[i]+v/h**2
   v=R@y
   s-=y@v
 return int(cnt+(s.real<0)-1)
for label in ['1.0','1.2']:
 d=np.load('sol'+label+'.npz')
 for h in [1,.5,.25,.1]:
  ix=np.arange(int(round(h*20)),len(d['r'])-1,int(round(h*20)))
  r=d['r'][ix]
  X=d['Y'][x][:,ix].T+np.sqrt(2)*np.cos(4*np.pi*z/5)*d['u'][x][:,ix].T
  u=(X@Q)*r[:,None]
  u*=2*d['w']/np.sqrt(np.sum(X*r[:,None]*u))
  H=hess(X,0,d['w']).real
  for ell in [0,1]:
   B=H+(ell*(ell+1)/r**2)[:,None,None]*I
   print(label,h,ell,*[count(B,h,e,None if ell else u) for e in [-1e-5,-1e-6,-1e-7,-1e-8,0,1e-5]],flush=True)
