from wind_acquire import *
from run import coeff,decode,Counter,cmath,math,delta
def harmonic(v):
 n=len(v);mu=sum(v)/n
 return (2/n)*sum((x-mu)*cmath.exp(1j*math.tau*i/n) for i,x in enumerate(v))
def extract():
 raw=array('d',Path('winding.bin').read_bytes())
 if sys.byteorder!='little':raw.byteswap()
 ix=0;out=[]
 for (L,q),jobs in windgroups():
  for a,b,k,g,mu,n in jobs:
   for T in [0,.4,.8,1.6]:
    prof=[]
    for i in range(L):
     K,G,U,F,err=raw[ix:ix+5];ix+=5
     prof.append(dict(K=K,G=G,U=U,F=F,E=K+G+U,P=K+G-U,Q=K-G-U,H=K+U,err=err))
    energy=sum(r['E'] for r in prof)/L
    if T==0:e0=energy
    amp={j:harmonic([p[j] for p in prof]) for j in prof[0]}
    amp['four']=harmonic([p['P'] for p in prof[::L//4]])
    out.append(dict(a=a,b=b,q=q,k=k,g=g,L=L,T=T,goal=None if min(a,b)<0 or g==0 else (q*a*b-k)%5,z=amp,energy=energy,loss=abs(energy-e0),balance=max(abs(r['err']) for r in prof),p0=prof[0]['P']))
 assert ix==len(raw)
 return out
def report(rows):
 print('energy drift and continuity',*[max(r[k] for r in rows) for k in ('loss','balance')])
 for T in [0,.4,.8,1.6]:
  sample=[r for r in rows if r['L']==20 and r['T']==T]
  live=[r for r in sample if r['goal']!=None and not r['k']]
  omit=[r for r in sample if r['goal']==None]
  mismatch=[r for r in sample if r['k']]
  for k in ('P','four','Q','K','U','E','H'):
   if T!=.8 and k not in ('P','E'):continue
   print(T,k,len(live),*[Counter(None if decode(r['z'][k],t)==None else (decode(r['z'][k],t)-r['goal'])%5 for r in live) for t in [1e-12,1e-10]],'min',min(abs(r['z'][k]) for r in live),'omit',len(omit),max(abs(r['z'][k]) for r in omit),'offset',sum(decode(r['z'][k])==r['goal'] for r in mismatch))
  if T==.8:
   print('E total variation',max(abs(r['energy']-s['energy']) for r in live for s in live if (r['b'],r['q'])==(s['b'],s['q'])))
   print('origin reflection',max(abs(r['p0']-s['p0']) for r in live for s in live if (r['b'],r['q'],r['a'])==(s['b'],s['q'],-s['a']%5)))
 for L in (20,40,80):
  v=[r for r in rows if r['q']==1 and r['g'] and not r['k'] and r['a']==2 and r['b']>=0 and r['T']==.8 and r['L']==L]
  print(L,[(r['b'],abs(r['z']['P']),abs(r['z']['E'])) for r in v])
if __name__=='__main__':
 r=extract()
 report(r)
 Path('wind.json').write_text(json.dumps(r,default=lambda z:[z.real,z.imag],allow_nan=False,separators=(',',':'))+'\n')
