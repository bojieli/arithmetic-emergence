import sys
sys.path.insert(0,'../../round903/feedback')
from score import *
def motion(R,j):
 def source(q):
  p=f'{R}_{q}w200_.04_720_2.txt' if R else f'../../round791/uniform/uniform_{q}w200_.04_720_2.txt'
  return np.loadtxt(p).reshape(721,2,3,10)[:,1,j,3]
 u=np.arange(40,161)+200/.712768189823743
 return np.polyfit(u,CubicSpline(t,source('m')-source('w'))(u),1)[0]/.712768189823743
for j in [1,0,2,3]:
 a=gap(0,j)
 try:
  b=gap(24,j)-a;d=gap(-24,j)-a
  e=gap('../../round904/control/24',j)-a
 except FileNotFoundError as ex:print(ex);continue
 if j<3:print('source velocity difference',j,[motion(k,j) for k in [0,24,-24]])
 for l,f,tol in [(480,1.54,-18.14),(600,3.52,-42.30)]:
  x,y,z=[rate(q,l) for q in [b,d,e]]
  print(j,l,'odd even combined closure',x,y,z,x+y-z,'pass',abs(y-tol)<.25*abs(tol),abs(x)<.25*abs(y),abs(x+y-z)<3,x>0)
