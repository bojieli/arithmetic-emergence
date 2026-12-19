from score import *
import bisect
def model(ctr,q):
 prior=load('first_rest.txt')[4][0]
 z=trajectory(prior,l2)
 r=phase(list(map(cmath.phase,signal(prior,4))))
 assert min(b-a for a,b in zip(r,r[1:]))>0
 a=q['rates']['8']
 carrier=a['projected'][0]/a['rest'][0]
 tag=q['scales']['projected']
 observed=phase([math.atan2(c[5]*carrier,c[4]) for c in ctr])
 def lookup(y):
  j=bisect.bisect_right(r,y)-1
  assert 0<=j<len(r)-1
  return j+(y-r[j])/(r[j+1]-r[j])
 age=[lookup(v) for v in observed]
 def integrate(scale):
  w=math.sqrt(1.3+.25*l2)
  a,b=cmath.exp(-.2j*w*scale),1+0j
  out=[]
  for x in ctr:
   out.append(.004*b)
   a,b=b,2*b-a+.04*scale*scale*(-1.1-.25*l2+.1*math.log(max(1e-100,x[4]**2)))*b
  return out[-601:]
 return dict(universal=[interp(z,v) for v in age][-601:],differential=[interp(z,v+(tag-carrier)*i) for i,v in enumerate(age)][-601:],
             integrate_neutral=integrate(carrier),integrate_tag=integrate(tag))
def main():
 verify('carrier')
 rows=[]
 for q in json.loads(Path('predictions.json').read_text()):
  if not Path("late%d_%d_%d.txt"%(q['s'],q['d'],q['age'])).exists():continue
  ctr,pilot,data=raw(q)
  refs=model(ctr,q)
  a=[]
  for (R,k),x in sorted(data.items()):
   a.append(dict(R=R,k=k,metrics={label:phases(signal(x,6),ref,k) for label,ref in refs.items()}))
  rows.append(dict(s=q['s'],d=q['d'],age=q['age'],records=a))
 name='carrier.json' if len(rows)==18 else 'partial_carrier.json'
 Path(name).write_text(json.dumps(rows,indent=2,allow_nan=False)+'\n')
 for R in [6,8]:
  for n in refs:
   v=[[r['metrics'][n]['late'] for r in p['records'] if r['R']==R] for p in rows]
   print(R,n,len(v),sum(all(a['all8'] for a in b) for b in v),sum(all(a['fine'] for a in b) for b in v),statistics.fmean(a['rms'] for b in v for a in b),max(a['max_abs'] for b in v for a in b))
if __name__=='__main__':main()
