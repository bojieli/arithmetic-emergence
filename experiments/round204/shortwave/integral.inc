using Profile=array<double,3>;
constexpr int nk=7;
double freq[nk]={0,.5,1,2,4,8,16};
array<Profile,nk> profile(double x){
 array<Profile,nk> out={};
 double r=abs(x);
 if(r>=9.)return out;
 double a=exp(-x*x/18.),d=-x*a/9.,e=a*(x*x/81.-1./9.);
 if(r>7.5){
  double h=M_PI/1.5;
  double w=.5+.5*cos(h*(r-7.5)),w1=-.5*h*sin(h*(r-7.5))*(x>0?1.:-1.),w2=-.5*h*h*cos(h*(r-7.5));
  e=e*w+2*d*w1+a*w2;d=d*w+a*w1;a*=w;
 }
 double sn=0,cs=1;
 for(int i=0;i<nk;i++){
  if(i==1){sn=sin(x*.5);cs=cos(x*.5);}
  if(i>1){double y=cs*cs-sn*sn;sn*=2*cs;cs=y;}
  double k=freq[i];
  out[i]={a*cs,d*cs-k*a*sn,(e-k*k*a)*cs-2*k*d*sn};
 }
 return out;
}
vector<array<double,2>> gauss(int n){
 vector<array<double,2>> points;
 for(int k=1;k<=n;k++){
  double x=cos(M_PI*(k-.25)/(n+.5)),dp=0;
  for(int j=0;j<9;j++){
   double p0=1,p1=x;
   for(int i=2;i<=n;i++){double v=((2*i-1)*x*p1-(i-1)*p0)/i;p0=p1;p1=v;}
   dp=n*(x*p1-p0)/(x*x-1);
   double delta=p1/dp;
   x-=delta;if(abs(delta)<1.e-15)break;
  }
  points.push_back({x,2./((1-x*x)*dp*dp)});
 }
 return points;
}
