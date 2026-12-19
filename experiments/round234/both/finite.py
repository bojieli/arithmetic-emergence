from dual_signal import *
from choose import sets
def run(d,v,cols):
 n=520*d
 c=np.zeros(n+2)
 c[cols]=np.array(v['direction'])*(1-1.e-12)
 assert np.sum(np.abs(c))<=.003
 a,u=c.reshape(2,n//2+1)@np.cos((2*np.pi/n)*np.outer(np.arange(n//2+1),np.arange(n)))
 z,p=history(d,a,u)
 y,q=history(d,-a,-u)
 s=np.sqrt(8/5)*1.e-8
 sig=z-y
 return dict(contrast=p-q,forecast=v['predicted'],joint=float(np.linalg.norm(sig)/s),
  common=float(np.linalg.norm(sig[:20*d])/s),diff=float(np.linalg.norm(sig[20*d:])/s),l1=float(np.sum(abs(c))))
out={}
for d in (1,2,3):
 out[d]={}
 for source in ('earlier','selected'):
  q=json.loads(Path(source+'.json').read_text())[str(d)]
  for tag,v in q.items():
   label=tag.split('_')[0]
   if label not in ('both','drift'):continue
   r=run(d,v,sets(d)[label])
   print(d,tag,r['contrast'],r['common'],r['diff'])
   out[d][tag]=r
Path('results.json').write_text(json.dumps(out,indent=1))
