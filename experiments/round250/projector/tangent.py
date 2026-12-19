from model import *
import numpy as np,cmath
def trial(d):
 n=600*d;K=k0/d**2;H=1+k0-K;C=12*(1+k0)
 x,z,w=np.ogrid[:5,:5,:n]
 waves=[];base=prev=0.
 for r,j in modes(d):
  v,l,th,short,full=profile(d,r,j)
  psi=np.asarray(v)[:,None,None]*np.exp(2j*np.pi*((r*z)%5/5+(j*w)%n/n))
  norm=np.sum(abs(psi)**2)
  waves.append((psi.conj()*(2/norm),l,th))
  base=base+psi.real
  prev=prev+(l*psi).real
 def T(q):
  L=K*(2*q-np.roll(q,1,0)-np.roll(q,-1,0)+2*q-np.roll(q,1,2)-np.roll(q,-1,2))+H*(2*q-np.roll(q,5,2)-np.roll(q,-5,2))
  return q-L/C

 def evolve(law):
  q,p=base,prev
  u=v=np.zeros_like(base)
  s=t0=e[0]
  for t in range(4):
   n=np.mean(q,axis=1,keepdims=True);c=q-n
   S=T(n)
   free=f[t]*q;delta=f[t]*u
   source=np.zeros_like(q);neutral=np.zeros_like(n)
   for j in (1,-1,4,-4,5,-5):
    W=K if abs(j)==1 else H if abs(j)==5 else 0.
    D=K*(.8 if abs(j)==1 else .2 if abs(j)==4 else 0.)
    wc=W if law=='full' else D
    wn=D if law=='short' else W
    for axis in (0,1,2):
     if axis!=2 and abs(j)==5:continue
     def difference(a):
      if axis==1:return a-a[np.arange(5)[:,None],(np.arange(5)[None,:]+np.arange(5)[:,None]*j)%5,:]
      return a-np.roll(a,-j,axis)
     if W:
      free-=W*difference(q)
      delta-=W*difference(u)
     if wc:source+=wc*difference(c)
     if wn and axis!=1:neutral+=wn*difference(S)
   q,p=2*q-p+.04*free,q
   u,v=2*u-v+.04*(delta+.002*s*(source+T(neutral))),u
   s,t0=2*s-t0+.04*f[t]*s,s
  return u,v
 rows=[]
 for law in ('split','short','full'):
  q,p=evolve(law)
  for (r,j),(test,l,th) in zip(modes(d),waves):
   delta=(np.sum(test*p)-l.conjugate()*np.sum(test*q))/(l-l.conjugate())
   alpha=(delta*cmath.exp(1j*th)).imag*d/.8
   ref=target(d,r,j,law)
   rows.append(dict(d=d,law=law,r=r,j=j,alpha=alpha,target=ref,error=alpha/ref-1))
  print(d,law,max(abs(z['error']) for z in rows[-5:]),flush=True)
 return rows
if __name__=='__main__':
 Path('tangent.json').write_text(json.dumps([q for d in (8,32,64) for q in trial(d)],indent=1))
