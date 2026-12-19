#include <vector>
#include <cmath>
#include <iostream>
#include <iomanip>
#include <complex>
#include <array>
#include <algorithm>
using namespace std;
using C=complex<double>;
using V=vector<C>;
const double pi=acos(-1.);
struct Edge{int i,j,m; C t,h;};
struct Mode{double shift,v[3],coincide,after,res; V f;};
Mode solve(int L,double U,double B,double imbalance,array<double,3> K){
    int n=2*L+1,M=n*n*n,zero=M/2;
    V f(M),y(M);f[zero]=1;
    vector<Edge> edges;
    vector<double> outside(M);
    for(int x=-L;x<=L;x++)for(int z=-L;z<=L;z++)for(int w=-L;w<=L;w++){
        int i=zero+x*n*n+z*n+w, inc[]={n*n,n,1},d[]={x,z,w};
        double q[]={K[0]-B*z,K[1]+B*x,K[2]};
        for(int m=0;m<3;m++){
            double a=q[m]*.5;
            C t(2*cos(a),2*imbalance*sin(a)),der(-sin(a),imbalance*cos(a));
            if(d[m]<L)edges.push_back({i,i+inc[m],m,t,der});
            if(abs(d[m])==L)outside[i]+=norm(t);
        }
    }
    for(int step=0;step<300;step++){
        fill(y.begin(),y.end(),C(0));
        for(auto e:edges){y[e.i]+=e.t*f[e.j]; y[e.j]+=conj(e.t)*f[e.i];}
        double shift=y[zero].real(),mu=U+shift;
        y[zero]+=U;
        double res=0,ext=0;
        for(int i=0;i<M;i++)res+=norm(y[i]-mu*f[i]);
        if(res<1.e-25){
            double mag=0;
            for(int i=0;i<M;i++){mag+=norm(f[i]);ext+=outside[i]*norm(f[i]);}
            for(auto &u:f)u/=sqrt(mag);
            Mode s{};
            s.shift=shift;s.res=sqrt((res+ext)/mag);
            for(auto e:edges)s.v[e.m]-=2*real(conj(f[e.i])*e.h*f[e.j]);
            s.coincide=norm(f[zero]);s.after=norm(f[zero-n*n]);s.f=std::move(f);
            return s;
        }
        for(int i=0;i<M;i++)f[i]=y[i]/mu;
    }
    abort();
}
C overlap(const V& x,const V& y){
    C z=0;
    for(int i=0;i<x.size();i++)z+=conj(x[i])*y[i];
    return z;
}
int main(){
    cout<<setprecision(17);
    int L,r;double U,e,h;
    while(cin>>L>>U>>r>>e>>h){
        double B=pi*r/6;
        auto s=solve(L,U,B,e,{0,0,0});
        auto x=solve(L,U,B,e,{h,0,0}),y=solve(L,U,B,e,{0,h,0}),w=solve(L,U,B,e,{0,0,h});
        auto u=solve(L,U,B,e,{-h,0,0}),v=solve(L,U,B,e,{0,-h,0});
        auto diag=solve(L,U,B,e,{.6*h,-.8*h,h});
        C phase=overlap(x.f,y.f)*overlap(y.f,u.f)*overlap(u.f,v.f)*overlap(v.f,x.f);
        cout<<s.shift<<" "<<x.v[0]/h<<" "<<y.v[1]/h<<" "<<w.v[2]/h<<" "<<arg(phase)/(2*h*h)<<" "<<max({x.res,y.res,w.res,s.res,u.res,v.res,diag.res})<<" "<<x.v[1]/h<<" "<<x.v[2]/h<<" "<<s.coincide<<" "<<s.shift-diag.shift<<"\n";
    }
}
