from linear import *
odd=json.loads(Path('odd.json').read_text())
for k,v in odd.items():
 assert max(q['error'] for q in v['stats'])<1.e-7
 op[k]['odd']=v['odd']
def pair(d,tag,j,width):
 x,p=profile(d,width)
 h,z=spectrum(tag,d,j)
 h,idx=np.unique(h.round(15),return_inverse=True)
 z=np.bincount(idx,weights=z)
 B=(h[:,None]+x).ravel();q=(z[:,None]*p).ravel()
 n=160*d+1
 U=basis(B,n);out=U@q
 U[0]=0;U[1]=-1
 coef=temporal(np.arange(n))
 for i in range(1,n):U[i+1]=(coef[i]-B)*U[i]-U[i-1]
 return out,U@q
def simulate(d,tag):
 Z,V=[np.array(row) for row in zip(*[pair(d,tag,j,12) for j in (0,1,2)])]
 F,B=[np.array(row) for row in zip(*[pair(d,tag,j,6) for j in (0,1,2)])]
 phase=np.exp(-2j*np.pi*np.arange(3)/5)[:,None]
 a=.15*.2/d
 S={}
 for key,dp,delta in [('equal',0*Z,0*V),('opposite',-2*Z,-2*V),('velocity',a*Z,a*V),('label',a*phase*Z,a*phase*V),('width',a*F,a*B),('both',.25*phase*F,.25*phase*B),('offset',0*Z,0*V)]:
  now=(Z+delta)[:,:-1];back=(Z+dp-delta)[:,1:] if key=='offset' else (Z+dp-delta)[:,:-1]
  vals={}
  for branch,y,filterkey in [('forward',now,'band'),('even',(now+back)/2,'band'),('odd',(now-back)/2,'odd')]:
   vals[branch]=measure(y,d,filterkey) if np.max(abs(y[:,0]))>=1.e-8 else dict(state=0,score=None)
  S[key]=vals
 return S
def run(d):
 out={tag:simulate(d,tag) for tag in tags}
 print('done',d,flush=True)
 return out
if __name__=='__main__':
 Path('results.json').write_text(json.dumps({d:run(d) for d in (1,2,4,8)}))
