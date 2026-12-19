#include <array>
#include <vector>
#include <cmath>
#include <queue>
#include <iomanip>
#include <iostream>
#include <algorithm>
using namespace std;
using V=vector<double>;
void trial(int m,int W,bool high=false){
 int N=m*m*5*W;
 auto id=[&](int x,int y,int z,int w){return ((((x+m)%m)*m+(y+m)%m)*5+(z+m)%5)*W+(w+W)%W;};
 vector<array<int,6>> G(N);
 for(int x=0;x<m;x++)for(int y=0;y<m;y++)for(int z=0;z<5;z++)for(int w=0;w<W;w++)
  G[id(x,y,z,w)]={id(x+1,y,z,w),id(x-1,y,z,w),id(x,y+1,z+x,w),id(x,y-1,z-x,w),id(x,y,z,w+1),id(x,y,z,w-1)};
 vector<int> D(N,-1),ports;
 queue<int> Q; Q.push(0);D[0]=0;
 while(!Q.empty()){
  int i=Q.front();Q.pop();
  if(D[i]<=3)ports.push_back(i);
  for(int j:G[i])if(D[j]<0){D[j]=D[i]+1;Q.push(j);}
 }
 V prev(N),u(N),a(N),p(N),pulse(N),b(N),last(N),tan(N),c(N),v(N),plain(N),d(N);
 pulse[0]=tan[0]=plain[0]=1;
 double back=.5,old=.5;
 for(int i=0;i<N;i++)prev[i]=u[i]=high?2.:.5+1.5*exp(-D[i]*D[i]/6.);
 for(int t=0;t<=29;t++){
  double diff=0,tot=0;
  for(int i=0;i<N;i++){diff+=(tan[i]-plain[i])*(tan[i]-plain[i]);tot+=plain[i]*plain[i];}
  cout<<m<<" "<<W<<" "<<t<<" "<<sqrt(diff/tot)<<" "<<back;
  for(int l=0;l<=2;l++)cout<<" "<<u[l]<<" "<<tan[l];
  for(int i:ports)cout<<" "<<pulse[i]<<" "<<u[i]<<" "<<tan[i]<<" "<<plain[i];
  cout<<"\n";
  if(t==29)break;
  double s=1.728+.004*log(back*back);
  for(int i=0;i<N;i++){
   double X=0,Y=0,Z=0,H=0;
   for(int j:G[i]){X+=u[j];Y+=pulse[j];Z+=tan[j];H+=plain[j];}
   double R=.004*log(u[i]*u[i]);
   a[i]=(1.72+R)*u[i]-prev[i]+.04*X;
   b[i]=1.72*pulse[i]-p[i]+.04*Y+(pulse[i]?.004*pulse[i]*log(pulse[i]*pulse[i]):0.);
   c[i]=(1.728+R)*tan[i]-last[i]+.04*Z;
   d[i]=s*plain[i]-v[i]+.04*H;
  }
  prev.swap(u);u.swap(a);p.swap(pulse);pulse.swap(b);last.swap(tan);tan.swap(c);v.swap(plain);plain.swap(d);
  double f=(1.96+.004*log(back*back))*back-old;old=back;back=f;
 }
}
int main(){cout<<setprecision(17);int m,W;while(cin>>m>>W)trial(abs(m),W,m<0);}
