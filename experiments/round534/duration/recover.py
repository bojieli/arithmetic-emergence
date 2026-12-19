from pathlib import Path
exec(Path('../../round515/causal/original.py').read_text().split('def truth')[0])
import csv
def evolve(kind,dt):
 x,p=initial(kind)
 prev=x-dt*p+.5*dt**2*force(x,x[D])
 out=[x]
 for j in range(round(4/dt)):
  prev,x=x,step(prev,x,x[D],dt)
  if (j+1)%round(.0125/dt)==0:out.append(x)
 return np.array(out)
def recover(three,f,refine):
 # last increment = ratio * first increment + integrated acceleration
 a,b,c=three
 u,v=b-a,c-b
 prev,F,nxt=f
 if len(u)<2:return np.nan,np.nan
 A=F
 for j in range(4 if refine else 1):
  Z=np.stack([u,A],axis=1)
  (r,B),_,rank,_=np.linalg.lstsq(Z,v,rcond=1e-10)
  if rank<2 or r<=0 or B<=0:return np.nan,np.nan
  # Interpolate acceleration at -1,0,r. Triangular kernel averages of s and s^2
  slope=((nxt-F)/r-r*(prev-F))/(1+r)
  curve=(prev-F)+slope
  A=F+slope*(r-1)/3+curve*(1-r+r*r)/6
 return np.sqrt(2*B/r/(1+r)),np.sqrt(2*B*r/(1+r))
def test(seq,kind,dt):
 rng=np.random.default_rng(534)
 gap=rng.integers(2,7,(40,2))
 mid=rng.integers(48,272,40)
 for scale in [1,2,4]:
  ix=np.stack([mid-scale*gap[:,0],mid,mid+scale*gap[:,1]],1)
  truth=.0125*scale*gap
  for noise in ([0,1e-7,1e-5] if scale==2 else [0]):
   data=seq[ix]+noise*rng.normal(size=(len(ix),3,size))
   for n in [625,25,1]:
    ids=np.arange(0,625,625//n)
    tracks=[]
    for center in [0,10]:
     j=ids+625*center
     x=data[:,:,j]
     f=np.array([[force(z[j],z[D[j]]) for z in w] for w in data])
     est=lambda a,b,method:np.array([recover(l,k,method) for l,k in zip(a,b)])
     for method in [0,1]:
      y=est(x,f,method)
      if method:tracks.append(y)
      err=abs(y/truth-1)
      if np.isfinite(y).any():
       reverse=est(x[:,::-1],f[:,::-1],method)[:,::-1]
       double=est(x,4*f,method)
       quant=np.nanpercentile(err,[50,95,100])
       rev=np.nanmax(abs(y-reverse));normerr=np.nanmax(abs(y-2*double))
      else:quant=[np.nan]*3;rev=normerr=np.nan
      rows.append([kind,dt,scale,noise,n,center,method,int(np.isnan(y[:,0]).sum()),*quant,rev,normerr])
    if n==625 and noise==0:
     print(kind,dt,scale,'median/95/max errors',np.round(np.percentile(abs(np.array(tracks)/truth-1),[50,95,100]),9),'max disagreement',np.max(abs(tracks[0]-tracks[1])/truth),flush=True)
rows=[]
for kind in ['mixed','wave']:
 for dt in [.0125,.00625]:
  test(evolve(kind,dt),kind,dt)
with open('records.csv','w') as file:
 w=csv.writer(file);w.writerow('kind dt scale noise n center refined invalid median p95 max reversal scalecheck'.split());w.writerows(rows)
