from pathlib import Path
import numpy as np,json,csv
root=Path('../../round1506/radii/results')
def windows(y,m):
 c=np.vstack([np.zeros((1,3)),y.cumsum(0)])
 return np.concatenate([c[1:m],c[m:]-c[:-m],c[-1]-c[-m:-1]])
def measure(y,width):
 m=width//4
 i,o,f=windows(y,m).T
 gross=abs(f).sum()/m
 net=f.sum()/m
 assert abs(net-y[:,2].sum())<1e-10
 source=abs(i)+abs(o)-abs(i+o)
 comp=abs(i+f)+abs(o-f)-abs(i+o)
 distance=np.maximum.reduce([np.minimum(-i,o)-f,f-np.maximum(-i,o),np.zeros_like(i)])
 assert abs(comp-2*distance).max()<1e-12 and (abs(comp-source)<=2*abs(f)+1e-12).all()
 return dict(gross=gross,net=net,source=source.sum()/m,comp=comp.sum()/m,correction=comp.sum()/m-2*gross)
def main():
 rows=[];seen=set();checks=[]
 for path in sorted(Path('results/1506').glob('*/*.out')):
  _,h,d,_,pct,_=map(float,path.stem.split('_'))
  k=pct/100,h,d
  assert k not in seen
  seen.add(k)
  ref=json.loads((root/path.parent.name/path.name).read_text())
  panels=np.fromfile(path,dtype='<f8').reshape(4,2,7500,3)
  for (y,z),r in zip(panels,ref['rows'],strict=True):
   _,a,b=next(t for t in r['pairs'] if t[0]==300)
   u,v=[measure(y,w) for w in (300,600)]
   alt=[measure(z,w) for w in (300,600)]
   for t,g,j in zip([u,v],alt,[a,b]):
    checks.extend([abs(t['source']-j[0]),abs(t['comp']-j[2]),abs(g['source']-j[5]),abs(g['comp']-j[4])])
   delta=max(abs(t['gross']-g['gross']) for t,g in zip([u,v],alt))/(u['gross']+v['gross']+1e-14)
   gap=max(abs(t['comp']-j[1]) for t,j in [(u,a),(v,b)])/(a[1]+b[1]+1e-14)
   fall=a[1]-b[1];est=2*(u['gross']-v['gross'])
   discrepancy=abs(est-fall)/max(abs(fall),1e-14)
   rows.append(dict(beta=k[0],h=h,dt=d,radius=r['radius'],**u,**{key+'600':val for key,val in v.items()},fall=fall,prediction=est,relative=discrepancy,quad=delta,direct=gap,flag=bool(max(delta,gap)>.01 or any(c['flag'] for c in r['checks']))))
 assert max(checks,default=0)<1e-8
 refs={(float(r['beta']),float(r['h']),float(r['dt']),int(r['radius'])):r for r in csv.DictReader(open('../../round1506/radii/summary.csv')) if r['width']=='300'}
 rows=[r for r in rows if (r['beta'],r['h'],r['dt'],r['radius']) in refs]
 print(len(rows)//4,'of 24 batches',len(checks),'checks',max(checks,default=0))
 for r in rows:
  k=r['beta'],r['h'],r['dt']
  r['flag']|=refs[k+(r['radius'],)]['flag']=='True'
  r['ratio']=r['gross']/next(t['gross'] for t in rows if (t['beta'],t['h'],t['dt'],t['radius'])==k+(24,))
  print(*k,r['radius'],*[round(r[c],8) for c in ['gross','net','ratio','fall','prediction','relative']],r['flag'])
 if rows:
  with open('summary.csv','w') as f:
   w=csv.DictWriter(f,rows[0]);w.writeheader();w.writerows(rows)
if __name__=='__main__':main()
