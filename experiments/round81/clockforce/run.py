from cases import *
from launch import verify
from itertools import accumulate
mean=statistics.fmean
def slope(y):
 a=(len(y)-1)/2
 return sum((i-a)*t for i,t in enumerate(y))/(1.6*sum((i-a)**2 for i in range(len(y))))
def rms(y):return sqrt(mean(t*t for t in y))
def load(i):
 d=[list(map(float,t.split())) for t in Path(f'raw{i}.txt').read_text().splitlines()]
 assert len(d)==41 and all(len(t)==111 and t[0]==i and t[1]==8*j and all(map(isfinite,t)) for j,t in enumerate(d))
 for r in d:
  for k in (6,10):r[k]=r[2]*.2+remainder(r[k]-r[2]*.2,100.)
 return d
def interpolate(row,w,c):
 x=w/.2-row[2];a=floor(x);dx=x-a
 assert -11<=a<=10
 return sum(row[11+4*(12+a+j)+c]*prod((dx-k)/(j-k) for k in [-1,0,1,2] if k!=j) for j in [-1,0,1,2])
def phase(x):
 d=[-cmath.phase(b*a.conjugate()) for a,b in zip(x,x[1:])]
 assert max(map(abs,d))<.9*pi
 return list(accumulate(d,initial=-cmath.phase(x[0])))
def signal(x,y):
 return [complex(interpolate(r,q[10],0),interpolate(r,q[10],1)) for r,q in zip(x,y)]
def estimate(c,d,e):
 i=c['i']
 u=signal(d,d);v=signal(e,e);fixed=signal(d,e)
 trace={}
 for key,col in [('E',4),('A',8)]:
  for j,axis in enumerate('xyw'):
   trace[key+axis]=[a[col+j]-b[col+j] for a,b in zip(d,e)]
 for key,y in [('moving',u),('fixed',fixed)]:
  angles=[a-b for a,b in zip(phase(y),phase(v))]
  trace[key]=angles
 vals={}
 for pref,row in trace.items():
  vals[pref+'_end']=row[-1]
  vals[pref+'_slope']=slope(row)
  vals[pref+'_bend']=slope(row[-11:])-slope(row[:11])
  vals[pref+'_rms']=rms(row)
 grad=[interpolate(r,q[10],3) for r,q in zip(d,e)]
 potential=[interpolate(r,q[10],2) for r,q in zip(d,e)]
 bx=.2*c['bx'];bw=.2*c['bw']
 expected=[c['j']*bx/(4*pi*(1+.04*K)*hypot(bx,q[10]-bw)**3) for q in e]
 def impulse(z):return 1.6*(sum(z)-.5*(z[0]+z[-1]))
 vals['impulse']=impulse(grad);vals['potential_integral']=impulse(potential)
 q=dict(field_rms=rms(g/x-1 for g,x in zip(grad,expected)) if c['j'] else None,max_gradient=max(map(abs,grad)),mean_phi=mean(potential),expected_impulse=impulse(expected))
 obs=dict(min_amp=min(map(abs,u))/abs(u[0]),phase_step=max(abs(cmath.phase(b*a.conjugate())) for a,b in zip(u,u[1:])),action_variation=max(abs(t[7]/d[0][7]-1) for t in d),energy_variation=max(abs(t[3]/d[0][3]-1) for t in d),vacuum_x=max(abs(t[8]) for t in e),vacuum_y=max(abs(t[9]) for t in e),speed=slope([t[10] for t in d]))
 return dict(i=i,case=c,observables=vals,gradient=q,checks=obs,series=dict(**trace,gradient=grad,phi=potential,expected=expected))
def contrasts(records):
 groups={}
 for r in records:
  c=r['case']
  if c['j']:groups.setdefault((c['r'],c['bg'],c['amp'],abs(c['j'])),[]).append(r)
 out=[]
 for (r,b,a,j),g in groups.items():
  if len(g)<4:continue
  assert len(g)==4 and len(set((x['case']['j'],x['case']['bx']) for x in g))==4
  vals={}
  for name in g[0]['observables']:
   vals[name]={}
   for offset in [0,1]:
    for polarity in [0,1]:
     key=('odd' if offset else 'even')+'_'+('odd' if polarity else 'even')
     vals[name][key]=mean(copysign(1,x['case']['bx'])**offset*copysign(1,x['case']['j'])**polarity*x['observables'][name] for x in g)
  out.append(dict(r=r,bg=b,amp=a,strength=j,contrasts=vals))
 return out
def score(settings):
 data=[]
 for k,c in enumerate(settings):
  if not Path('raw%d.txt'%c['i']).exists():continue
  if not c['j']:ref=load(c['i'])
  data.append(estimate(c,load(c['i']),ref))
 return dict(runs=data,groups=contrasts(data))
def main():
 verify()
 allcases=cases();assert allcases==json.loads(Path('cases.json').read_text())
 out=score(allcases)
 name='results.json' if len(out['runs'])==len(allcases) else 'partial.json'
 Path(name).write_text(json.dumps(out,indent=2,allow_nan=False)+'\n')
 print(len(out['runs']),'measured')
 print('r bg amplitude J, E and A deflections signed, A even, fixed/moving phase signed and fixed even, impulse, gradient error')
 for g in out['groups']:
  z=g['contrasts']
  print(g['r'],g['bg'],g['amp'],g['strength'],*[f'{x:.6g}' for x in [z['Ex_bend']['odd_odd'],z['Ax_bend']['odd_odd'],z['Ax_bend']['odd_even'],z['fixed_end']['even_odd'],z['moving_end']['even_odd'],z['fixed_end']['even_even'],z['impulse']['odd_odd']]])
 if out['groups']:
  valid=[x['gradient']['field_rms'] for x in out['runs'] if x['case']['j']]
  print('gradient rms',min(valid),max(valid))
if __name__=='__main__':main()
