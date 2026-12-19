from choose import *
from array import array
import sys
threshold=json.loads(Path('design.json').read_text())['threshold']
mat=json.loads(Path('matrices.json').read_text())
A=mat['A'];B=mat['B']
H=[[x-y for x,y in zip(a,b)] for a,b in zip(A,B)]
def load(name,length):
 a=array('d');a.frombytes(Path(name+'.bin').read_bytes())
 if sys.byteorder!='little':a.byteswap()
 assert len(a)==length and all(math.isfinite(v) for v in a)
 return a
res=(8,16,32,64,128)
L=5*257
data=load('micro',len(tags)*5*3*L)
patch=load('sectors',len(tags)*5*L)
if hasattr(math,'sumprod'):dot=math.sumprod
else:dot=lambda a,b:math.fsum(x*y for x,y in zip(a,b))
def get(tag,d,launch):
 if launch=='patch':
  k=L*(res.index(d)*len(tags)+tags.index(tag))
  return patch[k:k+L]
 k=L*(3*(5*tags.index(tag)+res.index(d))+['linear','plus','minus'].index(launch))
 return data[k:k+L]
def check():
 err=[]
 for line in Path('independent.dat').read_text().splitlines():
  tag,d,A,n,t,k,x=line.split();t=int(t);d=int(d)
  if d in res and t<=32 and k=='0':
   launch='linear' if n=='0' else ('plus' if float(A)>0 else 'minus')
   err.append(abs(float(x)-get(tag,d,launch)[t*40]))
 print('shared',len(err),max(err));assert max(err)<1.e-10
def station(h,b):
 y=h[:4];u=b[0][:4];v=b[1][:4]
 # SVD threshold agrees away from numerical rank limits. Check rank exactly in two dimensions.
 M=dot(u,u);N=dot(v,v);P=dot(u,v)
 det=M*N-P*P
 l=.5*(M+N+math.hypot(M-N,2*P))
 if not l or det/l<1.e-20:return None
 beta1=(dot(u,y)*N-dot(v,y)*P)/det
 beta2=(dot(v,y)*M-dot(u,y)*P)/det
 return max(abs(h[i]-beta1*b[0][i]-beta2*b[1][i]) for i in range(4,8))
def classify(tag,d,launch,correct):
 rec=get(tag,d,launch)
 marker=max(range(5),key=lambda i:abs(rec[i]))
 assert marker==0 and abs(rec[0]-1)<1.e-9
 step=5*d//8
 eta=.968+.008*math.log(84.79318771573914)
 e=[eta if correct and (t*step)%4 in (1,2) else 1 for t in range(257)]
 z=[[a/b for a,b in zip(rec[j::5],e)] for j in range(5)]
 X=[[dot(row,y) for row in H] for y in z]
 Y=[[dot(row,y) for row in B] for y in z]
 out=[]
 for j in range(5):
  b=[[.5*(x+y) for x,y in zip(Y[(j-r)%5],Y[(j+r)%5])] for r in (1,2)]
  val=station(X[j],b)
  alt=station(X[j],[[q*g for q in y] for y,g in zip(b,[.17,3.1])])
  assert (val is None)==(alt is None)
  if val is not None:assert abs(val-alt)<1.e-7
  out.append(val)
 return out
def assess(d,launch,correct):
 labels={tag:classify(tag,d,launch,correct) for tag in tags}
 aff=r['ref']
 accept=lambda z:z is not None and z<=threshold
 negative=[tag for tag in tags if tag!=aff]
 fp=lambda center:sum(r['classes'][tag] for tag in negative if accept(labels[tag][center]))
 miss=lambda center:sum(r['classes'][tag] for tag in tags if labels[tag][center] is None)
 scan=sum(r['classes'][tag] for tag in negative if any(map(accept,labels[tag])))
 print(d,launch,correct,'target',*[round(q,6) if q is not None else None for q in labels[aff][:3]],'fp',*[fp(i) for i in range(3)],'scan',scan,'unresolved',*[miss(i) for i in range(3)])
 return dict(rows=labels,fp=[fp(i) for i in range(5)],scan=scan,missing=[miss(i) for i in range(5)])
if __name__=='__main__':
 check()
 out={f'{d}/{launch}/{correct}':assess(d,launch,correct) for d in res for launch in ['linear','plus','minus','patch'] for correct in ([True,False] if d<32 else [True])}
 Path('summary.json').write_text(json.dumps(out))
