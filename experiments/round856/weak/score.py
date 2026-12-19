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
 p=Path(dict(positive='.',negative='.',reverse='../../round852/reverse',pulse='../../round850/pulse',uniform='../../round791/uniform')[tag])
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
 a,b=gap('negative'),gap('positive')
 for l,y in [(540,4.15575),(600,2.143425)]:
  fit=lambda z:np.polyfit(t[l:],z[:,l:].T,1)[0]
  odd=fit((a-b)/2)
  print(l,'odd even',odd,fit((a+b)/2),'forecast pass',abs(odd-y)<1)
 c,d=gap('pulse'),gap('reverse')
 for l in [540,600]:
  err=np.polyfit(t[l:],((a-b)/2-(c-d)/8)[:,l:].T,1)[0]
  print(l,'scaling error pass',err,abs(err)<1)
if __name__=='__main__':
 try:main()
 except FileNotFoundError as e:print('pending',e)
