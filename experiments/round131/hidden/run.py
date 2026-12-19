from acquire import *
import math,cmath
from collections import Counter
delta=math.tau/5
def coeff(v):
 y=[x-sum(v)/5 for x in v]
 return .4*sum(z*cmath.exp(1j*delta*i) for i,z in enumerate(y))
def decode(z,t=1e-12):
 return round(cmath.phase(z*z)/delta)*3%5 if abs(z)>t else None
def data():
 raw=array('d',Path('profiles.bin').read_bytes())
 if sys.byteorder!='little':raw.byteswap()
 ix=0;out={}
 for (L,q),jobs in groups():
  for a,b,k,g,mu,n in jobs:
   for T in [0,.4,.8,1.6]:
    v=[]
    for i in range(L):
     K,G,U,F=raw[ix:ix+4];ix+=4
     v.append(dict(K=K,G=G,U=U,F=F,E=K+G+U,P=K+G-U,Q=K-G-U,H=K+U))
    out[L,q,a,b,g,mu,n,T,k]=v
 assert ix==len(raw)
 return out
def summarize(raw):
 group={}
 for key in raw:
  L,q,a,b,g,mu,n,T,k=key
  if not mu or k:continue
  v=[raw[*key[:-1],i] for i in range(5)]
  z={field:coeff([f[0][field] for f in v]) for field in v[0][0]}
  z['total']=coeff([sum(r['E'] for r in f)/L for f in v])
  group[key[:-1]]=dict(L=L,q=q,a=a,b=b,g=g,n=n,T=T,goal=None if min(a,b)<0 or g==0 else q*a*b%5,z=z)
 return list(group.values())
def report(raw,rows):
 for L in [1,16,32]:
  loss=[];unmarked=[];coshift=[];fixed=[]
  for key,v in raw.items():
   l,q,a,b,g,mu,n,T,k=key
   if l!=L:continue
   e0=sum(t['E'] for t in raw[l,q,a,b,g,mu,n,0,k])/L
   loss.append(abs(sum(t['E'] for t in v)/L-e0))
   if min(a,b)<0 or n!=32 or not g:continue
   ref=raw[l,q,0,b,g,mu,n,T,(k-q*a*b)%5 if mu else 0]
   err=max(abs(u[c]-r[c]) for u,r in zip(v,ref) for c in u)
   if mu:coshift.append(err)
   else:unmarked.append(err)
   if k==0 and mu:
    r=raw[l,q,(-a)%5,b,g,mu,n,T,0]
    fixed.append(max(abs(u['P']-s['P']) for u,s in zip(v,r)))
  print('size',L,'loss,unmarked,coshift,fixed +/-',*[max(j) for j in [loss,unmarked,coshift,fixed]])
  for T in [0,.4,.8,1.6]:
   v=[r for r in rows if r['T']==T and r['L']==L and r['n']==32]
   live=[r for r in v if r['goal']!=None];omit=[r for r in v if r['goal']==None]
   for key in ['P','K','U','E','H','Q','total']:
    if T!=.8 and key not in ['P','total']:continue
    if L==1 and key in ['Q','H','total'] and T==.8:continue
    print(T,key,len(live),*[Counter(None if decode(r['z'][key],t)==None else (decode(r['z'][key],t)-r['goal'])%5 for r in live) for t in [1e-12,1e-10]],'range',min(abs(r['z'][key]) for r in live),max(abs(r['z'][key]) for r in live),'null',len(omit),max([abs(r['z'][key]) for r in omit] or [0]))
   if T==.8:
    print('a=2',[(r['b'],abs(r['z']['P']),abs(r['z']['E'])) for r in live if r['a']==2 and r['q']==1])
 for n in [16,32,64]:
  v=[r for r in rows if r['L']==1 and r['q']==1 and r['a']==2 and r['goal']!=None and r['T']==.8 and r['n']==n]
  print('refinement',n,[abs(r['z']['P']) for r in v])
if __name__=='__main__':
 raw=data()
 rows=summarize(raw)
 report(raw,rows)
 Path('results.json').write_text(json.dumps(rows,default=lambda z:[z.real,z.imag],allow_nan=False,separators=(',',':'))+'\n')
