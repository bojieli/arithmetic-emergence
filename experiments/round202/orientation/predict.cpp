#include <vector>
#include "tile.inc"
using Mode=array<Z,25>;
int main(){
 int d,len,m,b,q;
 double left,right;
 const double delta=tau/5,c=sqrt(H*(1+K)*(1+r*r)/2),rad=1.35;
 cout<<setprecision(17);
 while(cin>>d>>len>>m>>q>>b>>left>>right){
  int L=len*5*d,B=L/2;
  double e=1./d,h=.2*e,k=K*e*e,J=1+K-k;
  vector<Mode>A(L),Bv(L),P(L),Q(L);
  using V4=array<double,4>; vector<V4> z(L),v(L),f(L);
  Z phase[5];for(int i=0;i<5;i++)phase[i]=polar(1.,delta*m*q*i);
  for(int w=0;w<L;w++)for(int dir:{-1,1}){
   double X=(w-B)*h-dir*(3*m+(dir<0?left:right));
   if(abs(X)>=rad)continue;
   double u=tau*X/(4*rad),s=cos(u),f0=s*s*s*s,df=-tau/rad*s*s*s*sin(u);
   if(dir<0){A[w][0]=f0;P[w][0]=-c*df/H;}
   else for(int x=0;x<5;x++){
    int j=5*x+b;
    Z rot=polar(1.,delta*((w-B)%5));
    Bv[w][j]=rot*f0;Q[w][j]=rot*(c*df/H);
   }
  }
  for(int n=0;n<=64*d;n++){
   if(n%d==0)for(int w=B-2;w<=B+2;w++)for(auto a:z[w])cout<<a<<" ";
   if(n==64*d)break;
   double gn=g[n%4],dt=(n?.2:.1)*e*gn*gn/(e*e);
   for(int w=0;w<L;w++){
    V4 src{};
    for(int i=0;i<25;i++){
     int x=i/5,y=i%5;
     Z a=A[w][i],b0=Bv[w][i],la{},lb{};
     auto add=[&](int W,int j,Z rot,double u,double t){
      Z da=a-rot*A[W][j],db=b0-rot*Bv[W][j];
      la+=u*da;lb+=u*db;
      src[0]+=t*norm(da);src[1]+=t*norm(db);
      Z mix=conj(da)*db;src[2]+=2*t*mix.real();src[3]-=2*t*mix.imag();
     };
     for(int l:{-1,1}){
      add(w,5*((x+5+l)%5)+y,1.,k,k);
      add(w,5*x+(y+5+l)%5,l>0?phase[x]:conj(phase[x]),k,k);
      add((w+l+L)%L,i,1.,k,.8*k);
      add((w+4*l+L)%L,i,1.,0,.2*k);
      add((w+5*l+L)%L,i,1.,J,0);
     }
     P[w][i]-=dt*la;Q[w][i]-=dt*lb;
    }
    for(int i=0;i<4;i++)f[w][i]=src[i]*gn/100;
   }
   for(int w=0;w<L;w++)for(int j=0;j<4;j++){
    auto lap=[&](const vector<V4>&X){return 2*(k+J)*X[w][j]-k*(X[(w+1)%L][j]+X[(w-1+L)%L][j])-J*(X[(w+5)%L][j]+X[(w-5+L)%L][j]);};
    v[w][j]+=dt*(-lap(z)+f[w][j]-lap(f)/C);
   }
   double u=h/(gn*g[(n+1)%4]);
   for(int w=0;w<L;w++){
    for(int i=0;i<25;i++){A[w][i]+=u*P[w][i];Bv[w][i]+=u*Q[w][i];}
    for(int j=0;j<4;j++)z[w][j]+=u*v[w][j];
   }
  }
  cout<<endl;
 }
}
