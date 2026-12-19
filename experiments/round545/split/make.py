from pathlib import Path
s=Path('../../round528/long/evolve.cu').read_text()
i=s.index(' const double *q=x+c;')
j=s.index(' old[c]=init')
op=s[i:j].replace(' const double *q=x+c;',' auto lap=[&](const double *q){double v=q[0];').replace(' double acc=(zz+rr)*dh-grad;', ''' return (zz+rr)*dh;
 };
 double acc=lap(x+c)-grad;
 double neutral=0;
 for(int b=0;b<5;b++)neutral+=lap(x+c+(b-z)*n);
 acc+=(1.08*1.08-1.)/5*neutral;''')
Path('evolve.cu').write_text(s[:i]+op+s[j:])
