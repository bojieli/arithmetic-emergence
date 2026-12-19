from run_drift import *
import cmath
exec(Path('../../round160/reference/score.py').read_text().split('def gate')[0].split('import cmath,sys')[1])
O=[]
with gzip.open('snapshots.gz')as f:
 for j,row in enumerate(f):
  job,r=json.loads(row);assert job==J[j];O.append(bins(r))
assert len(O)==len(J)
def decode(ids,w,coeff,mode,bits=None):
 ok=True;h=0
 for i,k in zip(ids,w,strict=True):
  I,V,A,B,E=O[i]
  z=[I,V][mode%2]
  ok &= abs(z)>(1e-12 if mode%2 else 1.024e-9) and (mode%2 or E>1e-6)
  p=phase(z)
  if mode>=2:
   p+=phase(A)-phase(B)
   ok &= min(abs(A),abs(B))>1e-6
  val=2*p/5
  if bits!=None: val=round(val*(1<<bits))/(1<<bits)
  h+=k*val*5
 return [round(h)*pow(coeff,-1,5)%5 if ok else 5,h]
def stats(name,cases,w,coeff,mode):
 res=[]
 for ids,target in cases:
  reading,h=decode(ids,w,coeff,mode)
  err=math.remainder(h-coeff*target,5) if target!=5 else None
  res.append([reading,target,err])
 cnt=[sum(a==b and b!=5 for a,b,e in res),sum(a==b==5 for a,b,e in res),sum(a==5 and b!=5 for a,b,e in res)]
 maxerr=max(abs(e)for a,b,e in res if e!=None)
 bits=[sum(decode(ids,w,coeff,mode,n)[0]==b for ids,b in cases if b!=5) for n in range(3,11)]
 print(name,mode,cnt,round(maxerr,6),bits)
 return [res,bits]
if __name__=='__main__':
 scores={}
 for d,m in [(3,1),(3,2),(4,2),(4,3)]:
  w=[(-1)**i*math.comb(m,i)for i in range(m+1)]
  cases=[(p[d][:m+1],p[0]*p[1]%5 if p[2] and min(p[:2])>=0 else 5)for p in panels]
  name=f'panel{d}-diff{m}'
  scores[name]=[stats(name,cases,w,2**(m+1),mode)for mode in range(2)]
 cases=[([i],a*b%5 if g and min(a,b)>=0 else 5)for i,(a,b,g,*_)in enumerate(J)]
 scores['single']=[stats('single',cases,[1],2,mode)for mode in range(4)]
 Path('results.json').write_text(json.dumps(scores))
