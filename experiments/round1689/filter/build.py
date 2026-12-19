from pathlib import Path
import math
v=[-1,4,10,4,-1]
weights=[sum(a*b for i,a in enumerate(v) for j,b in enumerate(v) if i+j==k) for k in range(9)]
assert sum(weights)==256 and all(sum(a*(i-4)**n for i,a in enumerate(weights))==0 for n in (1,2,3))
for f in [480.413/1200,416.719/1200,(480.413-416.719)/1200,.4156269377774534,.3594356706798569]:
 val=sum(a*math.cos(8*f*(i-4)) for i,a in enumerate(weights))/256
 assert abs(val-(1-math.sin(4*f)**4)**2)<1e-14
 print(f,val)
for f in ['coupling.cu','launch.py','jobs.py','fetch.py']:
 s=(Path('../../round1671/short')/f).read_text().replace('ae1671','ae1689').replace('ae1670','ae1686')
 if f=='coupling.cu':
  i=s.index('   double u=(r/sqrt(B)-2000.')
  j=s.index('   double early[]',i)
  s=s[:i]+'''   double taps[]={'''+','.join(map(str,weights))+'''};
   double P=0,V=0,Q=0,R=0;
   for(int k=0;k<9;k++){
    double u=(r/sqrt(B)-2000.-8.*(k-4))/72.,w=max(0.,1.-u*u);
    double A=taps[k]/256.,N=.47915742374995507;
    double f=A*pow(w,6)/D,g=-12*A*u*pow(w,5)/D;
    P+=72*f; V+=g; Q+=72*N*(1-15*u*u)*f; R+=N*((1-15*u*u)*g-30*u*f);
   }
'''+s[j:]
 Path(f).write_text(s)
