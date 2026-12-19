from math import sqrt,fsum
from pathlib import Path
import json,sys
def rms(x):return sqrt(fsum(y*y for y in x)/len(x))
def crossing(series):return next((t for t,z in series.items() if abs(z)>.001 and t<=20000),None)
def predict(n):
 h=.19671567867310397
 out={}
 with open(f'{n}.moments') as f:
  for ppm in (-1000,0,1000):
   values={}
   x=y=0.
   for k in range(20001):
    p,t,u,c,a,b,m=f.readline().split()
    assert int(p)==ppm and int(t)==k
    u,c,a,b,m=map(float,(u,c,a,b,m))
    if k>0 and k%32==0:values[k]=(x+m,x,m)
    x,y=2*x-y+h*h*(c*x+.2*a/u-b/(30*u*u)),x
   out[ppm]=values
  assert not f.read()
 return out
if __name__=='__main__':
 for n in map(int,sys.argv[1:] or [400,600]):
  data=predict(n)
  for p,row in data.items():
   a,b,c=zip(*(v for t,v in row.items() if 8192<=t<=12288))
   print(n,p,rms(a),rms(b),rms(c),crossing({t:v[0] for t,v in row.items()}),max(abs(v[0]) for v in row.values()))
  Path(f'{n}.forecast.json').write_text(json.dumps(data,indent=1))
