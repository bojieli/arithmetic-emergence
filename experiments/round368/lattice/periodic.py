from analyze import *
rows=[]
for name in names():
 if not name.startswith(('period','isol')):continue
 cfg,a,y,m,A,B=get(name);N,R,dt,T,samp,bc,lin,amp,seed,damp,width=cfg['args']
 t=a[:,0];d=(a[:,44]-a[0,44])/N**3;pred=-m*A*t*t/(2*N**3)
 for title,sel in [('near',(.5*B<=t)&(t<=B)),('fourth',(3*B<=t)&(t<=4*B)),('settled',(7*B<=t)&(t<=10*B))]:
  if not any(sel):continue
  rows.append(dict(name=name,window=title,guess=pred[sel].mean(),actual=d[sel].mean(),ratio=(d[sel]/pred[sel]).mean(),J2=np.mean(a[sel,40])/(a[0,33]+2*a[0,34]),s=y['s'][sel].mean(),error=max(abs(y['energy_err'][sel]))))
if rows:write(rows,'periodic.csv')
for r in rows:print(r['name'],r['window'],*['%.7g'%r[k]for k in ['guess','actual','ratio','J2','s','error']])
