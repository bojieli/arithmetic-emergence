import sys
from catalog import cases,jobs
from pathlib import Path
import test
import numpy as np
exec(Path('blind.py').read_text().split('s=Path')[0])
source=Path('test.py').read_text().split("if __name__")[0].replace('for cubic in [True,False]:','for cubic in [True]:')
def check(name):
 if name not in jobs:return
 src,host,h,k,v=jobs[name];r,tag=name.split('-')
 x=np.load('../../round'+src+'/compact/'+tag+'-modes.npz')['nominal']
 t=test.t
 q=np.load(test.base/(name+'.npz'))['q']
 z=test.sample(q,36+v*t/h-np.floor(v*t/h+.5))
 np.testing.assert_allclose(z,x[:,k]+1j*x[:,k+1],atol=1e-10,rtol=1e-8)
def execute(case):
 v,h,rest,mov=cases[case]
 for name in rest+mov:check(name)
 for mode in ['phase','mass','straight']:
  print(case,mode,flush=True)
  s=source
  if mode=='phase':s=s.replace('speeds.append(s/np.hypot(s,m))','speeds.append(launch(q,h,origin))').replace('check=[np.max(abs(steer(s,e,origin,h,cubic)-p)) for s,e,p in zip(speeds,E,P)]','check=speeds')
  if mode=='straight':s=s.replace('p=steer(speeds,(E[0]+E[1])/2,origin,h,cubic)','p=v*t')
  env={'launch':launch}
  exec(s,env)
  env['run'](v,h,rest,mov)
if __name__=='__main__':
 for name in sys.argv[1:]:execute(name)
