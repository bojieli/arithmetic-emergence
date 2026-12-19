import json,math,cmath
from array import array
from acquire import cases,jobs,qval,name,Path
from bound import radii
tau=math.tau
delta=tau/5
threshold=1e-11
def first(u,L,kernel,prec=None):
 out=[]
 event=None
 for t in range(7):
  a=[]
  for i in range(2):
   seg=u[L*(2*t+i):L*(2*t+i+1)]
   if prec!=None:seg=[round(x,prec) for x in seg]
   a.append(sum(x*y for x,y in zip(seg,kernel)))
  out.append(a)
  if event==None and max(map(abs,a))>threshold:
   arg=cmath.phase(a[0]*a[1].conjugate())
   event=(t,round(arg/delta)%5 if min(map(abs,a))>threshold else None,arg)
 return (event or (None,None,None)),out
def reduced(a,b,o,mask,alpha,pp,pm,q,L,s,kernel):
 E=.25*.04**s
 def f(x):return .004*x*math.log(max(1e-100,x*x))
 out=[]
 for i,sign in enumerate([1,-1]):
  if not mask&(1<<i):
   out.append(0j);continue
  beta=(pp if i==0 else pm)[a]
  x=0j
  for w in range(o,o+L):
   h=tau*w/(5*L)
   for z in range(5):
    v=E*math.cos(4*h+(z-sign*q*a*s)*delta+alpha)
    u=E*math.cos(3*h+2*(z+sign*q*a*s)*delta+beta)
    x+=(f(v+u)-f(v)-f(u))*kernel[w-o]/5
  out.append(x)
 return out
def wrap(x):return math.remainder(x,tau)
def analyze():
 results=[]
 for L,kind,J in jobs():
  q=qval(kind);kernel=[2/L*cmath.exp(-1j*tau*j/L) for j in range(L)]
  raw=array('d',Path(name(L,kind,J)).read_bytes())
  rows=[];overlap=0
  if J==5:replica=array('d',Path(name(L,kind,1)).read_bytes())
  for idx,row in enumerate(cases(L,kind,J)):
   a,b,o,mask,alpha,pp,pm=row
   u=raw[14*L*idx:14*L*(idx+1)]
   if J==5:
    v=replica[14*L*(idx+24):14*L*(idx+25)]
    overlap=max(overlap,max(abs(x-y) for x,y in zip(u,v)))
   s=next((i for i in range(1,6) if 2*i%5==b),None) if a>=0 else None
   (t,p,phase),record=first(u,L,kernel)
   target=None;error=None;dev=None;offset=None;score=None;desired=None
   if s!=None:
    H=.002*.25*.04**s
    x,y=record[s+1]
    r=reduced(*row,q,L,s,kernel)
    dev=max(abs(x-r[0]),abs(y-r[1]))/H
    if mask==3:
     target=q*a*b*delta+pm[a]-pp[a]
     desired=q*a*b%5
     measured=cmath.phase(x*y.conjugate())
     error=abs(wrap(measured-target))
     offset=[round((measured-tau*j/L)/delta)%5 for j in range(L)]
     score=p==desired and t==s+1
   prior=max(abs(z) for pair in record[:s+1 if s else 7] for z in pair)
   quant=[]
   if kind=='standard' and J==1:
    for digit in [14,13,12,11,10,9]:
     (tt,y,ph),_=first(u,L,kernel,digit)
     quant.append((tt==s+1 and y==desired) if s else (y==None))
   rows.append(dict(a=a,b=b,t=t,read=p,scheduled=s+1 if s else None,angle=phase,truth=target,error=error,
        dev=dev,prior=prior,success=score,offset_correct=sum(z==desired for z in offset) if offset else None,quant=quant))
  active=[r for r in rows if r['scheduled']!=None]
  score=dict(n=len(active),hits=sum(r['success']==True for r in active),wrong=sum(r['read']!=None and not r['success'] for r in active),
    accepted=sum(r['read']!=None for r in active),timing=sum(r['scheduled']==r['t'] for r in active),false=sum(r['scheduled']==None and r['read']!=None for r in rows),
    residual=max((r['error'] or 0) for r in active),prior=max(r['prior'] for r in rows),dev=max(r['dev'] for r in active),overlap=overlap)
  print(L,kind,J,score,flush=True)
  results.append(dict(L=L,kind=kind,J=J,score=score,rows=rows))
 return results
if __name__=='__main__':
 cert=[radii(L) for L in (6,12,30,60,84,132,216)]
 trials=analyze()
 nominal=[z for z in trials if z['J']==1 and z['kind']=='standard']
 for digit in range(6):
  print(14-digit,sum(r['quant'][digit] for z in nominal for r in z['rows'] if r['scheduled']),sum(not r['quant'][digit] for z in nominal for r in z['rows'] if not r['scheduled']))
 print('offset',sum(r['offset_correct'] or 0 for z in nominal for r in z['rows']),sum(25*z['L'] for z in nominal))
 Path('results.json').write_text(json.dumps(dict(certificate=cert,trials=trials),indent=1))
