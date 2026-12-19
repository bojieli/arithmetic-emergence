#include <cmath>
#include <numeric>
#include <iostream>
#include <iomanip>
#include <vector>
using namespace std;
using V=vector<double>;
const double K=.20890894205034952;
struct Edge{int j,b;double w;};
void run(int m,int q,int L,int alt,int d,int j,double A,double g,int start=0){
 int N=(alt&&L%2?6:5)*L,H=N*N;
 vector<vector<Edge>> graph(H);
 auto id=[&](int x,int y){return ((x+N)%N)*N+(y+N)%N;};
 for(int x=0;x<N;x++)for(int y=0;y<N;y++)
 for(int r:{1,-1,L,-L}){
  double w=abs(r)==1?K:1;
  graph[id(x,y)].push_back({id(x+r,y),0,w});
  graph[id(x,y)].push_back({id(x,y+r),((r*q*(alt?x%2:x))%m+m)%m,w});
 }
 auto T=[&](int i,const V& v){double u=0;for(auto e:graph[i])u+=e.w*(v[i]-v[e.j]);return v[i]-u/(12*(1+K));};
 V x(m*H),pr(m*H),nx(m*H),R(H),U(H),S(H),f(H);
 x[start]=A;x[j]=-A;
 double peak=0;
 for(int tick=1;tick<=(d?d:2);tick++){
  int r=(tick-1)%4;double a=.2*log((r==0||r==3)?84.79318771573914:35.209983648649875)-.8;
  for(int i=0;i<H;i++)U[i]=accumulate(x.begin()+m*i,x.begin()+m*(i+1),0.)/m;
  for(int i=0;i<H;i++){S[i]=T(i,U);f[i]=S[i]/sqrt(1+S[i]*S[i]);}
  for(int i=0;i<H;i++){
   double w=0;
   for(int z=0;z<m;z++){
    int p=i*m+z;double l=a*x[p],B=0,M=0;
    for(auto e:graph[i]){
     int h=e.j;double dx=x[p]-x[h*m+(e.b+z)%m],dc=dx-U[i]+U[h],ds=S[i]-S[h];
     l+=e.w*(-dx+g*(f[i]+f[h])*dc);
     M+=.5*e.w*(ds*ds+dc*dc);
     B+=e.w*(f[i]+f[h])*ds;
    }
    nx[p]=2*x[p]-pr[p]+.04*l;
    w+=g*(B+M/pow(1+S[i]*S[i],1.5))-pow(S[i],5);
   }
   R[i]=w/m;
  }
  for(int i=0;i<H;i++){
   double c=.04*T(i,R);
   for(int z=0;z<m;z++){double val=(nx[m*i+z]+=c);peak=max(peak,abs(val));}
  }
  swap(x,pr);swap(nx,x);
  if(!d){
   if(tick==2){
    int p=m*id(1,1);
    double mu=accumulate(x.begin()+p,x.begin()+p+m,0.)/m,v=0;
    for(int z=0;z<m;z++)v+=pow(x[p+z]-mu,2);
    cout<<start<<' '<<j<<' '<<v<<'\n';
   }
   continue;
  }
  for(int h:{d-2,d-1}){
   int p=m*id(h,1);double mu=accumulate(x.begin()+p,x.begin()+p+m,0.)/m,v=0;
   for(int z=0;z<m;z++)v+=pow(x[p+z]-mu,2);
   double unit=sqrt(2.)*A*pow(.04*K,tick);
   if(d==L&&h==d-1&&tick==3)unit/=K;
   cout<<m<<' '<<q<<' '<<L<<' '<<alt<<' '<<d<<' '<<j<<' '<<A<<' '<<g<<' '<<tick<<' '<<h<<' '<<sqrt(v)<<' '<<sqrt(v)/unit<<' '<<peak<<'\n';
  }
 }
}
int main(int argc,char**){
 cout<<setprecision(17);int m,q,L,alt,d,j;
 while(cin>>m>>q>>L>>alt>>d>>j){
 if(argc>1){for(int a=0;a<m;a++)for(int b=a+1;b<m;b++)run(m,q,L,alt,0,b,.1,.032,a);continue;}
 for(double A:{.1,.05})for(double g:{0.,.032})run(m,q,L,alt,d,j,A,g);}
}
