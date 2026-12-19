"""Summaries by method, sign recovery and stationary transfer."""
from run import *
def compare():
 src=Path('results.json') if Path('results.json').exists() else Path('partial.json')
 outcome=json.loads(src.read_text())
 prior=load('first_rest.txt')
 rest=load('rest300.txt')
 out={'stationary':[]}
 for R in radii:
  for j in [2,3]:
   x=stats(prior[R][j],6)
   y=stats(rest[R][j],6)
   source=x['rate']
   ratio=tangent(prior[4][0],l2)/tangent(prior[4][0],l1)
   base=tangent(prior[4][0],l2)
   pred=math.sqrt(source**2+.25*(l2-l1))
   out['stationary'].append(dict(R=R,j=j,first=x,second=y,measured_ratio=y['rate']/source,tangent_ratio=ratio,
      tangent_error=y['rate']/(source*ratio)-1,shift_error=y['rate']/pred-1,isolated_error=y['rate']/base-1,
      turns=y['turns']-stats(rest[R][1][-601:],6)['turns']))
 for group in ['all','wide','R4','R5','R6','R8','R10','pilot','W','X','diagonal']:
  arms=[];signs=[]
  for p in outcome['runs']:
   if group in ['W','X','diagonal'] and p['axis']!=['W','X','diagonal'].index(group):continue
   def valid(R):return not ((group.startswith('R') and R!=int(group[1:])) or (group=='wide' and R<6))
   arms.extend(z for z in p['cases'] if valid(z['R']) and (z['j']==1 if group=='pilot' else z['j']>=2))
   signs.extend(z for z in p['signs'] if valid(z['R']))
  if not arms:continue
  a=[z for z in arms if z['usable']]
  entry={'eligible':len(a),'total':len(arms)}
  if a:
   diff=[abs(z['phases'][1]['obs']['rate']/z['pred'][1]['rest']['rate']/(z['phases'][0]['obs']['rate']/z['pred'][0]['rest']['rate'])-1) for z in a]
   entry['differential']=dict(mean=statistics.fmean(diff),worst=max(diff),under=sum(v<.001 for v in diff))
   entry['passes']={m:sum(z['threshold'][m] for z in a) for m in methods}
   entry['single']={m:[sum(z['phases'][j]['passes'][m] for z in a) for j in (0,1)] for m in methods}
  if group!='pilot':
   entry['signs']={}
   for m in signs[0]['diagnostics']:
    x=[u['diagnostics'][m] for u in signs]
    entry['signs'][m]=dict(total=len(x),sparse=sum(all(v['sparse']) for v in x),continuous=sum(v['late']==121 for v in x),
                          mean_late=statistics.fmean(v['late']/121 for v in x),worst_late=min(v['late'] for v in x))
  out[group]=entry
 Path('details_'+src.name).write_text(json.dumps(out,indent=2,allow_nan=False)+'\n')
 for k,v in out.items():
  if k!='stationary':print(k,v['eligible'],v['total'],v.get('passes'))
if __name__=='__main__':compare()
