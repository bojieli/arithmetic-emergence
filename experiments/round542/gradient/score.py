from pathlib import Path
base=Path('../../round518/breath')
exec((base/'fit.py').read_text().split('def compare')[0])
rest=np.load(base/'r503_4/pure_rest_2100_1.5_0.05_70.trace.npz')
a,b=[np.load(base/f'r518_4/pure_rest_{s}0.005_2100_1.5_0.05_70.trace.npz') for s in ('','-')]
m=np.load('pure_strong_0.0_2500_1.5_0.05_70.npz')
period=[];cycles=[]
for start in [200,400]:
 for x,y,z in [('peak','amp','phase'),('centroid','ac','pc')]:
  t=np.arange(start,2451);q=np.arange(start,2051)
  p,r,*_=fit(t,np.log(m[y][t]))
  p0=fit(q,np.log(a[y][q]/b[y][q]))[0]
  slope=lambda d,k,t:np.polyfit(t,d[k][t],1)[0]
  v=slope(m,x,t);pred=np.sqrt(1-v*v)
  carrier=slope(m,z,q)/slope(rest,z,q)
  print(start,x,'p0,p,R2,v,slow err%,fast err ppm',p0,p,r,v,100*(p0/p/pred-1),1e6*(carrier-np.sqrt(1-slope(m,x,q)**2)))
  period.append(p);cycles.extend([np.ptp(t)/p,np.ptp(q)/p0])
print('min cycles,spread',min(cycles),np.ptp(period)/np.mean(period))
