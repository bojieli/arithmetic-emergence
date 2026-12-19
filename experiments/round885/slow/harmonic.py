from score import *
def one(f):
 tag,s,h,dt,T=f.stem.split('_')
 s,h,dt,T=float(s),float(h),float(dt),int(T)
 q=np.load(f)
 start=int(390+180*s)
 k=start+5400
 I=slice(start,k+1)
 t=np.arange(start,k+1)
 p=periods[tag]
 z,y,r,d,ph,D=[q[n][I] for n in ('z','dz','r','dr','phase','dphase')]
 om=slope(t,ph)
 delta=coef(t,D*1e6/om,p)[2]*np.exp(-2j*np.pi*t.mean()/p)
 shape=s*beta(s,p)*np.exp(-2j*np.pi*(270+90*s)/p)
 mag=coef(t,d,p)[2]*np.exp(-2j*np.pi*t.mean()/p)
 return dict(tag=tag,s=s,h=h,dt=dt,T=T,delta=delta,shape=shape,mag=mag)
def order():
 rows=[one(f) for f in sorted(Path('.').glob('*_*.npz'))]
 for tag in periods:
  block=sorted([r for r in rows if r['tag']==tag and r['h']==4 and r['dt']==.125],key=lambda x:x['s'])
  u=block[0]
  for s in block:
   pred=u['delta']*s['shape']/u['shape']
   y=s['delta']
   print(tag,s['s'],'amp, forecast, phase error, abs complex error, rel amplitude prediction error',*np.round([abs(y),abs(pred),np.angle(y/pred),abs(y-pred),abs(abs(y)-abs(pred))/abs(y)],4))
  for key in ['delta','mag']:
   b=block[1:]
   y=np.array([r[key] for r in b])
   p=np.array([u[key]*r['shape']/u['shape'] for r in b])
   print(tag,key,'all new durations, rel norm error amplitude and complex',*np.round([np.linalg.norm(abs(y)-abs(p))/np.linalg.norm(y),np.linalg.norm(y-p)/np.linalg.norm(y)],5))
if __name__=='__main__':order()
