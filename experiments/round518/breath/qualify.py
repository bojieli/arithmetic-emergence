from pathlib import Path
import csv,glob,numpy as np
exec(Path('fit.py').read_text().split('def compare')[0])
def load(f):
 return [dict(np.load(f.replace('_0.005_',s))) for s in ('_0.005_','_-0.005_')]
def endpoint(a,b,x,y,z,start,stop):
 t=np.arange(len(a[x]));q=(t>=start)&(t<=stop)
 slope=lambda p:np.polyfit(t[q],p[q],1)[0]
 v=np.array([slope(d[x]) for d in (a,b)])
 carrier=np.array([slope(d[z]) for d in (a,b)])
 T,R,_,_=fit(t[q],np.log(a[y][q]/b[y][q]))
 return v,carrier,T,R
out=[]
for f in sorted(glob.glob('r518_*/*_0.005_*.trace.npz')+glob.glob('r526/*_0.005_*.trace.npz')):
 family,mode,eps,duration,h,dt,tail=Path(f).name.split('_')
 if mode=='rest':continue
 g=f.replace('_'+mode+'_','_rest_').replace('r526/','r518_4/')
 try:m,r=load(f),load(g)
 except FileNotFoundError:continue
 results=[]
 end=2050 if mode=='kick' else 2100
 for start in [200,400]:
  for det in [('peak','amp','phase'),('centroid','ac','pc')]:
   v,c,T,R=endpoint(*m,*det,start,end)
   v0,c0,T0,R0=endpoint(*r,*det,start,end)
   pred=np.sqrt(1-v*v).mean()
   results.append(dict(profile=family,mode=mode,h=h,dt=dt,start=start,end=end,det=det[0],v=v.mean(),dv=np.ptp(v),period=T,rest=T0,cycles=(end-start)/max(T,T0),R2=R,R20=R0,slow=T0/T,fast=(c/c0).mean(),pred=pred,slowErrPercent=100*(T0/T/pred-1),fastErrPPM=1e6*((c/c0).mean()-pred)))
 spread=max(np.ptp([r[k] for r in results])/np.mean([r[k] for r in results]) for k in ['rest','period'])
 for row in results:
  row['spread']=spread;row['pass_window']=row['cycles']>=2 and spread<=.03
  row['pass_both']=min(x['cycles'] for x in results)>=2 and spread<=.03
 out+=results
 a=results[0]
 print(family,mode,h,'T,T0,cycles(min),spread%,v,pred,slow,fast,slowErr%,fastErrPPM',*np.round([a['period'],a['rest'],min(x['cycles'] for x in results),100*spread,a['v'],a['pred'],a['slow'],a['fast'],a['slowErrPercent'],a['fastErrPPM']],6),a['pass_both'])
with open('qualification.csv','w') as fh:
 w=csv.DictWriter(fh,fieldnames=list(out[0]));w.writeheader();w.writerows(out)
