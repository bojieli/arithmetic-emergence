from tangent import *
def windows():
 out=[]
 for settings in [cases(),configurations()[:18]]:
  for n in [0,1,3,6]:
   allrecords=[]
   for c in settings:
    d=load(c['i'])
    if not c['j']:ref=d
    # Binomial convolution over 2n+1 sites at predetermined nominal center.
    def read(x):
     return sum(complex(*x[(11+4*(j+12)):(13+4*(j+12))])*cmath.exp(-1j*c['q']*j)*comb(2*n,n+j) for j in range(-n,n+1))/4**n
    phase=[-cmath.phase(read(x)/read(y)) for x,y in zip(d,ref)]
    allrecords.append(dict(case=c,observables={str(i):p for i,p in enumerate(phase)}))
   for g in contrasts(allrecords):
    item=dict(g);v=item.pop('contrasts')
    for k in ['even_odd','even_even']:
     row=[r[k] for r in v.values()]
     item[k]=dict(end=row[-1],peak=max(map(abs,row)),slope=slope(row),values=row)
    out.append(dict(item,n=n,tangent=settings[0]['i']>=100))
 return out
def independent():
 results=json.loads(Path('results.json').read_text())
 err=[]
 for t in results['runs']:
  d=load(t['i'])
  if not t['case']['j']:ref=d
  def bend(data,col):
   def velocity(part):return statistics.linear_regression([r[1]*.2 for r in part],[r[col] for r in part]).slope
   return velocity(data[-11:])-velocity(data[:11])
  for key,col in [('Ex',4),('Ax',8)]:
   err.append(abs(t['observables'][key+'_bend']-(bend(d,col)-bend(ref,col))))
  # Direct terminal relative phase, without accumulated winding
  x,y=signal(d,ref)[-1],signal(ref,ref)[-1]
  err.append(abs(cmath.phase(x/y)+t['observables']['fixed_end']))
 main=results['groups']
 # Pass the source-only field through the same estimator as the trajectories.
 def integrate(a):return list(accumulate((.8*(x+y) for x,y in zip(a,a[1:])),initial=0))
 reference=[]
 for r in results['runs']:
  x=integrate(integrate(r['series']['gradient']))
  reference.append(dict(case=r['case'],observables=dict(unit=slope(x[-11:])-slope(x[:11]))))
 ref=[x['contrasts']['unit']['odd_odd'] for x in contrasts(reference)]
 def mx(k,p):return max(abs(g['contrasts'][k][p]) for g in main)
 assert max(err)<1e-12
 out=dict(recalculation=max(err),signed_action_bend=mx('Ax_bend','odd_odd'),signed_energy_bend=mx('Ex_bend','odd_odd'),signed_action_w=mx('Aw_slope','even_odd'),signed_energy_w=mx('Ew_slope','even_odd'),mirror_residual=mx('Ax_bend','even_even'))
 out['unit_bend']=ref
 out['max_signed_ratio']=max(abs(g['contrasts'][k]['odd_odd']/u) for g,u in zip(main,ref) for k in ['Ax_bend','Ex_bend'])
 controls=json.loads(Path('tangent.json').read_text())
 out['action_variation_tangent']=max(x['action_variation'] for x in controls['data'])
 out['max_action_energy_disagreement']=max(abs(g['contrasts']['Ax_bend']['odd_even']/g['contrasts']['Ex_bend']['odd_even']-1) for g in main)
 out['max_tangent_disagreement']=max(abs(x['metrics']['Ax_bend']['even']/g['contrasts']['Ax_bend']['odd_even']-1) for x,g in zip(controls['groups'][:4],main[:4]))
 out['speed_vacuum']=[r['checks']['speed'] for r in results['runs'] if not r['case']['j']]
 for k in ['min_amp','phase_step','action_variation','energy_variation','vacuum_x','vacuum_y']:
  out[k]=(min if k=='min_amp' else max)(r['checks'][k] for r in results['runs'])
 return out
if __name__=='__main__':
 w=windows()
 for r in w:
  if r['r']==r['bg']==1 and r['strength']==10 and r['amp']==.15:print(r['tangent'],r['n'],r['even_odd']['peak'],r['even_even']['end'])
 a=independent()
 print(json.dumps(a,indent=2))
 Path('audit.json').write_text(json.dumps(dict(checks=a,windows=w),indent=2,allow_nan=False)+'\n')
