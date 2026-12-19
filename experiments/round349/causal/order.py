import sys,random
sys.path.insert(0,'../../round344/full')
from graph import *
T=32
def apply(rows,v):
 return [sum(c*v[j]for j,c in row)for row in rows]
def P(rows,x):
 r=x;y=[0.]*N
 for a in coefs:
  r=apply(rows,r)
  y=[s+a*u for s,u in zip(y,r)]
 return y
def plain(rows,x,v,offset=0):
 out=[]
 for t in range(T):
  y=P(rows,x)
  v,x=x,[core.G[(t+offset)%4]*a-b-.04*c for a,b,c in zip(x,v,y)]
  out.append(x)
 return out
def blocked(rows,x,ref):
 # Apply twice the four-tick half trace as a polynomial in the graph operator.
 m=s.m
 def times(a,q):return [a*z-y/25 for z,y in zip(q,P(rows,q))]
 v=x;x=ref[3];err=0.
 for t in range(7,T,4):
  u=times(m,times(2,times(m-2,x)))
  v,x=x,[2*a-b-c/25 for a,b,c in zip(x,v,P(rows,u))]
  err=max(err,max(map(lambda z:abs(z[0]-z[1]),zip(x,ref[t]))))
 return err
class Local:
 def __init__(self,rows,x,v):
  self.rows=rows;self.h=[0]*N
  self.x=x.copy();self.v=v.copy();self.val=x.copy();self.saved=[None]*N;self.acc=[0.]*N
 def event(self,i,latest):
  t=self.h[i];level=t%4
  row=self.rows[i]
  if any(self.h[j]==(t-1)%16 for j,c in row):return False
  assert all(self.h[j] in (t,(t+1)%16)for j,c in row)
  y=sum(c*(self.val[j]if latest or self.h[j]==t else self.saved[j]) for j,c in row)
  self.saved[i]=self.val[i];self.acc[i]+=coefs[level]*y
  if level==3:
   self.v[i],self.x[i]=self.x[i],core.G[t//4]*self.x[i]-self.v[i]-.04*self.acc[i]
   self.val[i]=self.x[i];self.acc[i]=0.
  else:self.val[i]=y
  self.h[i]=(t+1)%16
  return True
def schedule(rows,x,v,ref,style,seed,latest=False):
 rng=random.Random(seed);law=Local(rows,x,v)
 # The counters are used only for observation and finite termination.
 counts=[0]*N;todo=list(range(N));complete=attempt=0;error=0.;mid=0;spread=0
 while todo:
  if style==2:j=-1
  else:j=rng.randrange(len(todo))
  i=todo[j]
  attempt+=1
  if style==1 and i%7==0 and rng.random()<.9:continue
  if law.event(i,latest):
   counts[i]+=1;complete+=1
   if counts[i]%4==0:
    error=max(error,abs(law.x[i]-ref[counts[i]//4-1][i]))
    if not i and counts[i]==4*T//2:mid=attempt
   if complete%N==0:spread=max(spread,max(counts)-min(counts))
   if counts[i]==4*T:todo[j]=todo[-1];todo.pop()
  elif style==2:
   # Push the blocking neighbor to the front, without reading a global age.
   u=next(k for k,c in rows[i]if law.h[k]==(law.h[i]-1)%16)
   k=todo.index(u);todo[k],todo[-1]=todo[-1],todo[k]
  assert attempt<50000000
 return error,attempt,mid,spread
if __name__=='__main__':
 rng=random.Random(349)
 field=lambda:[complex(rng.uniform(-1,1),rng.uniform(-1,1))for _ in range(N)]
 x,v=field(),field()
 for n in (1,4):
  for i,p in enumerate((points[0],points[1],points[3])):
   rows=[list(w.items())for w in graph(n,p)]
   assert all(any(k==a for k,d in rows[j])for a,row in enumerate(rows)for j,c in row)
   ref=plain(rows,x,v);alt=plain(rows,x,v,1)
   er=blocked(rows,x,ref)
   diff=max(abs(a-b)for a,b in zip(ref[-1],alt[-1]))
   print('blocked',n,i,er,diff,flush=True)
   assert er<1e-9 and diff>1e-5
   for style in (0,1,2,3):
    z=schedule(rows,x,v,ref,style%3,349+i,style==3)
    print('schedule',n,i,style,*z,flush=True)
    assert z[0]>1e-5 if style==3 else z[0]<1e-12
