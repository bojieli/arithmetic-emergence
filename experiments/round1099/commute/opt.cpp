#include <algorithm>
#include <cmath>
#include <iostream>
using namespace std;
int q[3][1500];double r[3][1500];
double score(int i,int cut,double x) {
 int n=500*(i+1);
 double y=0,z=0,v=0,d=0,d0=0;
 for(int j=n-1;j>=0;--j){
 double t=r[i][(j+n-cut)%n];d0+=t;
 y+=t*(1+x*(2*v+t*x*z));v+=x*t*z;d+=t*z+y;
 z+=1+x*(x*y-2*v);v-=x*y;
 }
 return (d/(n*d0)-1)/(x*x);
}
int main(){
 int s;cin>>s;int count=0;
 for(int g=0;g<125;g++){
 for(int i=0;i<3;i++)for(int j=0;j<500*(i+1);j++){cin>>q[i][j];r[i][j]=400./q[i][j];}
 int best=0;double hi=-1e30;
 for(int k=0;k<=s;k+=2){
 double lo=1e30;
 for(int i=0;i<3&&lo>hi;i++)for(double x:{.0001,.001,.002,.003,.004,.005,.006,.008,.010,.014,.018,.024}){
 lo=min(lo,score(i,k,x));if(lo<=hi)break;
 }
 if(lo>hi)hi=lo,best=k;
 }
 cerr<<g<<" "<<best<<" "<<hi<<endl;
 count+=hi>0;
 for(int i=0;i<3;i++){int n=500*(i+1);cout<<n<<" "<<g;for(int j=0;j<n;j++)cout<<" "<<q[i][(j+n-best)%n];cout<<endl;}
 }
 cerr<<"passed "<<count<<endl;
}
