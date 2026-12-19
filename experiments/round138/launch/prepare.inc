int launch=1,pad=2;
using Wave=vector<Z>;
void fft(Wave&x,int sign){
 int n=int(x.size());
 for(int i=1,j=0;i<n;i++){
  int bit=n>>1;
  for(;j&bit;bit>>=1)j^=bit;
  j^=bit;
  if(i<j)swap(x[i],x[j]);
 }
 for(int m=2;m<=n;m*=2){
  for(int j=0;j<m/2;j++){
   Z w=polar(1.,sign*tau*j/m);
   for(int k=j;k<n;k+=m){
    Z a=x[k],b=w*x[k+m/2];x[k]=a+b;x[k+m/2]=a-b;
   }
  }
 }
 if(sign>0)for(auto&v:x)v/=n;
}
Z quad(const Pilot&a,double p){
 double lam=K*(a.lambda+4*pow(sin(p*dt*.5),2))+4*h/e/e*pow(sin(2.5*p*dt),2);
 auto tick=[&](double u,double v){
  for(int j=0;j<4;j++){
   double f=g[j],z=g[(j+1)%4];
   v-=dt*f*f*lam*u*(j?1:.5);u+=dt*v/(f*z);
  }
  v-=dt*.5*lam*u;
  return Z(u,v);
 };
 Z l=tick(1,0),b=tick(0,1);
 double ct=.5*(l.real()+b.imag());
 if(abs(ct)>=1||b.real()<=0)abort();
 return Z(.5*(b.imag()-l.real()),-sqrt((1-ct)*(1+ct)))/b.real();
}
Wave prepare(const Pilot&a,int shape,int label){
 int M=1;while(M<pad*N)M*=2;
 Wave x(M),y(M),q(M),out(N);
 double delta=1e-5;
 Z qp=(quad(a,a.wave+delta)-quad(a,a.wave-delta))/(2*delta);
 for(int i=0;i<N;i++){
   double X=(i-L)*dt,z=env(X,shape);
   Z wave=polar(amp,a.wave*X);
   x[M/2+i-L]=wave*z;
   if(launch==0||launch==3){
    out[i]=wave*z*a.quad;
    if(launch==3&&abs(X)<R){
     double fp=-8*X/(R*R)*pow(1-X*X/(R*R),3);
     out[i]-=Z(0,1)*wave*qp*fp;
    }
   }
 }
 fft(x,-1);
 for(int j=0;j<M;j++){
  q[j]=quad(a,tau*(j<=M/2?j:j-M)/(M*dt));
  y[j]=x[j]*q[j];
 }
 fft(y,1);
 double total=0,tail=0,tailPeak=0,maxP=0,box=0,maxbox=0;
 double t1=0,t4=0,t8=0,t16=0,t32=0;
 for(int i=0;i<M;i++){
  double xabs=abs(i-M/2)*dt,v=abs(y[i]);
  total+=v*v;maxP=max(v,maxP);
  if(xabs>=R){tail+=v*v;tailPeak=max(v,tailPeak);}
  if(xabs>=L*dt-14*dt){box+=v*v;maxbox=max(v,maxbox);}
  if(xabs>=R+1)t1=max(v,t1);
  if(xabs>=R+4)t4=max(v,t4);
  if(xabs>=R+8)t8=max(v,t8);
  if(xabs>=R+16)t16=max(v,t16);
  if(xabs>=R+32)t32=max(v,t32);
 }
 for(int i=0;i<N;i++)if(launch==1||launch==2){
  if(launch==2&&abs(i-L)*dt>=R)continue;
  if(i>=14&&i<N-14)out[i]=y[M/2+i-L];
 }
 Wave check(M);
 for(int i=0;i<N;i++)check[M/2+i-L]=out[i];
 fft(check,-1);
 double minus=0,plus=0;
 for(int j=0;j<M;j++){
  Z reverse=(check[j]-q[j]*x[j])/(conj(q[j])-q[j]);
  minus+=norm(reverse);plus+=norm(x[j]-reverse);
 }
 cerr<<setprecision(17)<<label<<" "<<M<<" "<<tail/total<<" "<<tailPeak<<" "<<maxP<<" "<<box/total<<" "<<maxbox<<" "<<minus/plus<<" "<<t1<<" "<<t4<<" "<<t8<<" "<<t16<<" "<<t32<<"\n";
 return out;
}
