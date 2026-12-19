def incident(t,r,width,center,null=False):
 c=np.sqrt(.95/4)
 lo=np.maximum(-1,(t-r/c-center)/width)
 hi=np.minimum(1,(t+r/c-center)/width)
 ix=lo<hi
 x,w=np.polynomial.legendre.leggauss(10)
 u=(lo[ix,None]*(1-x)+hi[ix,None]*(1+x))/2
 v=np.zeros_like(t)
 v[ix]=width**2*(hi[ix]-lo[ix])*c/(4*r)*(((1-u*u)**6*(.47915742374995507*(1-15*u*u) if null else 1))@w)/(12/np.sqrt(11)*(10/11)**5)
 return v

def worst(age,t,lag=2400):
 x,y=age.T
 assert np.diff(t).min()>0
 out=[]
 for e in (x-t,y-t,x-y):
  rate=0.
  for sign in (-1,1):
   v=sign*e*1e6
   for _ in range(40):
    f=v-rate*t
    g=f[lag:]-np.minimum.accumulate(f[:-lag])
    if g.max()<1e-5:break
    j=int(g.argmax())+lag
    i=int(f[:j-lag+1].argmin())
    rate=float((v[j]-v[i])/(t[j]-t[i]))
   else:raise AssertionError()
  out.append(rate)
 return out
maps={('core', 5): [998700.6472311261, -12.876480764581617, -17.264652192181348, 23.72076763776421, -10.049254293531712, 998534.981502713, -49.97959114495064, -36.31511362116665, 11.114732208809839, -5.865954602897468], ('core', 7): [998700.3469577424, 18.440338341054094, -3.929296959527369, 21.74735390478737, -8.747573640660791, -4.6872572878033205, 1.939829271199857, 998525.3545810857, -0.8685909461880384, -25.778749472958935, 7.165941498090918, -3.14789275032172, 1.396366351942902, 1.1733018641722441], ('core', 9): [998674.049966111, 10.667694001299903, 15.864794809788282, 23.071108631528055, -9.358354643318167, -4.25365507218695, 1.3665087830385205, 0.7876197632268647, 2.3403597937400353, 998475.7024090092, -5.458161376610841, 27.779810768200832, 6.770894540316453, -1.970555704038059, 2.0351277986936513, 1.7285373306089569, -5.803300130123077, 2.0140733573757363], ('core', 11): [998667.185690255, 20.15101997453289, 25.09340865094293, 24.893315471353635, -9.743989086046502, -3.0647950906233623, 1.7377161075261212, -3.4819160134119036, 3.2610522239708684, -1.3992235570604645, -0.6362548767810969, 998515.3701680878, -0.604979382424883, 9.98111714597707, 7.68092231383645, -2.0863281639540108, 3.444881452804977, 1.3870950275293876, -7.037406406805643, 3.274210667488053, 2.5561014323417197, -3.148928050193832], ('sensor', 5): [998702.8564025754, 22.065267996440124, 1.8991831374069457, 35.83506417785535, -15.268733788595826, 998443.4092802765, 38.87944025564564, 56.08693026886339, 20.443735334306815, -7.760933517752907], ('sensor', 7): [998718.7346853331, 23.91056477552243, -4.652899800006362, 38.88340797560057, -13.716188878469369, 3.386950093106559, -1.1473860825809685, 998471.5364634092, 24.121972137081666, 25.52919457557581, 27.61823915585953, -8.899149350186487, 7.429436069701982, 1.3621547176409279], ('sensor', 9): [998699.4709859419, 36.84469664000791, 1.7928326108294268, 37.73765942194439, -15.988485604047643, 0.4195567597175025, 0.1235329496687009, 2.067417998143718, 0.39558462571463154, 998675.2025348238, 23.166697313478426, -67.11379179662217, 23.986233163104615, -11.614607629787528, 6.5483521400432245, 1.0128581874521854, 3.048002641952043, -5.079980272765077], ('sensor', 11): [998683.5287323996, 41.207012012890644, 2.768975766066664, 37.414526275444345, -15.548907718501088, 1.5294796556655346, -0.3318741386727531, 2.318149983853838, -1.0871828642040353, 5.040472239574723, -1.8665979603825218, 998462.6984601245, 24.458878455353847, 29.301706624231954, 21.693747792087144, -9.502986928659318, 7.768806261451714, 1.3447258642933069, 2.100494919350477, -3.5064847613073384, -2.119531055642969, -6.2945887240703815]}
periods={'core': [[1130, 874, 580, 1409], [874, 1140, 708, 590]], 'sensor': [[1130, 1425, 1900, 570], [1130, 880, 588, 1900]]}
from pathlib import Path
exec(Path('analyze.py').read_text().split('def stats(')[0])
def clock(site,z,row):
  p=np.unwrap(np.angle(z),axis=0)
  delta=p[4800:]-p[2400:-2400]
  assert delta.min()>0
  valid=row['core'] and row['retention']>=.5 and row['charge']<.001 and row['energy']<=1e-5 and (site=='core' or row['far'])
  t=4+1200*(p-p[0])/[480.413,416.719]
  from scipy.optimize import linprog
  T=np.arange(len(p)-2400)*.5
  lag=1200
  for degree in (11,):
   angle=2*np.pi*t[:,:,None]/np.array(periods[site])[None,:,:]
   basis=np.stack([9600*((t-9600)/9600)**k for k in range(1,4)]+[9600*fn(angle[:,:,j]) for j in range(4) for fn in (np.sin,np.cos)],axis=2)[:,:,:degree]
   age=(basis*np.array(maps[site,degree]).reshape(2,degree)).sum(2)*1e-6
   forward=bool(np.diff(age,axis=0).min()>0)
   return age,t,bool(valid and forward)
