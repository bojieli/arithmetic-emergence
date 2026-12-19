#include <cmath>
#include <algorithm>
#include <array>
#include <vector>
#include <iostream>
#include <iomanip>
using namespace std;
constexpr int M=625;
struct Field{
    int n;vector<double> prev,u;
    array<array<int,6>,M> nbr;
    Field(vector<double> g):n(g.size()),prev(n*M),u(n*M){
        for(int i=0;i<n*M;i++){
            prev[i]=u[i]=g[i/M];
            if(i>=M)continue;
            int x=i/125,y=i/5%25,z=i%5;
            for(int j=0;j<2;j++){
                int d=j?-1:1;
                nbr[i][j]=125*((x+d+5)%5)+y*5+z;
                nbr[i][2+j]=125*x+5*((y+d+25)%25)+(z+d*x+5)%5;
                nbr[i][4+j]=125*x+5*((y+5*d+25)%25)+z;
            }
        }
    }
    void write(int t,int a,int b,const vector<double>& g){
        for(int i=0;i<n*M;i++){
            int x=i%M/125,y=i/5%25,z=i%5;
            u[i]+=.01*g[i/M]*cos(2*M_PI*(t==0?z-b*y:a*x+y*.2)/5);
        }
    }
    void advance(){
        for(int v=0;v<n;v++){
            auto q=&u[M*v];
            auto l1=&u[M*((v+n-1)%n)],r1=&u[M*((v+1)%n)];
            auto l5=&u[M*((v+n*5-5)%n)],r5=&u[M*((v+5)%n)];
            for(int i=0;i<M;i++){
                auto j=nbr[i];
                double x=q[i];
                prev[M*v+i]=1.74*x-prev[M*v+i]+.01*(q[j[0]]+q[j[1]]+q[j[2]]+q[j[3]]+l1[i]+r1[i])+.04*(q[j[4]]+q[j[5]]+l5[i]+r5[i])+.004*x*log(max(x*x,1e-100));
            }
        }
        u.swap(prev);
    }
    void report(int a,int b,int t,Field& base,const vector<double>&g){
        double err=0,mean=0,ref=0,r=0,s=0;
        for(int i=0;i<M*n;i++){
            err=max(err,abs(u[i]-g[i/M]*base.u[i%M]));
            mean+=u[i]/(M*n);
            if(i<M)ref+=base.u[i]/M;
            if(i/5%5==0){
                double h=cos(2*M_PI*(i%5)/5)*u[i]/(5*n);
                r+=h*cos(2*M_PI*(i/25%5)/5);
                s-=h*sin(2*M_PI*(i/25%5)/5);
            }
        }
        cout<<a<<" "<<b<<" "<<t<<" "<<err<<" "<<mean<<" "<<ref<<" "<<r<<" "<<s<<"\n";
    }
};
int main(){
    cout<<setprecision(17);
    vector<double> g(150),one(1,1);
    for(double&x:g)cin>>x;
    for(int a=0;a<5;a++) for(int b=0;b<5;b++){
        Field base(one),ext(g);
        for(int t=0;t<=602;t++){
            if(t==0||t==2){ext.write(t,a,b,g);base.write(t,a,b,one);}
            if(t>2 && (t==22||(a==1&&b==2)))ext.report(a,b,t-2,base,g);
            if(t==22&&!(a==1&&b==2))break;
            base.advance();ext.advance();
        }
    }
}
