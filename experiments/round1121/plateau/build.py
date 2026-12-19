from pathlib import Path
s=Path('../../round1119/species/fast.cpp').read_text()
s=s.replace('return a*exp(-.5*pow((q-3500)/s,2));};','''return a*.5*erfc((2200-q)/(s*sqrt(2.)));};
 auto F=[&](double q){double z=(q-2200)/s;return (q-2200)*f(q)+a*s*exp(-.5*z*z)/sqrt(2*M_PI);};''')
s='\n'.join(('  double g=.5*(F(R)-F(-R));' if 'double g=.5*a*s' in q else '    return .5*(F(time+R)-F(time-R));' if 'return .5*a*s' in q else q) for q in s.splitlines())+'\n'
s=s.replace('   fwrite(&A','   if(!k)A=x[lround(10/h)]/10;\n   fwrite(&A')
s=s.replace('double m=sqrt','double m=k?sqrt').replace('cos(2*M_PI*k/5))/8);','cos(2*M_PI*k/5))/8):1;')
Path('plateau.cpp').write_text(s)
