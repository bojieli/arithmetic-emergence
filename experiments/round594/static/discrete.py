from stationary import *
from scipy.interpolate import CubicSpline
from pathlib import Path
s=Path('../../round571/sensitivity/discrete.py').read_text().split('def setup')[1].split('if __name__')[0]
s=s.replace("data=np.load(glob.glob('../../round494/moving/rawm0.407*.npz')[0])","data=np.load('alt_mixed_1000_4.npz')").replace("r,w=data['r'][:round(R/h)],float(data['w']);X=data['A'][:len(r),:9]","r,w=np.arange(h/2,R,h),float(data['w']);X=CubicSpline(np.r_[-data['r'][:3][::-1],data['r']],np.concatenate([data['A'][:3][::-1],data['A']]))(r)")
exec('def setup'+s)
replace(1)
s=Path('resonance.py').read_text()
s=s[:s.index('def run')]+'''
def run(job):
 dt,h=job
 N=4
 U,w,G,H,F,W,r=setup(dt,h=h,R=200)
 X=U/r[:,None,None];X[:,0]+=1
 L=len(r);d=n*(2*N+1);D=L*d
 C=sp.diags(np.broadcast_to(np.cos(w*F*dt),X.shape).ravel())
'''+s[s.index(' T=np.eye'):]
s=s.replace('=j*w;B[2*j-1,2*j]=-j*w','=np.sin(j*w*dt)/dt;B[2*j-1,2*j]=-np.sin(j*w*dt)/dt')
s=s.replace('J=H+(z*z)*I-2*z*B','J=H+(2*np.sinh(z*dt/2)/dt)**2*C-2*np.sinh(z*dt)/dt*B')
s=s.split(' z0=')[0]+'''
 for side in [1,-1]:
  z0=side*.00010+1j*.00905
  try:
   z=newton(fun,z0,x1=z0*1.0001,tol=3e-10,maxiter=20)
   print('result',dt,h,w,z,2*np.pi/z.imag,w/z.imag,count,flush=True)
  except Exception as e:print('failed',dt,h,e,flush=True)
'''
exec(s)
if __name__=='__main__':
 from concurrent.futures import ProcessPoolExecutor
 with ProcessPoolExecutor(2) as pool:list(pool.map(run,[(dt,h) for h in (1.,.5) for dt in [.05,.1,.15,.025,.001]]))
