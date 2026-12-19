#include <cstdio>
#include <algorithm>
#include <vector>
using namespace std;
int P,n;
struct Poly{int a[16]={}; int deg()const{int i=n;while(i>=0&&!a[i])i--;return i;}};
int inv(int x){for(int i=1;i<P;i++)if(x*i%P==1)return i;__builtin_trap();}
Poly gcdp(Poly a, Poly b){
 while(b.deg()>=0){
  int l=b.deg(),u=inv(b.a[l]);
  while(a.deg()>=l){
   int j=a.deg()-l,q=a.a[j+l]*u%P;
   for(int i=0;i<=l;i++)a.a[j+i]=(a.a[j+i]-q*b.a[i]%P+P)%P;
  }
  swap(a,b);
 }
 return a;
}
Poly advance(Poly a,Poly b,int val){
 Poly p;
 for(int i=0;i<=n;i++)p.a[i]=((i?a.a[i-1]:0)+val*a.a[i]+P-b.a[i])%P;
 return p;
}
Poly characteristic(const vector<int>&f,int r,int k){
 Poly a,b,c,d;a.a[0]=d.a[0]=1;
 int t[16];t[0]=1;for(int j=1;j<n;j++)t[j]=t[j-1]*r%P;
 for(int x:f){
  int j=(x+k)%n,v=(2*P-t[j]-t[(n-j)%n])%P;
  Poly aa=advance(a,b,v),cc=advance(c,d,v);b=a;d=c;a=aa;c=cc;
 }
 for(int i=0;i<=n;i++)a.a[i]=(a.a[i]+d.a[i])%P;
 a.a[0]=(a.a[0]+2*P-2)%P;
 return a;
}
int main(){
 for(n=5;n<=11;n+=2){
  if(n==9)continue;
  vector<int> f(n);long count=0,aff=0,unresolved=0;
  auto test=[&](){
   bool linear=true;for(int i=0;i<n;i++)linear&=f[i]==(i*f[1])%n;
   linear&=f[1]!=0;
   ++count;aff+=linear;
   for(int prime:{11,29,31,41,43,71,113,211,281,331,421,463,617,661,881}){
    if((prime-1)%n)continue;
    P=prime;for(int z=2;z*z<=P;z++)if(P%z==0)__builtin_trap();int r=2;
    for(;r<P;r++){int t=1;for(int i=0;i<n;i++)t=t*r%P;if(t==1)break;}
    if(r==P)__builtin_trap();
    auto g=characteristic(f,r,0);
    for(int j=1;j<n&&g.deg()>0;j++)g=gcdp(g,characteristic(f,r,j));
    if(linear){if(g.deg()!=n)__builtin_trap();return;}
    if(g.deg()==0)return;
   }
   if(unresolved++<10){for(auto i:f)printf("%d ",i);puts("");}
  };
  if(n<11){
   long total=1;for(int j=1;j<n;j++)total*=n;
   for(long i=0;i<total;i++){long t=i;for(int j=1;j<n;j++){f[j]=t%n;t/=n;}test();}
  }else{
   for(int i=0;i<n;i++)f[i]=i;
   do{test();}while(next_permutation(f.begin()+2,f.end()));
  }
  printf("n %d tested %ld affine %ld unresolved %ld\n",n,count,aff,unresolved);
 }
}
