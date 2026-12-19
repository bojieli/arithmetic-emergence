#include <cstdio>
#include <cmath>
#include <vector>
#include <cstdlib>
using namespace std;
template<int M> int evolve(double h,double dt,double scale){
 const int Q=2*M-1; int el[M];
 int N=lround(1500/h),L=(N+2)*25*M,nt=lround(1100/dt);
 vector<double> now(L),old(L),wave((N+2)*M),a((N+2)*M),b((N+2)*M);
 double A[Q][M],B[Q][M];
 if(fread(A,8,Q*M,stdin)!=Q*M||fread(B,8,Q*M,stdin)!=Q*M)return 1;
 for(auto& v:{&now,&old})for(int i=0;i<N+2;i++)
  if(fread(v->data()+i*M*25,8,25,stdin)!=25)return 2;
 if(fread(el,sizeof(int),M,stdin)!=M)return 4;
 int F=60*M*2*25;
 vector<float> c(F),d(F),e(F),f(F);
 if(fread(d.data(),4,F,stdin)!=F)return 5;
 for(int n=0;n<=nt;n++){
  if(n%20==0){
   c=d;d=e;e=f;
   if(n==0){
    if(fread(d.data(),4,F,stdin)!=F)return 6;
    if(fread(e.data(),4,F,stdin)!=F)return 7;
   }
   if(n+40<=nt&&fread(f.data(),4,F,stdin)!=F)return 8;
  }
  double s=(n%20)*dt;
  double b0=-s*(s-1)*(s-2)/6,b1=(s+1)*(s-1)*(s-2)/2,b2=-(s+1)*s*(s-2)/2,b3=(s+1)*s*(s-1)/6;


  if(n==0&&fread(b.data(),8,(N+2)*M,stdin)!=(N+2)*M)return 3;
  int ns=lround(1/dt);
  if(n%ns==0){
   a=b;
   if(n<nt&&fread(b.data(),8,(N+2)*M,stdin)!=(N+2)*M)return 3;
  }
  double weight=(n%ns)*dt;
  for(int k=0;k<(N+2)*M;k++)wave[k]=(1-weight)*a[k]+weight*b[k];

  if(n%lround(1/dt)==0){
   for(int i=0;i<=lround(330/h);i++)for(int mode=0;mode<M;mode++){
    double val[5]={},wr[5]={},wi[5]={}; double sum=0;
    for(int j=0;j<25;j++){
      int k=mode*25+j;
      double v= i ? now[25*M*i+k]/(i*h) : (mode ? 0 : (1.5*now[25*M+k]-.3*now[50*M+k]+now[75*M+k]/30)/h);
      wr[j/5]+=v*cos(4*M_PI*j/5);wi[j/5]+=v*sin(4*M_PI*j/5);
      sum+=v/25;
    }
    fwrite(wr,8,5,stdout);fwrite(wi,8,5,stdout);fwrite(&sum,8,1,stdout);
   }
  }
  for(int i=1;i<N;i++){
   double r=i*h,g[M][25]={}; int k=i*M*25;
   double u[M][25];
   for(int m=0;m<M;m++)for(int j=0;j<25;j++)u[m][j]=now[k+m*25+j]/r+wave[i*M+m];
   if(i<60){
    for(int m=0;m<M;m++)for(int j=0;j<25;j++){
      int a=(i*M+m)*50+j;
      u[m][j]+=b0*c[a]+b1*d[a]+b2*e[a]+b3*f[a];
      a+=25;
      g[m][j]-=b0*c[a]+b1*d[a]+b2*e[a]+b3*f[a];
    }
   }
   for(int q=0;q<Q;q++){

    double x[25],b[25],v[25];
    for(int j=0;j<25;j++){
     double a=scale;
     for(int m=0;m<M;m++)a+=A[q][m]*u[m][j];
     x[j]=a; b[j]=a*a;
    }
    for(int j=0;j<25;j++){
     int a=j/5,z=j%5;
     v[j]=x[j]*(4*b[j]-b[(j+5)%25]-b[(j+20)%25]-b[5*a+(z+a)%5]-b[5*a+(z+5-a)%5])/16;
    }
    for(int m=0;m<M;m++)for(int j=0;j<25;j++)g[m][j]+=B[q][m]*v[j];
   }
   for(int mode=0;mode<M;mode++){
    int ell=el[mode];
    for(int j=0;j<25;j++){
     int m=k+j+mode*25;
     double l=i>1?now[m-50*M]:(ell%2?1:-1)*now[m];
     double acc=(-l+16*(now[m-25*M]+now[m+25*M])-30*now[m]-now[m+50*M])/(12*h*h)-r*g[mode][j]-ell*(ell+1)*now[m]/(r*r);
     old[m]=n?2*now[m]-old[m]+dt*dt*acc:now[m]+dt*old[m]+.5*dt*dt*acc;
    }
   }
  }
  swap(now,old);
 }
 return 0;
}
int main(int argc,char**argv){
 double h=atof(argv[1]),dt=atof(argv[2]),scale=atof(argv[3]);
 switch(atoi(argv[4])){
 case 5:return evolve<5>(h,dt,scale);
 case 7:return evolve<7>(h,dt,scale);
 case 9:return evolve<9>(h,dt,scale);
 case 11:return evolve<11>(h,dt,scale);
 case 13:return evolve<13>(h,dt,scale);
 }
 return 1;
}
