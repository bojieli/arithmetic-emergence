#include <bits/stdc++.h>
using namespace std;
using V=array<double,25>;
const double m=.4156269377774533;
const double T[]={1.,.30901699437494745,-.8090169943749475,-.8090169943749475,.30901699437494745};
V flip(const V& x){
 V y=x;
 for(int i=0;i<25;i+=5)for(int j=0;j<5;j++)
 for(int k=0;k<5;k++) y[i+j]-=.8*T[(j-k+5)%5]*x[i+k];
 return y;
}
V force(const V& x){
 V f,b;
 for(int j=0;j<25;j++)b[j]=x[j]*x[j];
 for(int q=0;q<5;q++)for(int z=0;z<5;z++){
  int i=5*q+z;
  f[i]=x[i]*(4*b[i]-b[(i+5)%25]-b[(i+20)%25]-b[5*q+(z+q)%5]-b[5*q+(z-q+5)%5])/16;
 }
 return f;
}
V grad(const V& x,bool rev){
 V f=force(x);
 if(rev){V b=flip(force(flip(x))); for(int j=0;j<25;j++)f[j]=.5*(f[j]+b[j]);}
 return f;
}
double sq(double x){return x*x;}
int main(int argc,char** argv){
 int seed=atoi(argv[1]),rev=atoi(argv[2]),pin=atoi(argv[3]);
 double dx=atof(argv[4]),dt=atof(argv[5]),L=atof(argv[6]);
 int n=round(L/dx);
 vector<V>x(n),p(n),a(n);
 mt19937 gen(seed); normal_distribution<double> norm(0,1);
 int period=atoi(argv[7]); double u[]={1.9021130325903068,.5877852522924738,.5877852522924738,.5877852522924738,.5877852522924738};
 vector<complex<double>>psi(n),psit(n); double total=0;
 for(int j=-round(16*period/256.0);j<=round(16*period/256.0);j++){
  double k=2*M_PI*j/period,w=hypot(k,m);
  auto b=complex<double>(norm(gen),norm(gen))*exp(-.25*sq(k/(m*.15)))/sqrt(w);
  b*=.001/sqrt(1.*period/256); if(!j)b=1.;
  total+=w*std::norm(b);
  for(int i=0;i<n;i++){
   auto c=b*polar(1.,k*i*dx);
   psi[i]+=c;psit[i]+=complex<double>(0,-w)*c;
  }
 }
 for(int i=0;i<n;i++)for(int j=0;j<25;j++){
  auto c=polar(sqrt(2.e-4/m/total)*u[j/5],4*M_PI*(j%5)/5.);
  x[i][j]=1+(psi[i]*c).real();p[i][j]=(psit[i]*c).real();
 }
 for(int s=0;s<=round(2400/dt);s++){
  bool sample=s%int(round(10/dt))==0;
  vector<double> e(n);
  double mean=0,uniform=0;
  for(int i=0;i<n;i++){
    V f=grad(x[i],rev);
    auto &l=x[(i+n-1)%n],&r=x[(i+1)%n],&c=x[i];
    double local=0;
    for(int j=0;j<25;j++){
      double d2=l[j]+r[j]-2*c[j];
      a[i][j]=(16*d2-(x[(i+n-2)%n][j]+x[(i+2)%n][j]-2*c[j]))/(12*dx*dx)-f[j];
      local+=a[i][j];
      if(sample){
        double v=p[i][j]+(s?dt*.5*a[i][j]:0);
        e[i]+=(.5*sq(v)+.25*c[j]*f[j]+(.25*(sq(c[j]-l[j])+sq(c[j]-r[j]))+sq(d2)/24)/sq(dx))/25;
        uniform+=c[j];
      }
    }
    if(pin==2)for(double& v:a[i])v-=local/25;
    if(pin==1)mean+=local;
    if(sample&&s&&pin==2)e[i]-=.125*sq(dt*local/25);
  }
  mean/=25*n;
  if(sample){
    if(pin==1&&s)for(int i=0;i<n;i++)for(int j=0;j<25;j++)
      e[i]+=(-dt*.5*mean*(p[i][j]+dt*.5*a[i][j])+.125*sq(dt*mean))/25;
    double sum=accumulate(e.begin(),e.end(),0.),peak=0;
    for(int i=0;i<n;i++){
     double v=0;for(int j=0;j<round(32/dx);j++)v+=e[(i+j)%n];peak=max(peak,v);
    }
    cout<<setprecision(13)<<s*dt<<" "<<uniform/n/25<<" "<<sum/n<<" "<<peak/sum*L/32<<" "<<inner_product(e.begin(),e.end(),e.begin(),0.)*n/sq(sum)<<"\n";
  }
  for(int i=0;i<n;i++)for(int j=0;j<25;j++){
    p[i][j]+=(a[i][j]-mean)*(s?dt:.5*dt);
    x[i][j]+=dt*p[i][j];
  }
 }
}
