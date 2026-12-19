#include "common.hpp"
int main(int argc,char**argv){
 L=atoi(argv[1]);M=atoi(argv[2]);N=2*M+1;
 int step=atoi(argv[3]),zstep=atoi(argv[4]);
 vector<Basis> base(N*N*N);
 for(int x=0;x<N;x++)for(int y=0;y<N;y++){
  double X=q(x)*dt,Y=q(y)*dt;
  for(int j=0;j<5;j++){
   double t,re,im;if(!(cin>>t>>re>>im))abort();
   double l=disp(X)+disp(Y)+k*(2*cos(X)+2*cos(Y)-t);
   for(int z=0;z<N;z++){
    auto r=map4(l+disp(q(z)*dt));auto& b=base[(x*N+y)*N+z];
    Z amp(re,im);
    b.r+=r.u*amp;b.p+=r.p*amp;b.ref+=amp;
    if(j==4)b.phase=r.phase;
   }
  }
 }
 int type,details;
 double wave,s,mu;
 cout<<setprecision(15);
 while(cin>>type>>wave>>s>>mu>>details){
  double om=hypot(mass,c*wave),vel=c2*wave/om,chirp=-om*om*om/(30*c*mass*mass);
  V X(N),U(N),P(N);
  for(int i=0;i<N;i++){
   double p=q(i);
   if(type==0){
    Z alpha(1/(s*s),-mu);
    X[i]=exp(-.5*p*p/alpha)/sqrt(alpha);
    for(int l=-1100;l<1100;l++){
     double Y=l*dt+vel*30;
     if(abs(Y)>=18)continue;
     double f=sq(cos(pi*Y/36)),df=-pi/36*sin(pi*Y/18);
     Z b=polar(1.,wave*Y+.5*chirp*Y*Y-p*l*dt);
     U[i]+=f*b;P[i]+=(-I*(om+vel*chirp*Y)*f-vel*df)*b/H;
    }
    double filter=pow((1+2*cos(p*dt)+2*cos(2*p*dt))/5,24);
    U[i]*=filter;P[i]*=filter;
   }else{
    double phase=type==1?30*hypot(mu,c*p):0;
    double linear=type==1?30*(vel-c2*wave/hypot(mu,c*wave)):0;
    X[i]=polar(exp(-.25*sq(p/s)),phase);
    U[i]=polar(exp(-.25*sq((p-wave)/s)),phase+linear*p);
   }
  }
  V launch(base.size()),out(base.size());
  for(int i=0;i<N;i++)for(int j=0;j<N;j++)for(int z=0;z<N;z++){
   int ix=(i*N+j)*N+z;
   auto &b=base[ix];Z wt=X[i]*X[j];
   if(!type){
    out[ix]=wt*(b.r*U[z]+b.p*P[z]);
    launch[ix]=wt*b.ref*U[z];
   }else{
    launch[ix]=wt*U[z]*(type==2?conj(b.phase):Z(1,0));
    out[ix]=launch[ix]*b.phase;
   }
  }
  Obs val=measure(out,step,zstep),initial{};
  if(details)initial=measure(launch,step,zstep,lround(-vel*30/dt));
  cout<<L<<" "<<M<<" "<<step<<" "<<zstep<<" "<<type<<" "<<wave<<" "<<s<<" "<<mu<<" "<<val.fraction<<" "<<initial.fraction<<" "<<arg(val.center)<<" "<<arg(initial.center)<<endl;
 }
}
