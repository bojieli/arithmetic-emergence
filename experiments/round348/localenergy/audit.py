from gram import *
def verify():
 D=json.loads(Path('gram.json').read_text())
 ts=np.arange(65)/2
 X,x,h=operators(ts,12,128,tags)
 A=X[tags.index('01234')].reshape(-1,len(x)+1);wgt=np.sqrt(h)
 checks={}
 for i,tag in enumerate(tags):
  for j in (1,2):
   lam,p=spec(tag,j)
   for k in (.13,.8,2.):
    u=-k*np.sin(k*x)
    Y=X[i,j-1,:,:,0]+X[i,j-1,:,:,1:]@(h*u)
    P=np.cos(np.array([0.,8.])*k)[:,None]*(np.cos(np.outer(ts,np.sqrt(lam+(c*k)**2)))@p)
    err=float(np.max(abs(Y-P)))
    assert err<2.e-10
    checks[tag]=max(err,checks.get(tag,0.))
  if tag=='01234':continue
  for sw in (0,1):
   B=X[i,::(-1 if sw else 1)].reshape(-1,len(x)+1)
   for same in (0,1):
    v=D[f'{same}/{tag}/{sw}']
    v['fine']=radius(np.array(v['w']),A[:,0]-B[:,0],A[:,1:]*wgt,B[:,1:]*wgt,same)
 print('max change',max(abs(v['fine']-v['radius']) for v in D.values()),'cos error',max(checks.values()))
 for s in '01':print(s,sorted((v['fine'],k) for k,v in D.items() if k[0]==s)[:4],flush=True)
 Path('audit.json').write_text(json.dumps(dict(grad={k:v['fine'] for k,v in D.items()},cos=checks)))
if __name__=='__main__':verify()
