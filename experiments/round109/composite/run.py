from acquire import *
from functools import cache
K=.20890894205034952
C=12*(1+K)
A=84.79318771573914
V=A+.04*((.2*math.log(A)-1-C)*A)
tau=.04
gamma=.001
def modes(p,N,e):
 da=6*(1+K)-2*K*math.cos(4*math.tau/N)-2*math.cos(20*math.tau/N)
 db=4*(1+K)-2*K*math.cos(5*math.tau/N)-2*math.cos(25*math.tau/N)
 return da,db
def bound(p,N,e):
 da,db=modes(p,N,e)
 D=tau*gamma*K/C*e**2*(da*(p-1)/p**2+db/2)
 M=(2-1/p)*tau*K*e+D
 H=20*tau*(tau*K*e)**3/(40*V**2)*(p-2)/p**2
 R=2*tau*20*.01*M**5/V**4/(1-(M/V)**2)
 return dict(D=D,M=M,H=H,R=R,ratio=R/H,error=16*math.asin(R/H) if R<H else None,budget=math.pi/p)
@cache
def dft(N):
 return [[2*cmath.exp(-1j*math.tau*k*t/N)/N for t in range(N)] for k in (3,13)]
def harm(x):
 return [sum(a*b for a,b in zip(w,x)) for w in dft(len(x))]
def dec(p,Z):
 if min(map(abs,Z))<=1.e-10:return None
 x=13*cmath.phase(-Z[0])-3*cmath.phase(-Z[1])
 return round(p*x/math.tau)*pow(-32,-1,p)%p
def error(p,Z,t):
 return abs(cmath.phase(cmath.exp(1j*(13*cmath.phase(-Z[0])-3*cmath.phase(-Z[1])+32*math.tau*t/p))))
def R(t):
 # Odd Taylor terms 3..13. The remainder is negligible for our amplitudes.
 u=(t/V)**2
 return -.2*t*u*(1/6+u*(1/20+u*(1/42+u*(1/72+u*(1/110+u/156)))))
@cache
def reduced(p,N,e,qa,b):
 assert 0<b<p
 da,db=modes(p,N,e)
 out=[]
 for w in range(N):
  t=math.tau*w/N
  x=math.cos(4*t)
  d=tau*gamma*K/C*e**2*(da*(p-1)/p**2*x*x+db/2)
  acc=0.
  for z in range(p):
   f=(z==0)-1/p
   y=math.cos(5*t+math.tau*((b*(z+2*qa))%p)/p)
   acc+=R(tau*K*e*(f*x+y)+d)
  out.append(acc*20*tau/p)
 return harm(out)
def predict(p,N,e,qa,b):
 H=bound(p,N,e)['H']
 return [-H*cmath.exp(1j*math.tau*j*qa*b/p) for j in (-2,2)]
def analyze():
 raw=array('d',Path('profiles.bin').read_bytes())
 if sys.byteorder!='little':raw.byteswap()
 ix=0
 groups=[]
 for (p,N,q,e),pairs in cases():
  records=[]
  for a,b in pairs:
   z=[harm(raw[ix+N*i:ix+N*(i+1)]) for i in range(7)]
   ix+=7*N
   active=min(a,b)>=0
   target=q*a*b%p if active else None
   reads=[]
   for j in (0,1):
    outcomes=[dec(p,z[2*t+j]) for t in range(3)]
    ti=next((t for t in range(3) if outcomes[t]!=None),None)
    reads.append([ti,outcomes[ti] if ti!=None else None])
   err=error(p,z[4],target) if active else None
   pre=max(abs(s) for i in [0,2] for s in z[i])
   best=min(abs(s) for s in z[4])
   forced=max(abs(s) for s in z[6])
   chk=lead=None
   if active and b:
    chk=max(abs(v-h) for v,h in zip(z[4],reduced(p,N,e,q*a%p,b)))
    lead=max(abs(v/h-1) for v,h in zip(z[4],predict(p,N,e,q*a%p,b)))
   records.append(dict(a=a,b=b,target=target,z=z,reads=reads,angle=err,pre=pre,minamp=best,forced=forced,chk=chk,lead=lead))
  active=[r for r in records if r['target']!=None]
  blanks=[r for r in records if r['target']==None]
  charged=[r for r in active if r['b']]
  neutral=[r for r in active if not r['b']]
  count=[]
  for j in (0,1):
   count.append(dict(n=len(active),hit=sum(r['reads'][j]==[2,r['target']] for r in active),
    wrong=sum(r['reads'][j][1] not in (None,r['target']) for r in active),silent=sum(r['reads'][j][0]==None for r in active),
    controls=len(blanks),false=sum(r['reads'][j][0]!=None for r in blanks)))
  metrics=dict(pre=max(r['pre'] for r in records),minamp=min(r['minamp'] for r in active),
     angle=max(r['angle'] for r in active),gamma_charged=max(r['forced'] for r in charged),gamma_zero=max(r['forced'] for r in neutral),
     direct=max(r['chk'] for r in charged),relative=max(r['lead'] for r in charged))
  print((p,N,e,q),count,metrics)
  groups.append(dict(p=p,N=N,e=e,q=q,records=records,summary=count,metrics=metrics))
 assert ix==len(raw)
 return groups
def hold():
 out=[]
 for p,N,q,e in [(9,40,1,10),(15,40,1,10),(21,40,1,10),(25,40,1,10),(9,80,1,8),(15,80,-1,16),(9,40,1,2)]:
  aok=0;amax=0;mag=100;miss=0;div=0
  for a in range(p):
   for b in range(1,p):
    Z=reduced(p,N,e,(q*a)%p,b)
    aok+=dec(p,Z)==(q*a*b)%p
    amax=max(amax,error(p,Z,q*a*b))
    mag=min(mag,*map(abs,Z))
    miss=max(miss,*[abs(v/h-1) for v,h in zip(Z,predict(p,N,e,q*a,b))])
    div+=bool(a>0 and a*b%p==0 and dec(p,Z)==0)
  row=dict(p=p,N=N,q=q,e=e,count=p*(p-1),correct=aok,angular=amax,minamp=mag,max_relative=miss,zero_product=div,bound=bound(p,N,e))
  out.append(row)
  print(row)
 return out
if __name__=='__main__':
 result=dict(full=analyze(),reduced=hold())
 Path('results.json').write_text(json.dumps(result,allow_nan=False,default=lambda z:[z.real,z.imag],separators=(',',':'))+'\n')

