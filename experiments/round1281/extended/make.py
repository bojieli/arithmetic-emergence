from pathlib import Path
s='#include <random>\n'+Path('../../round1280/angular/angular.cu').read_text()
s=s.replace('T=lround(768*s*s)','T=lround(3072*s*s)')
s=s.replace(' vector<double>x(5*L),p(5*L);',''' vector<double>x(5*L),p(5*L);
 mt19937_64 rng(atoi(argv[6]));normal_distribution<double> normal;
 double dis[4][25],vel[4][25];
 for(int c=0;c<4;c++)for(int j=0;j<25;j++){dis[c][j]=normal(rng);vel[c][j]=.4*normal(rng);}''')
s=s[:s.index('   x[z+L]')]+'''   for(int c=0;c<4;c++){
    x[z+(c+1)*L]=G*dis[c][j];p[z+(c+1)*L]=G*vel[c][j];
   }
'''+s[s.index('  }\n }\n double *a,*v;'):]
Path('extended.cu').write_text(s)
