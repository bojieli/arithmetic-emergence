from score import *
def summary(runs,R):
 groups=[[a for a in p['records'] if a['R']==R] for p in runs]
 traces=sum(groups,[])
 res={'conditions':len(groups),'traces':len(traces)}
 if not traces:return res
 res.update(usable=sum(t['usable'] for t in traces),turn_failures=sum(abs(t['turns'])>=.25 for t in traces),
      max_turns=max(abs(t['turns']) for t in traces))
 for name in ['projected','kinematic']:
  stats=[a['slopes'][name] for a in traces]
  res[name+'_rates']=dict(pass_count=sum(x['passes'] for x in stats),slope_only=sum(x['slopes_pass'] for x in stats),
     mae=[statistics.fmean(map(abs,col)) for col in zip(*(x['errors'] for x in stats))],
     worst=[max(map(abs,col)) for col in zip(*(x['errors'] for x in stats))])
 for name in names:
  full=[z['metrics'][name] for z in traces]
  y=[z['late'] for z in full]
  paired=lambda check,binary=False:sum(all(check(z['metrics'][name]) for z in arms if not binary or z['k'] in [0,4]) for arms in groups)
  res[name]=dict(sign=paired(lambda x:x['late']['sign_pass'],True),sign_sparse=paired(lambda x:x['sparse_sign'],True),
      sign_full=paired(lambda x:x['full']['sign_pass'],True),min_margin=min(v['margin'] for v in y if v['margin'] is not None),
      all_symbols=paired(lambda x:x['late']['all8']),all_symbols_sparse=paired(lambda x:x['sparse']),all_symbols_full=paired(lambda x:x['full']['all8']),
      traces=sum(z['all8'] for z in y),correct=sum(z['correct'] for z in y),eligible=sum(z['valid'] for z in y),ticks=len(y)*121,
      fine=paired(lambda x:x['late']['fine']),fine_traces=sum(z['fine'] for z in y),
      worst_rms=max(z['rms'] for z in y),mean_rms=statistics.fmean(z['rms'] for z in y),peak=max(z['max_abs'] for z in y))
 return res
def main():
 verify('protocol');verify('freeze');verify('analysis')
 raw=Path('predictions.json').read_bytes()
 assert raw==forecasts()
 parts=[score(p) for p in json.loads(raw) if Path("late%d_%d_%d.txt"%(p['s'],p['d'],p['age'])).exists()]
 out=dict(complete=len(parts)==18,runs=parts)
 out['summary']={str(R):summary(parts,R) for R in [6,8]}
 out['groups']={str(key)+'_'+str(n):summary([p for p in parts if p[key]==n],8) for key,values in [('s',speeds),('d',[0,1,2]),('age',ages)] for n in values}
 Path('results.json' if out['complete'] else 'partial.json').write_text(json.dumps(out,indent=2,allow_nan=False)+'\n')
 for key,y in out['summary'].items():
  if y['conditions']:
   z=y['projected'];print(key,y['conditions'],y['traces'],'sign',z['sign'],'all8',z['all_symbols'],z['correct'],z['ticks'],'fine',z['fine_traces'],'rate',y['projected_rates']['pass_count'])
if __name__=='__main__':main()
