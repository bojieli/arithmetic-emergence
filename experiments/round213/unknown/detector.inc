#include <algorithm>
constexpr int ticks=140;
using History=array<double,ticks+1>;
struct Mode{double e1,e5;int parity,mult;};
struct Shape{int length,wrap;vector<Mode> entries;};
struct Parameter{double stiffness,step;};
vector<Shape> shapes;
void setup(){
 int count;cin>>count;vector<Mode> modes(count);
 for(auto &m:modes)cin>>m.e1>>m.e5>>m.parity>>m.mult;
 int size;cin>>size;
 for(int i=0;i<size;i++){
  int length;cin>>length;
  for(int q:{0,1}){
   Shape s{length,q,{}};
   for(auto &m:modes){
    for(int j=0;2*j+q*m.parity<=length;j++){
     int n=2*j+q*m.parity;double phase=tau*n/(2*length);
     s.entries.push_back({m.e1+2-2*cos(phase),m.e5+2-2*cos(5*phase),0,(n==0||n==length?1:2)*m.mult});
    }
   }
   shapes.push_back(move(s));
  }
 }
}
History trace(const Shape&s,Parameter a){
 const double k=a.stiffness/64,b=1+a.stiffness-k;
 int M=s.entries.size();vector<double> x(M,1),p(M),freq(M),wt(M);
 for(int i=0;i<M;i++){
  auto &m=s.entries[i];
  freq[i]=64*a.step*a.step*(k*m.e1+b*m.e5);
  wt[i]=m.mult/(1000.*s.length);
 }
 History y{};y[0]=1.;
 for(int t=0;t<ticks;t++){
  double fac=g[t%4]*g[t%4]*(t==0?.5:1.),dr=1/(g[t%4]*g[(t+1)%4]);
  for(int i=0;i<M;i++){p[i]-=fac*freq[i]*x[i];x[i]+=dr*p[i];}
  double s0=0,s1=0,s2=0,s3=0;int i=0;
  for(;i+3<M;i+=4){s0+=x[i]*wt[i];s1+=x[i+1]*wt[i+1];s2+=x[i+2]*wt[i+2];s3+=x[i+3]*wt[i+3];}
  for(;i<M;i++)s0+=x[i]*wt[i];
  y[t+1]=s0+s1+s2+s3;
 }
 return y;
}
array<double,2> initial(const Graph& graph,Parameter a,double amp){
 params(a.stiffness,a.step);
 State u{};int m=no(5,5,W/2,0);u.u[m]=amp;
 Graph &graph0=const_cast<Graph&>(graph);
 graph0.advance(u,0,.032);double y=u.u[m]/amp;
 graph0.advance(u,1,.032);return {y,u.u[m]/amp};
}
Parameter moments(const History& y){
 double H=2*r*(1-y[1]),M=2*r*(y[2]-y[1]-(y[1]-1)/r+H)-H*H;
 double T=H/6,u=M/(T*T);
 double q=(16-sqrt(max(0.,256-56*(8-u))))/28;
 double stiffness=q*64/(1-64*q);
 return {stiffness,sqrt(T/(64*(1+stiffness)))};
}
Parameter newton(Graph& graph,Parameter a,const History& y,double amp){
 auto v=initial(graph,a,amp),b=initial(graph,{a.stiffness+1e-6,a.step},amp),c=initial(graph,{a.stiffness,a.step+1e-8},amp);
 double l=(b[0]-v[0])*1e6,h=(b[1]-v[1])*1e6,m=(c[0]-v[0])*1e8,n=(c[1]-v[1])*1e8;
 double d=l*n-h*m,e=y[1]-v[0],f=y[2]-v[1];
 return {a.stiffness+(n*e-m*f)/d,a.step+(l*f-h*e)/d};
}
void choose(const History& y,Parameter a){
 double first=1e99,second=1e99;int w=-1,q=-1;
 for(auto &s:shapes){
  auto v=trace(s,a);
  double err=0;for(int t=3;t<=ticks;t++)err=max(err,abs(y[t]-v[t]));
  if(err<first){second=first;first=err;w=s.length;q=s.wrap;}
  else if(err<second)second=err;
 }
 cout<<a.stiffness<<" "<<a.step<<" "<<w<<" "<<q<<" "<<first<<" "<<second-first<<" "<<int(first<2e-6&&second-first>2e-6)<<" ";
}
int main(int argc,char **argv){
 setup();cout<<setprecision(17);
 if(argc>1){
  for(auto &s:shapes){for(double x:trace(s,{K,.025}))cout<<x<<" ";cout<<endl;}
  return 0;
 }
 W=30;S=W*1000;Graph graph(0);
 History y{};
 while(cin>>y[0]){
  for(int i=1;i<=ticks;i++)cin>>y[i];
  double amp=y[0];for(double &v:y)v/=amp;
  Parameter f=moments(y),h=f;
  for(int i=0;i<2;i++)h=newton(graph,h,y,amp);
  choose(y,{K,.025});choose(y,f);choose(y,h);cout<<endl;
 }
}
