from pathlib import Path
for f in ['coupling.cu','jobs.py','launch.py','fetch.py']:
 s=(Path('../../round1689/filter')/f).read_text().replace('ae1689','ae1700').replace('ae1686','ae1697')
 if f=='coupling.cu':
  s=s.replace('for(int k=0;k<9;k++){\n    double u=(r/sqrt(B)-2000.-8.*','for(int m=0;m<2;m++)for(int k=0;k<9;k++){\n    double u=(r/sqrt(B)-2000.-(16.+8.*m)*')
  s=s.replace('P+=72*f; V+=g; Q+=72*N*(1-15*u*u)*f; R+=N*((1-15*u*u)*g-30*u*f);','''double U1=72*N*(1-15*u*u)*f,V1=N*((1-15*u*u)*g-30*u*f);
    if(m==0){ P+=U1; V+=V1; }else{ Q+=U1; R+=V1; }''')
  assert '16.+8.*m' in s and 'P+=U1' in s
 Path(f).write_text(s)
