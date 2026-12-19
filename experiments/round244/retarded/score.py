from pathlib import Path
import json
forecast=json.loads(Path('forecast.json').read_text())
def study(tag,name):
 data=json.loads(Path(name+'.json').read_text())
 rows=[]
 for d,x in data.items():
  for k,v in x.items():
   if k=='checks':continue
   f=forecast[f'{tag}/{d}/{k}']
   for j in (0,1):
    r=f[str(j+1)]
    m=v['phase']['average'][j]
    err=max(abs(a-b) for a,b in zip(v['phase']['values'][j],r['full']))
    rows.append(dict(d=d,k=k,r=j+1,actual=m,proxy=f['proxy'],local=r['local'],mean=r['mean'],
      peak=err,rel=abs(r['mean']/m-1),local_err=abs(r['local']-m),proxy_err=abs(f['proxy']-m)))
 print(tag,*[max(row[t] for row in rows) for t in ('peak','rel','local_err','proxy_err')])
 for z in rows:print(z['d'],z['k'],z['r'],*[round(z[t]*1.e6,6) for t in ('actual','proxy','local','mean')])
 return rows
out={tag:study(tag,name) for tag,name in [('old','observed'),('new','heldout')]}
Path('comparison.json').write_text(json.dumps(out,indent=1))
