from stationary import *
from pathlib import Path
from width import trial
from scipy.interpolate import CubicSpline
from concurrent.futures import ThreadPoolExecutor
cases=[('a','native'),('a','equil'),('b','native'),('b','equil')]
jobs=[(f,m,e,1,.05,450) for f,m in cases for e in [.0002,-.0002]]
def prep():
 s=Path('export.py').read_text()
 z=s[s.index(" d=np.load"):].replace("f.split('_')[1]","out")
 for tag,m in cases:
  alt=m=='equil';w=.393591845 if tag=='a' else .3955
  replace(alt)
  d=np.load('alt_mixed_1000_4.npz' if alt else glob.glob('../../round494/moving/rawm0.394*_0.npz')[0])
  r=d['r'];X=mix.solve(d['A'],r,w,.5,4);assert X is not None
  f=f'matched_{tag}_{m}.npz';np.savez_compressed(f,r=r,w=w,A=X)
  out=('alt' if alt else '')+tag
  exec('if True:\n'+z,dict(globals(),**locals()))
  from width import prepare
  for e in [.0002,-.0002]:prepare(tag,m,e)
if __name__=='__main__':
 if len(sys.argv)>1:prep()
