from run import prior,jobs,Path,json
from math import log,sqrt,remainder,tau
from bisect import bisect_left
eta=1+.04*(.2*log(84.79318771573914)-.8)
def speed(d):return .5*(1+1/eta)*sqrt(.5*(1+eta**2)*(1+.20890894205034952*(1-.96/d**2)))
data={tuple(k):(diag,trace)for k,diag,trace in map(json.loads,Path('data.jsonl').read_text().splitlines())}
archive=json.loads((prior/'path.json').read_text())
def phase(v):
 z=[0]
 for x,y in zip(v,v[1:]):z.append(z[-1]-remainder(y-x,tau))
 return z
def slope(arr):return 5*sum((i-120)*x for i,x in enumerate(arr))/sum((i-120)**2 for i in range(241))
def analyze(mode,pad,i):
 j=jobs[i];d=j['d'];c=speed(d)
 dm,move=data[mode,pad,i,True];dr,rest=data[mode,pad,i,False]
 X=[r[1]for r in move[::2]]
 assert X==[r[1]for r in move[1::2]]
 beta=slope(X)/c
 out=dict(mode=mode,pad=pad,i=i,d=d,gamma=j['gamma'],amp=j['amp'],speed=beta,outer=max(t[5]for t in move+rest),bound=max(t[3]for t in move+rest),peakneutral=max(t[4]for t in move+rest),initial_moving=dm,initial_rest=dr)
 v=[(y-x)/(.2*c)for x,y in zip(X,X[1:])]
 out.update(peak_v=max(v),min_v=min(v),invalid=sum(abs(x)>=1 for x in v),max_residual=max(abs(x-.2*k*beta*c)for k,x in enumerate(X)))
 channels=[]
 for ch in range(2):
  a,b=move[ch::2],rest[ch::2]
  r=phase([t[6]for t in b]);m=phase([t[6]for t in a])
  assert all(x<y for x,y in zip(r,r[1:])) and 0<=min(m)<=max(m)<r[-1]
  def age(y):
   ix=max(1,bisect_left(r,y))
   return .2*(ix-1+(y-r[ix-1])/(r[ix]-r[ix-1]))
  fit=slope(m)/slope(r)
  channels.append(dict(rate_ratio=fit,fitted_error=fit/sqrt(1-beta*beta)-1,moving_drift=m[-1]-2*m[120],rest_drift=r[-1]-2*r[120],moving_phase=m[-1],rest_phase=r[-1],inferred=list(map(age,m)),constant=[48*h/r[-1]for h in m],contrast=min(t[7]/a[0][7]for t in a),spread=a[-1][2]/a[0][2]))
 seg=[]
 for k in [1,5,10,20,40]:
  Y=X[::k]
  w=[(y-x)/(.2*k*c)for x,y in zip(Y,Y[1:])]
  s=dict(k=k,bad=sum(abs(x)>=1 for x in w))
  if not s['bad']:
   z=[0]
   for vel in w:z.append(z[-1]+.2*k*sqrt(1-vel*vel))
   s.update(proper=z[-1])
   for key in ['inferred','constant']:
    s[key]=[max(abs(r-t)for r,t in zip(rec[key][::k],z))/z[-1]for rec in channels]
   s['final']=[rec['inferred'][-1]/z[-1]-1 for rec in channels]
   s['slip']=max(abs(a-b)for a,b in zip(*[z['inferred'][::k]for z in channels]))
  seg.append(s)
 if mode==0:
  old=archive[i]
  assert old[0:3]==[d,j['gamma'],j['amp']]
  out['control_X_error']=max(abs(a-b)for a,b in zip(X,old[3]))
 if pad==4:
  orig=data[mode,2,i,True][1]
  out['padding_errors']=[max(abs(x[u]-y[u])for x,y in zip(orig,move))for u in [1,6,7]]
 for z in channels:
  for key in ['inferred','constant']:z[key]=z[key][-1]
 out.update(channels=channels,segments=seg)
 return out
rows=[]
for mode,pad,i,move in data:
 if move and (mode,pad,i,False)in data:
  v=analyze(mode,pad,i);rows.append(v)
  print(mode,pad,v['d'],v['amp'],v['gamma'],v['invalid'],*['%.6g'%x for x in [v['min_v'],v['speed'],v['peak_v'],*[z['moving_drift']for z in v['channels']],*[z['fitted_error']for z in v['channels']]]],v['segments'][0])
Path('results.json').write_text(json.dumps(rows,indent=1))
