from pathlib import Path
base=Path('../../round1668/tilt')
for f in ('jobs.py','launch.py','fetch.py','coupling.cu','analyze.py'):
 s=(base/f).read_text().replace('ae1668','ae1681').replace('ae1664','ae1676')
 if f=='coupling.cu':
  s=s.replace('0.,-.12,.12,-.30,.30','-.30,-.30,-.30,-.30,-.30')
  s=s.replace('    double axis=a*r0[j%25]+b*i0[j%25],speed=-a*r0[j%25]+b*i0[j%25];','''    double angle=c*M_PI/8;
    double rc=cos(angle)*r0[j%25]+sin(angle)*i0[j%25];
    double ic=-sin(angle)*r0[j%25]+cos(angle)*i0[j%25];
    double axis=a*rc+b*ic,speed=-a*rc+b*ic;''')
 if f=='analyze.py':
  s=s.replace(' for i,z in enumerate([0.,-.12,.12,-.30,.30]):',''' ref=Path('../ae1668')/Path(name).name
 b=np.memmap(ref,dtype='<f8',mode='r',shape=shape)
 assert hashlib.sha256(b).hexdigest()==json.loads(ref.with_suffix('.out').read_text())['sha256']
 refError=float(abs(a[:,0,5:]-b[:,3,5:]).max())
 assert refError<1e-8
 for i,z in enumerate([-.30]*5):''').replace('  assert abs(x@v','''  beta=i*np.pi/8
  R=np.array([[np.cos(beta),-np.sin(beta)],[np.sin(beta),np.cos(beta)]])
  assert abs(x-R@a[0,0,5:7]).max()<1e-12 and abs(v-R@a[0,0,9:11]).max()<1e-12
  assert abs(x@v''').replace('dict(launch=', 'dict(refError=refError,angle=22.5*i,launch=')
 Path(f).write_text(s)
