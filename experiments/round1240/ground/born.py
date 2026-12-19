from check import *
from collections import defaultdict
def add(a,b):return a[0]+b[0],a[1]+b[1]
def mul(d,e):
 out=defaultdict(complex)
 for a,x in d.items():
  for b,y in e.items():out[add(a,b)]+=x*y
 return out
def M0(d):return {k:f@M for k,f in d.items()}
def coeff(f):
 a,b,u=f
 d={(0,0):-u[:,None]*np.ones(25)}
 for k,h,y in [((1,0),a,F[0]),((0,1),b,F[1])]:
  d[k]=h[:,None]*y/2
  d[(-k[0],-k[1])]=np.conj(d[k])
 MM=M0(mul(d,d));N=mul(d,M0(d));H=mul(d,MM)
 for k,x in MM.items():N[k]+=.5*x
 return d,N,{k:.5*z for k,z in H.items()}
eig,V=np.linalg.eigh(M)
vals=np.unique(np.round(eig,10))
groups=[(max(0,float(np.mean(eig[abs(eig-l)<1e-8]))),V[:,abs(eig-l)<1e-8]) for l in vals]
def analyze(sol,s,h):
 r,w,f,g=field(sol,s,h)
 a,b,u=f
 rr=r*r
 d,N,H=coeff(f)
 out=[];res=[];drive=0
 den=simpson(rr*.5*(m2[0]**2*a*a+m2[1]**2*b*b),x=r)
 for k,z in H.items():
  om=np.dot(w,k)
  if om<0:continue
  y=N.get(k,0.*z)
  R=y+z
  if k==(0,0):
   R-=.5*(a*a*m2[0]+b*b*m2[1])[:,None]
  elif k in [(1,0),(0,1)]:
   R+=2*m2[k[1]]*u[:,None]*d[k]
  val=simpson(rr*(abs(R)**2).mean(axis=1),x=r)*(1 if om==0 else 2)
  if val<den*1e-25:continue
  drive+=val
  res.append(dict(s=s,j=k[0],l=k[1],omega=om,rms=np.sqrt(val/den)))
  for ev,vec in groups:
   if om*om<=ev+1e-14:continue
   p=np.sqrt((om*om-ev)/B)
   wave=rr*np.sinc(p*r/np.pi)
   power=lambda Z:2*om*p/B*np.sum(abs(simpson(wave[:,None]*Z,x=r,axis=0)@vec)**2)/25
   P=power(R)
   if P>1e-27:out.append(dict(s=s,j=k[0],l=k[1],omega=om,mass=np.sqrt(ev),p=p,P=P,Pquad=power(y)))
 return sorted(out,key=lambda z:-z['P']),sorted(res,key=lambda z:-z['rms']),np.sqrt(drive/den)
if __name__=='__main__':
 sol=solve()
 data=[];err=[];summary=[]
 for s in [1,.875,.75,.625,.5,.375,.25]:
  a,b,e=analyze(sol,s,.125)
  c,_,_=analyze(sol,s,.25)
  data+=a;err+=b
  summary.append(dict(s=s,relative_rms=e,power=sum(z['P'] for z in a),coarse=sum(z['P'] for z in c)))
 save('born',data);save('residual',err);save('scales',summary)
