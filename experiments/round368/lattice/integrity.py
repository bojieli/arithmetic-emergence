from analyze import *
import hashlib
tally={}
for u in Path('.').glob('*.json'):
 conf=json.loads(u.read_text())
 if 'args' not in conf:continue
 name=u.stem
 N,R,dt,T,s,bc,lin,amp,seed,damp,width=conf['args']
 a=np.loadtxt(name+'.txt',ndmin=2)
 n=31 if conf['exe']=='sim' else 58 if conf['exe'].startswith('canon') else 61
 assert a.shape==(T//s+1,n), (u,a.shape)
 assert np.all(a[:,0]==np.arange(0,T+1,s)) and np.isfinite(a).all()
 assert N%10==0 and N<740
 if n>=58:
  assert np.all((a[:,31]+2*a[:,32])+1e-8>=abs(a[:,33]+2*a[:,34]))
 if n>=61:
  assert np.all(np.diff(a[:,58:61],axis=0)>=-1e-9)
 if bc==0:assert np.max(abs(a[:,12]))==0
 tally[name]=[n,len(a)]
print('complete',len(tally),'rows',sum(z[1]for z in tally.values()))
s={k for k,v in tally.items()if v[0]==61}
found=set()
for p in sorted(Path('.').glob('points*.npz')):
 with np.load(p,allow_pickle=False)as g:
  for name in g.files:
   assert name not in found
   found.add(name)
   q=g[name].astype('d')
   cfg=json.loads(Path(name+'.json').read_text());N,R,dt,T,samp=cfg['args'][:5]
   assert q.size==100*(int(T/dt)+1)
   u=Path(name+'.bin')
   if u.exists():assert hashlib.sha256(u.read_bytes()).digest()==hashlib.sha256(q.tobytes()).digest()
print('point archives',len(found),'missing',s-found,'extra',found-s)
if '--strict'in sys.argv:assert s==found
