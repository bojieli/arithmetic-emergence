from candidates import *
def check(key,pair,v):
 neutral,V=map(int,key.split('/'));tag,sw=pair.split('/')
 k=np.r_[np.arange(81)/40,np.random.default_rng(342).uniform(0,2,60)]
 def dg(tag,sw):
  R=np.stack([np.r_[np.ones((1,len(k))),direct(tag,j,k)][::4] for j in ((1,2,0) if neutral else (1,2))])
  return sysmat(R,k,sw,neutral)
 A=dg('01234',False);B=dg(tag,int(sw))
 w=np.zeros(len(A))
 for i,x in v['w'].items():w[int(i)]=x
 g=w@A;u=-w@B
 lower=float(((V+1)*(min(g)+min(u))-(V-1)*(max(g)+max(u)))/2)
 assert lower>v['lower']-1.e-9
 print(key,pair,lower,v['lower'],flush=True)
 return lower
D=json.loads(Path('dual.json').read_text())
out={key:{pair:check(key,pair,g[pair]) for pair in sorted(g,key=lambda s:g[s]['lower'])[:3]} for key,g in D.items()}
Path('independent.json').write_text(json.dumps(out))
