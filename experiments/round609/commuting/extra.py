from pathlib import Path
s=Path('tangent.cpp').read_text().replace('seed==0','seed<=0').replace('cos(2*M_PI*(c/5)/5)','cos((seed==-2?4:2)*M_PI*(c/5)/5)')
s=s.replace(' cout<<setprecision',''' if(argc>8){
 double e=atof(argv[7]);
 for(int c=0;c<C;c++)for(int k=1;k<=N;k++){U.x[c][k]+=e*V.x[c][k];U.p[c][k]+=e*V.p[c][k];}}
 cout<<setprecision''').replace('amplitude phase','amplitude phase re0 im0 re1 im1 re2 im2')
s=s.replace('<<vp*h/C<<endl;', '''<<vp*h/C;
   for(int y=0;y<=2;y++){
    double re=0,im=0;
    for(int z=0;z<5;z++){
     double x=U.x[5*y+z][1];
     re+=x*cos(4*M_PI*z/5);im+=x*sin(4*M_PI*z/5);}
    cout<<" "<<re<<" "<<im;}
   cout<<endl;''')
Path('extra.cpp').write_text(s)
