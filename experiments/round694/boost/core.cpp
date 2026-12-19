#include<cmath>
#include<algorithm>
#include<vector>
#include<cstdio>
#include<cstdlib>
using namespace std;
constexpr int C=125;
int main(int argc,char**argv){
 const double pi=acos(-1.),h=atof(argv[1]),dt=atof(argv[2]),T=atof(argv[3]);int n=lround(800/h)+1;
 int ids[C][5];double seed[2][2][C];
 FILE *f=fopen(argv[4],"rb");
 if(!f||fread(ids,sizeof(ids),1,f)!=1||fread(seed,sizeof(seed),1,f)!=1)return 1;
 vector<double>a(C*n),b(C*n),q(C*n),sig(n);
 for(int i=1;i<n;i++){
    double r=i*h;
    sig[i]=.25*dt*pow(max(0.,(r-400)/400),3);
    for(int c=0;c<C;c++){
       double f1=r*exp(-r*r/9800.),f2=r*exp(-r*r/288.);
       a[c*n+i]=seed[0][0][c]*f1+seed[1][0][c]*f2;
       b[c*n+i]=seed[0][1][c]*f1+seed[1][1][c]*f2;
    }
 }
 int k=lround(212/h)+1;
 vector<double> output(k*C);
 for(int it=0;it<=lround(T/dt);it++){
    double t=it*dt;
    for(double center:{100.,500.,1500.,3000.,30000.,40000.})if(abs(t-center)<=10.){
        for(int c=0;c<C;c++)copy_n(a.data()+c*n,k,output.data()+c*k);
        if(fwrite(output.data(),8,output.size(),stdout)!=output.size())return 2;
    }
    for(int c=0;c<C;c++){
       const double *x=a.data()+c*n;
       for(int i=1;i<n;i++)q[c*n+i]=x[i]*(2+x[i]/(i*h));
    }
    double z[3][11]={},lowest=1;
    for(int c=0;c<C;c++){
       int *e=ids[c];
       double* x=a.data()+c*n,*y=b.data()+c*n;
       auto t0=q.data()+e[0]*n,t1=q.data()+e[1]*n,t2=q.data()+e[2]*n,t3=q.data()+e[3]*n,t4=q.data()+e[4]*n;
       for(int i=1;i<n;i++){
          double R=i*h;
          double u=x[i],pr=i==1?-u:x[i-2],nx=i+2<n?x[i+2]:x[2*n-i-3],fo=i+1<n?x[i+1]:u;
          double m=.125*(4*t0[i]-t1[i]-t2[i]-t3[i]-t4[i]);
          double ll=(16*(fo+x[i-1])-pr-nx-30*u)/(12*h*h);
          double ff=.5*(1+u/R)*m,acc=ll-ff;
          y[i]=it?(2*u-(1-sig[i])*y[i]+dt*dt*acc)/(1+sig[i]):u+dt*(y[i]+.5*dt*acc);
       }
    }
    a.swap(b);
 }
}
