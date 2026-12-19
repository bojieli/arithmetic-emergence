from variation_score import *
def series(c,k):
 i=400+2*c['index']+k
 d=[list(map(float,q.split())) for q in Path(f'raw{i}.txt').read_text().splitlines()]
 assert len(d)==c['steps']+1 and all(len(y)==(46 if j%8==0 else 6) and y[0]==i and y[1]==j and all(map(isfinite,y)) for j,y in enumerate(d))
 b,sx,gx,pot=zip(*(y[2:6] for y in d))
 rhs=dict(b=b,phase=scale(left(sx)[::8],-.002),momentum=scale(left(gx)[::8],.002),unsmoothed=scale(left(pot)[::8],-.002))
 comp=[]
 for r in range(2):
  j=6+r*20
  col=list(zip(*(x[j:j+20] for x in d[::8])))
  a=col[0][0]
  def one(i):
   z=[complex(x,y) for x,y in zip(col[i+2],col[i+3])]
   return dict(action=col[i],momentum=col[i+1],phase=[-cmath.phase(t) for t in z],x=[cmath.phase(complex(x,y))*c['m']*.2/tau for x,y in zip(col[i+4],col[i+5])],overlap=[abs(t)/a for t in z])
  x,p,m=map(one,(0,6,12))
  q=odd(p['phase'],m['phase']);u=odd(p['momentum'],m['momentum'])
  assert max(map(abs,p['phase']+m['phase']))<.1
  assert max(map(abs,x['phase']))<1.e-12
  z=odd(p['x'],m['x'])
  comp.append(dict(A=a,phase=q,momentum=scale(u,1/a),rawP=u,bend=bend(z),x=z,contrast_min=min(p['overlap']+m['overlap']),action_max=max(abs(t/a-1) for v in [x,p,m] for t in v['action'])))
 return dict(rhs=rhs,components=comp)
def reduce_pair(row,v):
 c=row['case']
 d,b=[series(c,k) for k in [0,1]]
 total={}
 comp=[]
 for i in range(2):
  a=d['components'][i];zero=b['components'][i];p=v['components'][i];main=row['components'][i]
  out=dict(r=i+1,action=a['A'],contrast_min=a['contrast_min'],action_max=a['action_max'],x=dif(a['x'],zero['x']))
  out['bend_check']=abs(bend(out['x'])-main['values']['difference']['bend'])
  for k in ('phase','momentum'):
   obs=dif(a[k],zero[k]);pred=p['z'][k+'_source'][::8]
   orig=main['values']['difference']['phase' if k=='phase' else 'bend']
   out[k]=dict(measured=obs,predicted=pred,control=zero[k],direct=a[k],error=abs(pred[-1]/obs[-1]-1),trace_error=ratioerror(pred,obs),lapse=p['z'][k+'_lapse'][::8],lapse_error=abs(p['z'][k+'_lapse'][-1]/obs[-1]-1),centroid_ratio=orig/(obs[-1] if k=='phase' else bend(integrate(scale(obs,p['coefficients']['Dx'])))))
   q=scale(obs,a['A']) if k=='phase' else dif(a['rawP'],zero['rawP'])
   total[k]=add(total[k],q) if i else q
  comp.append(out)
 checks={}
 for k in ('phase','momentum'):
  x=total[k];y=d['rhs'][k]
  checks[k]=dict(measured=x,predicted=y,error=abs(y[-1]/x[-1]-1),trace_error=ratioerror(x,y))
 checks['unfiltered_phase']=abs(d['rhs']['unsmoothed'][-1]/total['phase'][-1]-1)
 return dict(case=c,components=comp,totals=checks,source=d['rhs'])
def aggregate_overlap(rows):
 entries=[x for d in rows for x in d['components']]
 out={}
 for k in ['phase','momentum']:
  d=[x[k] for x in entries]
  totals=[x['totals'][k] for x in rows]
  out[k]=dict(individual=error([x['predicted'][-1] for x in d],[x['measured'][-1] for x in d]),total=error([x['predicted'][-1] for x in totals],[x['measured'][-1] for x in totals]),worst_trace=max(x['trace_error'] for x in d),worst_total_trace=max(x['trace_error'] for x in totals),lapse=error([x['lapse'][-1] for x in d],[x['measured'][-1] for x in d]),centroid_ratio=span([x['centroid_ratio'] for x in d]))
 out.update(bend_check=max(x['bend_check'] for x in entries),min_overlap=min(x['contrast_min'] for x in entries),action_max=max(x['action_max'] for x in entries),source_min=min(min(d['source']['b']) for d in rows))
 return out
if __name__=='__main__':
 partial='--partial' in sys.argv
 out=[]
 for c in settings():
  try:v=analyze(c);r=reduce_pair(score_one(c),v)
  except FileNotFoundError:
   if partial:continue
   raise
  out.append(r)
  print(c['index'],*[f"{x['error']:.6g}" for x in (r['totals']['phase'],r['totals']['momentum'])])
 data=dict(rows=out)
 for name,values in [('primary',[r for r in out if r['case']['index']<12]),('controls',[r for r in out if r['case']['index']>=12])]:
  if values:data[name]=aggregate_overlap(values); print(name,data[name])
 if not partial:
  assert len(out)==18
  Path('overlap.json').write_text(json.dumps(data,indent=2,allow_nan=False)+'\n')
