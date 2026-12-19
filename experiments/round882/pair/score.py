import numpy as np
from scipy.interpolate import CubicSpline
from pathlib import Path
t=np.arange(721)
def get(folder,tag,q,n=720):
 return np.loadtxt(Path(folder)/f'{tag}_{q}200_.04_{n}_2.txt').reshape(n+1,2,3,10)[:,0]
def age(tag,q):
 d={'pair':'873/symmetric','inverse':'873/symmetric','pulse':'850/pulse','reverse':'852/reverse'}
 folder='../../round'+d[tag] if q=='l' else ('.' if tag in ['pair','inverse'] else '../../round869/third')
 ref=get('../../round862/reference','isolated',q,724) if q=='l' else get('../../round863/third','isolated',q,1080)
 a=get(folder,tag,q)
 if tag in ['pair','inverse']:
  print(q,tag,'motion',abs(a[:,:,3]).max())
  assert abs(a[:,:,3]).max()<.0001
 y=np.array([CubicSpline(r,np.arange(len(r)),extrapolate=False)(v) for r,v in zip(ref[:,:,6].T,a[:,:,6].T)])
 assert np.isfinite(y).all()
 return (y-t)*1e6
def gap(tag):return age(tag,'p')-age(tag,'l')
def main():
 a=(gap('pulse')-gap('reverse'))/2
 b=(gap('pair')-gap('inverse'))/2
 for i in [540,600]:
  f=lambda y:np.polyfit(t[i:],y[:,i:].T,1)[0]
  print(i,f(a),f(b),f(b-a),abs(f(b-a))<1)
if __name__=='__main__':main()
