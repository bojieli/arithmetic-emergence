from pathlib import Path
exec(Path('analyze.py').read_text().split("if __name__==")[0])
def sample(name):
 a=np.memmap(Path(name).with_suffix('.raw'),dtype='<f8',mode='r',shape=(38401,5,388))
 data=json.loads(Path(name).read_text())
 out=[]
 for i,row in enumerate(data['rows'][::2]):
  u=a[:,i]
  q=u[:,5:9:2]+1j*u[:,6:9:2]
  v=u[:,9:13:2]+1j*u[:,10:13:2]
  z=q-1j*v/mass
  p=phase(z[8:-8])
  exact=(p[4800:]-p[2400:-2400])/1200
  core=series(q)[0]
  sensor=series((u[:,13:].reshape(-1,3,125)[:,1]-1)@proj)[0]
  for end in (9600,14400,19200):
   n=2*end+1-4816
   result=dict(h=row['h'],dt=row['dt'],lam=row['lam'],seed=row['seed'],end=end,retention=float(u[:2*end+1,2].min()/u[0,1]),charge=float(abs(u[:2*end+1,4]/u[0,4]-1).max()),readable=row['core'],energy=row['energy'])
   for k,x in [('core',core[:n]),('sensor',sensor[:n]),('exact',exact[:n]),('pooled',np.vstack([core[:n],sensor[:n]]))]:
    r=x[:,0]/x[:,1]
    b=1e6*(1-np.sqrt(r.min()/r.max()))
    sol=optimize(x)
    result[k]=sol['upper']*1e6;result[k+'Bound']=b
    assert sol['upper']*1e6>=b-.001
    if k=='pooled':assert abs(sol['upper']-data['limits'][i]['upper'+str(end)])<1e-9
   out.append(result)
 return hashlib.sha256(a).hexdigest(),out
print(json.dumps({n:sample(n) for n in names},allow_nan=False))
