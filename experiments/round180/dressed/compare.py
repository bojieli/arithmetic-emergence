from evaluate import *
def compare(key):
 def read(path):return json.loads(Path(path).read_text())
 base=read('../../round150/universality/spectral/spectral.json')
 dat=read(key+'.json')
 z={}
 for label,row in dat.items():
  raw=row['intact']
  old=base[label]['intact']
  old_u=base[label]['uniform']['dv']
  z[label]=dict(initial_shift=raw['initial_velocity_shift'],final_shift=raw['dv']+raw['initial_velocity_shift'],
   uniform=row['uniform']['dv'],suppression=abs(row['uniform']['dv']/old_u) if label.split('/')[1]!='0' else None,
   pred=old['dv']-old_u,observed=raw['dv'],projection=row['neutral']['dv'],vs_subtracted=relative(old['dv']-old_u,raw['dv']),
   free_discrepancy=abs(raw['free_dv']-old['free_dv']))
 def pairs(field):
  return {s:[z[f'{r}/{s}'][field] for r in (1,2)] for s in [0,25,-25,50,-50]}
 maxdiff=max(abs(a-b) for a,b in pairs('initial_shift').values())
 summ=dict(max_initial_difference=maxdiff,max_free_discrepancy=max(v['free_discrepancy'] for v in z.values()),
    max_suppression_ratio=max(v['suppression'] or 0 for v in z.values()),max_departure=max(v['vs_subtracted'] for v in z.values()))
 for field in ('observed','projection','final_shift'):
  values=pairs(field)
  summ[field]=dict(positive=sum(t>0 for v in values.values() for t in v),relative={s:relative(*v) for s,v in values.items()})
 print(key,summ)
 return dict(cases=z,summary=summ)
if __name__=='__main__':
 Path('comparison.json').write_text(json.dumps({k:compare(k) for k in sys.argv[1:] or keys},indent=1))
