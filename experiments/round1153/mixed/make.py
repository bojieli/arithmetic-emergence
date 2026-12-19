from pathlib import Path
s=Path('../../round1151/charge/fixed.cpp').read_text().replace('9600','1400').replace('8000*K','100*K')
s=s.replace('double J0=0,worst=0,bal=0;', 'double J0=0,worst=0,bal=0,z0=0,alt=0;')
s=s.replace('b[n+i]=sqrt(m2)', '''a[3*n+i]=amp*atof(argv[8]);
  b[4*n+i]=-sqrt(m2*r)*a[3*n+i];
  b[n+i]=sqrt(m2)''')
s=s.replace('if(!t)J0=J;', 'if(!t){J0=J;z0=secondary;}')
s=s.replace('if(t%K==0)printf("%d %.16g %.16g %.16g %.16g %.16g\\n",t/K,J/J0-1,I/J0,secondary/J0,bal/J0,worst);','''double rec[]={t*dt,J/J0-1,(secondary-z0)/J0,bal/J0};fwrite(rec,8,4,stdout);''')
Path('mixed.cpp').write_text(s)
