from nonlinear import *
from choose import sets
def test(d,v,cols):
 n=520*d
 c=np.zeros(n+2)
 c[cols]=np.array(v['direction'])*(1-1.e-12)
 assert np.sum(np.abs(c))<=.003
 a,u=c.reshape(2,n//2+1)@np.cos((2*np.pi/n)*np.outer(np.arange(n//2+1),np.arange(n)))
 z,p=history(d,a,u)
 y,q=history(d,-a,-u)
 s=np.sqrt(8/5)*1.e-8
 sig=z-y
 return dict(contrast=p-q,forecast=v['predicted'],noise=float(np.linalg.norm(sig)/s),l1=float(np.sum(abs(c))),trajectory=sig.tolist())
data=json.loads(Path('selected.json').read_text())
out={}
for d in (1,2,3):
 out[d]={}
 for name,cols in sets(d).items():
  r=test(d,data[str(d)][name],cols)
  print(d,name,r['contrast'],r['forecast'],r['noise'])
  out[d][name]=r
Path('results.json').write_text(json.dumps(out,indent=1))
