from analyze import *
from carrier import *
from scipy.linalg import eigh_tridiagonal
from radial import solve
r,u,W,b,rms,res=solve(1.,1.,.01,64)
g=np.cos(2*np.pi*k/5);g/=np.linalg.norm(g)
e,C=np.linalg.eigh(H[2]);z=C[:,0]*np.sign(C[0,0]);O=np.sqrt(e[0])
def coefficients(local):
 d0=(-(0 if local else v*v)-Y0)@g
 d2=(-(0 if local else v*v/2)-Y2)@z
 pq=2*m/O*(Y2@z)
 return [(d0*g/2,d0*g/2),((d2-pq)*z/2,(d2+pq)*z/2)]
def operator(well,dx,L,cut):
 t=np.arange(1,round(L/dx))*dx
 Wt=np.interp(t,r,W)
 Wt[t>=r[-1]]=1/t[t>=r[-1]]
 V=-well*2*(O/m)**2*Wt
 a=1/dx**2
 lam,f=eigh_tridiagonal(2*a+V,np.full(len(t)-1,-a),select='v',select_range=(-2.,cut),tol=1e-13)
 y=np.interp(t,r,u/r,right=0.)**2/(u[0]/r[0])**2
 amp=f.T@(t*y)
 rows=[(4*f[0]-.5*f[1])/(3*dx)]
 for j in [2,3,4]:
  x=j*4.63519;h=x/dx;i=int(h)-1
  rows.append(((1-h+i+1)*f[i]+(h-i-1)*f[i+1])/x)
 arr=np.array(rows)*amp[None,:]
 print('radial',well,dx,L,cut,len(lam),lam[:4],arr.sum(axis=1),arr[0,:4],-lam[0]*m/O/b)
 return lam,arr
def match(name,op,label):
 cfg=json.loads(Path(name+'.json').read_text())
 N,R,dt,T,samp,bc,lin,amp,seed,damp,width=cfg['args']
 file=Path(name+'.bin')
 if not file.exists():return
 D=np.fromfile(f'profile{R}.bin')
 B=D[2];ell=R/4.63519
 eta2=5/(2*m)*D[9]**2
 u=np.fromfile(file).reshape(-1,2,10,5)
 tau=np.arange(len(u))*dt
 mask=(tau>=B)&(tau<=4*B);t=tau[mask]
 data=np.fft.fft(u[mask,1],axis=-1)/5
 Oh=2*np.arcsin(dt*O/2)/dt;d=1/np.sqrt(1-(dt*O/2)**2)
 lam,weights=op
 M=np.exp(-1j*np.outer(t*d/(2*O*ell**2),lam))@weights.T
 M*=np.exp(-1j*Oh*t[:,None])
 h=np.hanning(len(t));h/=np.sqrt(len(t)*np.sum(h*h))
 w=-2*np.pi*np.fft.fftfreq(len(t),dt);k=(w>=.345)&(w<=.46)
 coeffs=coefficients(name.startswith('local'))
 for j in (0,2):
  A,C=coeffs[j//2]
  for i in range(10):
   ix=((i+1)*R)%5 if 1<=i<=3 else 0
   col=(i-1)%3+1 if i else 0
   pred=1j*eta2*O*(-A[ix]*M[:,col]+C[ix]*M[:,col].conj())
   a=np.fft.fft(h*data[:,i,j])[k]
   b=np.fft.fft(h*pred)[k]
   fv=w[k][abs(a).argmax()];fp=w[k][abs(b).argmax()]
   c=b.conj()@a/(np.linalg.norm(a)*np.linalg.norm(b))
   yield dict(name=name,model=label,position=i,channel=j,R=R,obs=np.linalg.norm(a),pred=np.linalg.norm(b),ratio=np.linalg.norm(b)/np.linalg.norm(a),phase=np.angle(c),overlap=abs(c),error=np.linalg.norm(a-b)/np.linalg.norm(a),peak=fv,peakpred=fp,ground=Oh+lam[0]*d/(2*O*ell**2),step=2*np.pi/(dt*len(t)))
def main():
 ops={'well':operator(1,.06,210,6),'fine':operator(1,.03,270,10),'free':operator(0,.06,210,6)}
 ops['fixed']=(np.array([0.]),ops['well'][1].sum(axis=1)[:,None])
 cases=[n for n in names() if n in ('long16','long20','orig28','weak40','longfine16','longdouble16','longwide16','longsoft16') or n.startswith('local')]
 rows=[q for n in cases for label,op in ops.items() for q in match(n,op,label)]
 write(rows,'satellite.csv')
 for q in rows:
  if q['position']==0 and q['model']=='well':
   models=[next(z for z in rows if z['name']==q['name'] and z['channel']==q['channel'] and z['model']==k and z['position']==0) for k in ['fine','free','fixed']]
   print(q['name'],q['channel'],*['%.6g'%q[k]for k in ('obs','ratio','phase','overlap','peak','ground','error')],*['%.5g'%z['error'] for z in models])
if __name__=='__main__':main()
