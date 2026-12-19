import subprocess
import numpy as np
from scipy.signal import hilbert
def rms(x):return np.sqrt((x*x).mean())
def gain(y,x):
 xx=x.reshape(-1,2)
 return np.linalg.lstsq(xx,y.ravel(),rcond=None)[0]
def scalar(onset,E,pdot):
 a=subprocess.check_output(['./scalar',str(onset),str(E),str(pdot)])
 return np.frombuffer(a).reshape(60001,6)[5000:-1]
def comparison(y,model):
 v=hilbert(model,axis=0)
 X=np.stack([v.real,v.imag],axis=-1)
 c=gain(y[:30000],X[:30000])
 print('fitted gain (real,imag)',c)
 for p in [slice(0,30000),slice(30000,None)]:
  d=rms(y[p])
  print('measured rms',d,'prediction rms',rms(model[p]),'relative error (direct, fitted)',rms(y[p]-model[p])/d,rms(y[p]-X[p]@c)/d)
if __name__=='__main__':
 for tag in ['free','wide','second','original']:
  P=np.fromfile('../../round1090/source/p1090.bin' if tag=='second' else '../../round1087/angular/pol.bin').reshape(2,125)
  x=np.fromfile(tag+'.wave').reshape(60001,12)[5000:-1,:6]
  pred=scalar(400 if tag=='original' else 800,0. if tag=='free' else 11.35,P[0]@P[1])
  print(tag,'r120,160')
  comparison(x[:,2:4],pred[:,2:4])
  print(tag,'all')
  comparison(x,pred)
