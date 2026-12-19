from forecast import *
import statistics
verify('velocity')
src=Path('results.json') if Path('results.json').exists() else Path('partial.json')
data=json.loads(src.read_text())
out=[]
for p in data['runs']:
 rows=[]
 for q in p['cases']:
  if q['j']<2:continue
  a=[]
  for z,r in zip(q['pred'],q['phases']):
   w=z['rest']['rate'];f=estimate(w,p['late_speed'],p['axis']);m=r['obs']['rate']
   a.append(dict(late_error=m/f-1,early_error=r['errors']['contracted'],pass_late=abs(m/f-1)<.001 and abs(m-f)<abs(m-w)))
  rows.append(dict(radius=q['R'],source=q['j'],usable=q['usable'],early=q['threshold']['contracted'],late=all(z['pass_late'] for z in a),errors=a))
 out.append(dict(nominal=p['nominal'],axis=p['axis'],early=p['v'],late=p['late_speed'],delta=p['late_speed']-p['v'],rows=rows))
for x in out:
 good=[z for z in x['rows'] if z['usable']]
 print(x['nominal'],x['axis'],round(x['delta'],6),len(good),sum(z['early'] for z in good),sum(z['late'] for z in good),round(100*max(abs(t['late_error']) for z in good for t in z['errors']),4))
Path('velocity_'+src.name).write_text(json.dumps(out,indent=2)+'\n')
