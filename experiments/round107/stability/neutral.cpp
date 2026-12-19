// Compile following series.cpp up to its main function.
constexpr int N=1800;
int main(){
 double amp,mu;
 if(scanf("%lf%lf",&amp,&mu)!=2)return 2;
 const double eps=1e-5,pi=acos(-1.);
 const double lam=4*K*pow(sin(pi/N),2)+4*pow(sin(5*pi/N),2);
 const double s=beta(lam),t=beta(C-lam);
 vector<double> f(N),rms(32769);
 for(int i=0;i<N;i++)f[i]=sin(2*pi*i/N);
 for(int mode=0;mode<4;mode++){
  vector<double> z(2*N),v(2*N);
  double u=mode==0?1:mode==1?h*s/2:0,m=mode==2?1:mode==3?h*t/2:0;
  for(int i=0;i<2*N;i++){
   int x=i%N,sg=(i/N+x)%2?-1:1;
   double q=(u+sg*m)*f[x]*eps;
   z[i]=mu+sg*amp+q;
   v[i]=mu+sg*amp+(mode%2?-q:q);
  }
  double ux=u,mx=m;
  for(int k=1;k<=32768;k++){
   double uc=0,mc=0;
   for(int i=0;i<2*N;i++){
    int x=i%N,y=(i+N)%(2*N),b=i-x;
    double z0=z[i];
    double l=K*(z[b+(x+1)%N]+z[b+(x+N-1)%N]-2*z0)
      +z[b+(x+5)%N]+z[b+(x+N-5)%N]-2*z0+4*(1+K)*(z[y]-z0);
    v[i]=2*z0-v[i]+.04*(l+z0*(.2*log(abs(z0))-1));
    if(k%4==0||k%4==3){
     double a=f[x]*v[i];uc+=a;mc+=(x+i/N)%2?-a:a;
    }
   }
   v.swap(z);
   uc/=N*eps;mc/=N*eps;
   if(k%4==0){
    double a=(uc+ux)/2,b=(uc-ux)/(h*s),c=(mc+mx)/2,d=(mc-mx)/(h*t);
    rms[k]+=(a*a+b*b+c*c+d*d)/4;
   }
   ux=uc;mx=mc;
  }
 }
 double peak=0;
 for(int k=4;k<=32768;k+=4){
  peak=max(peak,sqrt(rms[k]));
  if(k==4096||k==32768)printf("%d %.17g %.17g\n",k,peak,sqrt(rms[k]));
 }
}
