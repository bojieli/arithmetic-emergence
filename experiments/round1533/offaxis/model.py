import numpy as np
angles=np.deg2rad([0,180,90,270,45,225,135,315])
targets=np.deg2rad([11.25,191.25,123.75,303.75])
def peak(x):return float(np.max(abs(x)))
def odd(x):return (x[::2]-x[1::2])/2
def forecast(y):
 assert len(y)==8
 a=y.mean(axis=0)
 train=np.tile(a,(8,1));pred=np.tile(a,(4,1))
 out=[]
 for j in range(1,4):
  for f in (np.cos,np.sin):
   v=f(j*angles)
   weight=(v[:,None]*y).sum(axis=0)/4
   train+=v[:,None]*weight
   pred+=f(j*targets)[:,None]*weight
  out.append(pred.copy())
 v=np.cos(4*angles)
 train+=v[:,None]*(v[:,None]*y).sum(axis=0)/8
 assert peak(train-y)<1e-12 and peak(odd(out[0])-odd(out[1]))<1e-12
 out.append(pred+np.cos(4*targets)[:,None]*(v[:,None]*y).sum(axis=0)/8)
 return np.array(out,dtype='<f8')
