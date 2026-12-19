from pathlib import Path
s=Path('../../round1242/binding/radial.cpp').read_text().replace('#include "graph.h"','#include "../../round1242/binding/graph.h"')
s=s.replace('puts("t,total,non,inner,core,ar,ai,br,bi,mean");','''puts("t,total,non,inner,core,ar,ai,br,bi,mean,charge,charge24");
 double cs[3][5],sn[3][5];
 for(int k=1;k<=2;k++)for(int z=0;z<5;z++){
  cs[k][z]=cos(2*M_PI*k*z/5)/5;
  sn[k][z]=-sin(2*M_PI*k*z/5)/5;
 }''')
s=s.replace('double E=0','double global=0,inside=0; double E=0')
s=s.replace('  L+=H*weight','''  for(int X=0;X<5;X++)for(int k=1;k<=2;k++){
   double ur=0,ui=0,pr=0,pi=0;
   for(int Z=0;Z<5;Z++){
    int j=i*25+5*X+Z;
    ur+=cs[k][Z]*u[j];ui+=sn[k][Z]*u[j];
    pr+=cs[k][Z]*p[j];pi+=sn[k][Z]*p[j];
   }
   double val=k*(ui*pr-ur*pi);
   global+=val;inside+=weight*val;
  }
  L+=H*weight''')
s=s.replace(r'%.12g\n",t',r'%.12g,%.17g,%.17g\n",t').replace('mu/25/h);','mu/25/h,global*h/5,inside*h/5);')
Path('clock.cpp').write_text(s)
