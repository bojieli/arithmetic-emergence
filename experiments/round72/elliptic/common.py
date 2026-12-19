from forecast import *
import statistics
def windows(y):
 n=101
 a=sum(y[:n]);b=sum(i*v for i,v in enumerate(y[:n]))
 c=.2*n*(n*n-1)/12
 yield (b-50*a)/c
 for i in range(n,len(y)):
  a-=y[i-n]
  b+=100*y[i]-a
  a+=y[i]
  yield (b-50*a)/c
def cumulative(z):
 return phase(list(map(cmath.phase,z)))
def rate(x,y):
 a,b=map(cumulative,[x,y])
 w=slope(a)
 return dict(whole=abs(slope(b)/w-1),local=max(abs(e-f) for e,f in zip(windows(a),windows(b)))/w,drift=max(abs(e-f) for e,f in zip(a,b)),min_pred=min(map(abs,y)),min_obs=min(map(abs,x)),step=max(abs(e-f) for z in [a,b] for e,f in zip(z,z[1:])))
def assess(x,y,k,thr):
 carrier=rate(x[0],y[0])
 tag=rate(x[1],y[1])
 lim=all(a['step']<.9*math.pi and a['min_pred']>=m and a['min_obs']>=n for a,m,n in [(carrier,.2,.2),(tag,thr,.0002)])
 def phase_scores(start):
  data=list(zip(x[1][start:],y[1][start:]))
  err=[math.remainder(cmath.phase(a*b.conjugate())-k*math.pi/4,math.tau) for a,b in data]
  valid=[abs(a)>=.0002 and abs(b)>=thr for a,b in data]
  peak=max(map(abs,err));rms=math.sqrt(statistics.fmean(t*t for t in err))
  right=sum(abs(e)<math.pi/8 and ok for e,ok in zip(err,valid))
  return dict(peak=peak,rms=rms,errors=len(err)-right,valid=sum(valid),fine=all(valid) and peak<.2 and rms<.1)
 return dict(carrier=carrier,tag=tag,valid=lim,late=phase_scores(480),full=phase_scores(0),mean=lim and max(tag['whole'],carrier['whole'])<.001,clock=lim and max(tag['whole'],carrier['whole'])<.001 and max(tag['drift'],carrier['drift'])<.2,local=lim and max(tag['local'],carrier['local'])<.001)
def rows(path):
 a=[list(map(float,line.split())) for line in path.read_text().splitlines()]
 assert all(math.isfinite(q) for v in a for q in v)
 return a
def score(p):
 s,d,age=p['s'],p['d'],p['age']
 name=f"{s}_{d}_{age}.txt"
 pred=rows(Path('spatial'+name))
 assert len(pred)==age+601
 a={}
 for x in rows(Path('truth'+name)):
  R,k,axis,v,j,t=x[:6]
  assert R==8 and axis==d and v==s/100
  z=a.setdefault(int(k if j>1 else -j-1),[])
  assert abs(t-.2*(len(z)-(age if j<2 else 0)))<1.e-7
  z.append(x[6:])
 assert sorted(a)==[-2,-1,1,2,5,6]
 assert all(len(v)==(601+age if k<0 else 601) for k,v in a.items())
 center=max(max(abs(u-v) for u,v in zip(row[1:3],r[:2])) for row,r in zip(pred,a[-1]))
 assert center<1e-9
 y=dict(spatial=[signal(pred[-601:],j) for j in (3,5)],scalar=[[cmath.exp(.2j*i*p['rates']['8']['projected'][0]) for i in range(601)],[complex(*z) for z in p['curves']['projected']]])
 observations=[]
 for k in [1,2,5,6]:
  obs=[signal(a[k],i) for i in (4,6)]
  assert abs(obs[1][0]-.5*signal(a[-2],6)[age]*cmath.exp(1j*k*math.pi/4))<1e-12
  observations.append(dict(k=k,**{key:assess(obs,value,k,.0002 if key=='spatial' else .0004) for key,value in y.items()}))
 return dict(s=s,d=d,age=age,v=p['v'],center=center,records=observations)
def main():
 for k in ['protocol','freeze','analysis']:verify(k)
 assert forecasts()==Path('predictions.json').read_bytes()
 parts=[score(p) for p in json.loads(Path('predictions.json').read_text()) if Path('truth%d_%d_%d.txt'%(p['s'],p['d'],p['age'])).exists()]
 name='results.json' if len(parts)==18 else 'partial.json'
 Path(name).write_text(json.dumps(parts,indent=2,allow_nan=False)+'\n')
 for key in ['scalar','spatial']:
  grouped=[[r[key] for r in p['records']] for p in parts]
  if not grouped:continue
  print(key,len(parts))
  for k in ['late','full']:
   print(k,'pass',sum(all(r[k]['errors']==0 for r in g) for g in grouped),'errors',sum(r[k]['errors'] for g in grouped for r in g),'fine',sum(all(r[k]['fine'] for r in g) for g in grouped),'peak',max(r[k]['peak'] for g in grouped for r in g))
  for k in ['valid','mean','clock','local']:
   print(k,sum(all(r[k] for r in g) for g in grouped))
  for k in ['drift','whole','local']:
   for j in ['carrier','tag']:
    x=[r[j][k] for g in grouped for r in g]
    print(k,j,min(x),statistics.median(x),max(x))
if __name__=='__main__':main()
