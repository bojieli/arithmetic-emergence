from pathlib import Path
base=Path('../../round1652/weak')
for f in ('jobs.py','launch.py','fetch.py','coupling.cu'):
 s=(base/f).read_text().replace('ae1652','ae1673').replace('ae1651','ae1671')
 if f=='coupling.cu':
  s=s[:s.index('   double u=(r/sqrt(B)-2000.')]+'''   double width=576.*sqrt(2./3.),width2=576.*sqrt(14./15.);
   double u=(r/sqrt(B)-2000.)/width,w=max(0.,1.-u*u);
   double P=width*pow(w,6)/D,V=-12*u*pow(w,5)/D;
   double u2=(r/sqrt(B)-2000.)/width2,w2=max(0.,1.-u2*u2);
   double Q=width2*pow(w2,6)/D,R=-12*u2*pow(w2,5)/D;
'''+s[s.index('   double early[]'):]
 Path(f).write_text(s)
