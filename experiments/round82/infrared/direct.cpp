#include <vector>
#include <cmath>
#include <iostream>
#include <algorithm>
#include <iomanip>
using namespace std;
int main(int argc,char**argv){
 int n=atoi(argv[1]),ppm=atoi(argv[2]);double amp=atof(argv[3]),h=.19671567867310397;
 vector<double>a(n+10),b(n+10),s(n);
 for(int i=0;i<n;i++){
   s[i]=sin(2*acos(-1.)*i/n);
   a[i+5]=b[i+5]=(i%2?-1:1)*84.7944954564049*(1+ppm*1e-6)+amp*s[i];
 }
 double peak=0;
 for(int t=1;t<=24576;t++){
   for(int i=0;i<5;i++){a[i]=a[i+n];a[n+5+i]=a[5+i];}
   double c=0;
   for(int i=5;i<n+5;i++){
    double u=a[i];
    double f=.25*(a[i-1]+a[i+1])+a[i-5]+a[i+5]-5*a[n+10-i]+u*(.1*log(max(1e-100,u*u))-8.5);
    b[i]=2*u-b[i]+h*h*f;
   }
   for(int i=1;i<n/2;i++)c+=(b[i+5]-b[n+5-i])*s[i];
   peak=max(peak,abs(c*2/n/amp));
   if(t%4096==0)cout<<setprecision(17)<<t<<" "<<peak<<" "<<c*2/n<<endl;
   swap(a,b);
 }
}
