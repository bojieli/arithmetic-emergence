from score import *
def main():
 q=json.loads(Path('results.json' if Path('results.json').exists() else 'partial.json').read_text())
 for R,summary in q['summary'].items():
  print('R',R,'usable + turn failures, max',summary['usable'],summary['turn_failures'],summary['max_turns'])
  for k in names:
   a=summary[k]
   print(k,'sign/sp/full',a['sign'],a['sign_sparse'],a['sign_full'],'margin',a['min_margin'],'all/sp/full',a['all_symbols'],a['all_symbols_sparse'],a['all_symbols_full'],'traces',a['traces'],'correct',a['correct'],a['eligible'],a['ticks'],'fine',a['fine'],a['fine_traces'],'rms,peak',a['mean_rms'],a['peak'])
  print(summary['projected_rates'],summary['kinematic_rates'])
 print('speed',min(p['v'] for p in q['runs']),max(p['v'] for p in q['runs']),'blank',max(p['blank'] for p in q['runs']))
 for p in q['runs']:
  y=[r for r in p['records'] if r['R']==8]
  m=[r['metrics']['projected']['late'] for r in y]
  print(p['s'],p['d'],p['age']//5,'rate',sum(r['slopes']['projected']['passes'] for r in y),'8 errors',sum(121-a['correct'] for a in m),'fine',sum(a['fine'] for a in m),'peak',round(max(a['max_abs'] for a in m),3))
 for key,q in q['groups'].items():
  print(key,'rate',q['projected_rates']['pass_count'],'8way',q['projected']['all_symbols'],'fine',q['projected']['fine'])
if __name__=='__main__':main()
