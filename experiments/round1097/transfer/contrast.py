"""Test the competing prediction with the same near-principal frequency group and wrong degree."""
from score import *
def template(l,j):
 ll=np.sqrt((l+.5)**2+mu*Q**2)-.5
 n=ll+1+j
 y=2*r*mu*Q/n
 v=y**(ll+1)*np.exp(-y/2)*eval_genlaguerre(j,2*ll+1,y)
 return v/v[2],10*np.arcsin(.1*np.sqrt(mu-(mu*Q/n)**2))
def compare(z,j):
 out=[]
 for l in [2,3,4,5]:
  if 4+j-l<0:continue
  q,f=template(l,4+j-l)
  c=abs(z@q)/(np.linalg.norm(q)*np.linalg.norm(z))
  out.append((l,round(float(f),9),round(float(c),6)))
 print('j',j,'(degree, predicted frequency, shape cosine)',out)
if __name__=='__main__':
 import sys,io
 from contextlib import redirect_stdout
 print('Analytic expectations')
 for j in [0,1]:
  compare(shape(j),j)
  print('degree3',template(3,j+1))
 for tag in sys.argv[1:]:
  print(tag)
  x=np.fromfile(tag+'.wave').reshape(60001,12)[5000:-1,:6]
  with redirect_stdout(io.StringIO()):p=spectral(x)
  for j,f in enumerate(p):
   compare((np.hanning(len(x))*np.exp(-2j*np.arange(len(x))*f))@x,j)
