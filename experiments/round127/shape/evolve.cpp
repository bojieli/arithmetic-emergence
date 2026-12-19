#define main scan_main
#include "scan.cpp"
#undef main
void evolve(Model&w,D N,int l,int c,int factor,D dt){
 int n=w.n;w.setup(l);for(auto &off:w.off)off*=factor;
 D om2=w.bottom(c);
 int end=factor==1?640:ceil(10/sqrt(-om2));
 if(factor>1)assert(om2<0);
 Mode z=w.translation(),mom(n);
 if(l==2)for(int i=1;i<=n;i++){D r=i*w.h;z.x[i]*=r*exp(-r*r/(24*24));z.y[i]=0;}
 D norm=sqrt(w.dot(z,z));for(int i=1;i<=n;i++){z.x[i]/=norm;z.y[i]/=norm;}
 Mode ref=z;
 auto potential=[&](D step)->D{
  D sum=0;
  for(int i=1;i<n;i++){
   D x=w.diag[i]*z.x[i]+w.off[i]*z.y[i]-w.k*(z.x[i-1]+z.x[i+1]);
   D y=w.diag2[i]*z.y[i]+w.off[i]*z.x[i]-w.k*(z.y[i-1]+z.y[i+1]);
   if(!step)sum+=x*z.x[i]+y*z.y[i];
   else {mom.x[i]-=step*x;mom.y[i]-=step*y;}
  }
  D y=w.diag2[n]*z.y[n]-w.k*z.y[n-1];
  if(!step)sum+=y*z.y[n];else mom.y[n]-=step*2*y;
  return sum*w.h;
 };
 auto kinetic=[&](D step)->D{
  D sum=0;
  for(int i=1;i<n;i++){
   D x=w.diag[i]*mom.x[i]-w.k*(mom.x[i-1]+mom.x[i+1]);
   D y=c*c*mom.y[i];if(!step)sum+=x*mom.x[i]+y*mom.y[i];else {z.x[i]+=step*x;z.y[i]+=step*y;}
  }
  if(!step)sum+=.5*c*c*mom.y[n]*mom.y[n];else z.y[n]+=step*c*c*mom.y[n];
  return sum*w.h;
 };
 D en=potential(0),scaled=0,maxe=0,maxnorm=0,disp=0,late=0,measure=0,project=0;
 int steps=lround(end/dt),sample=lround(1/dt);
 for(int t=0;t<=steps;t++){
  if(t%sample==0){
   D mixed=0;
   for(int i=1;i<n;i++)mixed+=2*w.h*w.off[i]*z.x[i]*z.y[i];
   D energy=potential(0)+kinetic(0);
   scaled=max(scaled,abs(energy-en)/(abs(en)+energy-mixed+abs(mixed)));
   D drift=abs(energy-en)/abs(en);assert(isfinite(drift));maxe=max(maxe,drift);
   D amp=sqrt(w.dot(z.x,z.x)+w.dot(mom.x,mom.x));maxnorm=max(maxnorm,amp);
   project=w.dot(z,ref);
   if(factor==1)disp=max(disp,abs(project-cos(sqrt(om2)*t*dt)));
   else if(t/sample==end/2)late=amp;
   if(t==steps&&factor>1)measure=log(amp/late)/(end-end/2);
  }
  if(t==steps)break;
  potential(.5L*dt);kinetic(dt);potential(.5L*dt);
 }
 cout<<N<<" "<<w.h<<" "<<l<<" "<<c<<" "<<factor<<" "<<dt<<" "<<end<<" "<<om2<<" "<<maxe<<" "<<maxnorm<<" "<<project<<" "<<(l==1?disp:0)<<" "<<measure<<" "<<scaled<<endl;
}
int main(){
 ifstream f("../../round126/dynamic/profiles.txt");Profile p;
 cout<<setprecision(10)<<"N h ell c cross dt time omega2 max_rel_energy_change max_wave_norm projection_end translation_error rate scaled_drift\n";
 while(p.read(f))for(D h:{.4L,.2L}){
  Model w(160,h,p);w.newton();
  for(int c:{1,4}){
   for(int l:{1,2})evolve(w,p.N,l,c,1,h*h/8);
   evolve(w,p.N,1,c,2,h*h/8);
   if(p.N==1&&c==4&&h==.2L)for(int f:{1,2})evolve(w,p.N,1,c,f,h*h/32);
  }
 }
}
