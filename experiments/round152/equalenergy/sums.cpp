#include <iostream>
#include <cmath>
#include <iomanip>
#include <vector>
using namespace std;
int main(){
 double width,re,im,k=.20890894205034952,fp;
 int high;double c[5];
 cout<<setprecision(17);
 while(cin>>width>>high>>re>>im>>fp){
  for(double &x:c)cin>>x;
  int M=ceil(15*width),N=2*M+11,R=M+5;
  // Sum over all x and all y,w. Reflection and y/w interchange reduce radial work.
  vector<double> env(3*R*R+1);for(int r=0;r<=3*R*R;r++){
   double d=.2*sqrt(double(r))/width;
   env[r]=d>=3?0:exp(-.5*d*d)*(d>2.5?.5+.5*cos(2*M_PI*(d-2.5)):1.);
  }
  double sign=high?-1.:1.;long double J=0,E=0,W=0;
  for(int x=-M;x<=M;x++){
   int i=(x%5+5)%5;
   double ex=cos(2*M_PI*i/5);
   for(int y=0;y<=M;y++)for(int w=0;w<=y;w++){
    int u=x*x+y*y+w*w;
    double q=env[u]*c[i];if(q==0.)continue;
    double S[3];int t=0;
    for(int j:{1,4,5}){
     double f=(j%2?sign:1.);
     S[t++]=6*q-f*(c[(i+j)%5]*env[u+j*j+2*x*j]+c[(i+5-j)%5]*env[u+j*j-2*x*j]+c[i]*(ex*(env[u+j*j+2*y*j]+env[u+j*j-2*y*j])+(env[u+j*j+2*w*j]+env[u+j*j-2*w*j])));
     if(j==5)S[t-1]-=f*c[i]*(1-ex)*(env[u+j*j+2*y*j]+env[u+j*j-2*y*j]);
    }
    double m=(y?2:1)*(w?2:1);
    if(y!=w){
      // Add exchanged y,w contributions, whose magnetic factor stays in y.
      t=0;
      for(int j:{1,4,5}){
       double f=j%2?sign:1.;
       S[t]+=6*q-f*(c[(i+j)%5]*env[u+j*j+2*x*j]+c[(i+5-j)%5]*env[u+j*j-2*x*j]+c[i]*((j==5?1:ex)*(env[u+j*j+2*w*j]+env[u+j*j-2*w*j])+(env[u+j*j+2*y*j]+env[u+j*j-2*y*j])));
       S[t++]*=.5;
      }
      m*=2;
    }
    W+=m*q*q;
    E+=m*q*(k*S[0]+S[2]);J+=m*q*k*(.8*S[0]+.2*S[1]);
   }
  }
  double e=.002*(E+W*(25*((1-re)*(1-re)+im*im)-fp));
  cout<<e<<" "<<.004*W<<" "<<.004*E<<" "<<.004*J<<" "<<.008*W*im/.2<<"\n";
 }
}
