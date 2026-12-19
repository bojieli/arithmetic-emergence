__global__ void energy(const double*a,const double*b,const double*d,int nr,int nz,int L,double h,double dr,double dt,bool first,int skip,int taps,double*out){
 int p=blockIdx.x*blockDim.x+threadIdx.x;
 if(p>=nr*nz)return;
 int i=p/nz,j=p%nz;
 int col=(j-nz/2+skip*360+skip/2)/skip;
 if(i>=38||j-nz/2+skip*360+skip/2<0||col>=taps||i>=nr-2||j==0||j==nz-1)return;
 long n=(long)nr*nz;
 int v=(j+L-((nz/2)%L))%L;
 double E=0,P=0,G=0,H=0,Y=0,J=0;
 for(int q=0;q<125;q++){
  long id=q*n+p;
  const double*u=a+id;
  double x=*u,f=4*x*(2+x);
  for(int t=1;t<=4;t++){
   double y=a[idx[5*q+t]*n+p];f-=y*(2+y);
  }
  double zz=(d[q*L+v]*(u[1]-x)+d[q*L+(v?v-1:L-1)]*(u[-1]-x))/(h*h);
  double m=u[i<=1?0:-2*nz];
  double rr=i?16*(u[-nz]+u[nz])-30*x-u[2*nz]-m+(8*(u[nz]-u[-nz])-u[2*nz]+m)/i:2*(32*u[nz]-30*x-2*u[2*nz]);
  double acc=zz+c2*rr/(12*dr*dr)-(1+x)*f/16;
  double vel=first?b[id]:(x-b[id])/dt+.5*dt*acc;
  Y+=(u[1]-u[-1])/(2*h);J+=vel;
  E+=.5*vel*vel;
  P+=x*(2+x)*f/64;
  G+=.25*(d[q*L+v]*(u[1]-x)*(u[1]-x)+d[q*L+(v?v-1:L-1)]*(u[-1]-x)*(u[-1]-x))/(h*h);
  double r=!i?0:(i==1?u[nz]-u[-nz]:(8*(u[nz]-u[-nz])-u[2*nz]+m)/6)/(2*dr);
  H+=i?.5*c2*r*r:0;
 }
 double w=6.283185307179586*dr*dr*h*(i?i:.125)/125;
 double a6[6]={E,P,G,H,Y,J*J/125*.5};
 for(int k=0;k<6;k++)atomicAdd(out+(k*38+i)*taps+col,w*a6[k]);
}
