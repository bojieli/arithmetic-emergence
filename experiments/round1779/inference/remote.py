from estimator import transform,comb
import hashlib,json
from pathlib import Path
exec(Path('analyze.py').read_text().split('def run(')[0])
def infer(X,h,dt):
 x=X[:,1];c=x[8:-8]
 a=np.zeros_like(c)
 for k in range(1,9):
  w=(-1)**(k+1)*2*comb(16,8+k)/(k*k*comb(16,8)*dt**2)
  a+=w*(x[8+k:len(x)-8+k]-c+(x[8-k:len(x)-8-k]-c))
 U,apply,inv=transform(c,1.)
 n=round(3/dt)
 weights=(1-(np.arange(-n,n+1)/n)**2)**6
 weights/=weights.sum()
 def avg(x):return np.lib.stride_tricks.sliding_window_view(x,2*n+1,axis=0)@weights
 left=(10-h)*(X[8:-8,0]-c)/(10*h*h)
 right=(10+h)*(X[8:-8,2]-c)/(10*h*h)
 D,Y,L,R=map(avg,[U,4*U+16*inv(a),16*inv(left),16*inv(right)])
 coef,_,rank,_=np.linalg.lstsq(D,np.column_stack((Y,L,R)),rcond=3e-6)
 cy,cl,cr=np.hsplit(coef,3)
 y,l,r=Y-D@cy,L-D@cl,R-D@cr
 def slopes(y,l,r):
  z=np.stack([l,r],axis=2).transpose(1,0,2)
  return (np.linalg.pinv(z,rcond=1e-9)@y.T[:,:,None])[:,:,0]
 b=slopes(y,l,r)
 g=cy-cl*b[:,0]-cr*b[:,1]
 g=(g+g.T)*.5
 np.fill_diagonal(g,-np.inf)
 order=np.argsort(g,axis=0)[::-1]
 g=np.zeros_like(g)
 for j in range(125):
  ids=order[:8,j]
  v=np.column_stack([D[:,ids],L[:,j],R[:,j]])
  g[ids,j]=np.linalg.lstsq(v,Y[:,j],rcond=3e-6)[0][:-2]
 g=.5*(g+g.T)
 np.fill_diagonal(g,-np.inf)
 order=np.argsort(g,axis=0)[::-1]
 s=np.take_along_axis(g,order,axis=0)
 gap=float(np.min(s[3]-s[4]))
 edges=np.zeros_like(g,dtype=bool)
 np.put_along_axis(edges,order[:4],True,axis=0)
 local=slopes(avg(a-apply(U@edges-4*U)/16),avg(left),avg(right))
 return edges,local,gap,bool(gap>=.1 and np.array_equal(edges,edges.T) and local.min()>0),int(rank)
def assignments(seed,h):
 import subprocess,tempfile
 code="""#include <random>
#include <algorithm>
#include <cstdio>
#include <cstdlib>
int main(int argc,char**argv){
 int a[125];for(int i=0;i<125;i++)a[i]=i%5;
 std::mt19937_64 rng(1762000+atoi(argv[1]));
 std::shuffle(a,a+125,rng);
 for(int k:a)printf("%d ",k);
}"""
 with tempfile.TemporaryDirectory(dir='.') as tmp:
  exe=tmp+'/table'
  subprocess.run(['g++','-std=c++17','-x','c++','-','-o',exe],input=code.encode(),check=True)
  table=np.fromstring(subprocess.check_output([exe,str(seed)]),sep=' ',dtype=int)
 assert (np.bincount(table)==25).all()
 j=np.arange(125);x=y=z=r=0
 visits=np.zeros((5,5,5),int);ring=np.zeros(125,int)
 sides=[]
 for k in range(round(10/h)+1):
  if k>=round(10/h)-1:
   g=25*((y+j//25)%5)+5*((x+j//5)%5)+(z+j%5+x*(j//25))%5
   sides.append(np.stack([j,g,(j+r)%125,(j+k)%125,j]))
  step=bin(int(visits[x,y,z])).count('1')%2
  visits[x,y,z]+=1
  if step:x,z=(x+1)%5,(z+y)%5
  else:y=(y+1)%5
  inc=2-bin(int(ring[r])).count('1')%2
  ring[r]+=1;r=(r+inc)%125
 c=np.array([.45,.65,.9,1.1,1.45])
 b=c[table[np.stack(sides,axis=2)]]**2*np.mean(.2375/c**2)
 b[0]=.2375
 return b
def trial(name,stride):
 a=np.memmap(Path(name).with_suffix('.raw'),dtype='<f8',mode='r',shape=(9601,5,388))
 h=float(name.split('_')[1]);seed=int(Path(name).stem.split('_')[-1])
 rows=json.loads(Path(name).read_text())['rows']
 rng=np.random.default_rng(seed+176100)
 perm=rng.permutation(125)
 j=perm[:,None];i=np.array([round(10/h)-1,round(10/h)])
 out=[]
 refdata=assignments(seed,h)
 for arm,row in enumerate(rows):
  ref=refdata[arm,perm]
  x=a[::stride,arm,13:].reshape(-1,3,125)[:,:,perm]
  for noise in [0.,1e-6]:
   g,b,gap,ok,rank=infer(x+rng.uniform(-noise,noise,x.shape),h,stride*.125)
   exact=bool(np.array_equal(g,truth[np.ix_(perm,perm)]))
   err=float(abs(np.sqrt(np.maximum(b,0)/ref)-1).max())
   physical=row['core'] and row['far'] and row['retention']>=.5 and row['energy']<=1e-5
   out.append(dict(dt=.125*stride,arm=arm,noise=noise,exact=exact,accepted=ok,gap=gap,rank=rank,error=err,physical=physical,joint=ok and exact and err<.01 and physical))
 return out
def sample(name):
 a=np.memmap(Path(name).with_suffix('.raw'),dtype='<f8',mode='r',shape=(9601,5,388))
 return hashlib.sha256(a).hexdigest(),sum([trial(name,k) for k in (4,2,1)],[])
print(json.dumps({n:sample(n) for n in names},allow_nan=False))
