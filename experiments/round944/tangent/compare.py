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
 a=gap(80,j)
 d=gap(-48,j)-a
 if j<3:
  v=motion(80,j);u=motion(-48,j)
  print('velocity',j,v,u,abs(v-u)<.001)
 for l in [480,600]:
  x=rate(d,l)
  print(j,l,'even',x,'negative',x<0,'tangent baseline shift',rate(a-gap(0,j),l))
