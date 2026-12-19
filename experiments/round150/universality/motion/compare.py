from evaluate import *
def relative(a,b):return 2*abs(a-b)/(abs(a)+abs(b)+1e-50)
def motions(raw):
 rows={}
 for speed in (0,25,50):
  q={}
  if '1/'+str(speed) not in raw:continue
  for kind in raw['1/0']:
   v=[]
   for r in (1,2):
    a=raw[f'{r}/{speed}'][kind];b=raw[f'{r}/{-speed}'][kind]
    v.append(dict(plus=a['dv'],minus=b['dv'],even=.5*(a['dv']+b['dv']),odd=.5*(a['dv']-b['dv'])))
   q[kind]=dict(first=v[0],second=v[1],errors={k:relative(v[0][k],v[1][k]) for k in v[0]})
  rows[speed]=q
 return rows
def analyze_all():
 o=read('summary')
 data={}
 for key,score in o.items():
  r=read(key)
  ur=[v['intact'] for v in r.values()]
  row=dict(velocity_comparison=motions(r),max_free_drift=max(abs(u['free_dv']) for u in ur),
          max_charge_drift=max(abs(u['charge_drift']) for u in ur),min_retained=min(u['retained'] for u in ur))
  if 'field' in score:
   row['max_control_change']=max(abs(1-q['intact']) for q in score['velocity_ratios'].values())
  if 'momentum' in score and '2/99' in r:
   row['momentum']={}
   for k,m in score['momentum'].items():
    row['momentum'][k]=dict(lower=max(abs(v) for n,v in m['ratios'].items() if n!='2/99'),upper=m['ratios']['2/99'],corrected_upper=m['ratios']['2/99']-2)
  data[key]=row
 delay={}
 for key in ('veryearly','early','front','tail','main','late'):
  if key not in o:continue
  t=o[key]['field'];r=read(key)
  lag={name:dict(dv=q['intact']['dv'],lag=q['intact']['lag']) for name,q in r.items() if name.endswith('/0')}
  delay[key]=dict(field=t,lag=lag)
 errors={k:sqrt(fmean(q['field']['errors'][k]**2 for q in delay.values())) for k in ('B','G')}
 ref=read('../rest/summary')
 agreement={key:read(key)['2/0']['intact']['dv']/ref['blend'+str(i)]['lower']['dv']-1 for i,key in enumerate(('main','fine'),1) if key in data}
 Path('comparison.json').write_text(json.dumps(dict(control=data,delay=delay,errors=errors,rest_check=agreement),indent=1))
 print('delay',errors,'rest agreement',agreement)
 for key,q in data.items():print(key,q['max_charge_drift'],q.get('max_control_change'))
if __name__=='__main__':analyze_all()
