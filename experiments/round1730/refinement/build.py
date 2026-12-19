from pathlib import Path
for f in ['coupling.cu','jobs.py','launch.py','fetch.py','analyze.py']:
 s=(Path('../../round1692/pair')/f).read_text().replace('ae1692','ae1730').replace('ae1689','ae1726')
 if f=='jobs.py':
  s=s.replace('[(1,.125),(1,.0625),(.5,.0625)][rank%3]','[(.5,.0625),(1,.0625),(1,.03125)][(rank%3+rank//3%2)%3]')
 if f=='coupling.cu':
  s=s[:s.index('   double a3=')]+'''   double Q=P-576.*pow(w2,6)/D,R=V+12*a2*pow(w2,5)/D;
'''+s[s.index('   double early[]'):]
 if f=='analyze.py':
  s=s[:s.index(' ref=Path')]+''' for arm in (1,2):assert abs(a[:26001,arm,5:]-a[:26001,arm+2,5:]).max()<1e-8
'''+s[s.index(' assert np.ptp(a[0,:,4]'):]
 Path(f).write_text(s)
