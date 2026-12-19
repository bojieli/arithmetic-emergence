import math,cmath,subprocess,tempfile,json
from pathlib import Path
from array import array
from concurrent.futures import ThreadPoolExecutor
from functools import lru_cache
tau=2*math.pi;D=2520
@lru_cache(None)
def kernel(k,n):return [cmath.exp(-1j*tau*k*j/n) for j in range(n)]
def fourier(y,k):return 2*sum(u*v for u,v in zip(y,kernel(k,len(y))))/len(y)
def fft(y):
 # Mixed radix. Full first-frame power spectrum of a fixed-length record.
 n=len(y)
 if n==1:return y
 m=next(k for k in [2,3,5,7] if n%k==0)
 r=[fft(y[i::m]) for i in range(m)]
 z=kernel(1,n)
 return [sum(row[j%(n//m)]*z[(j*i)%n] for i,row in enumerate(r)) for j in range(n)]
def classify(data):
 sp=fft(data[1])
 peak,k=max((abs(sp[j])*2/D,j) for j in range(1,D//2+1))
 if peak<.0005:return None,None
 L=round(3*D/k)
 if L<5 or L>D:return L,None
 for i in range(2,7):
  y=data[i][:L]
  a,b=fourier(y,1),fourier(y,2)
  if min(abs(a),abs(b))>1e-11 and .8<=abs(a)/abs(b)<=1.25:
   return L,(i,3*round(5*cmath.phase(a*a*b.conjugate())/tau)%5)
 return L,None
def measure(key):
 L,e=key; n=5*L;ix=0
 buf=array('d',subprocess.check_output([exes[e],str(L),'1']))
 hits=miss=wrong=blank=false=badlength=0
 for a in range(-1,5):
  for b in range(-1,5):
   data=[buf[ix+n*t:ix+n*(t+1)] for t in range(7)]
   ix+=n*7
   for s in [0,7,43,137,301]:
    lent,value=classify([[y[(i+s)%n] for i in range(D)] for y in data])
    if b>=0 and lent!=L:badlength+=1
    if min(a,b)<0:
     if value==None:blank+=1
     else:false+=1
    elif value==None:miss+=1
    elif value==(next(k for k in range(1,6) if 2*k%5==b)+1,a*b%5):hits+=1
    else:wrong+=1
 assert ix==len(buf)
 row=dict(L=L,e=e,hits=hits,miss=miss,wrong=wrong,blank=blank,false=false,badlength=badlength)
 print(*row.values(),flush=True)
 return row
if __name__=='__main__':
 with tempfile.TemporaryDirectory() as d:
  exes={}
  for e in [.19,.25,.31]:
   src=Path('../../round89/collision/meet.cpp').read_text().replace('.25*cos',str(e)+'*cos')
   exe=d+'/t'+str(e)
   Path(exe+'.cpp').write_text(src)
   subprocess.run(['c++','-O3','-std=c++17',exe+'.cpp','-o',exe],check=True)
   exes[e]=exe
  with ThreadPoolExecutor(4) as pool:r=list(pool.map(measure,[(l,e) for e in exes for l in [84,168,252,420,504,180,96,132]]))
 Path('results.json').write_text(json.dumps(r,indent=1))
