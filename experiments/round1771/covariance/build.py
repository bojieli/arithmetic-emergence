from pathlib import Path
b=Path('../../round1767/slow')
for name in ['jobs.py','launch.py','fetch.py']:
 s=(b/name).read_text().replace('ae1767','ae1771').replace('ae1764','ae1768')
 # Retain host assignment for bytewise checks of the local histories.
 Path(name).write_text(s)
s=(b/'coupling.cu').read_text()
s=s.replace('__global__ void drift','''__host__ __device__ double factor(int arm,double time,double r){
 if(arm<3)return 1.;
 const double width=576.,s=r/sqrt(B);
 double a=(time-12000.-s)/width,b=(time-12000.+s)/width;
 if(fabs(a)>=1. && fabs(b)>=1.)return 1.;
 double p=fmax(0.,1.-a*a),q=fmax(0.,1.-b*b);
 double e=(arm==3?.02:-.02)/(12/sqrt(11.)*pow(10./11.,5));
 double A=1.-12*e*a*pow(p,5),C=1.-12*e*b*pow(q,5);
 double D=1.+e*width*(pow(q,6)-pow(p,6))/(2*s);
 return A*C/(D*D);
}
__global__ void drift''').replace('int ell,int full){','int ell,int full,double time){')
s=s.replace('p[k+j]+=d*(acc+(rho+lam*y/r)*f+(1-lam)*t[0]/125);','''double force=(rho+lam*y/r)*f+(1-lam)*t[0]/125;
  p[k+j]+=d*(acc+factor(blockIdx.y,time,r)*force);''')
s=s.replace('double a2=(r/sqrt(B)-12000.)/2304.', 'double a2=(r/sqrt(B)-12000.)/576.').replace('Q=2304.', 'Q=576.')
s=s.replace('double H=K+U','U*=factor(b,t*dt,r);\n     double H=K+U')
for time in ['(t+.5*f)*dt','(t+.5)*dt','(t+1.-.5*f)*dt']:
 s=s.replace('dt,ell,full);','dt,ell,full,'+time+');',1)
Path('coupling.cu').write_text(s)
s=(b/'analyze.py').read_text()
s=s.replace(' rows=[]\n for i,lam', ''' ref=Path('../ae1767')/Path(name).name
 old=np.memmap(ref,dtype='<f8',mode='r',shape=shape)
 assert hashlib.sha256(old).hexdigest()==json.loads(ref.with_suffix('.out').read_text())['sha256']
 rows=[]
 for i,lam''')
s=s.replace('  rows.append(dict(overlap=', '''  late=slice(30000,38353)
  def residual(x,y):
   return [float(np.linalg.norm(x-y)/np.sqrt(len(x))),float(np.linalg.norm(x-y)/np.linalg.norm(y))]
  coreErr=residual(u[late,5:9],a[late,0,5:9])
  sensorErr=residual(r[late],(a[late,0,138:263]-1)@proj)
  replay=float(abs(u[:,5:]-old[:,i,5:]).max()) if i<3 else None
  rows.append(dict(coreErr=coreErr,sensorErr=sensorErr,replay=replay,overlap=''')
Path('analyze.py').write_text(s)
