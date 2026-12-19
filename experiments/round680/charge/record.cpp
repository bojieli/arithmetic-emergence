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
 FILE *f=fopen("../../round675/open/init.bin","rb");
 if(!f||fread(ids,sizeof(ids),1,f)!=1||fread(seed,sizeof(seed),1,f)!=1)return 1;
 vector<double>a(C*n),b(C*n),q(C*n),sig(n);
 for(int i=1;i<n;i++){
    double r=i*h;
    sig[i]=.25*dt*pow(max(0.,(r-400)/400),3);
    for(int c=0;c<C;c++){
       double f1=r*exp(-r*r/9800.),f2=r*exp(-r*r/288.);
       a[c*n+i]=seed[0][0][c]*f1+seed[1][0][c]*f2;
       b[c*n+i]=seed[0][1][c]*f1+seed[1][1][c]*f2;
       if(argc>4){
          double phase=atof(argv[4])*r*r/(2*70),om=.41562694;
          double u=a[c*n+i],p=b[c*n+i];
          a[c*n+i]=u*cos(phase)-p/om*sin(phase);
          b[c*n+i]=p*cos(phase)+om*u*sin(phase);
       }
    }
 }
 int every=lround(.25/dt); FILE *data=fopen("source.bin","wb"); vector<double> src(2*n);
 printf("t R E S D H P Q J A U L min\n");
 for(int it=0;it<=lround(T/dt);it++){
    bool read=(it%every==0);
    for(int c=0;c<C;c++){
       const double *x=a.data()+c*n;
       for(int i=1;i<n;i++)q[c*n+i]=x[i]*(2+x[i]/(i*h));
    }
    if(read)fill(src.begin(),src.end(),0);double z[3][11]={},lowest=1;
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
          if(read){src[i]+=R*ff/C;src[i+n]-=4*pi*u/C;} if(read&&R<=200){
             double p=it?(u-y[i])/dt+.5*dt*acc:y[i];
             double dr=(8*(fo-x[i-1])+pr-nx)/(12*h)-u/R;
             double v=t0[i]*m/8;
             double en=.5*(p*p+dr*dr)+v;
             double j=-p*dr;
             lowest=min(lowest,1+u/R);
             for(int l=0;l<3;l++){
                double r=60+60*l;
                double w=clamp((R-r+20)/40,0.,1.);
                double W=4*pi*h/C,chi=W*(.5+.5*cos(pi*w));
                double d=W*pi/80*sin(pi*w);
                double *s=z[l];
                s[0]+=chi*en;s[1]+=chi*R*ff;
                s[2]+=chi*(R*j-u*p);
                s[3]+=d*(R*(en-2*v)+u*dr);
                s[4]+=chi*R*p;s[5]+=d*R*dr;
                s[6]+=d*j;s[7]-=d*u;
                s[8]+=d*R*p;s[9]+=d*R*R*en;
             }
          }
          y[i]=it?(2*u-(1-sig[i])*y[i]+dt*dt*acc)/(1+sig[i]):u+dt*(y[i]+.5*dt*acc);
       }
    }
    if(read){fwrite(src.data(),8,2*n,data);
       for(int l=0;l<3;l++){printf("%.6f %d",it*dt,60+60*l);for(int k=0;k<10;k++)printf(" %.14g",z[l][k]);printf(" %.12g\n",lowest);}
    }
    a.swap(b);
 }
}
