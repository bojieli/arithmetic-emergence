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
 def evolve(B,h,law):
  q=B*e[0]+h*base;p=B*e[-1]+h*prev
  for t in range(4):
   n=np.mean(q,axis=1,keepdims=True);c=q-n
   S=T(n);inv=1/np.sqrt(1+S**2);b=S*inv
   direct=f[t]*q
   R=-S**5/d**4
   for j in (1,-1,4,-4,5,-5):
    W=K if abs(j)==1 else H if abs(j)==5 else 0.
    D=K*(.8 if abs(j)==1 else .2 if abs(j)==4 else 0.)
    wc=W if law=='full' else D
    wn=D if law=='short' else W
    for axis in (0,1,2):
     if axis!=2 and abs(j)==5:continue
     if axis==1:
      dc=c-c[np.arange(5)[:,None],(np.arange(5)[None,:]+np.arange(5)[:,None]*j)%5,:]
      dn=ds=0.;m=2*b
     else:
      dc=c-np.roll(c,-j,axis)
      dn=n-np.roll(n,-j,axis)
      ds=S-np.roll(S,-j,axis)
      m=b+np.roll(b,-j,axis)
     if W:direct-=W*(dc+dn)
     if wc:direct+=.001*wc*m*dc
     R+=.001*(wn*m*ds+.5*inv**3*(wn*ds**2+wc*np.mean(dc*dc,axis=1,keepdims=True)))
   q,p=2*q-p+.04*(direct+T(R)),q
  return q,p
 rows=[]
 for law in ('split','short','full'):
  obs=[]
  for a in (.002,.001):
   phi=[]
   for B in (-a,a):
    h=a/10
    u,v=evolve(B,h,law);s,t=evolve(B,-h,law)
    q=(u-s)/(2*h);p=(v-t)/(2*h)
    shifts=[]
    for test,l,th in waves:
     y=np.sum(test*q);prevout=np.sum(test*p)
     z=(prevout-l.conjugate()*y)/(l-l.conjugate())
     shifts.append(-cmath.phase(z*cmath.exp(1j*th))*d/.8)
    phi.append(shifts)
   obs.append([(x-y)/(2*a) for x,y in zip(*phi)])
  for i,(r,j) in enumerate(modes(d)):
   alpha=(4*obs[1][i]-obs[0][i])/3
   ref=target(d,r,j,law)
   rows.append(dict(d=d,law=law,r=r,j=j,coarse=obs[0][i],fine=obs[1][i],alpha=alpha,target=ref,error=alpha/ref-1,
     relative_full=abs(alpha-ref)/target(d,r,j,'full')))
  print(d,law,[(round(z['error'],6),round(z['relative_full'],8)) for z in rows[-5:]],flush=True)
 return rows
if __name__=='__main__':
 Path('direct.json').write_text(json.dumps([q for d in (8,32,64) for q in trial(d)],indent=1))
