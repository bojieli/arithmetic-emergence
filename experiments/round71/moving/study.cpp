#include <cmath>
#include <vector>
#include <iostream>
#include <iomanip>
#include <array>
#include <random>
#include <algorithm>
using namespace std;
using V=vector<double>;
double f(double x){return x*(.1*log(max(1e-100,x*x))-1.1);}
double osc(double t){
 int n=int(abs(t)*256)+1;double x=1,v=0,h=t/n;
 while(n--){double a=f(x),b=f(x+h*v/2),c=f(x+h*v/2+h*h*a/4),d=f(x+h*v+h*h*b/2);
 x+=h*v+h*h*(a+b+c)/6;v+=h*(a+2*b+2*c+d)/6;}return x;
}
int main(int argc,char**argv){
 cout<<setprecision(17);
 V lam(150);for(auto&x:lam)cin>>x;
 double v=atof(argv[1]),phase=atof(argv[2]),floorv=atof(argv[3]);
 int F=atoi(argv[4]),N=atoi(argv[5])*5*F,sweep=atoi(argv[6]);
 int nt=2400*F;double dt=.2/F,D=1.01*F*F-.01,L=dt*N,gam=1/sqrt(1-v*v/1.01);
 V p(N),u(N),q(N),cc(N),ss(N),energy(N),diag((size_t)N*nt),center(nt+1),ini,vel,prior;
 for(int i=0;i<N;i++){
    cc[i]=cos(2*M_PI*i/N);ss[i]=sin(2*M_PI*i/N);
    for(int j=0;j<2;j++){double w=dt*remainder(i,N),t=-dt*j;
       (j?p:u)[i]=osc(gam*(t-v*w/1.01)+phase)*exp(-.05*pow(gam*(w-v*t),2)/1.01);}
 }
 vector<int> stops={300*F,600*F,1200*F,2400*F};
 for(int t=-300*F;t<=nt;t++){
    double re=0,im=0,total=0;int nFloor=0;
    for(int i=0;i<N;i++){
        double x=u[i],b=u[(i+1)%N],d=u[(i+5)%N],l=.1*log(max(floorv,x*x));
        q[i]=2*x-p[i]+(1./(F*F))*(-(.06+.08*D)*x+.01*(b+u[(i+N-1)%N])+.04*D*(d+u[(i+N-5)%N])+.04*x*l);
        if(t>=0 && t<nt)diag[(size_t)t*N+i]=l-(x*x>floorv?.8:1.)-2*(D+.25);
        if(x*x<floorv/(6.72e-5*6.72e-5))nFloor++;
        energy[i]=pow((q[i]-p[i])/(2*dt),2)+.25*pow(b-x,2)+D*pow(d-x,2)+x*x*(1.1-l);
        total+=energy[i];re+=cc[i]*energy[i];im+=ss[i]*energy[i];
    }
    if(t>=0){
       double c=L*atan2(im,re)/(2*M_PI);
       if(t>0)c=center[t-1]+remainder(c-center[t-1],L);
       center[t]=c;
       if(t==0){ini=u;prior=p;vel.resize(N);for(int i=0;i<N;i++)vel[i]=(q[i]-p[i])/(2*dt);}
       if(t%F==0){
         double core=0;
         for(int i=0;i<N;i++)if(abs(remainder(i*dt-c,L))<=5)core+=energy[i];
         cout<<"C "<<t/F<<" "<<c<<" "<<core/total<<" "<<total<<" "<<nFloor<<"\n";
       }
    }
    p.swap(u);u.swap(q);
 }
 V mask(N),local(N);
 for(int i=0;i<N;i++)mask[i]=abs(remainder(i*dt-center[0],L))<=5;
 mt19937_64 rng(71873);normal_distribution<double> normal;
 vector<V> inputs;
 for(int j=0;j<12;j++){
    V z(2*N);
    for(int i=0;i<N;i++)if(mask[i]){
        z[i]=j==0?ini[i]:j==1?vel[i]:normal(rng);
        z[N+i]=j<2?0.:normal(rng);
    }
    inputs.push_back(z);
 }
 #include "audit.inc"
 auto run=[&](int k,int j){
    double lamk=lam[k];V h(N),b(N),nxt(N);double norm0=0;
    for(int i=0;i<N;i++){
       h[i]=inputs[j][i];b[i]=inputs[j][N+i];norm0+=h[i]*h[i]+b[i]*b[i];
    }
    auto calc=[&](int i,const double* r){b[i]+=dt*(.25*(h[(i+N-1)%N]+h[(i+1)%N])+D*(h[(i+N-5)%N]+h[(i+5)%N])+(r[i]-lamk)*h[i]);nxt[i]=h[i]+dt*b[i];};
    int step=0;double floorLeak=0;
    for(int t=0;t<nt;t++){
       auto r=diag.data()+(size_t)t*N;
       if(j==2 && k==71){
          double leak=0,tot=0;
          for(int i=0;i<N;i++){
             if(r[i]+.8+2*(D+.25)<.1*log(floorv/(6.72e-5*6.72e-5)))leak+=h[i]*h[i];
             tot+=h[i]*h[i]+b[i]*b[i];
          }
          floorLeak=max(floorLeak,sqrt(leak/tot));
       }
       for(int i=0;i<5;i++)calc(i,r);
       for(int i=5;i<N-5;i++){
           b[i]+=dt*(.25*(h[i-1]+h[i+1])+D*(h[i-5]+h[i+5])+(r[i]-lamk)*h[i]);nxt[i]=h[i]+dt*b[i];
       }
       for(int i=N-5;i<N;i++)calc(i,r);
       h.swap(nxt);
       if(t+1==stops[step]){
          double tot=0,core=0;
          for(int i=0;i<N;i++){
             double s=h[i]*h[i]+b[i]*b[i];tot+=s;
             if(abs(remainder(i*dt-center[t+1],L))<=5)core+=s;
          }
          cout<<"R "<<k<<" "<<j<<" "<<step<<" "<<sqrt(norm0)<<" "<<sqrt(tot)<<" "<<sqrt(core)<<" "<<floorLeak<<"\n";
          step++;
       }
    }
 };
 for(int k=0;k<150;k++){
   bool sel=k==0||k==1||k==2||k==69||k==71||k==atoi(argv[7]);
   if(sel || sweep==2)for(int j=0;j<12;j++)run(k,j);
   else if(sweep)run(k,2);
 }
}
