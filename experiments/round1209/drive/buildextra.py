from pathlib import Path
s=Path('drive.cpp').read_text()
Path('dense.cpp').write_text(s.replace('stride=lround(.25/dt)','stride=lround(.125/dt)'))
s=s.replace('double Om=', 'FILE *ref=fopen(argv[9],"r");double Om=').replace('for(double pos:{xe,xq}){','''double base;
   if(fscanf(ref,"%lf",&base)!=1)abort();
   double ew=0,ex=0;
   for(int i=0;i<n;i++){
    double factor=.5+.5*cos(M_PI*clamp((abs(x[i]-base)/W-1.5)*2,0.,1.));
    ew+=dens[i]*factor;ex+=x[i]*dens[i]*factor;
   }
   printf(" %.16g %.16g",xe,ex/ew);
   int center=round(base/h)+n/2;
   for(int r=-int(5/h);r<=int(5/h);r++){
    double qr=0,qi=0;
    for(int j=0;j<5;j++){
     double val=u[center+r+j*n]*.2;
     qr+=val*cc[j];qi-=val*ss[j];
    }
    printf(" %.16g %.16g",qr,qi);
   }
   for(double pos:{xe,xq}){''')
Path('common.cpp').write_text(s)
