#define EXTERNAL
#include "lattice.cpp"
struct State {double u,p;};
State period(State s,double l,int n,double f){
 double h=.2/n;
 for(int j=0;j<4;j++){
  s.p+=h*g[j]*g[j]*(f-l*s.u);
  s.u+=h*s.p/(g[j]*g[(j+1)%4]);
 }
 return s;
}
double pulse(int kind,int t,int n){
 if(kind==1)return t<n/2?1.:-1.;
 if(kind==2)return 4.*max(0,min(t+1,n-1-t))/n;
 if(kind==3)return t?0.:n;
 return 1.;
}
void modes(){
 double worst=0;
 int count=0;
 for(int n:{2,4,8,16,32,64,128}){
  for(double lam:{.01,.2,1.,6.,5.*n*n,12*(1+K)*n*n}){
   auto obs=eval(lam,1,n);
   double expected[]={obs.box,obs.zero,obs.triangle,obs.kick};
   double c=.5*(period({1,0},lam,n,0).u+period({0,1},lam,n,0).p);
   for(int kind=0;kind<4;kind++){
    State s{};
    for(int t=0;t<n;t++)s=period(s,lam,n,pulse(kind,t,n));
    double x=s.u,y=period(s,lam,n,0).u;
    double z=.5*(x*x+pow(y-c*x,2)/(1-c*c));
    worst=max(worst,abs(z-expected[kind])/expected[kind]);
    count++;
   }
  }
 }
 cout<<"mode count "<<count<<" max relative discrepancy "<<worst<<endl;
 assert(worst<1e-7);
}
void field(int d){
 int n=2,L=2,N=5*n*L,V=1;
 for(int i=0;i<d;i++)V*=N;
 double h=.2/n,vol=pow(L,d);
 vector<State> s(V),eigen(V);
 vector<double> lam(V);
 vector<array<int,12>> link(V);
 for(int i=0;i<V;i++){
  int a=0,m=1;
  for(int j=0;j<d;j++){
   int c=i/m%N;
   double p=2*pi*c/N;
   lam[i]+=6./d*(K*(1-cos(p))+((1+K)*n*n-K)*(1-cos(5*p)));
   for(int l:{-1,1,-5,5})link[i][a++]=i+((c+N+l)%N-c)*m;
   m*=N;
  }
 }
 double worst=0,drift=0;
 for(int t=0;t<66;t++){
  double drive=t<n?1.:0.;
  for(int a=0;a<4;a++){
   for(int i=0;i<V;i++){
    double F=0;
    for(int j=0;j<4*d;j++){
     double w=(j%4<2?K:(1+K)*n*n-K)*3/d;
     F+=w*(s[link[i][j]].u-s[i].u);
    }
    s[i].p+=h*g[a]*g[a]*(F+(i==0?drive/pow(h,d):0.));
   }
   for(auto &v:s)v.u+=h*v.p/(g[a]*g[(a+1)%4]);
  }
  double q=0,mean=0,value=0;
  for(int j=0;j<V;j++){
   eigen[j]=period(eigen[j],lam[j],n,drive);
   q+=pow(eigen[j].u,2)/vol;
   value+=pow(s[j].u,2)*pow(h,d);
   mean+=s[j].p/V;
  }
  worst=max(worst,abs(q-value)/q);
  if(t>=n)drift=max(drift,abs(mean-.8*(1+b*b)*.5/vol));
 }
 cout<<"spatial D "<<d<<" max raw relative error "<<worst<<" mean momentum residual "<<drift<<endl;
 assert(worst<1e-9&&drift<1e-9);
}
int main(){
 cout<<setprecision(14);
 modes();field(2);field(3);
}
