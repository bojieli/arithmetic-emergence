from run import *
def left(x):return list(accumulate([.2*v for v in x[:-1]],initial=0.))
def scale(x,k):return [v*k for v in x]
def add(a,b):return [x+y for x,y in zip(a,b)]
def ratioerror(a,b):return max(map(abs,dif(a,b)))/max(map(abs,b))
def analyze_component(c,r,rows):
 j=2+40*(r-1);columns=list(zip(*(row[j:j+40] for row in rows)));A=columns[0][0]
 co=coefficients(r,c['q'] if r==1 else c['q2'])
 g=.001;w=co['omega']
 def project(j):return [complex(x,y) for x,y in zip(columns[j][::8],columns[j+1][::8])]
 def derivative(j,k,factor):return [factor*(x/y).imag for x,y in zip(project(j+k*2),project(j))]
 def phases(k):
  return dict(x=derivative(13,k,c['m']*.2/tau),w=derivative(31,k,c['m']*.2/tau),wide=derivative(19,k,-1),thin=derivative(25,k,-1))
 a=phases(1);b=phases(2)
 traces=dict(difference=a,control=b,direct={key:add(a[key],b[key]) for key in a})
 def endpoint(d):
  return dict(bend=bend(d['x']),x=d['x'][-1],w=d['w'][-1],speed=slope(d['w']),phase=d['wide'][-1],thin=d['thin'][-1])
 values={name:endpoint(t) for name,t in traces.items()}
 z=dict(phase_measured=scale(columns[3],1/A),phase_source=scale(left(columns[8]),-g/A),phase_lapse=scale(left(columns[11]),-g*w/A),momentum_measured=scale(columns[5],1/A),momentum_source=scale(left(columns[9]),g/A),momentum_smooth=scale(left(columns[10]),g/A),momentum_lapse=scale(left(columns[12]),g*w/A),control_phase=scale(columns[4],1/A),control_momentum=scale(columns[6],1/A),control_phase_source=scale(left(columns[38]),-1/A),control_momentum_source=scale(left(columns[39]),1/A))
 checks=dict(action=max(abs(y/A-1) for y in columns[0]),gamma_action=max(abs(y/A) for y in columns[1]),control_action=max(abs(y/A) for y in columns[2]),phase_identity=ratioerror(z['phase_measured'],z['phase_source']),momentum_identity=ratioerror(z['momentum_measured'],z['momentum_source']),control_phase_abs=max(map(abs,dif(z['control_phase'],z['control_phase_source']))),control_momentum_abs=max(map(abs,dif(z['control_momentum'],z['control_momentum_source']))))
 for field in ['phase','momentum']:
  checks[field+'_fraction']=z[field+'_source'][-1]/z[field+'_lapse'][-1]
 checks['smooth_fraction']=z['momentum_source'][-1]/z['momentum_smooth'][-1]
 checks['centroid_fraction']=values['difference']['bend']/bend(integrate(scale(z['momentum_source'][::8],co['Dx'])))
 checks['aperture_fraction']=values['difference']['phase']/z['phase_source'][-1]
 return dict(r=r,traces=traces,values=values,z=z,checks=checks,coefficients=co)
def analyze(c):
 i=300+c['index']
 rows=[list(map(float,t.split())) for t in Path('raw%d.txt'%i).read_text().splitlines()]
 assert len(rows)==c['steps']+1 and all(len(row)==82 and row[0]==i and row[1]==j and all(map(isfinite,row)) for j,row in enumerate(rows))
 return dict(case=c,components=[analyze_component(c,r,rows) for r in [1,2]])
def summary(a,b):
 v=[x for p in a for x in p['components']]
 d=[x for p in b for x in p['components']]
 assert len(v)==len(d)
 checks={k:span([x['checks'][k] for x in v]) for k in v[0]['checks']}
 out=dict(checks=checks)
 for key in ['direct','difference']:
  out[key]={k:error([x['values'][key][k] for x in v],[x['values'][key][k] for x in d]) for k in ('phase','thin','bend','x','speed')}
 return out
if __name__=='__main__':
 partial='--partial' in sys.argv
 data=score(partial)['rows'];p=[]
 for d in data:
  try:r=analyze(d['case'])
  except FileNotFoundError:
   if partial:break
   raise
  p.append(r)
 out=dict(rows=p)
 for name,a,b in [('primary',p[:12],data[:12]),('controls',p[12:],data[12:])]:
  if not a:continue
  m=summary(a,b[:len(a)]);out[name]=m
  print(name,m['checks'])
  print('relative errors', {k:round(v['maximum'],8) for k,v in m['difference'].items()})
 if not partial:
  assert len(data)==len(p)==18
  Path('variation.json').write_text(json.dumps(out,indent=2,allow_nan=False)+'\n')
