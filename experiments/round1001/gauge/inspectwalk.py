import numpy as np
c=.712768189823743
cfg={969:('walk',.04,35000),990:('offset',.04,67500),985:('finewalk',.02,70000)}
def launch(n,T=720,support=96):
 name,h,ctr=cfg[n]
 t=np.load(f'../../round{n}/{name}/walk.npz')
 half=int(np.ceil((1.45*T+178)/h))+4
 v=t['v'][ctr-half:ctr+half+1]
 assert len(v)==2*half+1
 loc=half-round(100/h)
 rad=round(support/h)
 ix=slice(loc-rad,loc+rad+1)
 bonds=t['T'][v]
 prim=np.zeros_like(bonds)
 prim[1:]=np.cumsum(c*c/bonds[:-1]-1,axis=0)
 prim-=prim.mean(0)
 return t['ids'],h,bonds[ix],prim[ix]*h
if __name__=='__main__':
 for n in cfg:
  ids,h,B,D=launch(n)
  print(n,ids.shape,B.shape,D.shape,B.min(),B.max(),abs(D).max())
  print('same counter?',np.max(np.ptp(B.reshape(-1,25,5),axis=2)))
  for rad in [0,12,24,36,48,64,96]:
   p=round(rad/h);m=len(D)//2
   a=D[m-p:m+p+1].mean(0)
   print(rad,'c RMS max',np.mean(a*a)**.5,abs(a).max(),'D centered RMS max',np.mean((D-a)**2)**.5,abs(D-a).max(),'bar',np.mean(a))
