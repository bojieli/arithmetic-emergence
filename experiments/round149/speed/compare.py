from pathlib import Path
import sys,os
here=Path.cwd();os.chdir('../../round143/delivery');sys.path.insert(0,'.')
from score import *
data=json.loads((here/'data.json').read_text())
def trace(a,g):
 return next(r for j,r in data if j[2]==a and j[6]==g and j[-1]==0)
out=[]
for j,r in data:
 g,a,k=j[6],j[2],j[-1]
 t=r[:301];v=[(y[4]-x[4])/.1/c for x,y in zip(t,t[1:])]
 assert max(map(abs,v))<1
 D=list(accumulate((.1*b*b/(1+math.sqrt(1-b*b))for b in v),initial=0.))
 Q=list(accumulate((.05*b*b for b in v),initial=0.))
 vals=[]
 for b in [-1,2]:
  ref=angle(trace(b,g));ph=angle(t)
  assert all(x<y for x,y in zip(ref,ref[1:])) and all(x<y for x,y in zip(ph,ph[1:]))
  T=[age(ref,u)for u in ph]
  measured=[i*.1-y for i,y in enumerate(T)]
  delta=measured[-1]-D[-1]
  rms=lambda pred:math.sqrt(sum((x-y)**2 for x,y in zip(measured[150:],pred[150:]))/151)
  vals.append(dict(age=T[-1],measured=measured[-1],ageError=max(abs(x-y)for x,y in zip(D,measured))/(30-D[-1]),fraction=measured[-1]/D[-1] if k else None,discriminates=abs(delta)<.5*abs(D[-1]-Q[-1]) if k else None,rms=[rms(D),rms(Q),rms([0]*301)]))
 z=dict(g=g,a=a,k=k,D=D[-1],Q=Q[-1],vmin=min(v),vmax=max(v),age=vals)
 if g>0 and a>0:
  y=[x.copy()for x in r]
  for x in y:
   for i in [11,16,21]:x[i]/=1024
  h=[aperture(x,0)[1]for x in y]
  i,p=first(h,3);z.update(first=i,label=p,wrong=sum(n not in [4,5]for n in h))
 out.append(z)
 print(g,a,k,*[round(t,7)for t in [D[-1],D[-1]-Q[-1],vals[0]['measured'],vals[0]['ageError'],vals[0]['fraction'] or 0]],vals[0]['discriminates'],z.get('label'))
(here/'results.json').write_text(json.dumps(out,indent=1))
