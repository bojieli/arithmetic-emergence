from matrix import *
from run import *
def check_components(row):
 c=row['case'];ids=[c['i'],c['index']*10+5,c['index']*10+6]
 data=[read(dict(c,i=i)) for i in ids]
 errors=[]
 for k,(a,p,m) in enumerate(zip(*data)):
  for mode in ['wide','thin']:
   y=row[mode]['end']['components'][k]
   vacuum=a[mode]
   v=statistics.linear_regression([1.6*t for t in range(len(vacuum))],phase(vacuum)).slope
   I=sum((x+y)*.8*c['strength']**2 for x,y in zip(a['P2'],a['P2'][1:]))
   # Complex product avoids accumulated phase sums.
   d=-.5*cmath.phase(p[mode][-1]*m[mode][-1]/vacuum[-1]**2)
   u=(1-c['target']**2)*d/v/I
   errors.append(abs(u/y['lapse']-1))
 return max(errors)
def summarize(rows):
 reports=[]
 for r,q in [(r,q) for row in rows for r,q in [(1,row['case']['q']),(2,row['case']['q2'])]]:
  x=design(r,q);a=independent(x);b=coefficient(r,q)
  reports.append(dict(r=r,q=q,nu=x['frequency'],beta=a['beta'],direct=a['direct'],mix=a['cross'],squared=2*a['beta']*x['frequency'],relative=abs(b/a['beta']-1)))
 v=reports[:2]
 obs=[x['squared'] for x in reports]
 return dict(components=reports,matrix_disagreement=max(x['relative'] for x in reports),min_U=min(obs),max_U=max(obs),U_variation=max(obs)/min(obs)-1,zero_ratio=v[0]['beta']/v[0]['nu']*v[1]['nu']/v[1]['beta'],gap_ratio_squared=(v[1]['nu']/v[0]['nu'])**2,direct_check=max(check_components(r) for r in rows))
if __name__=='__main__':
 d=json.loads(Path('results.json').read_text())
 a=summarize(d['rows'])
 x=[q['lapse'] for row in d['rows'][:12] for q in row['wide']['end']['components']]
 y=[2*design(q['r'],q['q'])['frequency']*q['phase']/q['integral'] for row in d['rows'][:12] for q in row['wide']['end']['components']]
 a['global_metric_minimax']=match_error(max(x)/min(x));a['global_squared_minimax']=match_error(max(y)/min(y))
 print({k:y for k,y in a.items() if k!='components'})
 assert a['matrix_disagreement']<2.e-5 and a['direct_check']<1e-8
 Path('audit.json').write_text(json.dumps(a,indent=2,allow_nan=False)+'\n')
