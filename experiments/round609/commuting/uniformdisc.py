from pathlib import Path
from equilibrium import *
from scipy.sparse.linalg import splu
from scipy.optimize import newton
mix=mixed
n=1;weights=np.ones(1);mix.n=n;mix.weights=weights
mix.M=lambda j:np.array([[float(M(j)[0,0]) if j%5 else 0.]])
s=Path('../../round571/sensitivity/discrete.py').read_text().split('def setup')[1].split('if __name__')[0]
s=s.replace("data=np.load(glob.glob('../../round494/moving/rawm0.407*.npz')[0])","data=np.load(label+'_uniform_5_500.npz')").replace("r,w=data['r'][:round(R/h)],float(data['w']);X=data['A'][:len(r),:9]","r,w=np.arange(h/2,R,h),float(data['w']);X=CubicSpline(np.r_[-data['r'][:3][::-1],data['r']],np.concatenate([data['A'][:3][::-1,:,:1],data['A'][:,:,:1]]))(r)").replace('N=4','N=5')
s=s.replace("  print('it',it,w,np.abs(residual).max(),den-Q,flush=True)","")
exec('def setup'+s)
s=Path('../../round594/static/discrete.py').read_text().split('replace(1)')[1].split('if __name__')[0]
s=s.replace("Path('resonance.py')","Path('../../round594/static/resonance.py')").replace(" N=4"," N=5").replace(' dt,h=job',' global label\n label,dt,h=job').replace('R=200','R=200').replace('for side in [1,-1]:','for side in [1]:').replace('z0=side*.00010+1j*.00905','z0=.000012+1j*(.7994 if label!="weak" else .8185)').replace("print('result',dt","print('result',label,dt")
exec(s.replace('exec(s)',"exec(s.replace('from stationary import *',''))"))
if __name__=='__main__':
 for label in ['mixed','pure','weak']:
  for dt in [.001,.05,.1,.2]:
   for h in [1.,.5]:run((label,dt,h))
