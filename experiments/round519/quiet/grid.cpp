#include <cstdio>
#include <cmath>
#include <vector>
#include <cstdlib>
using namespace std;
inline void graphApply(const double*x,double*y){
 for(int j=0;j<25;j++){int a=j/5,z=j%5;
 y[j]=(4*x[j]-x[(j+5)%25]-x[(j+20)%25]-x[5*a+(z+a)%5]-x[5*a+(z+5-a)%5])/16;
 }}
int main(int argc,char**argv){
 const double h=atof(argv[1]),dt=atof(argv[2]);
 int N=lround(atof(argv[3])/h),L=25*(N+2),nt=lround(atof(argv[4])/dt);
 double Q=atof(argv[5]);
 vector<double> now(3*L),vel(3*L),hist(5*(nt+2)),g(N+2),chi(N+2);
 if(fread(now.data(),8,L,stdin)!=L||fread(vel.data(),8,L,stdin)!=L||fread(hist.data(),8,hist.size(),stdin)!=hist.size())return 1;
 for(int i=0;i<=N;i++){
    g[i]=exp(-.25*dt*pow(fmax(0.,(h*(i-N)+200)/200.),3));
    chi[i]=pow(cos(M_PI/2*fmin(1.,fmax(0.,(i*h-90)/30))),2.);
 }
 for(int n=0;n<=nt;n++){
    double record[10],f=hist[5*n],G=hist[5*n+1],E=0.,M=0.;
    auto dir=[&](int i,int k,int mode){
       if(!mode||!Q)return 0.;
       int index=k-lround(i*h/dt);
       if(index<0)return 0.;
       const double*at=hist.data()+5*index;
       return mode==1?-Q*(at[2]/(i*h)+at[3]):Q*at[4];
    };
    bool output=n%lround(.5/dt)==0;
    if(output){
       double y[10];
       for(int j=0;j<10;j++){int k=(j/5)*2*L+j%5;
          y[j]=(1.5*now[25+k]-.3*now[50+k]+now[75+k]/30)/h;}
       fwrite(y,8,10,stdout);
       for(int j=0;j<5;j++){
          y[j]=(1.5*now[L+25+j]-.15*now[L+50+j]+now[L+75+j]/90)/(h*h);
          y[j+5]=(-13.*now[25+j]/12+2.*now[50+j]/3-now[75+j]/12)/(h*h*h);
       }
       for(int j=0;j<10;j++)record[j]=y[j];

    }
    for(int i=1;i<N-1;i++){
       double r=i*h,ri=1./r,X[25],Y[25],Z[25],a[25],b[25],c[25],U[25],V[25],W[25];
       int k=i*25;
       for(int j=0;j<25;j++){
          double x=X[j]=1+now[k+j]*ri;
          double y=Y[j]=now[k+j+L]*ri;
          double z=Z[j]=now[k+j+2*L]*ri;
          a[j]=x*x-1;b[j]=2*x*y;c[j]=2*x*z+y*y/3;
       }
       graphApply(a,U);graphApply(b,V);graphApply(c,W);
       double corr[3]={};
       if(Q&&g[i]<1.)for(int l=1;l<3;l++)corr[l]=(1-g[i])*(dir(i,n+1,l)-dir(i,n,l))/dt;
       for(int block=0;block<25;block+=5){
          double mx=0.,my=0.;
          for(int j=block;j<block+5;j++){mx+=X[j]/5;my+=Y[j]/5;}
          for(int j=block;j<block+5;j++){
             double F[3]={X[j]*U[j],Y[j]*U[j]+X[j]*V[j]-f*chi[i]*r*(X[j]-mx),
             Z[j]*U[j]+Y[j]*V[j]/3+X[j]*W[j]-f*chi[i]*(r*(Y[j]-my)/3-G*(X[j]-mx))};
             double P[2],dr[2];
             for(int l=0;l<3;l++){
                int m=k+j+l*L;double old=now[m];
                double low=i>1?now[m-50]:(l==1?old:-old);
                double acc=(-low+16*(now[m-25]+now[m+25])-30*old-now[m+50])/(12*h*h)-r*F[l]-(l==1?2*old*ri*ri:0.);
                if(output&&r<150&&l<2){
                   P[l]=vel[m]+(n?.5*dt*acc:0.);
                   dr[l]=(8*(now[m+25]-now[m-25])+low-now[m+50])/(12*h)-old*ri;
                }
                vel[m]=g[i]*(vel[m]+(n?dt:.5*dt)*acc)+corr[l];
             }
             if(output&&r<150){
                E+=.5*(P[0]*P[0]+dr[0]*dr[0])+.25*r*r*a[j]*U[j];
                M+=r/3*(P[0]*P[1]+dr[0]*dr[1]+r*r*X[j]*U[j]*Y[j]);
             }
          }
       }
    }
    if(output){fwrite(&E,8,1,stdout);fwrite(&M,8,1,stdout);fwrite(record,8,10,stdout);}
    for(int j=0;j<3*L;j++)now[j]+=dt*vel[j];
    if(Q)for(int l=1;l<3;l++)for(int i=N-1;i<=N;i++){
       double z=dir(i,n+1,l);
       for(int j=0;j<25;j++)now[l*L+i*25+j]=z;
    }
 }
}
