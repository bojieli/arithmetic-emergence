from pathlib import Path
import cmath,math,sys,json,hashlib
def load(d,m):
 source=Path(f'{d}-{m}.txt')
 rows={}
 for line in source.read_text().splitlines():
  u=line.split();axis,M,blank,a,b,t=map(int,u[:6]);x0,w0,x,w,*f=map(float,u[6:])
  assert d==axis and M==m and len(f)==10 and all(map(math.isfinite,f))
  distances=[.2*math.hypot(math.remainder(k*(x-x0),m),math.remainder(k*(w-w0),300)) for k in (1,2)]
  assert min(distances)>10,distances
  D=complex(*f[-2:])
  pred=3*round(5*cmath.phase(D*D)/math.tau)%5 if abs(D)>1e-12 else None
  phase_error=math.remainder(cmath.phase(D)-math.tau*a*b/5,math.pi)
  h=dict(axis=d,m=m,blank=blank,a=a,b=b,tick=t,elapsed=.2*t,positions=[x0,w0,x,w],q=round(x0),sep=min(distances),
     signal=f[-2:],magnitude=abs(D),phase_error=phase_error,pred=pred,correct=pred==a*b%5)
  for j,name in [(0,'volume'),(4,'plane')]:
   total,local,fixed,mirror=f[j:j+4]
   assert total>0 and min(local,fixed,mirror)>0 and total>=local+fixed+mirror-1e-10
   h[name]=dict(total=total,local=local,fixed=fixed,mirror=mirror,share=local/total,ratio=local/max(fixed,mirror))
  rows[blank,a,b,t]=h
 assert len(rows)==450
 for key,h in rows.items():
  if h['blank']:continue
  for field in ('plane','volume'):
   f=h[field]
   f['blank_ratio']=f['local']/rows[1,key[1],key[2],key[3]][field]['local']
   f['gates']=dict(decode=h['correct'],half=f['share']>.5,controls=f['ratio']>2,blank=f['blank_ratio']>1)
   f['pass']=all(f['gates'].values())
 return rows
def compare(rows):
 deltas=[]
 for line in Path('../volume/150.txt').read_text().splitlines():
  v=line.split();m,bl,a,b,t=map(int,v[:5]);f=list(map(float,v[7:]));y=rows[bl,a,b,t]
  deltas.extend([abs(x-z) for x,z in zip(y['signal'],f[-2:])])
  deltas.extend([abs(y['plane']['share']-f[5]/f[4]),abs(y['volume']['share']-f[1]/f[0])])
 assert len(deltas)==1800 and max(deltas)<1e-7,max(deltas)
 print('W replication max abs difference',max(deltas))
 return max(deltas)
def summary(rows):
 out=[]
 for t in range(180,301,15):
  q=[rows[0,a,b,t] for a in range(5) for b in range(5)]
  z=dict(direction=['W','X','diagonal'][q[0]['axis']],m=q[0]['m'],time=t//5,sep=q[0]['sep'],q=q[0]['q'],correct=sum(r['correct'] for r in q),
    blank_correct=sum(rows[1,r['a'],r['b'],t]['correct'] for r in q),min_magnitude=min(r['magnitude'] for r in q),
    max_phase_error=max(abs(r['phase_error']) for r in q),plane_only=sum(r['plane']['pass'] and not r['volume']['pass'] for r in q))
  for name in ('plane','volume'):
   v=[r[name] for r in q]
   z[name]=dict(passed=sum(r['pass'] for r in v),gate_passes={g:sum(r['gates'][g] for r in v) for g in v[0]['gates']},
    minima={k:min(r[k] for r in v) for k in ['share','ratio','blank_ratio']},max_share=max(r['share'] for r in v))
  out.append(z)
  print(z['direction'],z['m'],z['time'],z['correct'],z['blank_correct'],z['plane']['passed'],z['volume']['passed'],*z['volume']['gate_passes'].values(),*(round(x,4) for x in z['volume']['minima'].values()))
 return out
if __name__=='__main__':
 small=load(0,150)
 err=compare(small)
 if '--check' in sys.argv:sys.exit()
 obs=[small]
 for d in (0,1,2):
  if Path(f'{d}-300.txt').exists():obs.append(load(d,300))
 out=dict(overlap=err,summary=[item for r in obs for item in summary(r)],records=[x for r in obs for x in r.values()],
     sha256={p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in sorted(Path('.').glob('?-???.txt'))})
 if len(obs)==4:
  out['W_size_change']={name:max(abs(h[name]['share']-obs[1][key][name]['share']) for key,h in small.items() if not h['blank']) for name in ['volume','plane']}
  Path('results.json').write_text(json.dumps(out,indent=1,allow_nan=False)+'\n')
