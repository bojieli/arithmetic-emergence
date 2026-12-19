import glob,numpy as np
from pathlib import Path
def metric(f,start,det):
 a,b=[np.load(f.replace('0.005_',e+'0.005_')) for e in ('','-')]
 x,w=det
 t=np.arange(len(a[x])); q=(t>=start)&(t<=2050)
 slope=lambda y:np.polyfit(t[q],y[q],1)[0]
 v=np.array([slope(z[x]) for z in (a,b)])
 carrier=np.array([slope(z[w]) for z in (a,b)])
 return v,carrier
fits={}
for line in open('fits.txt'):
 a=line.split();fits[tuple(a[:3])]=float(a[6])
for f in sorted(glob.glob('r518_*/*_0.005_*.trace.npz')+glob.glob('r526/*_0.005_*.trace.npz')):
 if '_rest_' in f:continue
 parts=Path(f).name.split('_')
 family,mode=parts[:2]
 g=f.replace('_'+mode+'_','_rest_').replace('r526/','r518_4/')
 for start in [200,400]:
  for det in [('peak','phase'),('centroid','pc')]:
   def period(file):return fits.get((Path(file).name[:-10],str(start),det[0]))
   T,T0=period(f),period(g)
   if T is None or T0 is None:continue
   v,c=metric(f,start,det);v0,c0=metric(g,start,det)
   k=np.sqrt(1-v*v);ratio=T0/T
   print(family,mode,parts[4],start,det[0],'v %.6f dv %.6f slower %.7f fast %.7f expected %.7f slowErr %% %+.4f fastErr ppm %+.3f signedFast ppm'%(v.mean(),np.ptp(v),ratio,(c/c0).mean(),k.mean(),100*(ratio/k.mean()-1),1e6*(c/c0-k).mean()),np.round((c/c0-k)*1e6,3))
