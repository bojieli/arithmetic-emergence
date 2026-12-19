#include <random>
#include <algorithm>
int main(int argc,char**argv){
 int seed=stoi(argv[1]);twist=stoi(argv[2]);
 static Graph a(0);
 mt19937 rng(seed);
 vector<int> id(S);
 for(int i=0;i<S;i++)id[i]=i;
 shuffle(id.begin(),id.end(),rng);
 cout<<setprecision(17);
 for(int v=0;v<8;v++){
  State t{},r{};
  for(int i=0;i<S;i++){cin>>t.u[i];r.u[i]=-t.u[i];}
  if(!cin)abort();
  for(double gamma:{0.,.032}){
   State x{},y{};
   for(int i=0;i<S;i++){x.u[i]=t.u[id[i]];y.u[i]=r.u[id[i]];}
   a.advance(x,0,gamma);a.advance(y,0,gamma);
   Field means{};
   for(int i=0;i<S;i++)means[id[i]]=.5*(x.u[i]+y.u[i]);
   for(double z:means)cout<<z<<" ";
   cout<<"\n";
  }
 }
}
