from pathlib import Path
import numpy as np, sys,os
m=np.sqrt((2-2*np.cos(2*np.pi/5))/8)
def reduce(line):
 gpu,tag,T,h,dt,v,b,linear,pad=line.split()
 T=int(T);h=float(h);dt=float(dt);v=float(v);b=int(b)
 dest=Path('compact')/(tag+'.npz')
 src=Path(tag+'.bin')
 if dest.exists() or not src.exists():return
 a=np.memmap(src,dtype=float,mode='r')
 assert np.isfinite(a).all()
 i0=1+round(160/h);L=round(360/h);half=round(240/h)
 n=T//100+1
 E=a[1:1+i0*n*(2*L+1)].reshape(n,i0,-1)
 s=a[1+E.size:].reshape(T+1,2*half+1,-1)
 tt=np.arange(T+1)
 dis=v*tt/h
 centers=np.floor(dis+.5);shift=dis-centers
 k=0 if tag=="k1" else 5
 u=s[:,:,k]+1j*s[:,:,k+1]
 jj=abs(u).argmax(1)
 ii=np.arange(len(u))
 def peak():
  x=np.clip(jj,1,len(u[0])-2)
  w=abs(u[ii[:,None],x[:,None]+np.arange(-1,2)])**2
  return x-half+np.clip(.5*(w[:,0]-w[:,2])/np.minimum(w[:,0]+w[:,2]-2*w[:,1],-1e-300),-.5,.5)
 def interp(q):
  x=half+q
  j=np.clip(np.floor(x).astype(int),3,2*half-4)
  ans=np.zeros((len(q),s.shape[2]))
  for k in range(-3,5):
   w=np.prod([(x-j-l)/(k-l) for l in range(-3,5) if l!=k],axis=0)
   ans+=s[ii,j+k,:]*w[:,None]
  return ans
 q=peak();base=interp(shift)
 edge=(jj<=4)|(jj>=2*half-4)
 r=h*np.arange(i0)[:,None]
 z=h*np.arange(-L,L+1)[None,:]
 def weight(R):
  return np.pi*h*np.maximum(0,np.minimum((r+.5*h)**2,R*R-z*z)-np.maximum(r-.5*h,0)**2)
 weights=[weight(R) for R in (50,100,150)]
 k=round(200/h);d=np.arange(-k,k+1)
 e=np.empty((n,3))
 qmax=np.empty(n);emax=np.empty(n)
 for i,f in enumerate(E):
  e[i]=[np.sum(w*f) for w in weights]
  F=np.fft.rfft(f,axis=-1)
  if i==0:H=np.fft.rfft(np.roll(weights[1],-L,axis=1),axis=1)
  c=np.fft.irfft(np.sum(F*H.conj(),axis=0),n=f.shape[1])
  assert abs(c[L]-e[i,1])<1e-8
  j=d[np.argmax(c[L+d])]
  emax[i]=c[L+j];qmax[i]=j*h
 assert np.isfinite(base).all() and E.min()>=0 and e.min()>0 and a[0]>0
 np.savez_compressed(str(dest)+'.tmp',params=np.array([T,h,dt,v,b]),nominal=base[:,:5],observed=interp(q)[:,:5],peak=(centers+q)*h,edge=edge,energies=e,top=emax,zmax=qmax+centers[::100]*h,total=float(a[0]))
 if s.shape[2]==10:
  np.savez_compressed(str(dest).replace(".npz","-modes.npz"),nominal=base,observed=interp(q))
 else:assert s.shape[2]==5
 os.replace(str(dest)+'.tmp.npz',dest)
 print('reduced',tag,flush=True)
if __name__=='__main__':
 Path('compact').mkdir(exist_ok=True)
 for p in sys.argv[1:]:
  for line in Path(p).read_text().splitlines():reduce(line)
