#include "cell.hpp"
M eye(int n){M A(n,V(n));for(int i=0;i<n;i++)A[i][i]=1;return A;}
M mul(const M&A,const M&B){
 int m=A.size();M C(m,V(m));
 for(int i=0;i<m;i++)for(int k=0;k<m;k++)for(int j=0;j<m;j++)C[i][j]+=A[i][k]*B[k][j];
 return C;
}
M adj(const M&A){
 int m=A.size();M C(m,V(m));
 for(int i=0;i<m;i++)for(int j=0;j<m;j++)C[i][j]=conj(A[j][i]);return C;
}
double mismatch(const M&A,Z z){
 double t=0;
 for(int i=0;i<int(A.size());i++)for(int j=0;j<int(A.size());j++)t=max(t,abs(A[i][j]-(i==j?z:Z{})));return t;
}
Z det(M A){
 int n=A.size();Z d=1;
 for(int i=0;i<n;i++){
  int j=i;for(int k=i+1;k<n;k++)if(abs(A[k][i])>abs(A[j][i]))j=k;
  if(j!=i){d=-d;swap(A[i],A[j]);}
  d*=A[i][i];
  for(int k=i+1;k<n;k++){Z t=A[k][i]/A[i][i];for(int u=i;u<n;u++)A[k][u]-=t*A[i][u];}
 }return d;
}
int main(){
 cout<<setprecision(10)<<"m r cell_residual unitary_error loop_error determinant_error reversed_error\n";
 for(int m:{3,5,7,9,11})for(int r=-m/2;r<=m/2;r++)if(gcd(r,m)==1){
  double a=tau/m,res=0,uniterr=0;Z target=cis(-a*inv(m,r));
  // Basis in the genuinely periodic m-by-m supercell with phase only on seams.
  vector<double> X={0,a,a,0},Y={0,0,a,a};
  vector<M>w(4,M(m,V(m*m)));M W=eye(m);
  for(int t=0;t<4;t++){
   for(int j=0;j<m;j++){
    auto e=cell(m,r,X[t],Y[t]+j*a);
    for(int x=0;x<m;x++)for(int y=0;y<m;y++)
     w[t][j][x*m+y]=cis(x*X[t]+y*(Y[t]+j*a))*e.v[x]/sqrt(double(m));
    for(int x=0;x<m;x++)for(int y=0;y<m;y++){
     auto u=[&](int b,int c){return w[t][j][((b+m)%m)*m+(c+m)%m]*cis(m*((b>=m)-(b<0))*X[t]+m*((c>=m)-(c<0))*Y[t]);};
     Z h=(4-e.e[0])*u(x,y)-u(x+1,y)-u(x-1,y)-cis(a*r*x)*u(x,y+1)-cis(-a*r*x)*u(x,y-1);
     res=max(res,abs(h));
    }
   }
   // Independent unitary changes of frame.
   if(t!=0){
    M u(m,V(m*m));for(int j=0;j<m;j++)for(int k=0;k<m;k++){
     Z c=cis(a*j*k+t*(.14*j+.27*k))/sqrt(double(m));
     for(int l=0;l<m*m;l++)u[j][l]+=c*w[t][k][l];
    }w[t]=u;
   }
  }
  for(int t=0;t<4;t++){
   int n=(t+1)%4;M L(m,V(m));
   for(int x=0;x<m;x++)for(int y=0;y<m;y++){
    int u=x*m+y;Z phase=cis(-x*(X[n]-X[t])-y*(Y[n]-Y[t]));
    for(int j=0;j<m;j++)for(int k=0;k<m;k++)L[j][k]+=conj(w[t][j][u])*phase*w[n][k][u];
   }
   // The m singular values are identical by projective covariance.
   double scale=sqrt(real(dot(L[0],L[0])));
   for(auto&row:L)for(auto&z:row)z/=scale;
   uniterr=max(uniterr,mismatch(mul(L,adj(L)),1));
   W=mul(W,L);
  }
  double er=mismatch(W,target),de=abs(det(W)-Z(1)),rev=mismatch(adj(W),conj(target));
  cout<<m<<" "<<r<<" "<<res<<" "<<uniterr<<" "<<er<<" "<<de<<" "<<rev<<"\n";
  if(max({res,uniterr,er,de,rev})>1e-9)return 1;
 }
 for(int r:{0,3}){
  auto e=cell(9,r,tau/18,0);double gap=e.e[1]-e.e[0];cout<<"nonprimitive 9 "<<r<<" folded_gap "<<gap<<"\n";
  if(gap>1e-10)return 1;
 }
}
