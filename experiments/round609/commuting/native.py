from pathlib import Path
import sys
sys.path.insert(0,'../../round594/static')
s=Path('../../round594/static/resonance.py').read_text().split(" z0=")[0]
s=s.replace("label=['mixed','pure'][pure]","label=['mixed','pure','weak'][pure]").replace("f=f'alt_{label}_1000_4.npz' if alt else glob.glob(f'../../round494/moving/rawm0.394*_{pure}.npz')[0]","f=f'../../round594/static/alt_{label}_1000_4.npz' if alt else sorted(glob.glob('../../round494/moving/rawm*.npz'))[pure]")
s=s.replace("u[:,1:3]=-1.5*X[:,1:3]-r[:,None,None]*np.gradient(X[:,1:3],h,axis=0)","u[:,1:3]=X[:,1:3];u[:,2]*=-1")
exec(s+'''
 vals=[]
 for shift in [-.002,.001,.01] if pure<2 else [-.0003,.001,.005]:
  start=2*w+shift
  try:
   z=newton(fun,.000005+1j*start,x1=.000006+1j*start,tol=1e-10,maxiter=18)
   if min([abs(z-v) for v in vals]+[1.])<1e-7:continue
   vals.append(z)
   print('native',label,alt,N,L,start,z,flush=True)
  except Exception as e:print('failed',label,alt,N,L,start,e,flush=True)
''')
if __name__=='__main__':
 from concurrent.futures import ProcessPoolExecutor
 with ProcessPoolExecutor(2) as pool:list(pool.map(run,[(f,a,N,L if f!=2 else 800) for N,L in [(4,300),(5,400)] for a in [0,1] for f in [0,1,2]]))
