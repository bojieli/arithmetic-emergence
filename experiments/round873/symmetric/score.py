import numpy as np
from scipy.interpolate import CubicSpline
from pathlib import Path
t=np.arange(721)
def read(tag,q):
 root=Path(dict(pulse='../../round850/pulse',reverse='../../round852/reverse',pair='.',inverse='.',isolated='../../round862/reference')[tag])
 T=724 if tag=='isolated' else 720
 return np.loadtxt(root/f'{tag}_{q}200_.04_{T}_2.txt').reshape(T+1,2,3,10)[:,0]
def obs(tag):
 out=[]
 for q in ['l','m']:
  v=read(tag,q);ref=read('isolated',q)
  print(tag,q,'max motion, final',abs(v[:,:,3]).max(),v[-1,1,3])
  if tag in ['pair','inverse']:assert abs(v[:,:,3]).max()<1e-4
  a=np.array([CubicSpline(ref[:,i,6],np.arange(725),extrapolate=False)(v[:,i,6]) for i in range(3)])
  assert np.isfinite(a).all()
  out.append(a-t)
 return np.array(out)*1e6
def slope(x,i):return np.polyfit(t[i:],x[:,i:].T,1)[0]
def main():
 u=np.arange(0,601)*.01
 step=lambda x: x**3*(10+x*(-15+6*x))
 y=np.arange(60001)*.01
 p=-.0031655*(step(np.clip((y-270)/60,0,1))-step(np.clip((y-390)/60,0,1)))
 odd=np.trapezoid(p,y)*1e6
 even=np.trapezoid(.5*p*p,y)*1e6
 print('point odd age, single even age, predicted motion',odd,even,-.712768189823743*(odd+even)*1e-6)
 single=obs('pulse');reverse=obs('reverse')
 def compare(a,b,e):
  o=(a-b)/2;v=(a+b)/2
  print('mean late ages minus prediction, odd even',o[:,1,540:].mean(1)-odd,v[:,1,540:].mean(1)-e)
  d=o[1]-o[0]
  for i in [540,600]:print(i,'odd and even rates',slope(d,i),slope(v[1]-v[0],i))
  return d
 one=compare(single,reverse,even)
 err=abs(read('pair','w')[:,1,7]-read('pulse','w')[:,1,7]).max()*1e6
 print('empty wave max difference ppm',err)
 assert err<.1
 two=compare(obs('pair'),obs('inverse'),0)
 for i in [540,600]:print(i,'odd diff pass',slope(two-one,i),abs(slope(two-one,i))<1)
if __name__=='__main__':
 try:main()
 except FileNotFoundError as e:print('pending',e)
