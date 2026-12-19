from freeze import *
def fit(y):
 n=len(y)
 return 12*sum((i-(n-1)/2)*t for i,t in enumerate(y))/(.4*n*(n*n-1))
def verify(name):
 for line in Path(name+'.sha256').read_text().splitlines():
  h,p=line.split()
  assert hashlib.sha256(Path(p).read_bytes()).hexdigest()==h
def score(stage):
 verify(stage)
 data=Path(stage+'_predictions.json').read_bytes()
 assert data==freeze(stage)
 pred=json.loads(data)
 rows={}
 for line in Path(stage+'.txt').read_text().splitlines():
  v=list(map(float,line.split()))
  assert len(v)==20 and all(map(math.isfinite,v))
  rows.setdefault(tuple(v[:7]),[]).append(v[8:])
 out=[]
 for s in pred:
  cfg=tuple(s['cfg']);m,h,d,L,T,v,e=cfg
  q,r=rows[cfg],rows[(m,h,d,L,T,v//10*10,e)]
  moved=[phase([x[k] for x in q]) for k in [4,5]]
  for a,b in [(0,600),(0,300),(300,600)]:
   u=s['velocity'][a:b]
   speed=sum(u)/len(u)
   z=q[a:b+1]+r[a:b+1]
   ps=max(abs(y-x) for p in moved+s['coordinate'] for x,y in zip(p[a:b],p[a+1:b+1]))
   info=dict(speed=speed,carrier_core=min(x[2] for x in z),tag_core=min(x[3] for x in z),carrier_amp=min(x[6] for x in z),tag_amp=min(x[7] for x in z),gap=max(abs(x[1]) for x in z),max_phase_step=ps)
   tests=dict(speed=abs(speed)>=.1,subluminal=s['valid'],core=info['carrier_core']>=.5 and info['tag_core']>=.5,amplitude=info['carrier_amp']>=.2 and info['tag_amp']>=.2,gap=info['gap']<=2,sampling=ps<.9*math.pi)
   failures=[k for k,vv in tests.items() if not vv]
   clocks=[]
   for p,x,y in zip(moved,s['proper'],s['coordinate']):
    obs,proper,coord=[fit(track[a:b+1]) for track in [p,x,y]]
    rms=lambda t:math.sqrt(sum(((p[i]-t[i])-(p[a]-t[a]))**2 for i in range(a,b+1))/(b-a+1))
    clocks.append(dict(observed=obs,proper=proper,coordinate=coord,err=obs/proper-1,nullerr=obs/coord-1,rms=rms(x),nullrms=rms(y),passes=abs(obs/proper-1)<.001 and abs(obs-proper)<abs(obs-coord)))
   ok=not failures and all(x['passes'] for x in clocks)
   out.append(dict(cfg=cfg,start=a*.4,end=b*.4,diagnostics=info,failures=failures,clocks=clocks,passes=ok))
   if b-a==600:print(int(m),int(h),v,'%.4f'%speed,','.join(failures) or 'usable',*['%.5f'%x['err'] for x in clocks],ok)
 return out
if __name__=='__main__':
 verify('plan');verify('configs')
 out={name:score(name) for name in ['discovery','extension'] if Path(name+'.sha256').exists()}
 Path('results.json').write_text(json.dumps(out,indent=2,allow_nan=False)+'\n')
