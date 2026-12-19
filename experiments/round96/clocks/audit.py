from run import *
def ratio(x,y):return abs(x/y-1)
def range2(a):return [min(a),max(a)]
def band_metrics(rows,key):
 vals=[p[key] for r in rows for p in r['components']]
 clocks=[r['clock'][key] for r in rows]
 spread=[max(p[key]['inferred_metric'] for p in r['components'])/min(p[key]['inferred_metric'] for p in r['components']) for r in rows]
 byband={}
 for label in ['H','L']:
  q=[a[key]['inferred_metric'] for r in rows for n,a in enumerate(r['components']) if r['case']['pair'][n]==label]
  byband[label]=range2(q)
 series={}
 for g in ['HL','LH']:
  q=[r['clock'][key] for r in rows if r['case']['pair']==g]
  series[g]={k:range2([p[k] for p in q]) for k in ['nu','rate','fixed','shifted']}
  series[g]['reversals']=sum(p['shifted']*p['fixed']<0 for p in q)
  series[g]['min_rate']=min((u-v)/1.6 for p in q for u,v in zip(p['vacuum'][1:],p['vacuum']))
  series[g]['max_rate']=max((u-v)/1.6 for p in q for u,v in zip(p['vacuum'][1:],p['vacuum']))
 return dict(spread=range2(spread),band=byband,series=series,metric_incompatible=sum(v>1.5 for v in spread),odd_peak=max(v['signed_peak'] for v in clocks),min_signal=min(t['min_amp'] for t in vals),max_step=max(abs(x-y) for t in clocks for x,y in zip(t['vacuum'],t['vacuum'][1:])))
def recompute(r,key):
 c=r['case']
 ref,p,m=[read(dict(c,i=i)) for i in [c['i'],c['index']*10+5,c['index']*10+6]]
 def product(z):return [a*a*b.conjugate() for a,b in zip(z[0][key],z[1][key])]
 def relative(z):return [-cmath.phase(a/b) for a,b in zip(product(z),product(ref))]
 direct=avg(relative(p),relative(m))
 def tracked(z):
  w=avg(*(minus(a['w'],b['w']) for a,b in zip(z,ref)))
  derivatives=[[-(x/y).imag for x,y in zip(d['d'+key],d[key])] for d in z]
  return [q+j*t for q,j,t in zip(relative(z),relation(*derivatives),w)]
 fixed=r['clock'][key]
 corrected=avg(tracked(p),tracked(m))
 def time_law(comp):
  # Use actual time-varying vacuum phase increments as clock weights.
  a=comp[key]['vacuum'];y=comp['template']['integral']
  return a85/(1-c['target']**2)*sum((u-v)*(s-t)/1.6 for u,v,s,t in zip(a[1:],a,y[1:],y))
 metric=beat(*(time_law(q) for q in r['components']))
 return dict(phase=max(map(abs,minus(direct,fixed['phase']))),path=max(map(abs,minus(corrected,fixed['tracked']))),metric_drift=metric,vacuum_slope_prediction=fixed['pred']['fixed']['metric'])
def evaluate(rows):
 controls=[]
 for i,r in enumerate(rows[16:]):
  c=r['case'];orig=rows[i%2]
  out=dict(index=c['index'],name=c['name'],pair=c['pair'])
  for key in ['wide','thin']:
   out[key]={}
   for mode in ['fixed','shifted']:
    out[key][mode]=r['clock'][key][mode]/orig['clock'][key][mode]*(8/c['strength'])**2
  controls.append(out)
 q=rows[:16]
 checks=dict(speed_error=max(abs(p['speed']-r['case']['target']) for r in rows for p in r['components']),speed_gap=max(abs(r['components'][0]['speed']-r['components'][1]['speed']) for r in rows),max_path_gap=max(r['pathgap'] for r in rows),action_variation=max(p['action_drift'] for r in q for p in r['components']),action_variation_all=max(p['action_drift'] for r in rows for p in r['components']),max_movement=max(abs(x) for r in rows for x in r['delta']),motion_error=sum(abs(r['delta'][-1]-r['raypath'][-1]) for r in q)/sum(abs(r['delta'][-1]) for r in q))
 checks['bends']=range2([-p['X']['bend'] for r in q for p in r['components']])
 checks['speed_changes']=range2([p['W']['speed'] for r in q for p in r['components']])
 for key in ['wide','thin']:
  z=band_metrics(q,key)
  a=[recompute(r,key) for r in rows]
  z['direct_residual']=max(x['phase'] for x in a)
  z['tracked_discrepancy']=max(x['path'] for x in a)
  z['vacuum_drift_sign']=sum(x['metric_drift']*r['clock'][key]['fixed']>0 for r,x in zip(q[1:],a[1:]))
  z['vacuum_drift_error']=sum(abs(x['metric_drift']-r['clock'][key]['fixed']) for r,x in zip(q[1:],a[1:]))/sum(abs(r['clock'][key]['fixed']) for r in q[1:])
  assert z['direct_residual']<1e-14
  checks[key]=z
 return dict(checks=checks,controls=controls)
if __name__=='__main__':
 partial='--partial' in sys.argv
 rows=score(True)['rows'] if partial else json.loads(Path('results.json').read_text())['rows']
 d=evaluate(rows)
 if not partial:Path('audit.json').write_text(json.dumps(d,indent=2,allow_nan=False)+'\n')
 print(json.dumps(d['checks'],indent=2))
