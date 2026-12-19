from analyze import *
from carrier import *
g=np.cos(2*np.pi*k/5);g/=np.linalg.norm(g)
e,u=np.linalg.eigh(H[2]);z=u[:,0]*np.sign(u[0,0]);O=np.sqrt(e[0])
assert np.max(abs(H[0]@g-e[0]*g))<1e-12
assert np.max(abs(z[1:]/z[0]-np.cos(2*np.pi/5)))<1e-12
def theory(local):
 d0=(-(0 if local else v*v)-Y0)@g
 d2=(-(0 if local else v*v/2)-Y2)@z
 pq=2*m/O*(Y2@z)
 return d0*g/((d2-pq)*z),(d2+pq)/(d2-pq)
for local in [False,True]:print('local',local,*theory(local))
simple=2*m*(O-2*m)*(g@(v*v))*g/(O*(O+m)*(z@(v*v))*z)
assert np.max(abs(simple-theory(False)[0])) <1e-12 and np.max(abs(simple*((O+m)/m)-theory(True)[0])) <1e-12
assert abs(theory(False)[1]-(O-m)*(2*m-O)/((O+m)*(O+2*m)))<1e-12 and abs(theory(True)[1]-(O-2*m)/(O+2*m))<1e-12
def fit(name):
 cfg=json.loads(Path(name+'.json').read_text())
 N,R,dt,T,samp,bc,lin,amp,seed,damp,width=cfg['args']
 file=Path(name+'.bin')
 if not file.exists():return
 x=np.fromfile(file).reshape(-1,2,10,5)
 tau=np.arange(len(x))*dt
 data=np.fft.fft(x[:,1],axis=-1)[...,:3]/5
 m,A,B=np.fromfile(f'profile{R}.bin',count=3)
 for title,lo,hi in [('early',1,4),('settled',7,10),('late',50,100)]:
  if T<hi*B:continue
  v=data[(tau>=lo*B)&(tau<=hi*B)]
  h=np.hanning(len(v));h/=np.sqrt(len(v)*np.sum(h*h))
  p=np.fft.fft(v*h[:,None,None],axis=0)
  w=-2*np.pi*np.fft.fftfreq(len(v),dt)
  mask=(w>=.345)&(w<=.46)
  mask2=(-w>=.345)&(-w<=.46)
  for i in range(10):
   a=p[mask,i,0];b=p[mask,i,2]
   t=b.conj()@a/(b.conj()@b);corr=t*b
   pred=theory(name.startswith('local'))[0][((i+1)*R)%5 if 1<=i<=3 else 0]
   yield dict(name=name,window=title,position=i,R=R,b0=np.linalg.norm(a),b2=np.linalg.norm(b),freq=w[mask][abs(b).argmax()],negative=np.linalg.norm(p[mask2,i,2])/np.linalg.norm(b),real=t.real,imag=t.imag,gain=abs(t),resid=np.linalg.norm(a-corr)/np.linalg.norm(a),pred=pred if not name.startswith('d') else np.nan)
names0=[n for n in names() if n.startswith(('long','dressed','dbare','local','bare','orig','empty28','weak'))]
rows=[r for n in names0 for r in fit(n)]
if rows:write(rows,'fold.csv')
for r in rows:
 if r['position']==0 and r['window']=='early':
  print(r['name'],*['%.7g'%r[k]for k in ('b0','b2','freq','negative','real','imag','gain','resid','pred')])
