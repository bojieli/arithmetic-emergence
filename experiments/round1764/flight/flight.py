import numpy as np
def measure(d):
 y=d.mean(2)
 idx=np.argmax(y,axis=0)
 peaks=y[idx,np.arange(3)]
 def arrival(v):
  hits=y>=v
  j=hits.argmax(0)
  if not hits.any(0).all() or j.min()==0:return None
  low=y[j-1,np.arange(3)]
  high=y[j,np.arange(3)]
  return .5*(j-1+(v-low)/(high-low))
 def speed(t):
  if t is None or np.diff(t).min()<=0:return None
  return [float(1024/(t[2]-t[0])),*list(512/np.diff(t))]
 half=arrival(.5*peaks)
 shape=[]
 for i in range(2):
  u=y[:,i];v=y[:,i+1]
  lag=int(idx[i+1]-idx[i])
  shape.append(float(np.dot(u[:-lag],v[lag:])/(np.linalg.norm(u)*np.linalg.norm(v))) if lag>0 and min(np.linalg.norm(u),np.linalg.norm(v))>0 else None)
 label=np.argmax(d,axis=0)*.5
 valid=bool(np.all((peaks>.002)&(peaks<.06)) and min(idx)>0 and max(idx)<len(y)-1 and all(x is not None and x>=.9 for x in shape) and speed(idx*.5) is not None)
 return dict(speed=speed(idx*.5),half=speed(half),fixed=speed(arrival(.002)),times=(idx*.5).tolist(),peaks=peaks.tolist(),similarity=shape,spread=np.ptp(label,axis=1).tolist(),valid=valid)
