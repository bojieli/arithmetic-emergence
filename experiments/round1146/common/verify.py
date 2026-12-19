from common import *
import csv
def table_score(y,t):
 best=(-1.,);n=0
 for i in range(len(t)):
  j=int(np.searchsorted(t,t[i]+1000.))
  if j>=len(t):break
  while t[j]-t[i]<1000:j+=1
  a=1e6*((y[j:]-y[i])/(t[j:]-t[i])-1)
  k=np.argmax(abs(a));n+=len(a)
  best=max(best,(float(abs(a[k])),i,int(j+k),float(a[k])))
 return [*best,n]
def cycle(file,limited):
 rows=[r.split() for r in file.read_text().splitlines()]
 assert all(a[3:]==b[1:3] for a,b in zip(rows,rows[1:]+rows[:1]))
 const=0.;slope=0.
 for kind,a,i,b,j in rows:
  i,j=int(i),int(j);p,t=raw(a);q,s=raw(b)
  assert i>=2000 and j>=2000
  dx=q[j]-p[i]
  if kind=='duration':
   dt=s[j]-t[i]
   assert a==b and abs(dt)>=1000.
   const+=dt;slope+=abs(dt)
  else:
   assert dx<0 if kind=='order' else dx>0 and limited
   const+=(1.25*dx if kind=='order' else 2.25*dx) if limited else 0.
 return -1e6*const/slope
def verify():
 results=[]
 for label,group in cases.items():
  for mode in (['f','s'] if label=='joint' else ['f']):
   prefix='tables/'+label+'-'+mode
   low,high=map(int,Path(prefix+'.bracket').read_text().split())
   limit=cycle(Path(prefix+str(low)+'.cycle'),mode=='s')
   assert low<limit<=high+1e-6
   print(label,mode,'lower',limit,'upper',high)
   for threshold in sorted(set([high,500])):
    file=Path(prefix+str(threshold)+'.npz')
    if not file.exists():continue
    d=np.load(file);x=d['x'];y=d['y']
    slopes=np.diff(y)/np.diff(x)
    assert slopes.min()>=0
    if mode=='s':assert slopes.min()>=1.25-1e-6 and slopes.max()<=2.25+1e-6
    for tag in group:
     p,t=get(tag);j=np.searchsorted(x,p)
     assert np.array_equal(x[j],p)
     w,i,k,v,n=table_score(y[j],t)
     assert w<=threshold+1e-5
     results.append(dict(label=label,mode=mode,lower=limit,ppm=threshold,record=tag,worst=w,signed=v,i=2000+i,j=2000+k,count=n,minslope=min(slopes),maxslope=max(slopes)))
 with open('certificate.csv','w') as g:
  w=csv.DictWriter(g,fieldnames=results[0]);w.writeheader();w.writerows(results)
if __name__=='__main__':verify()
