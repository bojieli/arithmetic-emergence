from zero import *
from holdout import newcases
def check():
 raw=array('d',Path('holdout.bin').read_bytes())
 if sys.byteorder!='little':raw.byteswap()
 ix=0;out=[]
 for (p,N,q,e),pairs in newcases():
  rows=[]
  for a,b in pairs:
   z=[harm(raw[ix+N*i:ix+N*(i+1)]) for i in range(13)]
   ix+=13*N
   for i in [2,3,6,7,10,11]:
    z[i]=[x/((1-cmath.exp(1j*math.tau*k/4))*(1-cmath.exp(1j*math.tau*k/5))) for k,x in zip((3,13),z[i])]
   active=min(a,b)>=0
   target=q*a*b%p if active else None
   pred=([0j,0j] if not active else reduced(p,N,e,q*a%p,b) if b else zero(p,N,e)[2])
   metrics=[]
   for j in range(4):
    read=[dec(p,z[4*t+j]) for t in range(3)]
    ok=read==[None,None,target]
    coef=z[8+j]
    ampl=min(map(abs,coef))
    early=max(abs(c) for k in (0,4) for c in z[k+j])
    delta=max(abs(u-v) for u,v in zip(pred,coef))
    ang=error(p,coef,target) if active else None
    metrics.append(dict(read=read,ok=ok,ampl=ampl,early=early,delta=delta,ang=ang,Z=coef))
   rows.append(dict(a=a,b=b,target=target,pred=pred,metrics=metrics,addition=z[-1]))
  out.append(dict(p=p,N=N,q=q,e=e,rows=rows))
 assert ix==len(raw)
 return out
def summary(out):
 for label,selection in [('all',out),('primary',[r for r in out if r['N']==80]),('other',[r for r in out if r['N']==160])]:
  for j in range(4):
   cases=[row['metrics'][j] for d in selection for row in d['rows'] if row['target']!=None]
   blanks=[row['metrics'][j] for d in selection for row in d['rows'] if row['target']==None]
   print(label,j,len(cases),sum(r['ok'] for r in cases),len(blanks),sum(not r['ok'] for r in blanks),
    min(r['ampl'] for r in cases),max(r['delta'] for r in cases),max(r['early'] for r in cases),max(r['ang'] for r in cases))
@cache
def base(p,N,e,b,w):
 t=math.tau*w/N
 da,db=modes(p,N,e)
 x=math.cos(4*t)
 d=tau*gamma*K/C*e**2*(da*(p-1)/p**2*x*x+db/2)
 a=tau*K*e*x
 fo=[d-a/p+tau*K*e*math.cos(5*t+math.tau*(b*z%p)/p) for z in range(p)]
 b0=sum(R(v) for v in fo)
 return [(b0+R(v+a)-R(v))*20*tau/p for v in fo]
def analytical():
 out=[]
 for N,e,ps in [(80,12.,(9,15,21,25,27,33,35,49)),(160,13.,(21,25,27))]:
  for p in ps:
   good=0;err=0;minamp=1
   empty=zero(p,N,e)
   for b in range(p):
    source=[base(p,N,e,b,w) for w in range(N)] if b else []
    for a in range(p):
     v=harm([row[2*a%p] for row in source]) if b else empty[2]
     good+=dec(p,v)==a*b%p
     err=max(err,error(p,v,a*b))
     minamp=min(minamp,*map(abs,v))
   r=dict(p=p,N=N,e=e,total=p*p,correct=good,worst=err,minimum=minamp,zero=empty,bound=bound(p,N,e))
   out.append(r)
   print('projected',N,p,p*p,good,err,minamp,flush=True)
 return out
if __name__=='__main__':
 reduced_rows=analytical()
 full=check()
 summary(full)
 Path('transfer.json').write_text(json.dumps(dict(reduced=reduced_rows,full=full),allow_nan=False,default=lambda z:[z.real,z.imag],separators=(',',':'))+'\n')

