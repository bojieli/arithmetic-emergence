from pathlib import Path
import json
def read(f):return json.loads(Path(f+'.json').read_text())
cfg=read('design');results=[read(f'energy{i}') for i in range(4)]
small=read('energy-1');ref=read('original')[0]
rows=[]
for group,raw in zip(cfg,results):
 for i,(p,q) in enumerate(zip(group['launch'],raw['outputs'])):
  r=group['ref']
  entry=dict(ref=r,index=i,side=group['N']*.2/r,amp=p['amp'],q=p['q'],v=p['v'],fraction=p['v']/p['c'],E_at_fixed_amp=q['E']*(.05/p['amp'])**2,relative_minus=q['minus']/q['E'],bond_per_E=q['full']/q['E'],scale_to_reference=ref['E']/q['E'],**q)
  if 'energy' in p:
   entry['instant_error']=abs(q['instant']*r/p['energy']-1)
   entry['bond_error']=abs(q['full']*r/p['full']-1)
  rows.append(entry)
checks=dict(small=small['test'],small_direct=max(small['fold']['formula'],small['full']['formula']),normerr=max(x['normerr'] for x in results),Eref=abs(rows[0]['E']/ref['E']-1),instant=max(x.get('instant_error',0.) for x in rows),bond=max(x.get('bond_error',0.) for x in rows))
summary={str(r):dict(zero_instant=next(x['instant'] for x in rows if x['ref']==r and x['q']==0),zero_E=next(x['E'] for x in rows if x['ref']==r and x['q']==0),zero_fixed=next(x['E_at_fixed_amp'] for x in rows if x['ref']==r and x['q']==0)) for r in range(1,5)}
summary['stationary_ratio']=summary['2']['zero_E']/summary['1']['zero_E']
print(checks,summary)
Path('results.json').write_text(json.dumps(dict(checks=checks,summary=summary,rows=rows),indent=2)+'\n')
