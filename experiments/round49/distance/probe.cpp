#include <algorithm>
#include <array>
#include <cassert>
#include <cmath>
#include <iomanip>
#include <iostream>
#include <random>
#include <vector>
using namespace std;
constexpr int N=20*20*20*5,T=101;
using Vector=array<double,T>;
using Trace=array<array<double,5>,T>;
int id(int x,int y,int w,int z){
    return (((x+20)%20*20+(y+20)%20)*20+(w+20)%20)*5+(z+25)%5;
}
struct Site{int x,y,w,test;int dist()const{return x+y+w;}};
struct Template{Vector v;int d;};
int main(){
    vector<Site> sites;
    Site pt;
    while(cin>>pt.x>>pt.y>>pt.w>>pt.test)sites.push_back(pt);
    int M=sites.size();
    vector<array<int,6>> adj(N);
    for(int i=0;i<N;++i){
        int x=i/2000,y=i/100%20,w=i/5%20,z=i%5;
        adj[i]={id(x-1,y,w,z),id(x+1,y,w,z),id(x,y-1,w,z-x),id(x,y+1,w,z+x),id(x,y,w-1,z),id(x,y,w+1,z)};
    }
    vector<vector<Trace>> data(6,vector<Trace>(M));
    for(int k=0;k<7;++k){
        vector<double> u(N),old(N),b(N);
        double ss=0;
        for(int z=0;z<5;z++){
            u[z]= k==1 ? z==0 : k==2||k==6 ? 1+(z==0) : k==3 ? cos(2*acos(-1.)*z/5) : k==5 ? z==2 : 1;
            ss+=u[z]*u[z];
        }
        for(int z=0;z<5;z++)u[z]*=(k==5?.7:k==6?-1.:1.)/sqrt(ss/5);
        if(k==4)old=u;
        for(int t=0;t<T;t++){
            for(int j=0;j<M;++j){
                auto s=sites[j];
                for(int z=0;z<5;z++){
                    auto v=u[id(s.x,s.y,s.w,z)];
                    if(k==6)assert(v==-data[2][j][t][z]);
                    else data[k][j][t][z]=v;
                }
            }
            for(int i=0;i<N;i++){
                double a=u[i],sum=0;
                for(int l:adj[i])sum+=u[l];
                b[i]=2*a-old[i]+.04*(sum-7*a+.1*a*log(max(a*a,1e-100)));
            }
            old.swap(u);u.swap(b);
        }
    }
    mt19937_64 rng(4903);
    normal_distribution<double> normal;
    auto measure=[&](int k,int j,double sd,Vector &v){
        double ss=0;
        int when=T;
        for(int t=0;t<T;t++){
            double q=0;
            for(double a:data[k][j][t]){
                if(sd)a+=sd*normal(rng);
                q+=a*a;
            }
            v[t]=sqrt(max(0.,q/5-sd*sd));
            ss+=v[t]*v[t];
            if(v[t]>=max(.00001,5*sd)&&when==T)when=t;
        }
        if(ss)for(auto& a:v)a/=sqrt(ss);
        return make_pair(when,ss);
    };
    // Front amplitudes in unnormalized records.
    cout<<setprecision(17);
    for(int j=0;j<M;j++)for(int k=0;k<6;k++){
        double ss=0;
        for(double x:data[k][j][sites[j].dist()])ss+=x*x;
        for(int t=0;t<sites[j].dist();t++)for(double x:data[k][j][t])assert(x==0);
        cout<<j<<" "<<k<<" "<<sqrt(ss/5)<<"\n";
    }
    for(double sd:{0.,.001,.01}){
        vector<Template> library,full;
        array<vector<int>,T> bins;
        for(int k:{0,1})for(int j=0;j<M;j++)if(!sites[j].test){
            Vector v;
            measure(k,j,0.,v);
            int t=0;
            while(t<T){
                double q=0;
                for(double x:data[k][j][t])q+=x*x;
                if(sqrt(q/5)>=max(.00001,5*sd))break;
                t++;
            }
            int d=sites[j].dist();
            library.push_back({v,d});
            if(t<T)bins[t].push_back(d);
        }
        for(auto &a:bins)sort(a.begin(),a.end());
        // Post-hoc comparison with all positions available for the two calibration launches.
        if(sd==.001)for(int k:{0,1})for(int j=0;j<M;j++){
            Vector v;
            measure(k,j,0.,v);
            full.push_back({v,sites[j].dist()});
        }
        for(int k=0;k<6;k++)for(int j=0;j<M;j++)if(sites[j].test){
            for(int trial=0;trial<(sd?8:1);trial++){
                Vector v;
                auto [t,norm]=measure(k,j,sd,v);
                int nearest=-1;
                double score=-2.;
                if(norm)for(const auto &e:library){
                    double dot=0;
                    for(int n=0;n<T;n++)dot+=v[n]*e.v[n];
                    if(dot>score){score=dot;nearest=e.d;}
                }
                int expanded=-1;
                double high=-2.;
                if(norm)for(const auto &e:full){
                    double dot=0;
                    for(int n=0;n<T;n++)dot+=v[n]*e.v[n];
                    if(dot>high){high=dot;expanded=e.d;}
                }
                double timing=-1;
                int gap=T;
                if(t<T)for(int n=0;n<T;n++)if(!bins[n].empty()&&abs(t-n)<gap){
                    gap=abs(t-n);
                    auto &q=bins[n];
                    timing=.5*(q[q.size()/2]+q[(q.size()-1)/2]);
                }
                cout<<sd<<" "<<j<<" "<<k<<" "<<nearest<<" "<<timing<<" "<<expanded<<"\n";
            }
        }
    }
}
