from math import *
from pathlib import Path
import gzip,json
def rms(a):return sqrt(fsum(x*x for x in a)/len(a))
def sd(a):
 m=fsum(a)/len(a);return rms([x-m for x in a])
def err(a,b):return rms([x-y for x,y in zip(a,b)])
def load(key):
 data=gzip.decompress(Path(key+'.gz').read_bytes()).decode().splitlines()
 args=json.loads(data.pop(0));S,A=[],[]
 for x in data:
  (S if x[0]=='S' else A).append(list(map(float,x[2:].split())))
 return args,list(zip(*S)),list(zip(*A))
def spectrum(a,n):
 m=len(a[0])-1
 z=[complex(cos(-2*pi*j*n/m),sin(-2*pi*j*n/m)) for j in range(m)]
 wt=[sin(pi*j/m)**4 for j in range(m)]
 return [2*sum(x*w*c for x,w,c in zip(a0,wt,z))/sum(wt) for a0 in a]
def compute(key):
 args,S,A=load(key)
 t,q,f,v,d,b,F=A
 s=[x+y+h for x,y,h in zip(q,f,b)]
 cross=fsum(x*y for x,y in zip(q,f))/len(q)
 out=dict(terms=[rms(a)for a in [q,f,d,b,s,v]],ratio=rms(f)/rms(q),delta=err(s,v),point_error=err(f,d),cross=cross,source_range=[min(F),max(F)],source_sd=sd(F),mass_error=max(abs(x-1)for x in S[1]))
 out['small']=[[k,sd(a),sd(h),sd([x+y for x,y in zip(a,h)])] for k,a,h in zip([0]+[1e-6*2**i for i in range(18)],S[1::2],S[2::2])]
 out['bands']=[]
 for n in range(1,26):
  a,h,e,j=spectrum([q,f,d,v],n);out['bands'].append([n,n*2*pi/(t[-1]-t[0]),abs(a),abs(h),abs(e),abs(j),abs(h/a),abs(h-e)])
 return out
if __name__=='__main__':
 o={p.stem:compute(p.stem) for p in sorted(Path('.').glob('*.gz'))}
 for key,z in o.items():
  print(key,*['%.5g'%x for x in [*z['terms'],z['ratio'],z['delta'],z['point_error'],z['source_sd'],z['mass_error']]])
 for key in ('sync','breathe0.125'):
  if key in o:
   print(key)
   for a in o[key]['small']+o[key]['bands']:print(*['%.6g'%x for x in a])
 Path('results.json').write_text(json.dumps(o,indent=2))
