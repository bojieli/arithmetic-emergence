from refit import dataset
import numpy as np,sys
def cover(group,stride,ppm,radius=2*np.pi):
 p,t=dataset(group+':rest');q,s=dataset(group+':wide')
 limit=2*np.pi;d=np.sqrt(.75)
 pieces=[]
 # Outer q+c interval, inner p interval.
 starts=np.arange(2000,8001,stride)
 for n in range(int(np.ceil(1000/d/stride))*stride,int(2000/d)+1,stride):
  B=n*d;a=int(np.floor(B*(1+ppm*1e-6)/(1-ppm*1e-6)))+1
  assert (2*a*(1000000-ppm))**2>3*(n*(1000000+ppm))**2
  # restrict to the first few hundreds of moving events
  i=starts[(starts<2800)&(starts+n<=8000)]
  # for each start, all possible inner start indices
  lo=np.maximum(2000,np.searchsorted(p,q[i]-radius))
  hi=np.minimum(8000-a,np.searchsorted(p,q[i]+radius+1))
  if not np.any(lo<=hi):continue
  size=np.max(hi-lo)+1
  u=np.minimum(lo[:,None]+np.arange(size),8000-a)
  low=p[u+a]-q[i+n,None]
  high=p[u]-q[i,None]
  x,y=np.where((low+1e-6<high)&(low<radius)&(high>-radius)&(u>=2000))
  for j,k in zip(x,y):pieces.append((float(low[j,k]),float(high[j,k]),int(u[j,k]),int(u[j,k]+a),int(i[j]),int(i[j]+n)))
 pieces.sort(reverse=True)
 count=len(pieces);curr=-radius;out=[];gaps=[]
 while curr<radius:
  opts=[]
  while pieces and pieces[-1][0]<curr-1e-8:opts.append(pieces.pop())
  if not opts or max(a[1] for a in opts)<curr:
   if not pieces:
    gaps.append((curr,radius));break
   gaps.append((curr,pieces[-1][0]));curr=pieces[-1][0]+1e-7;continue
  best=max(opts,key=lambda v:v[1])
  out.append(best);curr=best[1]
 print(group,stride,ppm,count,len(out),'gaps',len(gaps),gaps[:6],flush=True)
 with open(f'offset-{group}-{stride}-{ppm}.txt','w') as f:
  for r in out:print(*r,file=f)
if __name__=='__main__':
 for k in sys.argv[1:]:
  for stride in ([4,1] if k=='middle' else [1]):
   cover(k,stride,500)
