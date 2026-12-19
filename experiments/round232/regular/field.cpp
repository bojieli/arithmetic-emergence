#include "../../round217/nine/tile.inc"
#include <algorithm>
#include <cassert>
#include <vector>
constexpr int L=20,Hn=28,S=L*L*L*Hn;
constexpr double k=K/64,J=1+K-k,e=.125,dt=.025,gamma0=.032;
using Vd=vector<double>;
using Row=array<double,5>;
using Field=vector<Row>;
struct State {Field u=Field(S),p=Field(S);};
int idx(int x,int y,int w,int a){return ((((x+L)%L)*L+(y+L)%L)*L+(w+L)%L)*Hn+a;}
int mod(int z){return (z%5+5)%5;}
struct Links{
 int neighbors[Hn][12]{};
 double weight[Hn][Hn][6]{};
 Links(bool sw){
  vector<pair<int,int>> v;
  for(int i=0;i<8;i++)for(int j=i+1;j<8;j++)v.push_back({i,j});
  for(int i=0;i<Hn;i++){
   auto [a,b]=v[i];int num=0;
   for(int j=0;j<Hn;j++){
    auto [c,d]=v[j];bool q=a==c||a==d||b==c||b==d;
    if(sw&&((a/2==b/2)!=(c/2==d/2)))q=!q;
    if(q&&i!=j){neighbors[i][num++]=j;weight[i][j][1]=1./12;}
   }
   assert(num==12);
  }
  for(int s=2;s<=5;s++)for(int i=0;i<Hn;i++)for(int j=0;j<Hn;j++)
   for(int l:neighbors[i])weight[i][j][s]+=weight[l][j][s-1]/12;
  for(int s:{1,4,5})for(int i=0;i<Hn;i++){
   double sum=0;for(int j=0;j<Hn;j++){
    sum+=weight[i][j][s];assert(abs(weight[i][j][s]-weight[j][i][s])<1e-14);
   }
   assert(abs(sum-1)<1e-14);
  }
 }
 template<class F> void visit(int i,int stride,double rate,F f) const{
  int a=i%Hn,w=i/Hn%L,y=i/Hn/L%L,x=i/Hn/L/L;
  for(int s:{-stride,stride}){
   f(idx(x+s,y,w,a),0,rate);
   f(idx(x,y+s,w,a),mod(x*s),rate);
   int base=idx(x,y,w+s,0);
   if(stride==1)for(int j:neighbors[a])f(base+j,0,rate/12);
   else for(int j=0;j<Hn;j++)f(base+j,0,rate*weight[a][j][stride]);
  }
 }
 double lap(const Vd& a,int i) const{
  double out=0;
  auto add=[&](int j,int,double wt){out+=wt*(a[i]-a[j]);};
  visit(i,1,k,add);visit(i,5,J,add);return out;
 }
 void advance(State& st,int n)const{
  Field v(S),F(S);Vd av(S),src(S),B(S),D(S);
  double gn=g[n%4],gn1=g[(n+1)%4];
  for(int i=0;i<S;i++)for(double z:st.u[i]){av[i]+=.2*z;assert(abs(e*gn*z)<1);}
  for(int i=0;i<S;i++){
   double diff=lap(av,i)/C,t=gn*(av[i]-diff),f=1/sqrt(1+t*t);
   B[i]=t*f;D[i]=gn*f*f*f;src[i]=-pow(e,4)*pow(t,5)/gn;
   for(int l=0;l<5;l++)v[i][l]=st.u[i][l]-diff;
  }
  for(int i=0;i<S;i++){
   double den=0;
   auto add=[&](int j,int shift,double wt){
    for(int z=0;z<5;z++){
     double d=v[i][z]-v[j][(z+shift)%5];
     den+=wt*d*d;F[i][z]+=wt*(B[i]+B[j])*d;
    }
   };
   visit(i,1,.8*k,add);visit(i,4,.2*k,add);
   double mean=.5*D[i]*den;for(double x:F[i])mean+=x;
   src[i]+=.2*gamma0*mean;
  }
  for(int i=0;i<S;i++){
   double f=src[i]-lap(src,i)/C;
   for(double x:F[i])f-=.2*gamma0*x;
   Row l{};
   auto add=[&](int j,int shift,double wt){for(int z=0;z<5;z++)l[z]+=wt*(st.u[i][z]-st.u[j][(z+shift)%5]);};
   visit(i,1,k,add);visit(i,5,J,add);
   for(int z=0;z<5;z++)st.p[i][z]+=dt*(n?1.:.5)*gn*gn/(e*e)*(-l[z]+gamma0*F[i][z]+f);
  }
  for(int i=0;i<S;i++)for(int z=0;z<5;z++)st.u[i][z]+=dt*st.p[i][z]/(gn*gn1);
 }
};
int main(){
 cout<<setprecision(17);
 Links A(false),B(true);
 // Distinct root labels, identical driving rule, not relying on marked alignment.
 int a=idx(7,3,9,0),b=idx(7,3,9,21);
 State s,t;double worst=0;
 for(int n=0;n<6;n++){
  for(int z=0;z<5;z++){
   double x=.24*sin(1.2+z+n)+.14+.07*s.u[a][z],y=.13*cos(.17+2*z+n);
   s.u[a][z]+=x;t.u[b][z]+=.24*sin(1.2+z+n)+.14+.07*t.u[b][z];
   s.p[a][z]+=y;t.p[b][z]+=y;
  }
  A.advance(s,n);B.advance(t,n);
  cout<<n+1;
  for(int z=0;z<5;z++){
   cout<<" "<<s.u[a][z]<<" "<<s.p[a][z];
   worst=max({worst,abs(s.u[a][z]-t.u[b][z]),abs(s.p[a][z]-t.p[b][z])});
  }
  cout<<endl;
 }
 cout<<"max discrepancy "<<worst<<endl;assert(worst<2e-12);
 // Two opposite counter values eliminate the initial mean and expose a single edge.
 for(auto G:{&A,&B}){
  State f;
  int src=idx(7,3,10,1);
  f.u[src][0]=1;f.u[src][1]=-1;G->advance(f,0);
  double val=.5*(f.u[a][0]-f.u[a][1]);
  cout<<"marked "<<val<<endl;
  assert(abs(val-(G==&A?.02*k/(12*r):0.))<1e-15);
 }
}
