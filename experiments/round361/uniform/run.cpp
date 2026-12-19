#include <array>
#include <vector>
#include <cmath>
#include <iostream>
#include <iomanip>
#include <algorithm>
using namespace std;
using Adj=array<int,6>;
constexpr int L=35,M=L*L*L,N=M*5;
struct Pair{double q,p;};
using V=vector<Pair>;
int main(int argc,char**argv){
 int a=atoi(argv[1]),b=atoi(argv[2]),r=atoi(argv[3]),tw=atoi(argv[4]),phase=atoi(argv[5]),nt=atoi(argv[6]),reverse=atoi(argv[8]);
 double eps=atof(argv[7]),dt=12./nt;
 vector<Adj> ng(N);vector<double> radii(M);
 auto id=[](int x,int y,int w,int z){return ((((w+L)%L)*L+(y+L)%L)*L+(x+L)%L)*5+(z+50)%5;};
 V initial(N);
 for(int x=-17;x<=17;x++)for(int y=-17;y<=17;y++)for(int w=-17;w<=17;w++)for(int z=0;z<5;z++){
 int i=id(x,y,w,z);
 ng[i]={id(x+1,y,w,z),id(x-1,y,w,z),id(x,y+1,w,z+tw*x),id(x,y-1,w,z-tw*x),id(x,y,w+1,z),id(x,y,w-1,z)};
 double R=sqrt(x*x+y*y+w*w);radii[i/5]=R;
 initial[i].q=R<4?pow(cos(M_PI*R/8),2)*cos(2*M_PI*z*r/5):0;
 }
 auto energy=[&](const V&x,bool lin){
 double e=0;
 for(int i=0;i<N;i++){
 double q=x[i].q,h=lin?0:tanh(q);
 e+=.5*exp(2*a*h)*x[i].p*x[i].p;
 for(int k:{0,2,4}){double u=x[ng[i][k]].q;e+=.5*exp(lin?0:b*(h+tanh(u)))*(q-u)*(q-u);}
 }return e;};
 double E=energy(initial,true),norm=0;
 for(auto v:initial)norm+=v.q*v.q;
 if(phase)for(auto&v:initial){v.p=v.q*sqrt(2*E/norm);v.q=0;}
 vector<double> W(N),D(N),I(N);
 auto rhs=[&](const V&x,V&out,bool lin){
 if(!lin)for(int i=0;i<N;i++){
 double h=tanh(x[i].q);D[i]=1-h*h; W[i]=exp(b*h);I[i]=exp(2*a*h);
 }
 for(int i=0;i<N;i++){
 double q=x[i].q,p=x[i].p,lap=0,diff=0;
 for(int j:ng[i]){double h=q-x[j].q;double wt=lin?1:W[i]*W[j];lap+=wt*h;diff+=wt*h*h;}
 if(!lin)out[i]={I[i]*p,-lap-D[i]*(a*I[i]*p*p+.5*b*diff)};
 else{
 out[i]={p,-lap};
 int s=N+i/5;
 if(i%5==0){
 for(int t:{s,s+M}){double v=0;for(int j:ng[i])v+=x[t].q-x[t-i/5+j/5].q;out[t]={x[t].p,-v};}
 }
 out[s].p+=(p*p-2*q*lap)/5;out[s+M].p+=(.5*diff-2*q*lap)/5;
 }
 }
 };
 V work(N+2*M),acc=work,k=work;
 auto run=[&](V&x,bool lin,double h){
 for(int t=0;t<nt;t++){
 for(int s=0;s<4;s++){
 rhs(s?work:x,k,lin);double u=h*(s<2?.5:1),w=h*(s==0||s==3?1:2)/6;
 for(int i=0;i<(int)x.size();i++){
 if(!s)acc[i]=x[i];
 acc[i].q+=w*k[i].q;acc[i].p+=w*k[i].p;
 if(s<3)work[i]={x[i].q+u*k[i].q,x[i].p+u*k[i].p};
 else x[i]=acc[i];
 }
 }
 }
 };
 V free=initial;free.resize(N+2*M);run(free,true,dt);
 double endpoint=0;for(int i=0;i<N;i++)endpoint+=free[i].q*free[i].p;
 vector<double> avg(M);long double mom=0;double de=0,rev=0;
 for(int sign:{1,-1}){
 V x=initial;for(auto&v:x){v.q*=eps*sign;v.p*=eps*sign;}
 double e=energy(x,false);run(x,false,dt);de=max(de,abs(energy(x,false)/e-1));
 for(int i=0;i<N;i++){mom+=x[i].p;avg[i/5]+=x[i].q/(10*eps*eps);}
 if(reverse){run(x,false,-dt);double err=0;for(int i=0;i<N;i++)err+=pow(x[i].q/eps-sign*initial[i].q,2)+pow(x[i].p/eps-sign*initial[i].p,2);rev=max(rev,sqrt(err/(2*E)));}
 }
 double raw=-mom/(2*eps*eps*12*E),corrected=raw-(a-b)*endpoint/(24*E);
 double signal=0,den=0,error=0;
 for(int j=0;j<M;j++)if(radii[j]>=7&&radii[j]<=12){
 double x=free[N+j].q,y=free[N+j+M].q;
 signal+=avg[j]*avg[j];den+=x*x+y*y;error+=pow(avg[j]-a*x-b*y,2);
 }
 cout<<setprecision(13)<<a<<" "<<b<<" "<<r<<" "<<tw<<" "<<phase<<" "<<nt<<" "<<eps<<" "<<raw<<" "<<corrected<<" "<<sqrt(signal/den)<<" "<<sqrt(error/den)<<" "<<de<<" "<<(reverse?rev:-1)<<endl;
}
