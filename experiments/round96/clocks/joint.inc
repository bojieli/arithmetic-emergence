__global__ void observe(Config c,const double*u,const double*p,int tick,Row*part){
 int m=c.m,i=blockIdx.x*256+threadIdx.x;
 Row row={};
 if(i<m*m*m){
  int x=i%m,y=i/m%m,w=i/(m*m);
  double X=2*pi*x/m,W=2*pi*w/m;
  double R=.2*min(x,m-x),Y=.2*min(y,m-y);
  double z=.2*remainder(w-c.target*tick,double(m)),L=m*.2;
  double s2=c.width*c.width;
  double wide=exp(-.5*(R*R+Y*Y+z*z)/s2);
  double thin=(y==0 && min(x,m-x)<=2)?exp(-.5*z*z/.1225):0.;
  double POT=0.,GW=0.,GX=0.;
  if(c.j==0){
   double xx=.2*remainder(double(c.bx-x),double(m)),ww=.2*remainder(double(c.bw-w),double(m));
   double d=sqrt(xx*xx+Y*Y+ww*ww),S=1.6,C2=1+.04*K;
   double A=d>0?erf(d/(sqrt(2.)*S))/(4*pi*d):sqrt(2./pi)/(4*pi*S);
   double P=(A-.22578495944075763/L+(d*d+3*S*S)/(6*L*L*L))/C2;
   POT=P*P;
   double g=d>0?2*P*((A-sqrt(2./pi)*exp(-.5*d*d/(S*S))/(4*pi*S))/(d*d)-1/(3*L*L*L))/C2:0.;
   GX=g*xx;GW=g*ww;
  }
  for(int r=1;r<=2;r++){
   double a=0.,b=0.,v=0.,g=0.;
   for(int k=1;k<5;k++){
    double f=.4*cos(2*pi*r*k/5),s=-.4*sin(2*pi*r*k/5);
    double h=u[5*i+k]-u[5*i],l=p[5*i+k]-p[5*i];
    a+=h*f;b+=h*s;v+=l*f;g+=l*s;
   }
   double J=(a*g-b*v)/.2,cell=r==1?c.cell[x%5]:c.cell2[x%5],k=(r==1?c.q:c.q2)/.2;
   double co=cos(k*z),si=sin(k*z);
   double re=cell*(a*co+b*si),im=cell*(b*co-a*si);
   double* t=row.f+16*(r-1);
   t[0]=J;t[1]=J*cos(X);t[2]=J*sin(X);t[3]=J*cos(W);t[4]=J*sin(W);
   t[5]=J*POT;t[6]=J*GW;t[7]=J*GX;
   t[8]=re*wide;t[9]=im*wide;t[10]=wide*(z*re/s2-k*im);t[11]=wide*(z*im/s2+k*re);
   t[12]=re*thin;t[13]=im*thin;t[14]=thin*(z*re/.1225-k*im);t[15]=thin*(z*im/.1225+k*re);
  }
 }
 for(int j=0;j<32;j++){
  double t=reduce(row.f[j]);if(!threadIdx.x)part[blockIdx.x].f[j]=t;
 }
}
