from pathlib import Path
s=Path('../../round444/radiation/extended.cpp').read_text()
s=s.replace('cut=lround(100','cut=lround(200').replace('time E25 E50 E100 Etot flux100 intflux100 work','time E50 E100 E200 Etot flux200 intflux200 work I IF')
s=s.replace(' double intF=',''' double A[5][5];
 for(int z=0;z<5;z++)for(int j=0;j<5;j++){
   double theta=2*M_PI*(z-j)/5;
   A[z][j]=.4*sin(2*theta)-.8*sin(theta);
 }
 auto current=[&](int i,double *w){
   double s=0;
   for(int j=0;j<B;j+=5)for(int z=0;z<5;z++){
     double y=0;
     for(int k=0;k<5;k++)y+=A[z][k]*u[i*B+j+k];
     s+=w[j+z]*y;
   }
   return s;
 };
 double IF=0,oldIF=0;
 double intF=''')
s=s.replace('oldF=F;', '''oldF=F;
    double IFnow=-C/(12*h)*(16*current(cut,&u[(cut+1)*B])-current(cut-1,&u[(cut+1)*B])-current(cut,&u[(cut+2)*B]));
    if(t)IF+=.5*dt*(IFnow+oldIF);
    oldIF=IFnow;''')
s=s.replace('printf(" %.12g %.12g %.12g %.12g\\n",e,F,intF,work);','''double I=0;
     for(int i=1;i<=cut;i++) I+=current(i,&v[i*B]);
     printf(" %.14g %.14g %.14g %.14g %.14g %.14g\\n",e,F,intF,work,C*h*I,IF);''')
Path('weak.cpp').write_text(s)
