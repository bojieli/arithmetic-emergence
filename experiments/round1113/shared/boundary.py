from independent import *
import model
old=model.get
def data(n):
 if n.startswith('new'):
  return tuple(a[2000:] for a in raw(Path('../../round1109/isolation/compact'),n[3:]))
 return old(n)
model.get=data
def nested(n,m):
 p,t=data(n);q,s=data(m)
 best=(-1.,)
 for i,x in enumerate(p):
  a=q.searchsorted(x)
  lo=t.searchsorted(t[i]+1000)
  if lo>=len(t) or a>=len(q):break
  b=q.searchsorted(p[lo:],'right')-1
  outer=t[lo:]-t[i];inner=s[b]-s[a]
  e=np.where(inner>=1000,(inner-outer)/(inner+outer)*1e6,-1.)
  k=e.argmax()
  if best[0]<e[k]:
   best=float(e[k]),i+2000,int(lo+k)+2000,int(a)+2000,int(b[k])+2000,float(q[a]-x),float(p[lo+k]-q[b[k]])
 return best
for n in ['symr','tr','rest','newmatched','newaxial']:
 if n=='newaxial' and not Path('../../round1109/isolation/compact/axial.npz').exists():continue
 for a,b in [(n,'newrest'),('newrest',n)]:
  print(a,b,*nested(a,b))
 solve([n,'newrest'],500,'boundary'+n)
