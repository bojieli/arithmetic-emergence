import numpy as np
from scipy import fft
import time,json,sys,math
tic=time.monotonic()
def packet(d,width=12,full=False,direct=False):
 n=d['ref'];N=d['N'];M=N//5;k=d['K']/n**2;W=1+d['K']-k
 rows=d['launch'];f=d['fp'];cell=d['cell'];Y=N if full else N//2+1
 j=np.arange(N);j=np.where(j>N//2,j-N,j)
 sig=width*5*n;R=math.ceil(3*sig)
 assert 2*R<N
 env=np.zeros((N,Y,N),np.complex128)
 sizes=np.arange(R+1)
 rest=j[:,None]**2+sizes[None,:]**2
 for x in range(R+1):
  r=np.sqrt(x*x+rest)/sig
  a=cell[x%5]*np.exp(-.5*r*r)*np.where(r<2.5,1.,np.where(r>3.,0.,.5+.5*np.cos(2*np.pi*(r-2.5))))
  b=fft.fft(a,axis=0,norm='ortho',workers=4) if full else fft.rfft(a,axis=0,norm='ortho',workers=4)
  env[x,:,:R+1]=b;env[x,:,-R:]=b[:,R:0:-1]
  if x:env[-x]=env[x]
 env=fft.fft(env.reshape(M,5,Y,N),axis=0,workers=8,norm='ortho',overwrite_x=True)
 q=np.array([x['q'] for x in rows])
 temporal=np.exp(1j*q[:,None]*j)
 yweight=np.ones(Y)
 if not full:yweight[1:-1]=2
 t=2*np.pi*np.arange(Y)/N
 a=2*np.pi*np.arange(N)/N
 lw=2*k*(1-np.cos(a))+2*W*(1-np.cos(5*a))
 stats=np.zeros((len(rows),7));err=0.;normerr=0.
 for i in range(M):
  if i%25==0:print(N,i,round(time.monotonic()-tic,2),file=sys.stderr,flush=True)
  L=np.zeros((Y,5,5),np.complex128)
  tx=2*np.pi*i/M
  for hop,strength in ((1,k),(5,W)):
   for z in range(5):
    L[:,z,z]+=strength*(4-2*np.cos(hop*(t+2*np.pi*z/5)))
    for e in (hop,-hop):L[:,z,(z+e)%5]-=strength*np.exp(1j*tx*((z+e)//5))
  values,U=np.linalg.eigh(L)
  for start in range(0,Y,64):
   s=slice(start,start+64)
   spec=(U[s].conj().transpose(0,2,1)@env[i,:,s,:].transpose(1,0,2))
   lam=values[s,:,None]+lw
   A,B,C,D=1.,0.,0.,1.
   for v in f:
    g=2+.04*(v-lam)
    A,B,C,D=g*A-C,g*B-D,A,B
   delta=(A+D)*.5
   theta=np.arccos(delta);r=(delta-A)/B;h=-np.sin(theta)/B
   assert np.isfinite(theta).all() and h.min()>0
   normerr=max(normerr,np.max(abs(r*r+h*h-1)),np.max(abs(B+C)))
   omega=theta/.8
   for m,row in enumerate(rows):
    re,im=row['r'],row['i']
    wt=abs(fft.fft(spec*temporal[m],axis=-1,norm='ortho',workers=4,overwrite_x=True))**2*yweight[s,None,None]
    ene=omega*(1-re*r)/(.2*h);dif=omega*im/.2
    if direct:
     ep=omega*((re-r)**2+(im+h)**2)/(.8*h);em=omega*((re-r)**2+(im-h)**2)/(.8*h)
     err=max(err,np.max(abs(ep+em-ene)),np.max(abs(ep-em-dif)))
    stats[m]+=np.array([wt.sum(),np.sum(wt*lam),np.sum(wt*ene),np.sum(wt*dif),np.sum(wt*lam**2),np.sum(wt*(lam>.5)),np.sum(wt*(lam>1.))])
 out=[]
 for a,v in zip(rows,stats):
  scale=.004*a['amp']**2/n
  mass,full,en,ed,second,tail1,tail2=v*scale
  instant=.5*(full+mass*(25*((1-a['r'])**2+a['i']**2)-f[0]))
  out.append(dict(instant=instant,E=en,plus=(en+ed)*.5,minus=(en-ed)*.5,full=full,mass=mass,second=second,above_half=tail1/mass,above_one=tail2/mass,mean_lambda=full/mass))
 return dict(outputs=out,normerr=normerr,formula=err)
if __name__=='__main__':
 data=json.load(sys.stdin);group=int(sys.argv[1])
 if group==-1:
  d=dict(data[0]);d['N']=80
  a=packet(d,2,False,True);b=packet(d,2,True,True)
  gap=max(abs(v/z[k]-1) for y,z in zip(a['outputs'],b['outputs']) for k,v in y.items())
  assert gap<1e-8 and max(a['formula'],b['formula'])<1e-9
  print(json.dumps(dict(test=gap,fold=a,full=b)))
 else:print(json.dumps(packet(data[group]),indent=2))
