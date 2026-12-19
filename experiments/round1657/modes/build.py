from pathlib import Path
base=Path('../../round1655/split')
for f in ['jobs.py','launch.py','fetch.py','coupling.cu','analyze.py']:
 s=(base/f).read_text().replace('ae1655','ae1657').replace('ae1652','ae1655').replace('4401+rank','4501+rank')
 if f=='coupling.cu':
  s=s[:s.index(' mt19937_64')]+''' double scale=.006+.004*(atoi(argv[6])-4501);
 if(scale<.005||scale>.035)return 7;
'''+s[s.index(' double u0,u1,tail;'):]
  s=s[:s.index('   double eps=0;')]+'''   int X=j/5%5,Y=j/25;
   double lo=sqrt(2.)*cos(2*M_PI*Y/5),hi=sqrt(2.)*cos(4*M_PI*(X+Y)/5);
   for(int c=0;c<4;c++){
    x[z+(c+1)*L]=x[z];
    p[z+(c+1)*L]=p[z]+scale*G*(c<2?lo:hi)*(c%2?-1.:1.);
   }
'''+s[s.index('  }\n }\n double *a,*v;'):]
 if f=='analyze.py':
  s=s[:s.index(' ref=Path')]+''' assert abs(a[0,:,5:]-a[0,0,5:]).max()<1e-12
 assert np.ptp(a[0,1:,0])<1e-10 and np.ptp(a[0,1:,1])<1e-10
 assert np.ptp(a[0,:,4])<1e-10
 assert a[0,1,0]>a[0,0,0]
'''+s[s.index(' rows=[]'):]
  s=s.replace('dict(arm=lam','dict(launch=float(u[0,0]),initialCharge=float(u[0,4]),arm=lam')
 Path(f).write_text(s)
