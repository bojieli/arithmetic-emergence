import numpy as np
angles=np.deg2rad([0,180,90,270,45,225,135,315])
targets=np.deg2rad([22.5,202.5,112.5,292.5])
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
 return np.array(out,dtype='<f8')
def metrics(pred,y):
 def rel(a,b):return peak(a-b)/peak(b) if peak(b)>0 else None
 peaks=np.max(abs(y),axis=1)
 actual=peaks<.001
 estimates=np.max(abs(pred),axis=1)<.001
 return dict(relative=rel(pred,y),odd=rel(odd(pred),odd(y)),correct=int(sum(estimates==actual)),majority=int(max(sum(actual),4-sum(actual))),observed=''.join('P' if x else 'F' for x in actual),predicted=''.join('P' if x else 'F' for x in estimates),**{'peak'+str(i):v for i,v in enumerate(peaks)})
