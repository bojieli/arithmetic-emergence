#define MOMENT_RUN
#include "pulse.cpp"
#include <array>
using namespace std;
constexpr int horizon=1128, after=2304, n=horizon+1, k=1301;
Vec mu,goal;
// In-place solve J delta = residual, symmetric blocked by rows.
void solve(Vec &J,Vec &b){
 for(int k=0;k<n;k++){
  int imax=k;
  for(int i=k+1;i<n;i++)if(abs(J[i*n+k])>abs(J[imax*n+k]))imax=i;
  if(imax!=k){
   swap(b[k],b[imax]);for(int i=k;i<n;i++)swap(J[k*n+i],J[imax*n+i]);
  }
  auto p=&J[k*n];
  if(abs(p[k])<1e-26){cerr<<"indefinite "<<k<<" pivot "<<p[k]<<"\n";exit(1);}
  for(int j=k+1;j<n;j++){
   auto r=&J[n*j];
   double w=r[k]/p[k];
   b[j]-=w*b[k];
   for(int i=k+1;i<n;i++)r[i]-=w*p[i];
  }
 }
 for(int k=n-1;k>=0;k--){
  for(int i=k+1;i<n;i++)b[k]-=J[k*n+i]*b[i];
  b[k]/=J[k*n+k];
 }
}
Vec multiply(const Vec &v,const Vec &a,int nout){
 Vec d(nout);
 for(int i=0;i<nout;i++){
  double acc=0;
  for(int j=0;j<k;j++)acc+=a[j]*(v[i+j]+v[abs(i-j)])*.5;
  d[i]=acc;
 }
 return d;
}
// Spatial operation at marked indices, complete 10 x 10 x 5 arithmetic graph.
const int J=500;
array<int,8> adj[J];
void init(){
 for(int i=0;i<J;i++){
  int x=i/50,y=i/5%10,z=i%5;
  int t=0;
  for(int d:{1,-1,5,-5}){
   adj[i][t++]=50*((x+d+10)%10)+5*y+z;
   adj[i][t++]=50*x+5*((y+d+10)%10)+(z+x*d+100)%5;
  }
 }
}
// Diagonalize the hidden normalized direction formally using T_j.
// Retain the complete field on the plane and the hidden moments as column j.
void trace(const Vec &target,const Vec &f,bool neutral){
 int s=after+1;
 Vec p(J*s),q(J*s);
 for(int r=0;r<(neutral?5:1);r++)p[r*s]=q[r*s]=1.;
 double e=0,later=0;
 for(int t=0;t<=after;t++){
  if(t==4||t==8||t==256||t==horizon||t==after)cout<<"signal "<<neutral<<" "<<t;
  for(int id:{0,1}){
   double a=0,b=0;
   for(int j=0;j<=t;j++){a+=q[id*s+j]*target[j];b+=q[id*s+j]*f[j];}
   if(t==4||t==8||t==256||t==horizon||t==after)cout<<" "<<a<<" "<<b;
   if(t<=horizon)e=max(e,abs(a-b));else later=max(later,abs(a-b));
  }
  if(t==4||t==8||t==256||t==horizon||t==after)cout<<endl;
  if(t==after)break;
  double c=2+h*h*(.2*log(u[t%4])-.8-7.5);
  for(int i=0;i<J;i++){
   auto v=&q[i*s],w=&p[i*s];
   double *z[8];for(int r=0;r<8;r++)z[r]=&q[adj[i][r]*s];
   for(int j=0;j<=t+1;j++){
    double neighbors=.25*(z[0][j]+z[1][j]+z[2][j]+z[3][j])+
                          z[4][j]+z[5][j]+z[6][j]+z[7][j];
    double axial=(j>0?v[j-1]:0.)+(j<s-1?v[j+1]:0.)+(j==1?v[0]:0.);
    w[j]=c*v[j]-w[j]+h*h*.75*(neighbors+2.5*axial);
   }
  }
  p.swap(q);
 }
 cout<<"temporal "<<neutral<<" "<<e<<" "<<later<<endl;
}
int main(){
 cout<<setprecision(17);
 L=after+2*(k-1);
 auto x=axis(false,false);
 mu=x;
 L=after;goal=join(x,x,.5);
 Vec a(k);a[0]=1.;
 for(int t=0;t<22;t++){
  auto d=multiply(mu,a,n+k-1),fit=multiply(d,a,n);
  double e=0;for(int i=0;i<n;i++)e=max(e,abs(fit[i]-goal[i]));
  cout<<"iter "<<t<<" "<<e<<endl;
  if(e<5e-15)break;
  Vec J(n*k),G(n*n);
  for(int i=0;i<n;i++){
   fit[i]-=goal[i];
   for(int j=0;j<k;j++)J[k*i+j]=d[i+j]+d[abs(i-j)];
   for(int j=0;j<=i;j++){
    double v=0;
    for(int l=0;l<k;l++)v+=J[k*i+l]*J[k*j+l];
    G[n*i+j]=G[n*j+i]=v;
   }
  }
  solve(G,fit);
  for(int i=0;i<n;i++)for(int j=0;j<k;j++)a[j]-=J[k*i+j]*fit[i];
 }
 auto f=multiply(multiply(mu,a,after+k),a,after+1);
 auto e=[&](int l,int r){double u=0;for(int i=l;i<=r;i++)u=max(u,abs(f[i]-goal[i]));return u;};
 cout<<"moments "<<e(0,horizon)<<" "<<e(horizon+1,after)<<endl;
 cout<<"coefficient";for(auto x:a)cout<<" "<<x;cout<<endl;
 init();
 trace(goal,f,false);trace(goal,f,true);
}
