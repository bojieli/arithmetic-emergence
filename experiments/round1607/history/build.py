from pathlib import Path
src=Path('../../round1349/durations')
s=(src/'coupling.cu').read_text()
s=s[:s.index('   double duration=')]+"""   double D=12/sqrt(11.)*pow(10./11.,5);
   double u=(r/sqrt(B)-1800.)/288.,v=(r/sqrt(B)-3000.)/144.;
   double w=max(0.,1.-u*u),b=max(0.,1.-v*v);
   double P=288.*pow(w,6)/D,V=-12*u*pow(w,5)/D;
   double Q=144.*pow(b,6)/D,R=-12*v*pow(b,5)/D;
   double early[]={0.,.02,0.,.02,-.02},late[]={0.,0.,-.02,-.02,.02};
"""+s[s.index('   double base='):]
s=s.replace('pulse[c]*sqrt(B)*P/2','sqrt(B)*(early[c]*P+late[c]*Q)/2').replace('pulse[c]*sqrt(B)*V/2','sqrt(B)*(early[c]*V+late[c]*R)/2')
Path('coupling.cu').write_text(s)
s=(src/'analyze.py').read_text().split('def peak(')[0]
l=Path('../../round1606/lattice/remote.py').read_text()
s+=l[l.index('from functools'):l.index('def sample')]
s=s.replace('2000','center').replace('def incident(t,r,width)','def incident(t,r,width,center)').replace('def lattice(h,width)','def lattice(h,width,center)')
s+='''from scipy.interpolate import CubicSpline
table=np.fromfile('/dev/shm/ae1605/table.bin',dtype='<f8').reshape(2,-1,2)
assert hashlib.sha256(table).hexdigest()=="'''+Path('table.sha256').read_text().split()[0]+'''"
t=np.arange(7185)*.5
models=[CubicSpline(table[0,:,j],t,extrapolate=False) for j in range(2)]
paths={}
'''
orig=(src/'analyze.py').read_text()
s+=orig[orig.index('def run(name):'):orig.index(' rates=(p[2400]')]
s+=''' A=lattice(h,288,1800);B0=lattice(h,144,3000)
 C=incident(t+1204,10.,288,1800);D=incident(t+1204,10.,144,3000)
 for i,(early,late) in enumerate([(0,0),(.02,0),(0,-.02),(.02,-.02),(-.02,.02)]):
  lam=1.;e=.006
  tau=t+early*A+late*B0
  analytic=t+early*C+late*D
'''
s+=orig[orig.index('  steps=np.diff(p[:,i]'):orig.index('   x=dict(pulse=')]
s+='''   x=dict(seed=seed,h=h,dt=d,arm=i,noise=noise,retention=retention,charge=charge,energy=energy,core=core,identified=identified,valid=False,passed=False)
'''
s+=orig[orig.index('   if result is not None:'):orig.index('    drift=diff(age)')].replace("    x['detector']=correct(age,detector*x['pulse'])\n","")
s+='''    pred=np.stack([models[j](age[:-32,j]) for j in range(2)],axis=1)
    good=bool(core and retention>=.5 and charge<.001 and energy<=1e-5 and identified and inferred and bands and ok and valid and err<.05 and np.isfinite(pred).all() and np.diff(pred,axis=0).min()>0)
    x.update(valid=good,error=err,exact=exact)
    if good:
     paths[noise,i]=pred
     x['gap']=float(abs(pred[:,0]-pred[:,1]).max())
     for length in [32,120,1200]:
      m=2*length
      def score(v):
       rates=(pred[m:]-pred[:-m])/(v[m:-32]-v[:-32-m])[:,None]-1
       return float(abs(rates).max()*1e6),float(abs(rates[:,0]-rates[:,1]).max()*1e6)
      x[str(length)]=score(tau)
      x['continuum'+str(length)]=score(analytic)
     x['passed']=bool(x['gap']<=.05 and max(max(x[k]) for k in ('32','120','1200'))<=500)
   rows.append(x)
 for noise in (1e-6,1e-5):
  if all((noise,i) in paths for i in range(4)):
   z,a1,b1,ab=[paths[noise,i] for i in range(4)]
   row=next(x for x in rows if x['arm']==3 and x['noise']==noise)
   row['early']=float(abs((ab-a1)[:2593]).max())
   row['interaction']=float(abs((ab-a1-b1+z)[4192:]).max())
 return hashlib.sha256(a).hexdigest(),rows
digest,rows=run(sys.argv[1])
print(json.dumps(dict(sha256=digest,rows=rows),allow_nan=False))
'''
Path('analyze.py').write_text(s)
