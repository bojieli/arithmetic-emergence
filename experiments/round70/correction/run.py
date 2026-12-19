from common import *
keys=['spatial','projected','energy']
def readreduced():
 tracks={}
 for r in rows(Path('reduced.txt')):
  i,j,t=map(int,r[:3])
  a=tracks.setdefault((i,j),[])
  assert t==len(a)
  a.append(r[3:])
 assert len(tracks)==20 and all(len(v)==601 for v in tracks.values())
 for i in [0,5]:assert tracks[i,1]==tracks[i+4,1]
 return tracks
def raw(case):
 i,width,amp,v,E,velocity,x,y=case[:8]
 i=int(i)
 a=rows(Path('truth%d.txt'%i))
 previous=a[0];assert len(previous)==2
 data={}
 for r in a[1:]:
  R,k,axis,s,j,t=r[:6]
  assert axis==0 and R==8 and abs(s-v)<1.e-6
  arm=data.setdefault(int(k if j>=2 else -j-1),[])
  assert abs(t-.2*(len(arm)-(230 if j<2 else 0)))<1e-7
  arm.append(r[6:])
 assert sorted(data)==[-2,-1,1,2,5,6] and all(len(r)==(831 if j<0 else 601) for j,r in data.items())
 obs=data[-1][0]
 measured=[obs[2],obs[1]/.2-previous[0]]
 rounded=[float('%.8g'%q) for q in measured]
 return data,dict(measured=measured,rounded=rounded,predicted=[E,velocity],same=rounded==[x,y])
def paired(u,v):
 a,b=cumulative(u),cumulative(v)
 f,g=slope(a),slope(b)
 assert min(f,g)>0
 return dict(fullA=f,fullB=g,whole=abs(f-g)/(f+g),local=max(abs(t-s) for t,s in zip(windows(a),windows(b)))/(f+g),
   integrated=.5*max(abs(x-y) for x,y in zip(a,b)),absolute=.5*max(abs(cmath.phase(x*y.conjugate())) for x,y in zip(u,v)))
def bounds(cases,i):
 a,pa=raw(cases[i]);b,pb=raw(cases[i+4])
 d=[abs(pa['measured'][0]/pb['measured'][0]-1),abs(pa['measured'][1]-pb['measured'][1])]
 valid=pa['same'] and pb['same'] and pa['rounded']==pb['rounded'] and max(d)<1.e-8
 c=paired(signal(a[-1][-601:],4),signal(b[-1][-601:],4))
 records=[dict(k=k,carrier=paired(signal(a[k],4),signal(b[k],4)),tag=paired(signal(a[k],6),signal(b[k],6))) for k in [1,2,5,6]]
 return dict(first=i,second=i+4,valid=valid,difference=d,neutral=c,records=records)
def evaluate(r,z):
 i=int(r[0]);data,meas=raw(r)
 a=rows(Path(f'spatial{i}.txt'))
 assert len(a)==831
 assert max(abs(r[2]-t[1]) for r,t in zip(a,data[-1]))<1.e-8
 p=[[r[2],*r[3:]] for r in a[-601:]]
 model=dict(spatial=p,projected=z[i,0],energy=z[i,1])
 rec=[]
 for k in [1,2,5,6]:
  x=[signal(data[k],j) for j in [4,6]]
  assert abs(x[1][0]-.5*signal(data[-2],6)[230]*cmath.exp(1j*k*math.pi/4))<1.e-12
  scores={}
  for key,t in model.items():
   y=[signal(t,j) for j in [1,3]]
   scores[key]=assess(x,y,k,.0002)
   scores[key]['center']=max(abs(math.remainder(o[1]-q[0],100)) for o,q in zip(data[k],t))
  rec.append(dict(k=k,**scores))
 return dict(i=i,width=r[1],amplitude=r[2],speed=r[3],measurements=meas,records=rec)
def summarize(cases):
 out={}
 for key in keys:
  arms=[[r[key] for r in case['records']] for case in cases]
  def tally(f):return sum(all(f(r) for r in a) for a in arms)
  y={k:tally(lambda r:r[k]) for k in ['valid','mean','clock','local']}
  for w in ['full','late']:
   y[w]=dict(classes=tally(lambda r:r[w]['errors']==0),fine=tally(lambda r:r[w]['fine']),peak=max(r[w]['peak'] for a in arms for r in a))
  for phase in ['carrier','tag']:
   y[phase]={k:max(r[phase][k] for a in arms for r in a) for k in ['whole','local','drift']}
  y['max_center']=max(r['center'] for a in arms for r in a)
  out[key]=y
 return dict(count=len(cases),**out)
def main():
 for h in ['protocol','analysis','freeze']:verify(h)
 cases=rows(Path('cases.txt'));z=readreduced()
 ready=[i for i in range(10) if Path('truth%d.txt'%i).exists()]
 if not ready:return
 runs=[evaluate(cases[i],z) for i in ready]
 pairs=[bounds(cases,i) for i in [0,5] if i in ready and i+4 in ready]
 s=dict(all=summarize(runs))
 for label,ids in [('factorial',[0,1,2,3,5,6,7,8]),('narrow',[0,1,5,6]),('wide',[2,3,7,8]),('lower_amp',[0,2,5,7]),('upper_amp',[1,3,6,8]),('slower',[0,1,2,3]),('faster',[5,6,7,8]),('matched',[0,4,5,9])]:
  a=[q for q in runs if q['i'] in ids]
  if a:s[label]=summarize(a)
 path='results.json' if len(ready)==10 else 'partial.json'
 Path(path).write_text(json.dumps(dict(runs=runs,pairs=pairs,summary=s),indent=2,allow_nan=False)+'\n')
 print('measured energy and velocity consistent',sum(r['measurements']['same'] for r in runs),len(runs))
 for key in keys:
  print(key,s['all'][key])
 for p in pairs:
  print(p['first'],p['second'],p['valid'],p['difference'],p['neutral'])
  for label in ['carrier','tag']:print(label,{k:max(r[label][k] for r in p['records']) for k in ['whole','local','integrated','absolute']})
if __name__=='__main__':main()
