#include <cmath>
#include <vector>
#include <random>
#include <algorithm>
#include <bitset>
#include <array>
#include <iostream>
#include <iomanip>
#include <numeric>
#include <cassert>
using namespace std;
constexpr int N=4500;
using Graph=vector<vector<int>>;
using Vec=vector<double>;
mt19937 rng(37102);
double rand01(){return rng()/4294967296.;}
int idx(int x,int y,int z,int w){return (((x+10)%10*10+(y+10)%10)*5+(z+10)%5)*9+(w+9)%9;}
Graph build(){
 Graph G(N);
 for(int x=0;x<10;x++)for(int y=0;y<10;y++)for(int z=0;z<5;z++)for(int w=0;w<9;w++){
   G[idx(x,y,z,w)]={idx(x+1,y,z,w),idx(x-1,y,z,w),idx(x,y+1,z+x,w),idx(x,y-1,z-x,w),idx(x,y,z,w+1),idx(x,y,z,w-1)};
 }
 return G;
}
struct Rule{
 Graph G;
 double c,b,a;
 double acceleration(const Vec& x,int i) const {
   double S=0;for(int j:G[i])S+=x[j];
   return c*S-b*x[i]+(x[i]?a*x[i]*log(x[i]*x[i]):0.);
 }
 Vec advance(const Vec& x,const Vec& prev,double dt) const {
   Vec y(N);
   for(int i=0;i<N;i++)y[i]=2*x[i]-prev[i]+dt*dt*acceleration(x,i);
   return y;
 }
};
struct Decoder{
 vector<bitset<N>> neighbors;
 double low=1e9,high=1e9;
 Decoder():neighbors(N){
    for(int i=0;i<N;i++){neighbors[i].set();neighbors[i].reset(i);}
 }
 void observe(const Vec& prev,const Vec& x,const Vec& next){
   bitset<N> active;
   for(int i=0;i<N;i++)active[i]=x[i]!=0.;
   for(int i=0;i<N;i++){
      double y=next[i]+prev[i]-2*x[i];
      if(!x[i] && abs(y)<1e-10)neighbors[i]&=~active;
      if(x[i]==1)low=min(low,y);
      if(x[i]==2)high=min(high,y/2);
   }
 }
 unsigned long long count() const {
   unsigned long long c=0;for(auto& b:neighbors)c+=b.count();return c;
 }
 Rule fit(const Vec& prev,const Vec& x,const Vec& next,double t){
   Graph G(N);
   for(int i=0;i<N;i++)for(int j=0;j<N;j++)if(neighbors[i][j])G[i].push_back(j);
   double S=0,D=0;
   for(int i=0;i<N;i++)if(!x[i]){
     double total=0;for(int j:G[i])total+=x[j];
     S+=total*(next[i]+prev[i]);D+=total*total;
   }
   return {G,S/(D*t*t),-low/(t*t),(high-low)/(log(4.)*t*t)};
 }
};
void single(const Graph& G,const Vec& prev,const Vec& x,const Vec& y,double dt,int mode){
   double M[3][4]={};
   for(int i=0;i<N;i++){
      double row[4]={0.,-x[i],x[i]*log(x[i]*x[i]),(prev[i]+y[i]-2*x[i])/(dt*dt)};
      for(int j:G[i])row[0]+=x[j];
      for(int j=0;j<3;j++)for(int k=0;k<4;k++)M[j][k]+=row[j]*row[k];
   }
   for(int i=0;i<3;i++){
      int idx=i;for(int j=i+1;j<3;j++)if(abs(M[j][i])>abs(M[idx][i]))idx=j;
      swap(M[i],M[idx]);double div=M[i][i];
      if(abs(div)<1e-7){cout<<"singular "<<mode<<"\n";return;}
      for(int j=i;j<4;j++)M[i][j]/=div;
      for(int j=0;j<3;j++)if(j!=i){
         double scale=M[j][i];
         for(int k=0;k<4;k++)M[j][k]-=scale*M[i][k];
      }
   }
   cout<<"single "<<mode<<" "<<M[0][3]<<" "<<M[1][3]<<" "<<M[2][3]<<"\n";
}
double potential(double x,double a){return x?.5*a*x*x*(1-log(x*x)):0;}
struct Stats{
 double E=0,H=0,L=0,nonlin=0;
};
Stats eval(const Rule& R,const Vec& x,const Vec& prev,const Vec& next,double dt){
 Vec p(N);
 for(int i=0;i<N;i++)p[i]=(next[i]-prev[i])/(2*dt);
 double E=0,H=0,L=0,err=0;
 for(int i=0;i<N;i++){
   double X=x[i],Y=next[i],Z=prev[i],KX=R.b*X,KP=R.b*p[i];
   for(int j:R.G[i]){KX-=R.c*x[j];KP-=R.c*p[j];}
   double U=potential(X,R.a),V=potential(Y,R.a),W=potential(Z,R.a);
   double grad=X?-R.a*X*log(X*X):0.;
   double G=KX+grad;
   E+=.5*(p[i]*p[i]+X*KX)+U;
   assert(X!=0);
   H+=p[i]*(KP-R.a*(2+log(X*X))*p[i])/12-G*G/24;
   L+=.5*(pow((Y-X)/dt,2)+Y*KX+U+V);
   err+=.5*(V-W-grad*(Y-Z));
 }
 return {E,E+dt*dt*H,L,err};
}
int main(){
 cout<<setprecision(17);
 Rule source{build(),1.,7.,.1};
 Decoder learner;
 Vec x(N),prev(N),y;
 for(int launch=1;launch<=512;launch++){
    for(int i=0;i<N;i++){x[i]=rand01()<.15?1.+double(rand01()<.5):0.;prev[i]=rand01()-.5;}
    y=source.advance(x,prev,.2);
    learner.observe(prev,x,y);
    if(launch==64||launch==128||launch==256||launch==512)cout<<"count "<<launch<<" "<<learner.count()<<"\n";
 }
 Rule R=learner.fit(prev,x,y,.2);
 int bad=0;
 for(int i=0;i<N;i++){
    auto g=source.G[i];sort(g.begin(),g.end());bad+=g!=R.G[i];
 }
 cout<<"fit "<<bad<<" "<<R.c<<" "<<R.b<<" "<<R.a<<"\n";
 assert(!bad);
 for(int mode=0;mode<5;mode++){
    Vec start(N),vel(N);
    for(int i=0;i<N;i++){
       start[i]=mode==0?1.1:mode==1?1+.07*(2*rand01()-1):.6*(2*rand01()-1);
       vel[i]=mode==0?.12:.3*(2*rand01()-1);
    }
    auto truth=source,model=R;
    if(mode==3){truth.a=model.a=0.;}
    if(mode==4){for(int i=0;i<N;i++)start[i]*=.005;}
    for(int step:{5,10,20}){
      double dt=1./step;
      x=start;
      for(int i=0;i<N;i++)prev[i]=x[i]-dt*vel[i]+.5*dt*dt*truth.acceleration(x,i);
      double E=0,H=0,L=0,P=0,Q=0,D=0,B=0,F=0,A=0,old=0;
      for(int t=0;t<=40*step;t++){
         y=truth.advance(x,prev,dt);
         if(step==5&&t==0)single(source.G,prev,x,y,dt,mode);
         Stats z=eval(model,x,prev,y,dt);
         if(t==0){E=z.E;H=z.H;L=z.L;}
         P=max(P,abs(z.E/E-1));Q=max(Q,abs(z.H/H-1));D=max(D,abs(z.L/L-1));
         if(t)B=max(B,abs((z.L-old-z.nonlin)/L));
         old=z.L;
         for(int i=0;i<N;i++){
            double f=model.acceleration(x,i),diff=f-truth.acceleration(x,i);
            F+=diff*diff;A+=f*f;
         }
         if(t==0||t==step/2||t==step||t==40*step)cout<<"snap "<<mode<<" "<<step<<" "<<dt*t<<" "<<z.E<<" "<<z.H<<" "<<z.L<<"\n";
         x.swap(y);prev.swap(y);
      }
      cout<<"trial "<<mode<<" "<<step<<" "<<E<<" "<<H<<" "<<L<<" "<<P<<" "<<Q<<" "<<D<<" "<<B<<" "<<sqrt(F/A)<<"\n";
    }
 }
}
