from pathlib import Path
base=Path('../../round1664/standing')
for f in ('jobs.py','launch.py','fetch.py','coupling.cu','analyze.py'):
 s=(base/f).read_text().replace('ae1664','ae1676').replace('ae1657','ae1673')
 if f=='coupling.cu':
  r=Path('../../round1645/wide/coupling.cu').read_text()
  pulses=r[r.index('   double D=12/sqrt'):r.index(' double *a,*v;')].replace('-2000.', '-12000.')
  assert '12000.' in pulses and '.01*G' in pulses
  s=s[:s.index('   x[z]+=.01')]+'''   double axis=i0[j%25];
   x[z]=r*(-U+A0*axis+A1*r1[j%25]);
   p[z]=r*(A0*f0*axis+A1*f1*i1[j%25]);
'''+pulses+s[s.index(' double *a,*v;'):]
 if f=='analyze.py':
  s=s.replace('../ae1649','../ae1664').replace('b[:,1,5:]','b[:,2,5:]').replace('dict(launch=',"dict(pre=float(abs(u[:21001,5:]-a[:21001,0,5:]).max()),launch=")
 Path(f).write_text(s)
