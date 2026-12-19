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
  b=gap(48,j)-a;d=gap(-48,j)-a
  e=gap('../../round903/feedback/48',j)-a
 except FileNotFoundError as ex:print(ex);continue
 if j<3:print('source velocity difference',j,[motion(k,j) for k in [0,48,-48]])
 for l,f,tol in [(480,6.97,3),(600,11.25,4)]:
  x,y,z=[rate(q,l) for q in [b,d,e]]
  print(j,l,'odd even combined closure',x,y,z,x+y-z,'pass',abs(x-f)<tol,abs(y)<.5*abs(x),abs(x+y-z)<2)
