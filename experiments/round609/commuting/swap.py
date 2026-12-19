from equilibrium import *
import equilibrium as E
from pathlib import Path
s=Path('poles.py').read_text().split(' pin=')[0].replace("d=np.load(f'{label}_{mode}_{N}_500.npz')","d=np.load(f'swap_{label}_{mode}_{N}.npz')").replace(" G=lap", """ X=X[:,:,:1]
 G=lap""")
s=s.replace('mix=mixed','''mix=mixed
n=1;weights=np.ones(1)
mix.n=n;mix.weights=weights
mix.M=lambda j:np.array([[float(E.M(j)[0,0]) if j%5 else 0.]])''')
s=s.replace('-1.5*X[:,1:3]-r[:,None,None]*np.gradient(X[:,1:3],h,axis=0)','X[:,1:3]')
exec(s+'''
 for start in [2*w-.0016,2*w+.001,2*w+.01,2*w+.014]:
  try:
   z=newton(fun,.000005+1j*start,x1=.000006+1j*start,tol=1e-10,maxiter=25)
   print('pole',label,mode,N,L,start,z,'j3',3*w-z.imag,'mass',np.sqrt(E.b),flush=True)
  except Exception as e:print('failed',label,mode,N,L,start,e,flush=True)
''')
def swap(label,mode,N):
 E.b=sorted(h1)[mode];E.M.cache_clear()
 mixed.n=3;mixed.weights=E.weights;mixed.M=E.M
 r,X,w,Q=E.base(label,N)
 try:
  X,w,it=E.solve(X,r,w,1,Q)
  print('core',label,mode,N,w,Q,abs(X[0,1,0]),it,flush=True)
  np.savez_compressed(f'swap_{label}_{mode}_{N}.npz',A=X,r=r,w=w)
  mixed.n=1;mixed.weights=np.ones(1);mixed.M=lambda j:np.array([[float(E.M(j)[0,0]) if j%5 else 0.]])
  solve_pole((label,mode,N,500))
 except Exception as e:print('failed case',label,mode,N,e,flush=True)
if __name__=='__main__':
 for mode in [1,2,3,4]:
  for label in ['mixed','weak']:
   swap(label,mode,5)
