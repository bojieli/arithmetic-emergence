import numpy as np
from pathlib import Path
from scipy.interpolate import CubicSpline
import sys
sys.path.insert(0,'../../round862/reference')
from extended import age_extended
end=719 if '--short' in sys.argv else 720
print('end',end)
t=np.arange(end+1)
def read(tag,q):
 p=Path(dict(reverse='.',pulse='../../round850/pulse',uniform='../../round791/uniform')[tag])
 a=np.loadtxt(p/f'{tag}_{q}200_.04_720_2.txt').reshape(721,2,3,10)
 assert np.all(a[:,0,:,2]==[28,36,42])
 return a[:,0]
def gap(tag):
 def age(q):
  x=read('uniform',q);a=read(tag,q)
  return age_extended(q,x,a,end)
 z=1e6*(age('m')-age('l'))
 assert np.isfinite(z).all()
 b=read(tag,'w')[:,1,7]*1e6
 print(tag,'empty at 360 and max late',b[360],np.max(abs(b[540:])), 'gaps at 360 and end',z[:,360],z[:,-1])
 assert np.max(abs(b[540:]))<1
 return z
def main():
 a,b=gap('pulse'),gap('reverse')
 for l,y in [(540,16.623),(600,8.5737)]:
  r,s=[np.polyfit(t[l:],q[:,l:].T,1)[0] for q in (a,b)]
  odd,even=(r-s)/2,(r+s)/2
  print(l,'pulse reverse odd even',r,s,odd,even,'pass',(r*s<0)&(abs(even)<.2*abs(odd))&(abs(odd-y)<4))
if __name__=='__main__':
 try:main()
 except FileNotFoundError as e:print('pending',e)
