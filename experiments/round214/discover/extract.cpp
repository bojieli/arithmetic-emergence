#include <fstream>
#include <vector>
#include <algorithm>
#include <iostream>
using namespace std;
int main(int argc,char**argv){
 int n,P=argc>1?stoi(argv[1]):24;
 ifstream f("inputs.bin",ios::binary);f.read((char*)&n,4);
 vector<unsigned char> h(n*P);
 vector<int> y(n*32*P);
 vector<unsigned> mask(n*P);
 for(int p=0;p<P;p++){
  f.read((char*)&h[n*p],n);
  f.read((char*)&y[n*32*p],4*n*32);
  for(int i=0;i<n;i++){
   unsigned b=1u<<h[n*p+i];
   for(int a=0;a<32;a++)if(y[(32*p+a)*n+i]>0)b|=1u<<a;
   mask[i*P+p]=b;
  }
 }
 if(!f)return 3;
 for(int i=0;i<n;i++){
  vector<int> supp;
  for(int j=0;j<n;j++)if(i!=j){
   int p=0;while(p<P&&(mask[i*P+p]&(1u<<h[n*p+j])))p++;
   if(p==P)supp.push_back(j);
  }
  cout<<i;
  for(int j:supp){
   vector<int> val;
   for(int p=0;p<P;p++){
    int b=h[p*n+j];
    if(b==h[p*n+i])continue;
    int c=0;for(int a:supp)c+=b==h[p*n+a];
    if(c==1)val.push_back(y[(32*p+b)*n+i]);
   }
   sort(val.begin(),val.end());
   cout<<" "<<j<<" "<<(val.empty()?-1:val[val.size()/2]);
  }
  cout<<"\n";
 }
}
