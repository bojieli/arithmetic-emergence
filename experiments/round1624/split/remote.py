from pathlib import Path
exec(Path('analyze.py').read_text().split('def run(')[0])
def sample(name):
 a=np.memmap(Path(name).with_suffix('.raw'),dtype='<f8',mode='r',shape=(9601,5,388))
 rows=json.loads(Path(name).read_text())['rows']
 x=rows[0]
 q=(a[:,:4,138:263]-1)@proj
 z=q[8:-8]-1j*velocity(q)/mass
 z=np.concatenate([z,(z[:,1]+z[:,2]-z[:,0])[:,None]],axis=1)
 p=np.unwrap(np.angle(z),axis=0)
 cal=(p[2384]-p[0])/1192
 y=(p[2400:-32]-p[2400])/cal[0]
 assert np.diff(y,axis=0).min()>0 and abs(z/z[0]).min()>.05 and np.diff(p,axis=0).max()<np.pi
 pred=np.stack([models[j](y[:,:,j]) for j in (0,1)],axis=2)
 assert np.isfinite(pred).all() and np.diff(pred,axis=0).min()>0
 def delta(v):return (v[:,3]-v[:,1])-(v[:,2]-v[:,0])
 total=delta(pred)
 field=y[:,3]-y[:,4]
 angle=(y[:,4]-y[:,1])-(y[:,2]-y[:,0])
 inv=delta(pred-y)
 assert abs(total-field-angle-inv).max()<1e-9
 late=slice(4192,None)
 def rms(v):return float(np.sqrt(np.mean(v[late]**2)))
 norm=rms(total)
 result=dict(seed=x['seed'],h=x['h'],dt=x['dt'],cal=float(abs(cal/cal[0]-1).max()),rms=norm,peak=float(abs(total[late]).max()),noisy=rows[6].get('interaction'),early=float(abs(total[2792:2993]).max()),complexDefect=float(abs((z[2400:-32,3]-z[2400:-32,4])/z[2400:-32,0])[late].max()))
 for key,v in [('field',field),('angle',angle),('inverse',inv),('raw',delta(y)),('superposed',angle+inv),('synthetic',pred[:,4]-pred[:,1]-pred[:,2]+pred[:,0])]:
  result[key]=rms(v)
  result[key+'Projection']=float(np.sum(v[late]*total[late])/np.sum(total[late]**2))
  result[key+'Miss']=rms(total-v)/norm
 assert abs(sum(result[k+'Projection'] for k in ['field','angle','inverse'])-1)<1e-5
 return hashlib.sha256(a).hexdigest(),result
print(json.dumps({n:sample(n) for n in names},allow_nan=False))
