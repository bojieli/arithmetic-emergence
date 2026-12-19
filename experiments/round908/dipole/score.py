from predict import *
import os,sys
from pathlib import Path
def residuals():
 cwd=Path.cwd()
 try:
  os.chdir('../../round902/roundtrip')
  sys.path.insert(0,str(Path.cwd()))
  import importlib.util
  spec=importlib.util.spec_from_file_location('trip','score.py')
  trip=importlib.util.module_from_spec(spec);spec.loader.exec_module(trip)
  for d in [200,240,300]:
   try:r=trip.residual(d)
   except FileNotFoundError:print(d,'pending');continue
   u=np.arange(40,161)+2*d/c
   yield d,np.polyfit(u,r(u),1)[0]
 finally:os.chdir(cwd)
if __name__=='__main__':
 a=list(residuals());out=[]
 for d,v in a:
  p=-slopes(np.loadtxt(f'mixed{d}.txt')[:,1:].T,d)[-1]
  b=-slopes(np.loadtxt(f'../../round909/scattered/mixed{d}_1.0_0.125.txt')[:,1:].T,d)[-1,0]
  print(d,'observed scalar and full residual',v,'same sign',v[1]*p[-1]>0,'position velocity both field',p,b)
  out.append(v[1]-np.r_[0,p,b])
 if len(out)==3:
  rms=np.mean(np.array(out)**2,0)**.5
  print('rms no correction position velocity both field',rms,'pass',rms[3]<min(rms[0]/2,rms[1]))
