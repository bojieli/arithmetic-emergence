from settings import *
import sys
from functools import cache
from bound import audit
def payload(name):
 data=array('d',Path(name+'.bin').read_bytes())
 if sys.byteorder!='little':data.byteswap()
 return data
def H(s):return .0005*.04**s
def decide(z,p,threshold):
 hi=max(map(abs,z));lo=min(map(abs,z))
 if hi<=threshold:return None
 if lo<=max(hi*.5,threshold):return -1
 turn=cmath.phase(z[0]**2*(z[1]*z[2]).conjugate())/math.tau
 return (round(p*turn)*pow(-4,-1,p))%p
def delta(z,p,a,b,q):
 return abs(cmath.phase(z[0]**2*(z[1]*z[2]).conjugate()*cmath.exp(4j*math.tau*q*a*b/p)))
def groups():
 return dict(n=0,correct=0,wrong=0,abstain=0,offtime=0,zero_divisors=0,zero_divisors_ok=0)
def count(d,x,out,expected,time=True,divisor=False):
 r=d.setdefault(x,groups())
 r['n']+=1
 if divisor:r['zero_divisors']+=1
 if out==expected:
  r['correct']+=1
  if not time:r['offtime']+=1
  if divisor:r['zero_divisors_ok']+=1
 elif out==-1 or out==None:r['abstain']+=1
 else:r['wrong']+=1
def direct():
 data=payload('contact')
 bank={}
 report={}
 rows=[]
 i=0
 for job in contact_jobs():
  p,a,b,q,_,_,alpha,beta,origin=job
  m,g,L,s,bins=params(p,b)
  comp=[complex(data[k],data[k+1]) for k in range(i,i+18,2)]
  i+=18
  u=96/(2*g-3)**2
  clip=(72/math.e)*1e-50/(.25*.04**p)
  r=report.setdefault(str(p),dict(ub=u,clip=clip,max_phase=0.,max_alias=0.,min_amp=2.,min_ratio=1.,max_subset_ratio=0.,false=0,controls=0,groups={}))
  for mask in range(8):
   z=[sum(comp[3*j+k] for j in range(3) if mask&(1<<j)) for k in range(3)]
   bank[job[:4]+(mask,)]=z
   leading=[cmath.exp(1j*(2*alpha-beta-4*math.tau*q*x*s/p+math.tau*n*origin/L)) if mask&(1<<j) else 0j
         for j,(x,n) in enumerate(zip((a,4*p,7*p),bins))]
   alias=sum(abs(w-v) for w,v in zip(z,leading))
   r['max_alias']=max(r['max_alias'],alias)
   hi=max(map(abs,z));lo=min(map(abs,z))
   ratio=lo/hi if hi else 0.
   read=decide(z,p,H(p)*.5/H(s))
   if mask==7:
    r['min_ratio']=min(r['min_ratio'],ratio)
    r['min_amp']=min(r['min_amp'],lo)
    r['max_phase']=max(r['max_phase'],delta(z,p,a,b,q))
    for name,th in [('adaptive',H(p)*.5),('fixed',1e-11)]:
     count(r['groups'],f'{q}_{name}',decide(z,p,th/H(s)),q*a*b%p,True,(a>0 and b>0 and a*b%p==0))
   else:
    r['max_subset_ratio']=max(r['max_subset_ratio'],ratio)
    r['controls']+=1
    r['false']+=int(read not in [None,-1])
  r['controls']+=1
  r['false']+=int(decide([0j]*3,p,H(p)*.5/H(s)) not in [None,-1])
  if p<=33:
   assert r['max_alias']<u+clip+1e-9
   assert r['max_phase']<math.pi/p
 assert i==len(data)
 return report,bank
@cache
def weights(p):
 _,_,L,_,bins=params(p,0)
 return [[cmath.exp(-1j*math.tau*n*w/L)*(2/L) for w in range(L)] for n in bins]
def full(bank,diff=False):
 from diffjobs import extra
 data=payload('difference' if diff else 'profiles')
 out=[]
 d={}
 idx=0
 for p,a,b,q,mask,B,alpha,beta,origin in (extra() if diff else jobs()):
  m,g,L,s,bins=params(p,b)
  active=mask==7 and B
  end=(s if B and mask else p)+1
  expected=q*a*b%p if active else None
  raw=[[],[]]
  for t in range(end+1):
   for j in range(2):
    f=data[idx:idx+L]
    idx+=L
    factor=2*(1-cmath.exp(1j*math.tau*((g-1)//2)/g)) if diff else 1
    raw[j].append([sum(c*r for c,r in zip(v,f))/factor*cmath.exp(1j*math.tau*n*origin/L) for n,v in zip(bins,weights(p))])
  for j,trace in enumerate(raw):
   contact=bank[p,a,b,q,mask] if B else [0,0,0]
   err=max(abs(x/H(s)-y) for x,y in zip(trace[s+1],contact)) if s+1<=end else None
   pre=max(abs(x) for z in trace[:s+1] for x in z)
   for name,th in [('adaptive',.5*H(p)),('fixed',1e-11)]:
    code=[decide(z,p,th) for z in trace]
    event=next((i for i,val in enumerate(code) if val!=None),None)
    answer=code[event] if event!=None and code[event]>=0 else None
    scheduled=code[s+1] if code[s+1]!=-1 else None
    group=f'{p}_{j}_{name}_'+('active' if active else 'omit')
    count(d,group,answer,expected,event==s+1 if active else True)
    out.append(dict(p=p,a=a,b=b,q=q,mask=mask,B=B,quantized=j,threshold=name,expected=expected,
        first=event,answer=answer,scheduled=scheduled,s=s,pre=pre,before=max(abs(x) for z in trace[:s] for x in z),error=err))
 assert idx==len(data)
 return dict(rows=out,groups=d)
if __name__=='__main__':
 d,bank=direct()
 for p,r in d.items():
  print('P',p,round(r['max_phase'],7),round(r['max_alias'],7),r['false'],r['controls'],[g['correct'] for g in r['groups'].values()])
 f=full(bank)
 z=full(bank,True)
 for label,block in [('raw',f),('paired',z)]:
  for k,r in block['groups'].items():print(label,k,r['n'],r['correct'],r['wrong'],r['offtime'])
 Path('results.json').write_text(json.dumps(dict(direct=d,full=f,difference=z,bound=[audit(p) for p in range(3,52,2)]),indent=1,allow_nan=False)+'\n')
