from array import array
from math import sqrt
from statistics import fmean
from cases import *
def read(file,count):
 v=array('d')
 with open(file,'rb') as f:v.fromfile(f,count)
 if sys.byteorder!='little':v.byteswap()
 return v
def compare():
 old=read('../../round109/localized/wide700.bin',1247*320*3)
 new=read('check700.bin',2447*320*3)
 diff=0.
 def delta(a,b):return max(abs(x-y) for x,y in zip(a,b))
 for k in range(960):
  for j in range(6):
   i=k*1247+j*206+11
   h=k*2447+j*406+11
   diff=max(diff,delta(old[i:i+206],new[h:h+206]))
 def gradient(data,R,j,t,r):
  stride=6*R+11
  def value(m,z):
   return sum(e[k%4]*data[(m*320+k-1)*stride+11+j*R+5*z] for k in range(t-7,t+1))
  return (value(2,r-1)-value(2,r+1))-(value(1,r-1)-value(1,r+1))
 norm=0;err=0
 for t in [240,280,320]:
  for r in [24,28,32]:
   for j in range(6):
    a=gradient(old,206,j,t,r);b=gradient(new,406,j,t,r)
    norm+=a*a;err+=(a-b)**2
 out=dict(max_abs=diff,gradient=sqrt(err/norm))
 print(out)
 assert diff<1e-10 and out['gradient']<1e-9
 Path('symmetry.json').write_text(json.dumps(out,indent=1))
def E(file,stride):
 a=read(file,8*stride)
 return .008/10*fmean(a[k*stride+1]+a[k*stride+2]-fp(k)*a[k*stride] for k in range(8))
def calibrate():
 a=E('../../round109/localized/wide700.bin',1247)
 b=E('pilot.bin',2447)
 out=dict(E10=a,E24=b,amplitude=.075*sqrt(a/b))
 print(out)
 Path('matching.json').write_text(json.dumps(out,indent=1))
if __name__=='__main__':
 if 'match' in sys.argv:calibrate()
 else:compare()
