#define CLOCKRUN
#include "probe.cpp"
int main(){
 for(int d:{1,8,32}){
  Model m(d,5);
  for(int r:{-1,2}){
   F mode(m.N);
   for(int i=0;i<m.N;i++){
    int x=i/5/m.W,z=i%5;
    double delta=2*acos(-1.)/5,c=cos(delta);
    mode[i]=(r<0?cos(x*delta):(x?c:1.)*cos(2*delta*z));
   }
   for(double phi:{-.01,0.,.01})for(double beta:{0.,1.})for(double amp:{1e-4,1e-5}){
    F q;
    m.trajectory(mode,beta,phi,amp/d,0,false,1000*d,&q);
    double cross=0,norm=0;
    for(int i=1;i<int(q.size())-1;i++){
     cross+=(q[i+1]+q[i-1])*q[i];norm+=q[i]*q[i];
    }
    double omega=d*acos(cross/(2*norm))/.8;
    printf("%d %d %.2f %.0f %.9g %.17g\n",d,r,phi,beta,amp,omega);
   }
  }
 }
}
