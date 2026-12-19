#include "modes.hpp"
#include <set>
struct Data{
 M x,p;
 Spectrum s;
 V r0;
 Data(int r,int n){
    Phase a(r,0,0);
    s=a.eig();
    for(int b=0;b<5;b++){
     r0[b]=Wave(s.val[b],a.L5,n).ratio;
     for(int j=0;j<5;j++){
      x[j][b]=s.v[b][j];
      p[j][b]=s.v[b][j]*r0[b];
     }
    }
 }
 void block(const Phase& a,double k){
  // Frozen Peierls parameters. Four explicit microscopic updates with no projection.
  double W=(1+K-k)*a.L5;
  double h=.04*k;
  Z f=h*a.fw,b=h*a.bw;
  F q;for(int j=0;j<5;j++)q[j]=-.04*(k*a.diag[j]+W);
  for(int t=0;t<4;t++){
   auto& u=t%2?p:x;auto& v=t%2?x:p;
   for(int j=0;j<5;j++){
    double d=drive[t]+q[j];
    for(int l=0;l<5;l++)v[j][l]=d*u[j][l]+f*u[(j+1)%5][l]+b*u[(j+4)%5][l]-v[j][l];
   }
  }
 }
 void emit(int r,int n,int len,int rev,int kind){
  for(int j=0;j<5;j++){
   V X,Y;
   for(int i=0;i<5;i++){X[i]=x[i][j];Y[i]=p[i][j];}
   Z return_{};double loss=0,opp=0;
   for(int m=0;m<5;m++){
    Z a=inner(s.v[m],X),b=inner(s.v[m],Y),w=r0[m];
    Z pos=(b-conj(w)*a)/(w-conj(w)),neg=a-pos;
    double scale=imag(w)/imag(r0[j]);
    if(m==j)return_=pos;
    else loss+=scale*norm(pos);
    opp+=scale*norm(neg);
   }
   cout<<kind<<" "<<r<<" "<<n<<" "<<len<<" "<<rev<<" "<<j<<" "<<return_.real()<<" "<<return_.imag()<<" "<<loss<<" "<<opp<<" "<<imag(inner(X,Y))/imag(r0[j])-1<<"\n";
  }
 }
};
int main(){
 cout<<setprecision(17);
 for(int n:{1,2,4,8})for(int r:{1,-1,2,-2})for(int kind:{0,1,2}){
   set<int> lengths;
   if(kind==0){
    for(int B:{128,512,2048,8192,32768})lengths.insert(B*n*n);
    lengths.insert(8192);
   }
   if(kind==1)lengths.insert(8192);
   if(kind==2&&n<=4)lengths.insert(32768*n*n);
   for(int len:lengths)for(int rev:{1,-1}){
    Data d(r,n);
    for(int i=0;i<len;i++){
     int j=rev==1?i:(len-i)%len;
     d.block(Phase(r,tau*j/len,kind),K/(n*n));
    }
    d.emit(r,n,len,rev,kind);cout.flush();
   }
 }
}