def sample(name):
 def load(f):
  a=np.memmap(f.with_suffix('.raw'),dtype='<f8',mode='r',shape=(38401,5,388))
  d=json.loads(f.read_text())
  assert hashlib.sha256(a).hexdigest()==d['sha256']
  return a,d['rows'],d['sha256']
 a,rows,digest=load(Path(name))
 b,ref,_=load(Path('../ae1676')/name)
 assert np.array_equal(a[:,0],b[:,0])
 h=float(name.split('_')[1]);out=[]
 T=np.arange(35961)*.5+1204
 late=27392
 assert T[late]==14900 and T[-1]==19184
 theta=2*np.pi*T[late:]/1130
 M=np.stack([np.ones_like(theta),T[late:]-17042,np.sin(theta),np.cos(theta)],axis=1)
 def rms(x):return float(np.mean(x*x)**.5)
 def fit(x):
  c=np.linalg.lstsq(M,x,rcond=None)[0]
  return dict(amp=float(np.linalg.norm(c[2:])),slope=(c[1]*1e6).tolist(),coef=c.tolist(),residual=rms(x-M@c),rms=rms(x))
 def average(age):
  s=np.vstack((np.zeros(2),np.cumsum(age,axis=0)))
  j=np.arange(2400,len(age)-24)
  return (s[j+13]-s[j-12])/25
 for site,radius in [('core',h),('sensor',10.)]:
  F=incident(T,radius,576,12000)
  for delay in (0,1553.75,2118.75):
   wave=F if not delay else F-incident(T,radius,576,12000+delay)
   assert abs(wave[late:]).max()<1e-10
   paths=[];linear=[];scores=[]
   for i in (0,1,2):
    k=i+2 if i and delay==2118.75 else i
    u,row=(a[:,k],rows[k]) if delay else (b[:,i],ref[i])
    overlap=float(abs(u[:25201,5:]-b[:25201,i,5:]).max())
    q=u[:,5:9:2]+1j*u[:,6:9:2]
    v=u[:,9:13:2]+1j*u[:,10:13:2]
    r=(u[:,13:].reshape(-1,3,125)[:,1]-1)@proj
    z=(q-1j*v/mass)[8:-8] if site=='core' else r[8:-8]-1j*velocity(r)/mass
    age,t,ok=clock(site,z,row)
    x=average(age)
    tau=T+[0,.02,-.02][i]*wave
    paths.append(x[late:]);linear.append(average(t)[late:])
    scores.append(dict(ok=bool(ok and row['pre']<1e-8 and overlap<1e-8),overlap=overlap,full=[worst(x,tau,k) for k in [1200,2400]],late=[worst(x[late:],T[late:],k) for k in [1200,2400]]))
   z,p,m=paths
   out.append(dict(site=site,delay=delay,valid=all(y['ok'] for y in scores),odd=fit((p-m)/2),raw=fit((linear[1]-linear[2])/2),even=fit((p+m)/2-z),scores=scores))
 return digest,out
print(json.dumps({n:sample(n) for n in names},allow_nan=False))
