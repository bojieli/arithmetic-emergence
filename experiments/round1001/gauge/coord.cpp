#include <cstdio>
#include <cmath>
#include <cstdlib>
#include <vector>
#include <algorithm>
using namespace std;
using V=vector<double>;
const int N=125;
int main(int argc,char**argv){
 int n=atoi(argv[1]),M=n*N,nr=atoi(argv[3]),m=n/2;double h=atof(argv[2]),dr=96./nr,c=.712768189823743;
 int ids[N][5];V D(M),d(M),u(2*20001*N),U(M),Vt(M),G(M),H(M),F(M),ft(M),prev(M),A(M);
 if(fread(ids,4,N*5,stdin)!=N*5)return 1;
 for(auto p:{&D,&d,&u})if(fread(p->data(),8,p->size(),stdin)!=p->size())return 2;
 double gain=0;
 for(int i=0;i<N;i++)gain+=4*.125/N;
 auto layer=[&](int l){
  double rho=l*dr;
  for(int j=0;j<n;j++){
   int a=j*N;double r=hypot((j-m)*h,rho),x=r/(.02*c),y=x-int(x);
   double b=clamp((96-r)/16.,0.,1.),w=b*b*b*(10+b*(-15+6*b));
   for(int k=0;k<N;k++){
    auto v=&u[int(x)*N+k];
    U[a+k]=w*((1-y)*v[0]+y*v[N]);v+=20001*N;
    Vt[a+k]=w*((1-y)*v[0]+y*v[N]);
   }
  }
  for(int a=N;a<M-N;a++){
   G[a]=(U[a+N]-U[a-N])/(2*h);H[a]=(Vt[a+N]-Vt[a-N])/(2*h);
  }
 };
 double w[N]={},b[N]={},sum[4]={};
 auto weight=[&](int l){return h*dr*dr*(l?l:.125);};
 for(int l=0;l<=nr;l++){
  layer(l);double wt=weight(l);
  for(int j=0;j<n;j++)for(int k=0;k<N;k++){
   int a=j*N+k;
   double z=wt*(G[a]*G[a]+H[a]*H[a]/gain);
   w[k]+=z;b[k]+=D[a]*z;
  }
 }
 for(int k=0;k<N;k++){b[k]/=w[k];fwrite(b+k,8,1,stdout);}
 for(int mode=0;mode<11;mode++){
  V shift(N),res(18),out(N),acc(N);
  for(int k=0;k<N;k++){
   if(mode==2)shift[k]=D[m*N+k];
   if(mode==3||mode==9)shift[k]=b[k];
   if(mode>=4&&mode<8){
    int r=lround((mode==4?96:mode==5?36:mode==6?48:24)/h);
    for(int j=m-r;j<=m+r;j++)shift[k]+=D[j*N+k]/(2*r+1);
   }
  }
  for(int l=0;l<=nr;l++){
   layer(l);double wt=weight(l);
   for(int j=0;j<n;j++)for(int k=0;k<N;k++){
    int a=j*N+k;
    double z=mode==0||mode==1?0:D[a]-shift[k];
    F[a]=U[a]+z*G[a];ft[a]=Vt[a]+z*H[a];if(mode>=9){
      double r=hypot((j-m)*h+z,l*dr),q=r/(.02*c),y=q-int(q);
      double b0=clamp((96-r)/16.,0.,1.),win=b0*b0*b0*(10+b0*(-15+6*b0));
      auto p=&u[int(q)*N+k];
      F[a]=win*((1-y)*p[0]+y*p[N]);p+=20001*N;
      ft[a]=win*((1-y)*p[0]+y*p[N]);
    }
    A[a]=F[a]*(2+F[a]);
   }
   for(int j=0;j<n;j++){
    double den=0,vm=0,odd=0;
    for(int k=0;k<N;k++){
     int a=j*N+k,rev=(n-1-j)*N+k;double x=F[a],f=ft[a],gx=4*A[a],eg=0;
     for(int r=1;r<5;r++){
      double y=A[j*N+ids[k][r]];gx-=y;eg+=(A[a]-y)*(A[a]-y);
     }
     double e=.5*f*f+eg/128;
     res[0]+=wt*.5*f*f;res[1]+=wt*eg/128;
     if(l)res[2]+=.5*h*(l-.5)*c*c*(x-prev[a])*(x-prev[a]);
     if(j<n-1){
      double grad=(F[a+N]-x)/h,sm=(U[a+N]-U[a])/h,conduct=mode==0?c*c:d[a];
      res[3]+=wt*.5*conduct*grad*grad;
      res[4]+=wt*pow(conduct*grad-c*c*sm,2);
      res[5]+=wt*pow(c*c*sm,2);
     }
     double oddx=(x-F[rev])*.5,oddv=(f-ft[rev])*.5;
     res[6]+=wt*(x*x+f*f/gain);
     res[7]+=wt*(oddx*oddx+oddv*oddv/gain);
     res[8]+=wt*((x-U[a])*(x-U[a])+(f-Vt[a])*(f-Vt[a])/gain);
     double z=(j-m)*h;res[9]+=wt*z*(x*x+f*f/gain);
     res[10]+=wt*G[a]*f;
     res[11]+=wt*(G[a]*G[a]+H[a]*H[a]/gain);
     res[12]+=wt*gx*gx*(1+x)*(1+x)/256.;
     out[k]+=wt*((x-U[a])*G[a]+(f-Vt[a])*H[a]/gain);
     acc[k]+=wt*(G[a]*G[a]+H[a]*H[a]/gain);
     den+=x;vm+=f;odd+=oddx;
    }
    res[13]+=wt*(den*den+vm*vm/gain)/N;
    res[14]+=wt*odd*odd/N;
   }
   prev.swap(F);
  }
  for(int k=0;k<N;k++)res[15]+=out[k]*out[k]/acc[k];
  for(int k=0;k<N;k++)out[k]/=acc[k];
  fwrite(res.data(),8,res.size(),stdout);
  fwrite(out.data(),8,N,stdout);
 }
}
