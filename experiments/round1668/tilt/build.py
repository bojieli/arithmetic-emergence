from pathlib import Path
base=Path('../../round1664/standing')
for f in ('jobs.py','launch.py','fetch.py','coupling.cu','analyze.py'):
 s=(base/f).read_text().replace('ae1664','ae1668').replace('ae1657','ae1664')
 if f=='coupling.cu':
  s=s[:s.index('   x[z]+=.01')]+'''   double tilt[]={0.,-.12,.12,-.30,.30};
   for(int c=0;c<5;c++){
    double a=sqrt((1+tilt[c])/2),b=sqrt((1-tilt[c])/2);
    double axis=a*r0[j%25]+b*i0[j%25],speed=-a*r0[j%25]+b*i0[j%25];
    x[z+c*L]=r*(-U+A0*axis+A1*r1[j%25])+.01*G*dis[0][j];
    p[z+c*L]=r*(A0*f0*speed+A1*f1*i1[j%25])+.01*G*vel[0][j];
   }
'''+s[s.index('  }\n }\n double *a,*v;'):]
 if f=='analyze.py':
  s=s[:s.index(' ref=Path')]+s[s.index(' assert np.ptp(a[0,:,4]'):]
  s=s.replace(' rows=[]',''' for i,z in enumerate([0.,-.12,.12,-.30,.30]):
  x=a[0,i,5:7];v=a[0,i,9:11]
  assert abs(x@v/(np.linalg.norm(x)*np.linalg.norm(v))+z)<1e-10
 rows=[]''')
 Path(f).write_text(s)
