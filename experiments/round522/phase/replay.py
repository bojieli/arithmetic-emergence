from rate import *
for p,dt in [('ab',.1),('cb',.1),('ab',.05)]:
  J=[0,1,2,-2,-1]
  if not all(Path(name((p,220,j,'only',2,dt,1100))).exists() for j in J): continue
  w=np.polyfit(np.arange(900,1101),reference(p[0],2,dt,1100)[900:],1)[0]
  a=[];b=[];v=[]
  for j in J:
    job=lambda k:(p,220,j,k,2,dt,1100)
    value=lambda k:next(r[20]*1e6 for r in rates(job(k),40) if r[8]==0 and r[9]==900)
    a.append(value('pair')-value('rad'))
    X,V,phi,*_=observe(job('only'),-1,40)
    b.append(np.polyfit(np.arange(900,1101),phi[900:],1)[0]/w*1e6)
    v.append(max(abs(V)))
  a=np.array(a);a-=a.mean();b=np.array(b);b-=b.mean()
  print(p,dt,'pair-cut',a,'only',b,'sd',a.std(),b.std(),'rmse',(a-b).std(),'corr',np.corrcoef(a,b)[0,1],'vmax',max(v),flush=True)
