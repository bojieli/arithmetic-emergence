from run import *
from local import shift_cell
def center(F,z,h):
 a=np.einsum('zmk,k->zm',F.reshape(-1,25,5),np.exp(4j*np.pi*np.arange(5)/5)/5)
 P=(abs(a)**2).sum(1)
 x=0.
 for _ in range(6):
  w=np.clip((36-abs(z-x))/h+.5,0,1)*P
  x=(w*z).sum()/w.sum()
 j=len(z)//2;r=round(2/h)
 m=F.mean(1)
 slope=(8*(m[j+r]-m[j-r])-(m[j+2*r]-m[j-2*r]))/24
 return np.r_[x,slope,np.sqrt(np.sum(abs(a-a[::-1])**2)/4/P.sum())]
def test(n,tag):
 name,h,idx=cfg[n];ids,h,b,D=launch(n,support=100)
 z=(np.arange(len(D))-len(D)//2)*h
 _,A=profile(tag);A-=A.mean((1,2),keepdims=True)
 wt=shift_cell(A,z,0,D/h,h,2,c)*h
 b=np.load(f'{n}_{tag}_2.npz')['b']
 assert np.max(abs(wt-b))<1e-9
 wr=shift_cell(A,z,0,D/h,h,2,c,alpha=1)*h
 r=abs(z)
 q=r/(c*.02);lo=q.astype(int);u=q-lo
 t=np.clip((96-r)/16,0,1)
 F=A.reshape(2,125,-1)[0]
 F=((1-u)*F[:,lo]+u*F[:,lo+1]).T*(t**3*(10+t*(-15+6*t)))[:,None]
 G=np.zeros_like(F);G[1:-1]=(F[2:]-F[:-2])/(2*h)
 def subset(R):return abs(z)<=R
 for label,shift in [('global',0.),('R96',D[subset(96)].mean(0)),('pin',D[len(D)//2]),('weighted',wt),('alpha1',wr)]:
  v=center(F+(D-shift)*G,z,h)
  print(n,tag,label,*['%.10g'%x for x in v], 'shift RMS',np.sqrt(np.mean(shift**2)))
  if label=='global':
   code={'weak':'l','pure':'p','mixed':'m'}[tag]
   for f in Path(f'../../round{n}/{name}').glob(f'*_{code}200_*_720_2.txt'):
    raw=np.loadtxt(f,max_rows=2)[1,[3,9]]
    assert np.max(abs(v[:2]-raw))<2e-10,(n,f,v,raw)
if __name__=='__main__':
 for n in cfg:
  for tag in ['pure','mixed','weak']:test(n,tag)
