// Exact integer word balls via unions of vertical intervals. Abort on any gap.
#include <algorithm>
#include <vector>
#include <iostream>
#include <cassert>
#include <utility>
#include <cstdlib>
using namespace std;
using I=pair<int,int>;
int main(){
 constexpr int R=256,N=2*R+5;
 int periods[]={1,8,64,512,4096,0};
 const I nil={10000000,-10000000};
 vector<I> a(N*N,nil),b(a);
 auto ix=[](int x,int y){return (x+R+2)*N+y+R+2;};
 a[ix(0,0)]={0,0};
 long long old[]={1,1,1,1,1,1};
 cout<<"r,m1,m8,m64,m512,m4096,full,maxZ\n0,1,1,1,1,1,1,0\n";
 for(int r=1;r<=R;r++){
    long long cur[6]={};
    for(int x=-r;x<=r;x++){
      int k=r-abs(x);
      for(int y=-k;y<=k;y+=2){
        I t[4]={a[ix(x+1,y)],a[ix(x-1,y)],a[ix(x,y-1)],a[ix(x,y+1)]};
        t[2].first+=x;t[2].second+=x;t[3].first-=x;t[3].second-=x;
        sort(t,t+4);I v=t[0];assert(v.first<=v.second);
        for(int j=1;j<4;j++)if(t[j].first<=t[j].second){
          assert(t[j].first<=v.second+1); v.second=max(v.second,t[j].second);}
        assert(v.first+v.second==x*y);
        b[ix(x,y)]=v;
        int count=v.second-v.first+1;
        for(int j=0;j<6;j++)cur[j]+=periods[j]?min(count,periods[j]):count;
      }
    }
    cout<<r;
    for(int j=0;j<6;j++){cout<<","<<(old[j]+cur[j]);old[j]=cur[j];}
    const auto c=b[ix(0,0)];
    cout<<","<<(r%2?a[ix(0,0)].second:c.second)<<"\n";
    swap(a,b);
 }
}
