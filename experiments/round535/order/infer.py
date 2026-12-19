from pathlib import Path
import csv
exec(Path('../../round534/duration/recover.py').read_text().replace('default_rng(515)','default_rng(535)').split('def recover')[0])
def force(x,z):
 M,G=operators(x,z)
 return -.5*x*M-grad*G
def solve(x,H):
 u,v=np.diff(x,axis=0)
 l,m,h=H
 F=m
 for k in range(4):
  Z=np.column_stack([u,F])
  (r,B,C),_,rank,_=np.linalg.lstsq(Z,v,rcond=1e-10)
  if rank<3 or min(r,B,C)<=0:return
  slope=((h-m)/r-r*(l-m))/(1+r)
  F=m+slope*(r-1)/3+(l-m+slope)*(1-r+r*r)/6
 a=np.sqrt(2*B/(r*(1+r)))
 return np.array([a,a*r,C/B])
def run(seq,kind,grad):
 rng=np.random.default_rng(3535)
 for times in [1,10]:
  for noise in [0.,1.e-5]:
   for center in [0,10]:
    j=625*center+np.arange(625)
    tests=[]
    for i in range(60):
     a,b=rng.integers(4,13,2)*times
     t=rng.integers(120,201)
     perm=rng.permutation(3)
     y=seq[np.array([t-a,t,t+b])[perm]]+rng.normal(size=(3,size))*noise
     x=y[:,j]
     M,G=operators_batch(y,j)
     H=np.stack([-.5*x*M,-G],axis=2)
     hits=[]
     for middle in range(3):
      idx=np.roll(np.arange(3),1-middle)
      est=solve(x[idx],H[idx])
      if est is not None:hits.append((perm[idx],est))
     status=['invalid','single','ambiguous','ambiguous'][len(hits)]
     errors=[np.nan]*3
     if len(hits)==1:
      order,est=hits[0]
      if order[1]!=1:status='wrong'
      else:
       truth=[a/80,b/80] if order[0]==0 else [b/80,a/80]
       errors=abs(est/np.array([*truth,grad])-1)
     tests.append([status,*errors]);rows.append([kind,grad,times,noise,center,i,status,*errors])
    err=np.array([e[1:] for e in tests if e[0]=='single'])
    print(kind,grad,times,noise,center,*[sum(e[0]==s for e in tests) for s in ['single','wrong','invalid','ambiguous']],*[np.round(np.percentile(z,[50,95])*100,6) for z in (err[:,:2],err[:,2])] if len(err) else [],flush=True)
def operators_batch(y,j):
 return np.array([operators(z[j],z[D[j]]) for z in y]).transpose(1,0,2)
rows=[]
for grad in [1.,.64]:
 for kind in ['mixed','wave']:run(evolve(kind,.00625),kind,grad)
with open('orders.csv','w') as f:
 w=csv.writer(f);w.writerow('kind grad times noise center trial status first second coefficient'.split());w.writerows(rows)
