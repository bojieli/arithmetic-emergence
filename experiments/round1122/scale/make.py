from pathlib import Path
s=Path('../../round1118/pulse/pulse.cpp').read_text()
i=s.index(' auto f=')
j=s.index(' for(int t=0;')
s=s[:i]+''' double B=1+a;
 int mode=atoi(argv[6]);
 double m=sqrt((2-2*cos(2*M_PI/5))/8)*(mode==0?1:B);
 if(mode==2)W/=B;
 if(mode==3){W/=B;h/=B;dt/=B;}
 for(int i=0;i<n;i++){
  double r=i*h;
  double A=(mode>=2?B:1)*.009208151015845567*exp(-.5*r*r/(W*W));
  g[i]=i?1./i:0.;
  for(int k=0;k<5;k++){x[k*n+i]=a+A*cos(2*M_PI*k/5); y[k*n+i]=m*A*sin(2*M_PI*k/5);}
 }
'''+s[j:]
s=s.replace('for(int k=0;k<5;k++)printf(" %.16g",x[k*n+lround(10/h)]);','''for(double R:{10.,10./B})for(int k=0;k<5;k++){
    double r=R/h,val=0;int b=floor(r)-3;
    for(int i=b;i<b+8;i++){
      double w=1;for(int j=b;j<b+8;j++)if(j!=i)w*=(r-j)/(i-j);
      val+=w*x[k*n+i];
    }
    printf(" %.16g",val);
   }''')
Path('uniform.cpp').write_text(s)
