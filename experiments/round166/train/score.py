from run import *
import math,cmath
D=math.tau/5
R={}
for key in J:
 p=Path(key+'.gz')
 if not p.is_file() and 'partial'in sys.argv:continue
 job,r=json.loads(gzip.decompress(p.read_bytes()))
 assert job[15]==J[key][1]
 R[key]=r
def bins(x,site=0):
 j=9+9*[0,1,-1,2,-2].index(site)
 return [complex(*x[i:i+2])for i in range(j,j+8,2)]+[x[j+8]]
def angle(z):return cmath.phase(z)/D
def measure(y,ch):
 z=y[ch];amp=abs(z)/y[4]if ch==0 else abs(z)
 valid=amp>(1e-12 if ch else 1.024e-9) and (ch or y[4]>1e-6)
 first=angle(z)
 ref=3*round(2*(first+angle(y[2])-angle(y[3])))%5 if valid and min(map(abs,y[2:4]))>1e-6 else 5
 return dict(p=first,amp=amp,valid=bool(valid),ref=ref)
def answers(ys,ch):
 obs=[measure(y,ch)for y in ys]
 gain,w=(4,[1,-1])if len(ys)==2 else (2,[1,-2,1])
 phi=sum(z['p']*k for z,k in zip(obs,w))
 label=gain*round(2*phi)%5 if all(x['valid']for x in obs)else 5
 return dict(label=label,coeff=math.remainder(2*phi,5),obs=obs)
def record(key,t):return R[key][t-260]
def sample(key,t,site=0):return bins(record(key,t),site)
def pack(key):
 b,mask,stride,drift,g=J[key]
 ts=[294,374]+([454]if drift else [])
 x=[record(key,t)for t in ts]
 data=[bins(z)for z in x]
 want=2*b%5 if mask==(63 if drift else 15)and g else 5
 return dict(want=want,clock=answers(data,0),mean=answers(data,1),enclosure=[z[5:9]for z in x],drift=max(abs(z[2]/R[key][0][2]-1)for z in R[key]))
def overlay(k):
 f='first'+k;s='second'+k;duo='train'+k
 out={}
 for ch in (0,1):
  fresh=[sample(f,294),sample(s,374)]
  r=answers(fresh,ch)
  now=[sample(key,374)[ch]for key in (duo,f,s,'empty')]
  x,y,z,e=now;cross=x-y-z+e
  combined=[[a+b-c for a,b,c in zip(sample(f,t),sample(s,t),sample('empty',t))] for t in (294,374)]
  additive=answers(combined,ch)
  orig=sample(f,294)[ch]
  out[ch]=dict(fresh=r,combined=additive,previous=abs(y-e)/abs(z),cross=abs(cross)/abs(z),actual=abs(x)/abs(z),early=abs(sample(duo,294)[ch]-orig)/abs(orig),phase=math.remainder(angle(x)-angle(z),5))
  print('comparison',k,ch,'separate',r['label'],'overlay',additive['label'],'prior,cross,actual,early,phase',*[round(out[ch][t],6) for t in ('previous','cross','actual','early','phase')])
 return out
summary={}
for key in R:
 s=summary[key]=pack(key)
 print(key,s['want'],*[(s[u]['label'],[e['ref']for e in s[u]['obs']],['%.3g'%e['amp']for e in s[u]['obs']])for u in ('clock','mean')])
comparisons={}
for i in '01234':
 if {'train'+i,'first'+i,'second'+i,'empty'}<=set(R):
  comparisons[i]=overlay(i)
if {'othercross','onlycross','empty','first2','second2','train2'}<=set(R):
 for ch in [0,1]:
  def cross(t,site=0):
   def value(key):return sample(key,t,site)[ch]
   return value('train2')-value('first2')-value('second2')+value('empty')
  for t in [294,313,334,353,374]:
   print('mixed',ch,t,*['%.4g'%abs(cross(t,x))for x in (-1,0,1)])
  for key,site in [('onlycross',1),('othercross',-1)]:
   print('unpaired',key,ch,site,*[(t,'%.4g'%measure(sample(key,t,site),ch)['amp'],'%.4g'%measure(sample(key,t),ch)['amp'])for t in [313,334,353,374]])
Path('results.json').write_text(json.dumps(dict(summary=summary,comparisons=comparisons),indent=1))
