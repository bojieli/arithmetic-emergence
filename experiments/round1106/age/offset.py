from age import phase,base
import numpy as np
def cover(ref,name):
 p,_,_,_=phase(ref);q,v,_,_=phase(name)
 d=np.sqrt(1-v*v);tol=.0005
 n=8001
 # Outer rest A, inner moving duration including smallest allowable B.
 # Longest incompatible A maximizes the upper endpoint.
 pieces=[]
 for moving_gap in range(int(np.ceil(1000/d)),int(np.ceil(2000/d)),1):
  B=moving_gap*d
  A=int(np.ceil(B*(1-tol)/(1+tol)))-1
  if A<1000:continue
  assert B*(1-tol)>A*(1+tol)
  i=np.arange(2000,n-moving_gap,1)
  a=np.searchsorted(p,q[i])
  for shift in range(-20,21):
   j=a+shift
   good=(j>=2000)&(j+A<n)
   l=i[good];s=j[good]
   low=p[s]-q[l];hi=p[s+A]-q[l+moving_gap]
   z=np.flatnonzero(hi-low>1e-4)[::6]
   for z in z:
    pieces.append((low[z],hi[z],int(s[z]),int(s[z]+A),int(l[z]),int(l[z]+moving_gap)))
 pieces.sort(reverse=True)
 target=-2*np.pi
 chain=[]
 while target<2*np.pi:
  opts=[]
  while pieces and pieces[-1][0]<target:opts.append(pieces.pop())
  if not opts or max(u[1] for u in opts)<=target:break
  hit=max(opts,key=lambda u:u[1])
  chain.append(hit)
  target=hit[1]
 print(name,len(pieces),'end',target,'complete',target>=2*np.pi,'n=',len(chain))
 with open('cover-'+name+'.txt','w') as f:
  for row in chain:print(*row,file=f)
if __name__=='__main__':
 for r,m in [('rest','moving'),('timer','timem'),('finer','finem'),('wider','widem'),('symr','symm'),('rest','match')]:cover(r,m)
