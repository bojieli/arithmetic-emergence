from score import *
from scipy.fft import fft,fftfreq
def signals(j,W,kind,K):
 data=np.load(path(j,4,W,kind));q=data['q'];u,p=data['z'][:,K-1];n=len(u);h=2.**-j
 k=2*np.pi*fftfreq(n,h);m=mass(K)
 w=np.sqrt(m*m+4*B*np.sin(k*h/2)**2/h**2)
 a=fft(np.fft.ifftshift(u))/n;b=fft(np.fft.ifftshift(p))/n
 f=.5*(a+1j*b/w);r=a-f
 weight=(abs(f)**2+abs(r)**2)*w*w
 e=weight.sum()
 assert abs(e*n*h/q[512,2]-(q[512,7] if K==1 else 1-q[512,7]))<1e-10
 mu=k@weight/e;sd=np.sqrt((k-mu)**2@weight/e)
 group=B*np.sin(k*h)/(h*w)
 v=(group@(w*w*(abs(f)**2-abs(r)**2)))/e
 assert abs(v-q[512,7+K])<1e-10
 stats=dict(k=K,W=W,kind=kind,h=h,mu=mu,sd=sd,scaled=sd/m,speed=v/c,backward=(abs(r)**2@w**2)/e)
 good=(np.abs(f)+np.abs(r))>1e-12*max(np.abs(f)+np.abs(r))
 k=k[good];w=w[good];f=f[good];r=r[good]
 ix=slice(512,None) if kind else slice(None)
 T=t[ix,None]-128;phasearg=q[ix,1,None]*k
 A=np.exp(1j*(phasearg-T*w))@f
 B0=np.exp(1j*(phasearg+T*w))@r
 Z=field(q,K)[ix];full=A+B0
 stats['reconstruction']=max(abs(full-Z))
 stats['angle_error']=max(abs(np.angle(full/Z)))
 stats['backward_amplitude']=max(abs(B0/A))
 if kind:
  base=phase(field(q,K));P=base.copy();P[512:]=base[512]-np.unwrap(np.angle(A/Z[0]))
  H=base.copy();H[512:]=base[512]-np.unwrap(np.angle(full/Z[0]))
  C=base.copy();C[512:]=base[512]+m*(t[512:]-128)*np.sqrt(1-(q[512,4]/c)**2)
  return stats,base,P,H,C
 return stats,phase(field(q,K)),phase(A),phase(full),t*m
def compute():
 observations=[];controls=[]
 for W in [6,8,12,16,24,36,48]:
  for j in ([3,4] if W==12 else [3]):
   ref=[signals(j,W,0,k) for k in (1,2)]
   observations+=[z[0] for z in ref]
   for kind in [1,2]:
    mov=[signals(j,W,kind,k) for k in (1,2)]
    observations+=[z[0] for z in mov]
    r,q=observed(j,4,W,kind)
    for end in [208,360]:
     for name,x,y in [('original',1,1),('spectral',3,3),('forward',2,2),('forward_moving',1,2),('forward_rest',2,1),('mono',1,4),('mono_both',4,4)]:
      z=measure(r,q,end,p=[(u[x],v[y]) for u,v in zip(ref,mov)])
      controls.append(dict(h=2.**-j,W=W,kind=kind,end=end,test=name,**{k:z[k] for k in ['first','second','gap','bad','age','a1','a2']}))
 save('spectra',observations);save('controls',controls)
if __name__=='__main__':compute()
