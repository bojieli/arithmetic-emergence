from pathlib import Path
for f in ['coupling.cu','launch.py','jobs.py','fetch.py']:
 s=(Path('../../round1676/late')/f).read_text().replace('ae1676','ae1734').replace('ae1673','ae1730')
 if f=='coupling.cu':
  i=s.index('   double N=.479')
  j=s.index('   double early[]',i)
  s=s[:i]+'''   double a2=(r/sqrt(B)-13553.75)/576.,w2=max(0.,1.-a2*a2);
   double a3=(r/sqrt(B)-14118.75)/576.,w3=max(0.,1.-a3*a3);
   double Q=P-576.*pow(w3,6)/D,R=V+12*a3*pow(w3,5)/D;
   P-=576.*pow(w2,6)/D; V+=12*a2*pow(w2,5)/D;
'''+s[j:]
 Path(f).write_text(s)
