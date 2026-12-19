#include <cmath>
#include <iostream>
#include <iomanip>
#include <vector>
using namespace std;
int main(){
 int n;cin>>n;
 vector<vector<double>>A(n,vector<double>(n)),V=A;
 for(int j=0;j<n;j++){
   double x;cin>>x;
   A[j][j]=2.5-.2*log(x);
   for(int s:{1,-1,5,-5})A[j][(j+n+s)%n]=abs(s)==1?-.25:-1;
   V[j][j]=1;
 }
 for(int it=0;it<100;it++){
   bool done=true;
   for(int i=0;i<n;i++)for(int j=i+1;j<n;j++){
      double b=A[i][j];
      if(abs(b)<1e-16)continue;
      done=false;
      double tau=(A[j][j]-A[i][i])/(2*b),t=copysign(1.,tau)/(abs(tau)+hypot(tau,1.));
      double c=1/sqrt(1+t*t),s=t*c;
      A[i][i]-=t*b;A[j][j]+=t*b;A[i][j]=A[j][i]=0;
      for(int k=0;k<n;k++){
         if(k!=i&&k!=j){
           double a=A[k][i],d=A[k][j];
           A[i][k]=A[k][i]=c*a-s*d;
           A[j][k]=A[k][j]=s*a+c*d;
         }
         double a=V[k][i],d=V[k][j];
         V[k][i]=c*a-s*d;V[k][j]=s*a+c*d;
      }
   }
   if(done)break;
 }
 cout<<setprecision(17);
 for(int i=0;i<n;i++){
    cout<<A[i][i];for(int k=0;k<n;k++)cout<<" "<<V[k][i];cout<<"\n";
 }
}
