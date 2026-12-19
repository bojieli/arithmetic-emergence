from run import *
def norm(x):return math.sqrt(sum(abs(v)**2 for v in x))
def sub(x,y):return [a-b for a,b in zip(x,y)]
def vector(d,a,b,t):return [value(d,a,b,t+2,w) for w in range(67,76)]
def decision(x,refs):
 distances=[norm(sub(x,y)) for y in refs]
 i=min(range(len(distances)),key=distances.__getitem__)
 z=sub(x,refs[i]);Q=sum(v*v for v in z)/len(z)
 return (math.sqrt(abs(Q)),3*round(5*cmath.phase(Q)/math.tau)%5,Q),i
out=[]
for profile in (1,2):
 for sign in (1,-1):
  d=data(profile,sign)
  for lib in (1,2):
   ref=data(lib,0);timeline=[]
   for t in range(1,31):
    bank=[vector(ref,-1,b,t) for b in range(-1,5)]
    separation=min(norm(sub(x,y)) for k,x in enumerate(bank) for y in bank[:k])
    labels=0;largest=0.;q={}
    for a,b in pairs:
     x=vector(d,a,b,t)
     q[a,b],i=decision(x,bank)
     labels+=i==b+1
     largest=max(largest,norm(sub(x,bank[b+1])))
    if 2*largest<separation:assert labels==36
    timeline.append(dict(t=t,selection=labels,separation=separation,radius=largest,certified=2*largest<separation,**measure(q,2e-10)))
   runs=[r['t'] for r in timeline if r['passed']]
   print(profile,sign,lib,timeline[19],runs)
   out.append(dict(profile=profile,sign=sign,library=lib,passes=runs,data=timeline))
Path('bank.json').write_text(json.dumps(out,indent=1)+'\n')
