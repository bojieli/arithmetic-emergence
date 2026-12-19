import subprocess
from aperture import summary
from score import *
subprocess.check_call('clang++ -mcpu=native -ffast-math -O3 -std=c++17 scalar.cpp -o scalar'.split())
p=np.fromfile('../../round1087/angular/pol.bin').reshape(2,125)
def scalar(onset,E=11.35):
 a=subprocess.check_output(['./scalar',str(onset),str(E),str(p[0]@p[1])])
 return np.frombuffer(a).reshape(60001,6)
if __name__=='__main__':
 data={}
 for t,s in [('wide',800),('original',400)]:
  print(t)
  y=scalar(s)
  spectral(y[5000:60000])
  data[t]=y[:,2:4]
 summary(data)
