using C=complex<double>;
struct Channels{ C q[2]{};double mean=0; };
struct Detector{
 double x=0,v=0;
 vector<double> path,speed;
};
Detector trackers[4];
vector<double> previous,earlier;
auto sample=[&](const vector<double>&field,double pos,int width=8) {
 int start=floor(pos/h)+n/2+1-width/2;
 Channels out{};
 for(int i=0;i<width;i++){
   double w=1.,mean=0.;
   for(int j=0;j<width;j++)if(i!=j)w*=(pos-x[start+j])/h/(i-j);
   for(int j=0;j<5;j++)mean+=field[start+i+j*n]/5;
   out.mean+=w*mean;
   for(int j=0;j<5;j++)for(int k=1;k<=2;k++)
    out.q[k-1]+=w*(field[start+i+j*n]-mean)/5.*polar(1.,-2*M_PI*k*j/5);
 }
 return out;
};
auto read=[&](double t,double den) {
 int i=lround(4*t);
 printf("%.10g",t);
 for(int mode=0;mode<4;mode++){
   auto& det=trackers[mode];
   double xp=det.x;
   det.path.push_back(xp);
   Channels r=sample(u,xp);
   double raw=0;
   if(mode<2&&i>=2) {
    double mid=det.path[i-1];
    Channels L=sample(previous,mid-.5),R=sample(previous,mid+.5),a=sample(earlier,mid),b=sample(u,mid);
    for(int j=0;j<2;j++)raw+=.5*B*arg(R.q[j]*conj(L.q[j]))/(2*arg(a.q[j]*conj(b.q[j])));
   }
   if(mode==2){
    Channels a=sample(u,xp,4),b=sample(p,xp,4),L=sample(u,xp-h,4),R=sample(u,xp+h,4);
    for(int j=0;j<2;j++)raw+=.5*B*arg(R.q[j]*conj(L.q[j]))/(2*h*(-imag(b.q[j]/a.q[j])));
   }
   det.speed.push_back(raw);
   double drive=0,margin=1.e3;
   if(mode<2&&i>=18) {
     margin=4*sqrt(B)-abs(det.path[i-17]-xp)-.5-4*h;
     double old=det.v;
     det.v+=(1-exp(-.25/6))*(clamp(det.speed[i-16],-.5,.5)-old);
     drive=det.v+(mode?0:41)*(det.v-old);
   }
   if(mode==2&&i>=12) {
     margin=2*sqrt(B)-abs(det.path[i-8]-xp)-3*h;
     drive=det.speed[i-8]+2.125*(det.speed[i-8]-det.speed[i-12]);
   }
   det.x+=.25*clamp(drive,-.5,.5);
   double loc=0;
   for(int l=0;l<n;l++)if(abs(x[l]-xp)<24)loc+=dens[l];
   printf(" %.16g %.16g %.16g %.16g %.16g %.16g %.16g %.16g %.16g %.16g %.16g",
     xp,real(r.q[0]),imag(r.q[0]),real(r.q[1]),imag(r.q[1]),1+r.mean,rho(t,xp),raw,drive,margin,loc/den);
 }
 earlier.swap(previous);previous=u;
 puts("");
};
