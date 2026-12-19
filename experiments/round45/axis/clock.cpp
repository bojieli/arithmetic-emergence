#include <vector>
#include <cmath>
#include <iostream>
#include <iomanip>
#include <string>
#include <algorithm>
using namespace std;
const double pi=acos(-1.),a=.1;
using V=vector<double>;
double logs(double x){return a*log(max(1.e-100,x*x));}
struct Model{
    string name;
    int n;
    vector<vector<int>> g;
    V tag;
    vector<V> history;
    int M;
    Model(string key,int count=4096):name(key),n(name=="path"?7:5),g(n),tag(n),M(count){
        for(int i=0;i<n;i++){
            for(int j=0;j<n;j++)if(i!=j){
                bool edge=name=="cycle"?abs(i-j)==1||abs(i-j)==n-1:name=="path"?abs(i-j)==1:(name=="star"||name=="brokenStar")?min(i,j)==0:true;
                if(edge)g[i].push_back(j);
            }
            tag[i]=name=="cycle"?cos(2*pi*i/n):name=="path"?cos(pi*(i+.5)/n):i==0?1.:-.25;
        }
        if(name=="brokenStar"||name=="brokenComplete"){
            tag[1]+=.5;tag[2]-=.5;
        }
        V y(n),v(n);
        for(int i=0;i<n;i++)y[i]=1+.03*tag[i];
        double h=1./M;
        V b(n),c(n),d(n),e(n),u(n);
        for(int j=0;j<=32*M;j++){
            history.push_back(y);
            force(y,b);
            for(int i=0;i<n;i++)u[i]=y[i]+.5*h*v[i];
            force(u,c);
            for(int i=0;i<n;i++)u[i]=y[i]+.5*h*(v[i]+.5*h*b[i]);
            force(u,d);
            for(int i=0;i<n;i++)u[i]=y[i]+h*(v[i]+.5*h*c[i]);
            force(u,e);
            for(int i=0;i<n;i++){
                y[i]+=h*v[i]+h*h*(b[i]+c[i]+d[i])/6;
                v[i]+=h*(b[i]+2*c[i]+2*d[i]+e[i])/6;
            }
        }
    }
    void force(const V &y,V &out){
        for(int i=0;i<n;i++){
            double f=-(1+a-logs(y[i]))*y[i];
            for(int j:g[i])f+=y[j]-y[i];
            out[i]=f;
        }
    }
    double init(int i,double w,double t,double v){
        double ga=1/sqrt(1-v*v),X=ga*(w-v*t),T=abs(ga*(t-v*w));
        if(abs(X)>42)return 0;
        double u=T*M;
        int j=u;double b=u-j;
        return exp(-.5*a*X*X)*((1-b)*history[j][i]+b*history[j+1][i]);
    }
    void run(int s,double v,int end){
        double h=1./s,dt=.2/s;
        int N=192*s,steps=end*s*5;
        V y(N*n),prev(N*n),z(N*n);
        for(int j=0;j<N;j++){
            double w=h*(j-N/2);
            for(int i=0;i<n;i++){
                y[j*n+i]=init(i,w,0,v);prev[j*n+i]=init(i,w,-dt,v);
            }
        }
        for(int k=0;k<=steps;k++){
            double E=0,X=0;
            for(int j=0;j<N;j++){
                int slot=j*n;
                double A=0;
                for(int i=0;i<n;i++){
                    int l=slot+i;
                    double x=y[l],lg=logs(x),f=-(1-lg)*x,gr=0;
                    for(int p:g[i]){double u=y[slot+p]-x;f+=u;gr+=u*u;}
                    double plus=y[(l+n)%(N*n)]-x,minus=y[(l+(N-1)*n)%(N*n)]-x;
                    z[l]=2*x-prev[l]+dt*dt*(f+s*s*(plus+minus));
                    double vel=(z[l]-prev[l])/(2*dt);
                    A+=vel*vel+(1.1-lg)*x*x+.5*(gr+s*s*(plus*plus+minus*minus));
                }
                E+=A;X+=A*h*(j-N/2);
            }
            X/=E;
            double pos=N/2+X*s;
            int j=floor(pos);double b=pos-j;
            double mean=0,amp=0,norm=0;
            for(int i=0;i<n;i++){
                double x=0;
                for(int l=-1;l<=2;l++){
                    double wt=1;
                    for(int r=-1;r<=2;r++)if(r!=l)wt*=(b-r)/(l-r);
                    x+=wt*y[(j+l)*n+i];
                }
                mean+=x/n;amp+=x*tag[i];norm+=tag[i]*tag[i];
            }
            cout<<(M==4096?name:name+"FineInit")<<" "<<s<<" "<<v<<" "<<k*dt<<" "<<E*h*.5<<" "<<X<<" "<<mean<<" "<<amp/norm<<"\n";
            prev.swap(y);y.swap(z);
        }
    }
};
int main(){
    cout<<setprecision(16);
    for(string name:{"path","cycle","star","complete"}){
        Model m(name);
        for(int s:{1,2,4,8,16})for(double v:{0.,.6})m.run(s,v,50);
    }

    for(string name:{"brokenStar","brokenComplete"}){
        Model m(name);
        for(double v:{0.,.6})m.run(8,v,50);
    }
    Model fine("cycle",8192);
    for(double v:{0.,.6})fine.run(16,v,50);
}
