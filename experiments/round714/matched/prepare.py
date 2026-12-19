from pathlib import Path
# Preserve R707's fixed-Q prescription. Move both origin operators from
# half-site regularity to odd extension across a zero node at r=0.
s=Path('../../round707/bracket/discrete.py').read_text().rsplit("if __name__",1)[0]
exec(s)
import inspect
lsrc=inspect.getsource(mix.lap).replace("T[0,0]+=1/h**2","")
s=Path('../../round641/native/pencil.py').read_text()
s=s[:s.index("exec('def setup'+s)")]
s=s.replace("data=np.load(sorted(glob.glob('../../round494/moving/rawm*.npz'))[family])","data=np.load(f'../../round677/crossover/core_{targets[family][0]}_1_500.npz')")
exec(s)
s=s.replace('T[0,0]+=1/h**2;','').replace('np.arange(h/2,R,h)','np.arange(h,R+h/2,h)')
exec('def setup'+s)
exec(lsrc,mix.__dict__)
lap=mix.lap
def make(key):
 global family
 family=key
 dt=.05
 U,w,_,_,_,_,r=setup(dt,h=1,R=500)
 n=1401;xx=np.arange(n)
 data=Path('../../round707/bracket/'+key+'.bin').read_bytes()
 x=np.frombuffer(data[2540:],float).copy().reshape(4,25,5,n)
 old=x.copy()
 X=U/r[:,None,None];X[:,0]+=1
 core=mix.unpack(X)
 x[:2]=0
 for j in range(5):
  y=core[j][:,lookup]
  if j==0:
   u=U[:,0][:,lookup]
   x[0,:,:,1:501]=u.T[:,None,:]
   x[0,:,:,501:]=u[-1].mean()
   continue
  v=y.T[:,None,:]*np.exp(4j*np.pi*j*np.arange(5)/5)[None,:,None]*r
  v*=np.cos(.5*np.pi*np.clip((r-300)/80,0,1))**2
  x[0,:,:,1:501]+=2*v.real
  x[1,:,:,1:501]+=2*np.sin(j*w*dt)/dt*v.imag
 print(key,'w',w,'delta',np.linalg.norm((x-old).reshape(4,-1),axis=1),'neutral spread',np.ptp(u[-1]))
 assert abs(w-targets[key][0]-7.15e-6)<1e-7
 assert np.array_equal(old[2:],x[2:])
 Path(key+'.bin').write_bytes(data[:2540]+x.tobytes())
if __name__=='__main__':
 for key in 'dbc':make(key)
