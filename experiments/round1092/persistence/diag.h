__global__ void energy(const double *__restrict__ x,double *__restrict__ old,int nr,int nz,double dh,double dt,bool init,double* e){
 int p=blockIdx.x*blockDim.x+threadIdx.x;
 int n=nr*nz;
 if(p>=nr*nz)return;
 int i=p/nz,j=p%nz;
 if(i>=nr-2||j<2||j>=nz-2){e[p]=0;return;}
 double total=0;
 for(int k=0;k<125;k++){
 int c=k*n+p;
 int a=k/5%5,z=k%5,y=k/25;
 auto fld=[&](int l){double y=x[l*n+p];return y*(2+y);};
 double v=x[c];
 double grad=(1+v)*(4*v*(2+v)-fld(y*25+(k+5)%25)-fld(y*25+(k+20)%25)-fld(((y+1)%5)*25+a*5+(z+a)%5)-fld(((y+4)%5)*25+a*5+(z+5-a)%5))*(1./16);
 const double *q=x+c;
 double zz=16*(q[-1]+q[1])-30*v-q[-2]-q[2];
 double rr;
 if(i==0)rr=2*(32*q[nz]-30*v-2*q[2*nz]);
 else{
  double m=q[i==1?0:-2*nz];
  rr=16*(q[-nz]+q[nz])-30*v-q[2*nz]-m+(8*(q[nz]-q[-nz])-q[2*nz]+m)/i;
 }
 double acc=(zz+rr)*dh-grad;
 double mom=init?old[c]:(v-old[c])/dt+.5*dt*acc;
 double uz=8*(q[1]-q[-1])+q[-2]-q[2];
 double ur=i?8*(q[nz]-q[-nz])+q[i==1?0:-2*nz]-q[2*nz]:0.;
 double f=v*(2+v);
 double a1=f-fld(y*25+(k+5)%25);
 double a2=f-fld(((y+1)%5)*25+a*5+(z+a)%5);
 total+=.5*(mom*mom+(uz*uz+ur*ur)*dh/12)+(a1*a1+a2*a2)/64;
 }
 e[p]=total/125;
}
