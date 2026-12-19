from pathlib import Path
import contextlib,io
import equilibrium as E
s=Path('locking.py').read_text().replace("print('phase',label","return Qp,e,kraw,kcorr\n print('phase',label").split("for label in ['mixed','weak']")[0]
s=s.replace("exec(s+","exec(s.replace(' print(label,q,N',' if False:print(label,q,N').replace(\"np.load(f'{label}_uniform_{N}_500.npz')\",\"profiles\").replace('h=.5','h=r[1]-r[0]').replace('idx=2+10*','idx=2+round(5/h)*')+")
exec(s)
from scipy.interpolate import CubicSpline
for label in ['mixed','weak']:
 d=np.load(f'{label}_uniform_5_500.npz')
 for h,R in [(.5,250),(.25,250),(.5,400)]:
  r=np.arange(h/2,R,h)
  X=CubicSpline(np.r_[-d['r'][:4][::-1],d['r']],np.concatenate([d['A'][:4][::-1],d['A']]))(r)[:,:,:1]
  mixed.n=1;mixed.weights=np.ones(1)
  mixed.M=lambda j:np.array([[float(E.M(j)[0,0]) if j%5 else 0.]])
  src=Path('../../round486/mixed/mixed.py').read_text().split('def solve(')[1].split('def export')[0]
  exec('def exact('+src.replace('1e-11','1e-14'),mixed.__dict__)
  for N in range(5,9):
   if N>5:X=np.pad(X,[(0,0),(0,2),(0,0)])
   with contextlib.redirect_stdout(io.StringIO()):X=mixed.exact(X,r,float(d['w']),h,N)
   profiles={'r':r,'w':d['w'],'A':X}
   _,_,r0,k0=calculate(label,0,N,len(r))
   for q in [1,2]:
    Qp,e,raw,k=calculate(label,q,N,len(r))
    print(label,h,R,N,q,'k0 kappa',k0,e,raw-r0,k-k0,'growth',np.sqrt(complex(-(k-k0)/Qp)),flush=True)
   mixed.M=lambda j:np.array([[float(E.M(j)[0,0]) if j%5 else 0.]])
