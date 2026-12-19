from pathlib import Path
s=Path('source.cpp').read_text().replace('768/h','1280/h').replace('T+88','(atof(argv[11])==1?352.:256.)')
s=s.replace('u[a0]=F*','''double r=atof(argv[11]);
   auto S=[](double v){v=clamp(v,0.,1.);return v*v*v*(10-15*v+6*v*v);};
   auto G=[](double v){v=clamp(v,0.,1.);return 30*v*v*(1-v)*(1-v);};
   double l=(-X-96)/64;
   u[a0]=(r-1)*(S(l)-S(l-6))+F*''').replace('p[a0]=F*','p[a0]=sqrt(B)*(r-1)*(G(l)-G(l-6))/64+F*')
s=s.replace('auto eval=', '''double xe=0;double ratio=atof(argv[11]);auto rho=[&](double t,double pos){
   double v=clamp((sqrt(B)*t-pos-96)/64,0.,1.);
   return 1+(ratio-1)*v*v*v*(10-15*v+6*v*v);
 };
 auto vel=[&](double t,double pos){double r=rho(t,pos);return sqrt(B)*(r*r-1)/(r*r+1);};
 auto eval=''')
s=s.replace('double xe=ME/E,xq=MQ/Z;', '''double xm=0,den=0,loc=0;
   for(int i=0;i<n;i++){
    int ip=(i+1)%n;double mp=0,mg=0;
    for(int j=0;j<5;j++){mp+=p[i+j*n]/5;mg+=(u[ip+j*n]-u[i+j*n])/(5*h);}
    double e=dens[i]-2.5*mp*mp-1.25*B*mg*mg;
    double gl=0;for(int j=0;j<5;j++)gl+=(u[i+j*n]-u[(i+n-1)%n+j*n])/(5*h);
    e-=1.25*B*gl*gl;xm+=x[i]*e;den+=e;if(abs(x[i]-xe)<24)loc+=e;
   }
   double xq=MQ/Z;''')
s=s.replace('for(int mode:{1,2})','double mean=0;for(int mode:{1,2})').replace('qr+=v*cos','if(mode==1)mean+=v;qr+=v*cos')
s=s.replace('puts("");','printf(" %.16g %.16g %.16g %.16g %.16g %.16g\\n",1+mean,rho(t,xe),xm/den,loc/den,den*h/5,vel(t,xe));')
s=s.replace('double time=(step-1)*dt;', '''double time=(step-1)*dt;
  double k1=vel(time,xe),k2=vel(time+dt/2,xe+dt*k1/2),k3=vel(time+dt/2,xe+dt*k2/2),k4=vel(time+dt,xe+dt*k3);
  xe+=dt*(k1+2*k2+2*k3+k4)/6;''')
Path('wave.cpp').write_text(s)
