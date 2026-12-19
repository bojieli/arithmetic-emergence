#include <cmath>
#include <cfenv>
#include <iostream>
#include <vector>
#include <algorithm>
#include <cassert>
#include <limits>
using namespace std;
static_assert(numeric_limits<double>::is_iec559 && numeric_limits<double>::digits==53);
int n,j;
vector<double> r;
double d0,e,first;
long tests=0, sums=0;
int maxdepth=0;
double point(double x){
    tests++;
    double a=1,b=0,c=0,d=1; // row vectors of u and previous p
    double y=0,z=first,v=0,det=0,w=1; b=x*first;
    for(double h:r){
        sums++;
        c-=x*a;d-=x*b;
        y+=a*a+h*c*c;
        z+=b*b+h*d*d;
        v+=a*b+h*c*d;
        w+=a*a+b*b+c*c+d*d;
        det=y*z-v*v;
        if(det>2*d0)break;
        a+=(x*h)*c;b+=(x*h)*d;
    }
    // absolute enclosure of determinant of Gram of computed rows
    double trace=y+z;
    double low=max(.0009*trace,det-12e-12*trace*trace);
    double drift=2e-12*(w+2);
    double answer=low/((1+drift)*(1+drift));
    if(!(answer>d0 && isfinite(answer) && trace<1e60)){
        cerr<<"point fail "<<n<<" "<<j<<" "<<x<<" "<<det<<" "<<w<<" "<<d0<<" "<<answer<<endl; exit(1);
    }
    return answer*(1-1e-13);
}
void check(double a,double b,double left,double right,int depth){
    maxdepth=max(depth,maxdepth);
    // stationary interior determinant controls every closer sample
    double q=(b-a)*sqrt(d0)/2;
    if(q<0.11 && min(left,right)>d0*(1+15*q*q+1e-12))return;
    double x=(a+b)*0.5;
    assert(depth<52 && x>a && x<b);
    double mid=point(x);
    check(a,x,left,mid,depth+1); check(x,b,mid,right,depth+1);
}
int main(){
    assert(fegetround()==FE_TONEAREST);
    int last=0,lines=0;
    while(cin>>n>>j>>d0>>e){
        assert(n>0&&n<=2000&&e>0);
        lines++;
        r.clear(); cin>>first; assert(first>.002&&first<5);
        for(int k=0;k<n;k++){
            double q; cin>>q;
            assert(q>.002&&q<5);
            r.push_back(q);
        }
        d0*=1+1e-13;
        check(e,3,point(e),point(3),0);
        if(lines%50==0) cout<<n<<" "<<j<<" "<<tests<<" "<<sums<<" "<<maxdepth<<endl;
        last=n;
    }
    assert(lines==1000);
    cout<<"finished "<<lines<<" columns "<<tests<<" endpoints "<<sums<<" steps "<<maxdepth<<" max depth"<<endl;
}
