from pathlib import Path
import math,json
r=json.loads(Path('plan.json').read_text())
eta=.968+.008*math.log(84.79318771573914)
raw={}
for l in Path('response.dat').read_text().splitlines():
 tag,d,amp,n,t,lag,x=l.split()
 raw[tag,int(d),float(amp),int(t),int(lag)]=float(x)
assert len(raw)==85*5*3*5*5
out={}
def score(plan,kind,d,skew):
 p=r['plans'][plan];radius=p['radius'];margin=float('inf');fp=fn=0
 for tag,count in r['classes'].items():
  state=tag==r['ref'];dev=[]
  for t in p['times']:
   ds=[]
   for a in ([0] if skew=='exact' else range(-2,3)):
    get=lambda A:raw[tag,d,A,t,a]
    observed={'reference':get(1.),'paired':.5*(get(.01)+get(-.01)),'positive':get(.01),'negative':get(-.01)}[kind]
    if skew=='corrected' and a%4 in (1,2):observed/=eta
    ds.append(abs(observed-r['values'][r['ref']][str(t)]))
   dev.append(max(ds) if state else min(ds))
  z=(radius-max(dev))*(1 if state else -1)
  if z<0:
   if state:fn+=count
   else:fp+=count
  if z<margin:margin=z;limiting=tag
 return dict(margin=margin,fp=fp,fn=fn,limiting=limiting)
for key in r['plans']:
 for d in (1,4,16,32,64):
  for kind in ('reference','paired','positive','negative'):
   for skew in ('exact','raw','corrected'):
    out[f'{key}/{d}/{kind}/{skew}']=score(key,kind,d,skew)
 vals=[v['margin'] for tag,v in out.items() if tag.split('/')[0]==key and int(tag.split('/')[1])>=16]
 print(key,min(vals),[(d,out[f'{key}/{d}/paired/exact']) for d in (1,16,64)])
Path('summary.json').write_text(json.dumps(out,indent=1))
