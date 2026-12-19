from pathlib import Path
s=Path('uniformdisc.py').read_text().split("\nif __name__")[0]
s=s.replace('exec(s.replace(\'from stationary import *\',\'\'))','exec(s.replace(\'from stationary import *\',\'\').replace(\'-1.5*X[:,1:3]-r[:,None,None]*np.gradient(X[:,1:3],h,axis=0)\',\'X[:,1:3]\'))')
s=s.replace('.7994 if label!="weak" else .8185','2*w-.0016 if label!="weak" else 2*w-.0003')
exec(s)
for label in ['mixed','pure','weak']:
 for dt in [.001,.05,.1,.2]:
  for h in [1.,.5]:run((label,dt,h))
