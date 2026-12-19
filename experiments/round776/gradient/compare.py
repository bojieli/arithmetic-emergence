"""Retrospective gradient test. Each interval uses the two measured clock rates and accelerations."""
import numpy as np
from pathlib import Path
c=.712768189823743
def measure(root,h,start,R):
 def get(tag):
  a=np.loadtxt(root/f'tour_{tag}_{h}_760_2.txt')
  assert a.shape==(3*761*(1+(tag!='iso')),8) and np.isfinite(a).all()
  x=a[a[:,2]==R].reshape(761,-1,8)
  assert (x[:,:,0]==np.arange(761)[:,None]).all()
  return x
 t=np.arange(start,761)
 u=t-t.mean()
 ref=get('iso')
 w=np.polyfit(u,ref[start:,0,6],1)[0]
 X=np.column_stack([np.ones(len(t)),u,u*u/2,np.sin(2*w*t),np.cos(2*w*t)])
 out=[]
 for d in range(200,321,20):
  y=get('pair'+str(d));x=y[start:]
  closure=x[:,0,3]-x[:,1,3]
  a=np.linalg.lstsq(X,closure,rcond=None)[0][2]
  shift=1-np.polyfit(u,x[:,:,6],1)[0].mean()/w
  out.append((d,d-closure.mean(),a,shift,np.min(y[:,:,5]/y[0,:,5]),np.max(y[:,:,4]/y[0,:,4])))
 return np.array(out)
for n in [769,770,771,775]:
 for h in (['.04','.08'] if n==769 else ['.04']):
  for R,start in [(36,560),(36,600),(28,560),(42,560)]:
   try:data=measure(Path(f'../../round{n}/distances'),h,start,R)
   except FileNotFoundError:continue
   D,r,a,s,norm,width=data.T
   print(n,h,R,start,'min norm max width',norm.min(),width.max())
   for name,d in [('initial',D),('mean',r)]:
    grad=-np.diff(s)/np.diff(d)
    amid=.5*(a[1:]+a[:-1])
    ratio=amid/(2*c*c*grad)
    print(name,'A/(2c²grad)',np.round(ratio,5),'mean',np.mean(ratio),'max deviation',np.max(abs(ratio-1)))
    if R==36 and start==560:print('inferred c',np.sqrt(amid/(2*grad)))
