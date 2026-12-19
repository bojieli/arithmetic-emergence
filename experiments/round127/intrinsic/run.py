from pathlib import Path
import math,sys,runpy,json,bisect,functools
from concurrent.futures import ProcessPoolExecutor
root=Path(__file__).resolve().parent
sys.path.insert(0,str(root/'../../round126/time'))
from base import D,omega,band,K
scale=runpy.run_path(str(root/'../../round126/scale/run.py'))
coef=scale['coeff'];H=1/scale['Z'];E6=scale['E6']
body=(root/'../../round125/dilute/radial.py').read_text()
body=body.split(' def inertia')[0]+''' return dict(a=a,b=b,r=r,w=w,mu=mu,peak=max(a),phi=max(b),rms=sqrt(dot(a,[v*v*x for v,x in zip(r,a)])),K=K,Q=Q,E=K+H+V-Q,mass=dot(a,a))
'''
env={};exec(body,env)
@functools.lru_cache(8)
def solve(N,mesh):return env['solve'](N,5,mesh)
@functools.lru_cache(None)
def coeff(r,d):return coef(r,1/d)
def action(c):return 4*math.pi*c['amp']**2*c['R']**3
def sample(p,x):
 if x==0:return p['phi']
 y=x*p['rms'];i=bisect.bisect(p['r'],y);i-=1
 r1,r2=p['r'][i:i+2];b1,b2=p['b'][i:i+2]
 return b1+(b2-b1)*(y-r1)/(r2-r1)
def rates(r,d,P):
 gamma=D('.001');phi=D(str(P))
 def om(s,b=0,field=phi):
  return omega(d,K*band(s)[0]/(d*d),s,field,b,gamma,power=5)
 ch=om(2);off=om(-1);on=om(-1,1)
 lag=om(r,field=D(0))-(ch if r==2 else om(r))
 return [float(v) for v in (lag,on-off,off-ch)]
def moments(weights,nodes):
 m=len(nodes);coef=[0.]*m
 factors=[(-1)**i*(.5 if i in [0,m-1]else 1)for i in range(m)]
 for x,w in weights:
  if w<1e-25:continue
  if x>=1:coef[0]+=w;continue
  t=[a/(x-j)for a,j in zip(factors,nodes)]
  s=w/math.fsum(t)
  for j in range(m):coef[j]+=s*t[j]
 return coef
def calc(job):
 r,d,N0,law,mesh=job
 c=coeff(r,d)
 N=N0 if law=='fixed_N' else N0*action(coeff(r,1))/action(c)
 p=solve(N,mesh)
 freq=abs(p['mu'])*c['D']*N*N/c['R']**2
 rms=c['R']*p['rms']/N;f=c['F']*N*N
 v=p['phi']*f
 def row(x,vals,P,P4):
  lag,sext,filter_=[z/freq for z in vals]
  return dict(radius=x,m=P/d,phi=P,lag=lag,linear=c['alpha']*P/freq,sextic=sext,filter=filter_,total=sext+filter_,leading=5*H*E6*P4/(d*d*2*coeff(2,d)['omega']*freq))
 obs=[]
 for x in [0,1,3,10,20]:
  P=f*sample(p,x)
  obs.append(row(x,rates(r,d,P),P,P**4))
 weights=[(b/p['phi'],a*a*w)for a,b,w in zip(p['a'],p['b'],p['w'])]
 def weighted(n):
  nodes=[(1+math.cos(math.pi*j/n))*.5 for j in range(n+1)]
  factors=moments(weights,nodes)
  vals=[rates(r,d,u*v)for u in nodes]
  return [math.fsum(a*b for a,b in zip(factors,z))for z in zip(*vals)]
 avg=weighted(16)
 P4=math.fsum((x*v)**4*w for x,w in weights)
 obs.append(row('action_average',avg,p['Q']*f,P4))
 diff=max(abs(a-b)/freq for a,b in zip(avg,weighted(8)))
 linear=1+p['K']/abs(p['mu'])
 assert abs(obs[-1]['linear']-linear)<1e-8
 return dict(source=r,d=d,N0=N0,N=N,law=law,mesh=mesh,action=N*action(c),rms=rms,detuning=freq,peak_normalized=v,weak=v<=.1,peak_physical=v/d,source_vacuum=c['omega'],matched_vacuum=coeff(2,d)['omega'],weighted_linear=linear,interpolation_test=diff,obs=obs)
if __name__=='__main__':
 cases=[(r,d,N,law,.005)for d in [1,2,4,8,16,32,64,128,256]for N in (1,.5,.25,.125,.0625) for law in ('fixed_N','fixed_action') for r in (1,2)]
 cases+=[(r,d,N,law,.01)for r,d,N,law,_ in cases if d in (1,8,32) and N in (1,.25)]
 with ProcessPoolExecutor(4)as pool:out=list(pool.map(calc,cases,chunksize=4))
 Path('results.json').write_text(json.dumps(out,indent=1))
 print(len(out))
