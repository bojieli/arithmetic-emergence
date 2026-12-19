#include <memory>
long walks(const Graph& a,int source){
 vector<long> p(S);p[source]=1;
 for(int t=0;t<10;t++){
  vector<long> q(S);
  for(int i=0;i<S;i++)for(auto &j:a.to[i])q[j[0]]+=p[i];
  p.swap(q);
 }
 return p[source];
}
int main(){
 auto a=make_unique<Graph>(0),b=make_unique<Graph>(1);
 cout<<setprecision(17);
 for(int i:{0,1})cout<<"walks "<<i<<" "<<walks(*a,i)<<" "<<walks(*b,i)<<endl;
 int i=no(4,3,6,0);
 for(int test:{0,1,2}){
  State s{};
  s.u[i]=.5;
  if(test==1)for(int j=0;j<S;j++){
   s.u[j]=.03*sin(.34*(j%2?j/10:j));s.p[j]=.02*cos(.73*(j%2?j/10:j));
  }
  if(test==2)for(int j=1;j<10;j+=2)s.u[i+j]=.25;
  State t=s;double worst=0,passive=0;
  for(int n=0;n<120;n++){
   if(test==1){
    int j=(n*338+56)%S;
    s.p[j]+=.05*cos(n);t.p[j]+=.05*cos(n);
   }
   a->advance(s,n,.032);b->advance(t,n,.032);
   for(int j=0;j<S;j++){
    worst=max(worst,max(abs(s.u[j]-t.u[j]),abs(s.p[j]-t.p[j])));
    if(j%2)passive=max(passive,abs(s.u[j]));
   }
  }
  cout<<"same "<<test<<" "<<worst<<" "<<passive<<endl;
 }
 for(double gamma:{0.,.032})for(double h:{-.05,.05,-.5,.5,-1.,1.}){
  State s{};s.u[i+1]=h;State t=s;
  for(int n=0;n<40;n++){
   a->advance(s,n,gamma);b->advance(t,n,gamma);
   cout<<"odd "<<gamma<<" "<<h<<" "<<n+1<<" "<<(s.u[i+1]-t.u[i+1])/h<<" "<<(s.u[i]-t.u[i])/(h*h)<<endl;
  }
 }
}
