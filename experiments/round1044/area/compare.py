from pathlib import Path
exec(Path('score.py').read_text().split('def measure')[0])
def errors(folder,q,w):
 out=[]
 for s in [1,-1]:
  d=np.load(f'{folder}/{q}_{w}_{s}.npz')
  a=rest(q) if q!='414' else np.load('../../round1036/extent/200iso.npz')['a'][:,d['cl']]
  t=np.arange(len(d['b']))
  y,H,r=record(a,d['x'][:,d['cl']],d['b'],t)
  out.append(np.c_[r,r+.046*H[:,2]][abs(t-1100)<=w/2]*1e6)
 u,v=out
 return np.stack([(u-v)/2,(u+v)/2])
rms=lambda x:np.mean(x*x,axis=1)**.5
for q in ['l','m','p','414']:
 for w in [720,1440]:
  a=errors('.',q,w)
  b=errors('../../round1042/slow',q,w)/(w/360)**np.array([1,2])[:,None,None]
  print(q,w,'odd/even rms diff',rms(a-b),'relative',rms(a-b)/rms(a))
