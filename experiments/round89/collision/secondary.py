from run import *
import functools
@functools.lru_cache(None)
def v(k):
 return tuple(cmath.exp(-1j*tau*k*j/360) for j in range(360))
def blind(y):
 p=[y[i%len(y)] for i in range(360)]
 def amp(k):return 2*sum(a*b for a,b in zip(v(k),p))/360
 spec={k:amp(k) for k in set(range(6,31))|set(range(12,61,2))}
 scores=[]
 for k in range(6,31):
  z,t=spec[k],spec[2*k]
  if min(abs(z),abs(t))>1.e-11 and .8<=abs(z)/abs(t)<=1.25:
   scores.append((min(abs(z),abs(t)),k,3*round(5*cmath.phase(z*z*t.conjugate())/tau)%5))
 return max(scores)[1:] if scores else None,len(scores)
def predicted(L,s,a,q):
 v=.25*.04**s
 def onsite(i,z):
  x=v*(math.cos(tau*(4*i/L+z-q*s*a)/5)+math.cos(tau*(3*i/L+2*z+2*q*s*a)/5))
  return .004*x*math.log(max(1e-100,x*x))
 p=[sum(onsite(i,z) for z in range(5))/5 for i in range(L)]
 return [next(coeff(p,L,j)) for j in (1,2)]
def process(L,q):
 buf=array('d',Path(f'{L}_{q}.bin').read_bytes())
 ix=0;rows=[]
 for a in range(-1,5):
  for b in range(-1,5):
   s=next((i for i in range(1,6) if 2*i%5==b),8) if a>=0 else 8
   truth=None if s>5 else (s+1,360//L,q*a*b%5)
   seen=error=None;peaks=0
   for t in range(7):
    y=buf[ix:ix+5*L];ix+=5*L
    if seen==None:
     pair,n=blind(y)
     if pair:seen=(t,*pair);peaks=n
    if t==s+1:
     error=max(abs(next(coeff(y,L,k))/p-1) for k,p in enumerate(predicted(L,s,a,q),1))
   rows.append(dict(L=L,q=q,a=a,b=b,truth=truth,seen=seen,peaks=peaks,err=error))
 return rows
if __name__=='__main__':
 out=[z for L in (12,24,36,60) for q in [1,-1,0] for z in process(L,q)]
 print('miss',sum(r['truth']!=r['seen'] for r in out),'multiple',sum(r['peaks']>1 for r in out),'error',max(r['err'] or 0 for r in out))
 print([r for r in out if r['truth']!=r['seen']][:2])
 Path('secondary.json').write_text(json.dumps(out,indent=1))
