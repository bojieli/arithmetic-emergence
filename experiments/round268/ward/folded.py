from trial import *
central=(0.,0.,0.)
transverse=(2*pi/5,-4*pi/5,0.)
fold=(2*pi/5,-4*pi/5,2*pi/5)
def split(v,n,charged,recenter):
 peak=dict(fixed=0,boost=0,off=0)
 p0=[.51,.13,-.32];q0=[.18,-.37,.62]
 h=.2/n
 pos=[x-(h*h*core.K/(1+core.K)*sin(x)if (not charged or i==2)and recenter else 0.)for i,x in enumerate(v)]
 for r in range(1,5)if charged else [0]:
  for b in range(5 if r else 1):
   m=mass(r,b,v)
   for s,t in itertools.product([1,-1],repeat=2):
    p=block(s*sqrt(m+c2*dot(p0,p0)),p0)
    q=block(t*sqrt(m+c2*dot(q0,q0)),q0)
    target=kg(p,q,m)
    T,_=compare(r,b,n,pos,p,q);U,_=compare(r,b,n,pos,lv(p),lv(q))
    peak['fixed']=max(peak['fixed'],diff(T[1],target))
    peak['boost']=max(peak['boost'],diff(lt(T[1]),U[1]))
   p=block(.75,p0);q=block(-.64,q0)
   T,_=compare(r,b,n,pos,p,q,False)
   rem=sum(m-x[0]**2+dot(x[1:],x[1:])for x in (p,q))/4
   D=mat(lambda i,j:0 if i!=j else (-rem if i==0 else rem))
   peak['off']=max(peak['off'],diff(T[1],add(kg(p,q,m),D)))
 return dict(n=n,**peak)
def symcheck():
 # Test whether the path average already has permutation symmetry under swapping X and Y.
 a=[.62,.35,-.43];b=[-.18,.55,.67]
 e=.5
 def tensor(a,b):return core.kernel(0,0,e,core.mode(0,0,e,a),core.mode(0,0,e,b,-1))[0]
 M=tensor(a,b);P=tensor([a[1],a[0],a[2]],[b[1],b[0],b[2]])
 return dict(flux1=M[0][1],permuted_flux2=P[0][2],error=abs(M[0][1]-P[0][2]))
if __name__=='__main__':
 out=[]
 for v,u in [(central,False),(transverse,False),(fold,False),(fold,True)]:
  for q in (True,False):
   out.append(dict(v=v,charged=q,recenter=u,peaks=[split(v,n,q,u)for n in [16,32,64,128,256,512]]))
 print(json.dumps(dict(symmetry=symcheck(),rows=out),indent=2))
