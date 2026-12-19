from run import *
from itertools import accumulate

def interpolate(y,u):
 j=max(1,min(len(y)-3,int(u)))
 z=u-j
 return sum(y[j+k]*math.prod((z-b)/(k-b) for b in range(-1,3) if b!=k) for k in range(-1,3))
def compare(name,dense):
 data=load(name+'.txt')
 comp=load(dense+'_dense.txt',.05)
 out=[]
 for cfg,q in data.items():
  m,s,d,L,T,v,e=cfg
  if not v or s<4:continue
  r=data[(m,s,d,L,T,0,e)]
  ref=comp[(m,s,d,40,T,0,e)]
  c=math.sqrt(1+.01/s**2)
  vel=[x/.4 for x in unwrap([x[0] for x in q],L)]
  tau=list(accumulate([.4*math.sqrt(1-(x/c)**2) for x in vel],initial=0))
  for j in [4,5,6]:
   def phase(x):
    angles=[a[min(5,j) if j!=6 else 4] for a in x]
    if j==6 and x is q:
     angles=[math.atan2(math.sin(angle)*math.sqrt(1-(v/c)**2),math.cos(angle)) for angle,v in zip(angles,vel+[vel[-1]])]
    return list(accumulate(unwrap(angles,math.tau),initial=0.))
   R,M,D=map(phase,[r,q,ref])
   disagreement=max(abs(x-y) for x,y in zip(R,D[::8]))
   pred=[interpolate(D,u/.05) for u in tau]
   for t in [120,240]:
    n=int(t/.4)+1
    slope=lambda a:rate([y-x for x,y in zip(a[:n-1],a[1:n])])
    rms=math.sqrt(sum((x-y)**2 for x,y in zip(pred[:n],M[:n]))/n)
    err=slope(M)/slope(pred)-1
    out.append(dict(m=m,s=s,t=t,j=j,rest_volume_error=disagreement,rms=rms,relative_rate_error=err))
    if t==240:print(name,m,s,j,'%.4g %.4g %.4g'%(disagreement,rms,err))
 return out
if __name__=='__main__':
 Path('replay.json').write_text(json.dumps({n:compare(n,v) for n,v in [('standard','slab'),('boost8192','boost8192')]},indent=2)+'\n')
