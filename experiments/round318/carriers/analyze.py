from pathlib import Path
import json,math,statistics
def read(x):return json.loads(Path(x+'.json').read_text())
def stats(v):
 a=list(map(abs,v));return dict(n=len(a),rms=math.sqrt(statistics.mean(q*q for q in a)),maximum=max(a),above=sum(q>=.0005 for q in a))
def main():
 p=read('predictions');d=read('observations')
 forecast={(x['f'],x['j'],x['d'],x['L'],x['t']):x for x in p['rows']}
 obs={(x['family'],x['j'],x['d'],x['L'],x['t']):x for x in d if x['D']==(4 if x['L']==32 else 2)}
 rows=[];summary={};methods=['static','velocity','population','coherent']
 for (g,j,d,L,t),x in obs.items():
  other=(g,j,d,L,2*t)
  if other not in obs:continue
  y=obs[other]
  a=forecast[g,j,d,L,t];b=forecast[other]
  pred={k:a[k]-b[k] for k in methods}
  for k,z in [('full',1.),('blend',x['goal']['scalar'])]:
   signal=(x[k]-y[k])/z
   rows.append(dict(f=g,j=j,d=d,L=L,t=t,law=k,signal=signal,forecast=pred,errors={m:signal-v for m,v in pred.items()}))
 for L,t in ((8,16),(16,16),(16,32),(32,32)):
  for k in ('full','blend'):
   x=[r for r in rows if (r['L'],r['t'],r['law'])==(L,t,k)]
   if not x:continue
   a={m:stats(r['errors'][m] for r in x) for m in methods}
   a['improvement']=a['static']['rms']/a['coherent']['rms']
   summary[f'{L}_{t}_{k}']=a
 print(p['checks'])
 for k,s in summary.items():print(k,s['coherent']['n'],*(s[m]['rms'] for m in methods),s['improvement'])
 Path('results.json').write_text(json.dumps(dict(rows=rows,checks=p['checks'],summary=summary),indent=2)+'\n')
if __name__=='__main__':main()
