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
 int every=1;
 printf("t R E S D H P Q J A U L body extra endpoint D2 min\n");
 for(int it=0;it<=lround(T/dt);it++){
    bool read=(it%every==0 && it*dt>=30000);
    for(int c=0;c<C;c++){
       const double *x=a.data()+c*n;
       for(int i=1;i<n;i++)q[c*n+i]=x[i]*(2+x[i]/(i*h));
    }
    double z[3][17]={},lowest=1;
    for(int c=0;c<C;c++){
       int *e=ids[c];
       double* x=a.data()+c*n,*y=b.data()+c*n;
       auto t0=q.data()+e[0]*n,t1=q.data()+e[1]*n,t2=q.data()+e[2]*n,t3=q.data()+e[3]*n,t4=q.data()+e[4]*n;
       double vs[256]={},as[256]={};
       for(int i=1;i<n;i++){
          double R=i*h;
          double u=x[i],pr=i==1?-u:x[i-2],nx=i+2<n?x[i+2]:x[2*n-i-3],fo=i+1<n?x[i+1]:u;
          double m=.125*(4*t0[i]-t1[i]-t2[i]-t3[i]-t4[i]);
          double ll=(16*(fo+x[i-1])-pr-nx-30*u)/(12*h*h);
          double ff=.5*(1+u/R)*m,acc=ll-ff;
          if(read&&R<=230){
             double p=it?(u-y[i])/dt+.5*dt*acc:y[i];
             vs[i]=p;as[i]=acc;double dr=(8*(fo-x[i-1])+pr-nx)/(12*h)-u/R;
             double v=t0[i]*m/8;
             double en=.5*(p*p+dr*dr)+v;
             double j=-p*dr;
             lowest=min(lowest,1+u/R);
             for(int l=0;l<3;l++){
                double r=80+40*l;
                double a0=clamp((r+40-R)/80,0.,1.),b0=1-a0;
                double a2=a0*a0,b2=b0*b0,a4=a2*a2,b4=b2*b2;
                double W=4*pi*h/C;
                double chi=W*a4*a0*(126+a0*(-420+a0*(540+a0*(-315+70*a0))));
                double d=W*(630./80.)*a4*b4;
                double *s=z[l];
                s[0]+=chi*en;s[1]+=chi*R*ff;
                s[2]+=chi*(R*j-u*p);
                s[3]+=d*(R*(en-2*v)+u*dr);
                s[4]+=chi*R*p;s[5]+=d*R*dr;
                s[6]+=d*j;s[7]-=d*u;
                s[8]+=d*R*p;s[9]+=(chi-R*d)*acc*acc;
             }
          }
          y[i]=it?(2*u-(1-sig[i])*y[i]+dt*dt*acc)/(1+sig[i]):u+dt*(y[i]+.5*dt*acc);
       }
       if(read){
        for(int i=1;i*h<=200;i++){
          double R=i*h;
          auto T=[&](const double* u){return R*(8*(u[i+1]-u[i-1])+(i==1?-u[i]:u[i-2])-u[i+2])/(12*h);};
          double vx=vs[i],ac=as[i],TU=T(x),TV=T(vs),TA=T(as);
          for(int l=0;l<3;l++){
            double r=80+40*l;
            double a0=clamp((r+40-R)/80,0.,1.),a2=a0*a0,a4=a2*a2;
            double chi=(4*pi*h/C)*a4*a0*(126+a0*(-420+a0*(540+a0*(-315+70*a0))));
            auto s=z[l];
            s[10]-=chi*(ac*TU+vx*TV);
            s[11]-=chi*ac*TA*dt*dt/4;
            s[12]-=chi*(ac*TV+vx*TA)*dt*dt/4;
            s[13]-=chi*vx*TU;
          }
        }
       }
    }
    if(read){
       for(int l=0;l<3;l++){printf("%.6f %d",it*dt,80+40*l);for(int k=0;k<14;k++)printf(" %.14g",z[l][k]);printf(" %.12g\n",lowest);}
    }
    a.swap(b);
 }
}
