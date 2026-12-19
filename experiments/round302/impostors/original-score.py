import math,json
from pathlib import Path
f=json.loads(Path('forecast.json').read_text())
t=str(f['time']);pred=f['returns'][t];g=f['gaps'][t];ref=pred[f['affine']]
eta=.968+.008*math.log(84.79318771573914)
raw={}
for row in Path('response.dat').read_text().splitlines():
 k,d,A,n,l,u=row.split()
 raw[k,int(d),float(A),int(l)]=float(u)
assert len(raw)==5*7*5*5
out={}
for d in (1,2,4,8,16,32,64):
 for control in ('linear','small','large','unpaired','negative','smallpos','smallneg'):
  A=1 if control=='linear' else .001 if control.startswith('small') else .01
  if control in ('negative','smallneg'):A=-A
  vals={};nom=[];margin=[];skew=[];corrected=[]
  for k,v in pred.items():
   for l in range(-2,3):
    r=raw[k,d,A,l]
    if control in ('small','large'):r=.5*(r+raw[k,d,-A,l])
    def m(x):return (g/2-abs(x-ref))*(1 if k==f['affine'] else -1)
    if not l:
     vals[k]=r
     nom.append(abs(r-v));margin.append(m(r))
    skew.append(m(r));corrected.append(m(r/(eta if l%4 in (1,2) else 1)))
  rec=dict(vals=vals,error=max(nom),margin=min(margin),skew=min(skew),corrected=min(corrected))
  out[f'{d}/{control}']=rec
  if control=='large':print(d,' '.join(f'{v:.7f}' for v in vals.values()),' '.join(f'{x:.7g}' for x in [max(nom),min(margin),min(skew),min(corrected)]))
for k in ('margin','skew','corrected'):
 print(k,min(v[k] for tag,v in out.items() if int(tag.split('/')[0])>=16))
Path('summary.json').write_text(json.dumps(out,indent=1))
