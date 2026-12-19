from common import *
def raw(case):
 i,wx,wy,amp,v,rot,E,velocity,B=case
 i=int(i)
 a=rows(Path('truth%d.txt'%i))
 previous=a[0];assert len(previous)==5
 data={}
 for r in a[1:]:
  R,k,axis,s,j,t=r[:6]
  assert axis==0 and R==8 and abs(s-v)<1.e-6
  arm=data.setdefault(int(k if j>=2 else -j-1),[])
  assert abs(t-.2*(len(arm)-(230 if j<2 else 0)))<1e-7
  arm.append(r[6:])
 assert sorted(data)==[-2,-1,1,2,5,6] and all(len(r)==(831 if j<0 else 601) for j,r in data.items())
 obs=data[-1][0]
 measured=[obs[2],obs[1]/.2-previous[0],obs[4]]
 rounded=[float('%.8g'%q) for q in measured]
 return data,dict(measured=measured,rounded=rounded,predicted=[E,velocity,B],same=rounded==[float("%.8g"%q) for q in [E,velocity,B]],ratios=[x/previous[2] for x in previous[3:]],origin=previous[2])
def paired(u,v):
 a,b=cumulative(u),cumulative(v)
 f,g=slope(a),slope(b)
 assert min(f,g)>0
 return dict(fullA=f,fullB=g,whole=abs(f-g)/(f+g),local=max(abs(t-s) for t,s in zip(windows(a),windows(b)))/(f+g),
   integrated=.5*max(abs(x-y) for x,y in zip(a,b)),absolute=.5*max(abs(cmath.phase(x*y.conjugate())) for x,y in zip(u,v)))
keys=['circular','spatial']
def evaluate(i,cases):
 data,meas=raw(cases[i])
 model={}
 for key,j in [('circular',i-i%4),('spatial',i)]:
  x=rows(Path(f'spatial{j}.txt'))
  assert len(x)==831
  if j==i:
   assert max(abs(q[2]-r[1]) for q,r in zip(x,data[-1]))<1.e-8
  model[key]=[signal(x[-601:],c) for c in [3,5]]
 rec=[]
 for k in [1,2,5,6]:
  x=[signal(data[k],j) for j in [4,6]]
  assert abs(x[1][0]-.5*signal(data[-2],6)[230]*cmath.exp(1j*k*math.pi/4))<1.e-12
  rec.append(dict(k=k,**{key:assess(x,y,k,.0002) for key,y in model.items()}))
 return dict(i=i,measurements=meas,records=rec)
def pair(i,j,cases,label):
 a,ma=raw(cases[i]);b,mb=raw(cases[j])
 e,v,h=ma['measured'];ee,vv,hh=mb['measured']
 dif=[abs(e/ee-1),abs(v-vv),abs(h-hh)]
 match=max(dif)<1e-8 and ma['same'] and mb['same'] and ma['rounded']==mb['rounded']
 center=max(abs(math.remainder(r[1]-q[1],100)) for r,q in zip(a[-1],b[-1]))
 def measure(k,c):
  x=signal(a[k][-601:],c);y=signal(b[k][-601:],c)
  w=paired(x,y)
  w['peak_angle']=2*w['absolute']
  w['peak_relative']=max(abs(t-s)/abs(t) for t,s in zip(x,y))
  w['min_amp']=min(map(abs,x+y))
  return w
 neutral=measure(-1,4)
 rec=[dict(k=k,carrier=measure(k,4),tag=measure(k,6)) for k in [1,2,5,6]]
 peaks={key:{field:max(r[key][field] for r in rec) for field in ['local','whole','integrated','peak_angle','peak_relative']} for key in ['carrier','tag']}
 exact=max(peaks[key][field] for key in ['carrier','tag'] for field in ['peak_angle','peak_relative'])<1.e-7 and center<1.e-8
 return dict(first=i,second=j,label=label,matched=match,difference=dif,center=center,neutral=neutral,records=rec,peaks=peaks,equivalent=exact)
def main():
 for h in ['protocol','analysis','freeze']:verify(h)
 cases=rows(Path('cases.txt'))
 ready=[i for i in range(8) if Path('truth%d.txt'%i).exists()]
 if not ready:return
 runs=[evaluate(i,cases) for i in ready]
 pairs=[pair(i+a,i+b,cases,key) for i in [0,4] for a,b,key in [(0,1,'shape'),(1,2,'swap'),(1,3,'rotated'),(2,3,'orientation')] if i+b in ready]
 summary={}
 for key in keys:
  group=[[r[key] for r in p['records']] for p in runs]
  def count(f):return sum(all(f(r) for r in g) for g in group)
  y={x:count(lambda r:r[x]) for x in ['valid','mean','clock','local']}
  for w in ['full','late']:
   y[w]=dict(classes=count(lambda r:r[w]['errors']==0),fine=count(lambda r:r[w]['fine']),peak=max(r[w]['peak'] for g in group for r in g))
  y['tag_worst_local']=max(r['tag']['local'] for g in group for r in g)
  summary[key]=y;print(key,y)
 path='results.json' if len(runs)==8 else 'partial.json'
 Path(path).write_text(json.dumps(dict(runs=runs,pairs=pairs,summary=summary),indent=2,allow_nan=False)+'\n')
 for q in pairs:print(q['first'],q['second'],q['matched'],q['label'],q['center'],q['neutral']['local'],q['peaks']['tag'])
if __name__=='__main__':main()
