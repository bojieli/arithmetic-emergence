from pathlib import Path
s=Path('out.cpp').read_text().replace('if(m==0&&argc>6)','if(false)').replace('if(!m&&argc>6)','if(false)')
s=s.replace(' for(int m=0;m<=T;m++){',''' double e=atof(argv[6]);
 for(int k=1;k<=N;k++){
   double mu=0,mp=0;
   for(int c=0;c<5;c++){mu+=U.x[c][k]*.2;mp+=U.p[c][k]*.2;}
   for(int c=0;c<5;c++){
    U.x[c][k]+=e*(U.x[c][k]-mu);
    U.p[c][k]-=e*(U.p[c][k]-mp);}}
 for(int m=0;m<=T;m++){''')
Path('seeded.cpp').write_text(s)
