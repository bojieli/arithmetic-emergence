from pathlib import Path
for f in ['coupling.cu','jobs.py','launch.py','fetch.py','analyze.py']:
 s=(Path('../../round1676/late')/f).read_text().replace('ae1676','ae1707').replace('ae1673','ae1700')
 if f=='coupling.cu':
  s=s.replace('-12000.)/576.', '-13695.)/576.')
  s=s[:s.index('   double N=.479')]+'''   double u2=(r/sqrt(B)-14260.)/576.,w2=max(0.,1.-u2*u2);
   double Q=576.*pow(w2,6)/D,R=-12*u2*pow(w2,5)/D;
'''+s[s.index('   double early[]'):]
  assert '-13695.' in s
 if f=='analyze.py':s=s.replace('21001','26001')
 Path(f).write_text(s)
