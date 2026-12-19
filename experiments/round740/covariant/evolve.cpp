#define EVOLVE
#include "make.cpp"
#undef main
int main(int argc,char**argv){
 int k=atoi(argv[1]);double h=atof(argv[2]),dt=atof(argv[3]);string prefix=argv[4];
 init(k);
 int n=lround(320/h),stride=lround(1.024/dt);
 vector<double>A((n+4)*C),B(A.size());
 auto x=A.data()+2*C,p=B.data()+2*C;
 FILE* f=fopen((prefix+".bin").c_str(),"rb");
 if(!f)return 1;
 for(auto u:{x,p})for(int j=0;j<n;j++){
   double a[125];if(fread(a,8,125,f)!=125)return 2;
   for(int i=0;i<C;i++)u[j*C+i]=a[25*(i/5)+i%5];
 }
 fclose(f);
 bool naive=argc>5&&string(argv[5])=="naive";
 if(naive){
    for(int j=0;j<n;j++){
     double r=j*h-160,a=.03*exp(-.5*pow(r*mass/5.5,2)),angle=-1.6*mass*r;
     for(int i=0;i<C;i++){
       x[j*C+i]=a*(re[i]*cos(angle)-im[i]*sin(angle));
       p[j*C+i]=-.55*a*(re[i]*sin(angle)+im[i]*cos(angle));
     }
    }
 }
 if(argc>5&&string(argv[5])=="noscalar"){
    for(auto u:{x,p})for(int j=0;j<n;j++){
       double b=0;for(int i=0;i<C;i++)b+=u[j*C+i]/25.;
       for(int i=0;i<C;i++)u[j*C+i]-=b;
    }
 }
 if(n%1000)return 3;
 int skip=lround(.032/dt);
 for(int t=0;t<=80*stride;t++){
  if(t%skip==0){
    double time=t*dt,X=v*time/h+n/2;
    int ix=(int)floor(X)-2;
    double w[6],dw[6];basis(6,X-ix,w,dw);
    double row[7]={time};
    for(int i=0;i<C;i++){
     double a=x[n/2*C+i],b=0;
     for(int j=0;j<6;j++)b+=w[j]*x[(ix+j)*C+i];
     row[1]+=.08*a*re[i];row[2]-=.08*a*im[i];row[3]+=.04*a;
     row[4]+=.08*b*re[i];row[5]-=.08*b*im[i];row[6]+=.04*b;
    }
    fwrite(row,8,7,stdout);
  }
  if(t%stride==0){
   for(int j=0;j<n;j+=n/1000){
    double z[3]={};
    for(int i=0;i<C;i++){double a=x[j*C+i];z[0]+=.08*a*re[i];z[1]-=.08*a*im[i];z[2]+=.04*a;}
    fwrite(z,8,3,stdout);
   }
  }
  extend(x,n,false);step(x,p,h,dt,n,t==0);swap(x,p);
 }
}
