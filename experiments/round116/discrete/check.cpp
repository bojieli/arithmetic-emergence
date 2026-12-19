#define VERIFY
#include "solve.cpp"
#include <random>
constexpr double gamma0=.001;
double direct(Model& m,const Field& u,Field& M){
 Field p(m.V),v(m.V);
 m.mean(u,p);
 for(int i=0;i<m.V;i++)v[i]=u[i]-p[i];
 auto c=[](int j){return j<6?K:1.;};
 double a=.04*C/12,energy=0,err=0;
 for(int i=0;i<m.V;i++){
  double mass=0,res=0;
  for(int j=0;j<12;j++){
   int h=m.adj[i][j];double d=v[i]-v[h];mass+=(1-a)*c(j)*d*d;
   for(int k=0;k<12;k++){
    double r=v[i]-v[m.adj[h][k]];
    mass+=a*c(j)*c(k)/C*r*r;
   }
  }
  double s=p[i]-m.lap(p,i)/C;
  M[i]=mass/2;
  double y=-gamma0*M[i]*s/sqrt(1+s*s)-err,t=energy+y;
  err=(t-energy)-y; energy=t;
 }
 return energy;
}
int main(){
 for(int q:{-2,0,1}){
  Model m(12,q,20);
  mt19937 gen(11506+q);
  auto r=[&](){return double(gen())/gen.max()*6-3;};
  Field u(m.V),d(m.V),p(m.V),M(m.V),ww(m.V),Dww(m.V);
  for(double&x:u)x=r();
  m.extra(u);direct(m,u,M);
  for(int i=0;i<m.V;i++)ww[i]=m.w[i]*m.w[i];
  m.D(ww,Dww);
  double md=0,tot=0,source=0;
  for(int i=0;i<m.V;i++){
   md=max(md,abs(M[i]-m.w[i]*m.Lw[i]+.5*Dww[i]));
   tot+=M[i];source+=m.r[i];
  }
  printf("density %d %.17g %.17g %.17g %.17g\n",q,md,*min_element(M.begin(),M.end()),tot,source);
  for(int j=0;j<3;j++){
   for(double&x:d)x=r();
   m.mean(d,p);
   if(!j)d=p;
   if(j==1)for(int i=0;i<m.V;i++)d[i]-=p[i];
   double dot=0;
   for(int i=0;i<m.V;i++)dot-=gamma0*m.r[i]*d[i];
   auto val=[&](double eps){
    for(int i=0;i<m.V;i++)p[i]=u[i]+eps*d[i];
    return direct(m,p,M);
   };
   for(double eps:{.001,.0001,.00001}){
    double fd=(val(eps)-val(-eps))/(2*eps);
    printf("gradient %d %d %.17g %.17g %.17g %.17g\n",q,j,eps,dot,fd,abs(fd/dot-1));
   }
  }
 }
 Model m(12,1);
 Field v(m.V);
 for(int j=0;j<m.N;j++)v[m.idx(0,0,j)]=cos(2*acos(-1.)*j/m.N);
 m.extra(v);
 double leak=0;
 for(int y=16;y<=84;y++)for(int x=0;x<m.X;x++)for(int j=0;j<m.N;j++)leak=max(leak,abs(m.r[m.idx(x,y,j)]));
 printf("range %.17g %.17g %.17g\n",h2*gamma0*Model::rho/(4*C),h2*gamma0*m.r[m.idx(0,15,0)],leak);
}
