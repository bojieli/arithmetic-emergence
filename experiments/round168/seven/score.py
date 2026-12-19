from run import *
from collections import Counter
import cmath
D=math.tau/7
R={}
for k in J:
 f=Path(k+'.gz')
 if 'partial'in sys.argv and not f.exists():continue
 job,r=json.loads(gzip.decompress(f.read_bytes()))
 assert tuple(job[2:4])==(J[k][0],J[k][3]) and tuple(job[6:])==J[k][1:3]
 R[k]=r
def binval(x,f,channel):
 i=7+6*(f%7)+2*channel
 return complex(*x[i:i+2])
def phase(z):return cmath.phase(z)/D
def call(x,slot,mode,reuse):
 a,b=(2,6)if slot and not reuse else (0,1)
 A=binval(x,a,2);B=binval(x,b,2);Z=binval(x,b-a,mode)
 ratio=abs(Z)/(1.024e-9 if mode==0 else 1e-8)
 valid=ratio>1 and x[6]>1e-6
 ref=min(abs(A),abs(B))>1e-6
 P=2*(phase(Z)+phase(A)-phase(B))
 return dict(label=4*round(P)%7 if valid and ref else 7,ungated=4*round(P)%7,raw=4*round(2*phase(Z))%7 if valid else 7,phase=phase(Z),err=P-round(P),refA=abs(A),refB=abs(B),ratio=ratio,E=x[6],valid=valid,ref=ref)
def pair(r,reuse,mode,ta=206,tb=262):
 x=call(r[ta-182],0,mode,reuse); y=call(r[tb-182],1,mode,reuse)
 return dict(first=x,second=y,difference=(2*round(2*(x['phase']-y['phase'])))%7 if x['valid']and y['valid']else 7)
scores={}
for key,r in R.items():
 b,mask,reuse,g=J[key]
 w=[2*b%7 if mask&3==3 and g else 7,-2*b%7 if mask&12==12 and g else 7]
 y=scores[key]=dict(want=w,clock=pair(r,reuse,0),mean=pair(r,reuse,1),drift=max(abs(x[2]/r[0][2]-1)for x in r),meta=[x[:7]for x in [r[24],r[80]]])
 def show(p):
  x,z=p['first'],p['second']
  return [x['label'],z['label'],p['difference'],*[round(o['ratio'],4)for o in [x,z]],*[round(z[i],8) for i in ['refA','refB']]]
 print(key,w,show(y['clock']),show(y['mean']))
Path('scores.json').write_text(json.dumps(scores,indent=1))
