#define main simmain
#include "sim.cpp"
#undef main
#include <random>
// Undirected edge expression evaluated directly from the counter averages.
double potential(Model& m,Field v){
 Field avg(m.V),b(m.V);
 m.mean(v,avg);
 for(int i=0;i<m.V;i++){
  double L=0;
  for(int j=0;j<12;j++)L+=(j<6?K:H)*(avg[i]-avg[m.adj[i][j]]);
  v[i]-=L/C;
  double s=avg[i]-L/C;
  b[i]=s/sqrt(E*E+s*s);
 }
 long double total=0;
 for(int i=0;i<m.V;i++)for(int j=0;j<12;j+=2){
  int l=m.adj[i][j];
  double d=v[i]-v[l];
  total+=.5*(j<6?K:H)*(b[i]+b[l])*d*d;
 }
 return -G*total;
}
int main(){
 gap=2;G=.001;
 Model m(9,12,1);
 mt19937 gen(581);
 for(double eps:{1.,.03125}){
  E=eps;K=.20890894205034952*eps*eps;H=1+.20890894205034952-K;
  Field v(m.V),dv(m.V),p(m.V),n(m.V);
  for(int i=0;i<m.V;i++){
   v[i]=E*.1*(gen()*2./gen.max()-1.);
   dv[i]=E*(.5+gen()/double(gen.max()));
  }
  m.extra(v);
  long double calc=0;
  for(int i=0;i<m.V;i++)calc-=G*m.r[i]*dv[i];
  for(double h:{.0001,.00001,.000001}){
   for(int i=0;i<m.V;i++){p[i]=v[i]+h*dv[i];n[i]=v[i]-h*dv[i];}
   double measured=(potential(m,p)-potential(m,n))/(2*h);
   printf("%.8g %.8g %.15g %.15g %.8g\n",eps,h,double(calc),measured,abs(measured/double(calc)-1));
  }
 }
}
