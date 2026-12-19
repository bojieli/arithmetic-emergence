#include <iostream>
#include <vector>
#include <array>
#include <string>
#include <algorithm>
using namespace std;
using Z=__int128;
string show(Z v){if(v<0)return "-"+show(-v);if(v<10)return to_string((int)v);return show(v/10)+show(v%10);}
const int n=12,B=6*n+8,M=2*B+1;
Z bin[n+1][n+1],w[n+1][M];
int main(){
 int l[]={-6,-5,-4,-1,1,4,5,6},weight[]={-2,1,3,24,24,3,1,-2};
 w[0][B]=1;bin[0][0]=1;
 for(int d=1;d<=n;d++){
  bin[d][0]=1;for(int j=1;j<=d;j++)bin[d][j]=bin[d-1][j]+bin[d-1][j-1];
  for(int i=B-6*d;i<=B+6*d;i++)for(int k=0;k<8;k++)w[d][i]+=weight[k]*w[d-1][i+l[k]];
 }
 for(int code=0;code<625;code++){
 int f[5]={},g=code;
 for(int j=4;j>=1;j--){f[j]=g%5;g/=5;}
 vector<Z>A(M*M*5),T(A.size());
 auto j=[](int x,int y,int z){return 5*((x+B)*M+y+B)+(z+50)%5;};
 A[j(0,0,0)]=1;A[j(0,0,1)]=-1;
 Z u[13][2][5]={};
 for(int d=1;d<=n;d++){
 int r=min(6*d,6*(n-d)+2);
 for(int x=-r;x<=r;x++)for(int y=-r+abs(x);y<=r-abs(x);y++)for(int z=0;z<5;z++){
 Z value=-156*A[j(x,y,z)];
 for(int k=0;k<8;k++)value+=weight[k]*(A[j(x-l[k],y,z)]+A[j(x,y-l[k],z-l[k]*f[(x+100)%5])]);
 T[j(x,y,z)]=value;
 }
 A.swap(T);fill(T.begin(),T.end(),0);
 for(int h=0;h<2;h++)for(int z=0;z<5;z++)u[d][h][z]=A[j(1-2*h,1,z)];
 }
 cout<<code;
 for(int d=0;d<=n;d++)for(int h=0;h<2;h++)for(int z=0;z<5;z++){
 Z value=0;for(int k=0;k<=d;k++)value+=bin[d][k]*u[k][h][z]*w[d-k][B];
 cout<<" "<<show(value);}
 cout<<"\n";
 }
}
