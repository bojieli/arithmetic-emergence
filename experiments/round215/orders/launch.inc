#include <algorithm>
#include <random>
#include <fstream>
int main(int argc,char**argv){
 int seed=stoi(argv[1]); twist=stoi(argv[2]);int wrap=stoi(argv[3]);
 static Graph a(wrap);
 mt19937 rng(seed);
 vector<int> id(S);
 for(int i=0;i<S;i++)id[i]=i;
 shuffle(id.begin(),id.end(),rng);
 ofstream ans("key.txt");
 for(int i=0;i<S;i++){
  ans<<id[i]<<" ";
  for(int j=0;j<6;j++)ans<<id[a.to[i][j][0]]<<" ";
  ans<<id[i/M*M+(i+1)%M]<<"\n";
 }
 ans.close();
 ofstream f("inputs.bin",ios::binary);f.write((char*)&S,sizeof(int));
 for(int part=0;part<24;part++){
  vector<unsigned char> group(S);for(auto &v:group)v=rng()%32;
  f.write((char*)group.data(),S);
  for(int b=0;b<32;b++){
   State t{},r{};
   for(int i=0;i<S;i++)if(group[id[i]]==b){t.u[i]=.01;r.u[i]=-.01;}
   a.advance(t,0,.032);a.advance(r,0,.032);
   vector<int> data(S);
   for(int i=0;i<S;i++)data[id[i]]=lround(1e6*((t.u[i]-r.u[i])/.02-(group[id[i]]==b)));
   f.write((char*)data.data(),S*sizeof(int));
  }
 }
}
