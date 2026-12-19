import numpy as np
from scipy.interpolate import CubicSpline
from pathlib import Path
t=np.arange(721)
def read(d,k,q,n=720):
 a=np.loadtxt(Path(d)/f'{k}_{q}200_.04_{n}_2.txt').reshape(n+1,2,3,10)[:,0]
 assert np.isfinite(a).all()
 return a
def obs(d,k,j):
 def one(q):
  a=read(d,k,q)[:,j]
  r=read('../../round860/memory','isolated',q,1080)[:,j]
  age=CubicSpline(r[:,6],np.arange(1081),extrapolate=False)(a[:,6])
  assert np.isfinite(age).all()
  p=a[480:,6,None];u=t[480:]-600
  b=np.stack([np.ones(len(u)),u,u*u/2],1)
  X=np.column_stack([b,b*np.cos(2*p),b*np.sin(2*p)])
  return age,np.linalg.lstsq(X,a[480:,3]-r[480:721,3],rcond=None)[0][2]*1e6
 w,x=one('l');m,y=one('m')
 return (m-w)*1e6,np.array([x,y])
def main():
 e=read('.','flip','w')[:,1]+read('../../round791/uniform','uniform','w')[:,1]
 err=abs(e[:,[7,9]]).max(0)*1e6
 print('empty field gradient',err,err<[1,.1])
 for j in [1,0,2]:
  cases=[('../../round897/gradient','replay'),('.','flip'),('../../round883/replay','replay'),('../../round891/sign','flip')]
  Y,A=map(np.array,zip(*(obs(*p,j) for p in cases)))
  odd=(A[0]-A[1])/2
  print([28,36,42][j],'accelerations pair',A[:2],'odd',odd,'R36 target pass',abs(odd/[8.3956,8.1983]-1)<.10)
  y=CubicSpline(t,Y.T)(np.arange(281)+200/.712768189823743)
  for l,h in [(0,100),(100,200),(200,280),(480,720)]:
   z=Y.T if l==480 else y
   a,b,c,d=np.polyfit(t[l:h+1],z[l:h+1],1)[0]
   o=(a-b-c+d)/2
   print(l,'signed rates',a,b,c,d,'odd change, even change, pass',o,(a+b-c-d)/2,abs(o)<1)
   if l==480:print('late residual vs R791 26.31',a-26.31)
if __name__=='__main__':main()
