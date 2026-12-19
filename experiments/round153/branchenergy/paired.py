from pathlib import Path
import json,statistics
r=json.loads(Path('results.json').read_text())
d=json.loads(Path('predictions.json').read_text())
cal=json.loads(Path('reference.json').read_text())
def calc(i,x,k):
 v=r['cases'][str(i)]['results'][str(x)]
 return (v['active'][k]-v['free'][k])/(cal['lower'][k]-cal['lowerfree'][k])
out={}
for k in ['dv','dx']:
 errs=[];pairs=[]
 for j,y in enumerate(d):
  if str(j) not in r['cases']:continue
  for x in [24,30,36]:
   if j==0 and x==30:continue
   errs.append(calc(j,x,k)/y['calculations'][str(x)]['source']-1)
 for i,j in [(2,5),(0,6),(3,7)]:
  if str(i) in r['cases'] and str(j) in r['cases']:
   for x in [24,30,36]:
    a,b=calc(i,x,k),calc(j,x,k)
    pairs.append(dict(width=d[i]['width'],distance=x,ratio=b/a,symmetric=2*abs(b-a)/(abs(b)+abs(a))))
 out[k]=dict(errors=errs,pairs=pairs,median=statistics.median(map(abs,errs)),maximum=max(map(abs,errs)),passes=sum(abs(x)<.20 for x in errs))
 print(k,out[k]['median'],out[k]['maximum'],out[k]['passes'])
Path('paired.json').write_text(json.dumps(out,indent=2)+'\n')
