from choose import *
import numpy as np
K0=.20890894205034952
alpha=1.0000092692679048
a=1.968+.008*math.log(84.79318771573914)
b=1.968+.008*math.log(35.209983648649875)
def eig(tag,kx,ky,L,d):
 # kx>=0 by conjugating the five-site matrix. Inverting ky changes r to -r.
 # q_y includes both carrier and envelope frequency.
 sx=2*np.pi*kx/(L*d)
 sy=2*np.pi*ky/(L*d)
 diag=np.zeros((len(kx),len(ky),5,5,5))
 phase=2*np.pi*np.arange(5)/5
 diag+=4-2*np.cos(sy[:,None,None,None]/5+phase[:,None,None]+phase[:,None]*np.array(list(map(int,tag))))
 mat=np.zeros(diag.shape+(5,),complex)
 for j in range(5):
  mat[...,j,j]=diag[...,j]
  mat[...,j,(j+1)%5]=-1 if j<4 else -np.exp(1j*sx)[:,None,None,None]
  mat[...,(j+1)%5,j]=mat[...,j,(j+1)%5].conj()
 lam,U=np.linalg.eigh(mat)
 return np.maximum(lam,0),abs(U[...,0,:])**2/25
def weights(R,L,d,step,cut):
 if L==2*R:
  k=np.arange(7)
  v=np.array([math.comb(12,6+i)/4096 for i in k])
 elif L==4*R:
  n=int(L*d*step);i=np.minimum(np.arange(n),n-np.arange(n))
  q=np.cos(np.pi*np.minimum(i/(R*d*step),1)/2)**12
  v=np.fft.rfft(q).real/n
  tail=2*sum(abs(v[cut+1:]))
  k=np.arange(cut+1);v=v[:cut+1]
  assert tail<3e-7,tail
 else:raise ValueError
 v[1:]*=2
 return k,v
def spectrum(tag,R,d,pad=False,cut=32):
 L=R*(4 if pad else 2)
 h=d or 16
 k,w=weights(R,L,h,1,cut)
 l,u=weights(R,L,h,5,cut)
 lam,P=eig(tag,k,k,L,d if d else float('inf'))
 P*=w[:,None,None,None,None]*w[None,:,None,None,None]
 if d:
  K=K0/d**2;H=1+K0-K
  f=lambda i:4*np.sin(np.pi*i/(L*d))**2
  E=H*f(k)
  base=K*lam+(E[:,None]+E)[...,None,None,None]
  add=K*f(l/5)+H*f(l)
 else:
  E=(1+K0)*(2*np.pi*k/L)**2
  base=alpha*(K0*lam+(E[:,None]+E)[...,None,None,None])
  add=alpha*(1+K0)*(2*np.pi*l/L)**2
 B=(base.reshape(-1,1)+add).ravel()
 p=(P.reshape(-1,1)*u).ravel()
 valid=abs(p)>1.e-17
 assert abs(sum(p[valid])-1)<3.e-6
 return B[valid],p[valid]
def calc(tag,R,d,pad=False,cut=32,tt=times):
 B,p=spectrum(tag,R,d,pad,cut)
 if not d:return {str(t):float(np.dot(np.cos(t*np.sqrt(B)),p)) for t in tt}
 x=a-.04*B;y=b-.04*B
 q=x-1;q2=y*q-1;q3=y*q2-q;q4=x*q3-q2
 tr=(q4+q3)*.5
 assert tr.min()>-1 and tr.max()<1+1.e-13
 th=np.arccos(np.minimum(tr,1))
 F=(q4-q3)*.5/np.where(th==0,1,np.sin(th))
 ans={}
 for t in tt:
  T=(5*d*t//4)*th
  c=np.cos(T);z=F*np.sin(T)
  q=c+z;prev=c-z
  next=x*q-prev
  ans[str(t)]=[float(np.dot(p,v)) for v in (x*prev-q,prev,q,next,y*next-q)]
 return ans
if __name__=='__main__':
 out={tag:calc(tag,40,0) for tag in tags}
 p=choose(out)
 print(p)
 Path('patch.json').write_text(json.dumps(dict(plans=p,values=out),indent=1))
