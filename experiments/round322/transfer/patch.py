from calc import *
def patch(tag,d,R=40):
 L=2*R
 k,w=weights(R,L,d,1,32)
 lam,P=eig(tag,k,k,L,d)
 P*=w[:,None,None,None,None]*w[None,:,None,None,None]
 K=K0/d**2;H=1+K0-K
 f=lambda i:4*np.sin(np.pi*i/(L*d))**2
 E=H*f(k)
 base=K*lam+(E[:,None]+E)[...,None,None,None]
 add=K*f(k/5)+H*f(k)
 B=(base[...,None]+add).ravel()
 p=(P[...,None]*w).ravel()
 index=np.broadcast_to(np.arange(5)[None,None,None,:,None],P.shape)
 index=np.broadcast_to(index[...,None],P.shape+(len(w),)).ravel()
 good=abs(p)>1.e-17
 B=B[good];p=p[good];index=index[good]
 x=a-.04*B;y=b-.04*B
 q=x-1;q2=y*q-1;q3=y*q2-q;q4=x*q3-q2
 th=np.arccos(np.minimum((q4+q3)/2,1))
 D=(q4-q3)*.5/np.where(th==0,1,np.sin(th))
 g=np.array([np.cos(2*np.pi*j*np.arange(5)/5) for j in range(5)])
 yout=np.empty((257,5))
 step=5*d//8
 stride=4//math.gcd(step,4)
 inc=2*np.cos(th*(stride*step//4))
 for offset in range(stride):
  def initial(j):
   n=j*step;T=th*(n//4)
   s=np.cos(T);z=D*np.sin(T)
   now=s+z;prev=s-z
   for m in range(n%4):now,prev=(x if m==0 else y)*now-prev,now
   return p*now
  v=initial(offset);u=initial(offset+stride)
  for j in range(offset,257,stride):
   yout[j]=g@np.bincount(index,weights=v,minlength=5)
   v,u=u,inc*u-v
 return yout
if __name__=='__main__':
 raw=json.loads(Path('independent.json').read_text())['raw']
 ans=[]
 for d in (8,16,32,64,128):
  q=np.array([patch(tag,d) for tag in tags])
  if d in (16,64):
   maxerr=max(abs(q[i,t*8,0]-raw[f'40/{d}'][tag][str(t)][2]) for t in times for i,tag in enumerate(tags))
   print('patch',d,maxerr,flush=True)
   assert maxerr<1.e-9
  neutral=q.sum(axis=2)
  assert np.max(abs(neutral-neutral[0]))<1.e-9
  assert np.max(abs(q[tags.index('00000'),:,1:]))<1.e-9
  ans.append(q)
 np.array(ans).astype('<f8').tofile('sectors.bin')
