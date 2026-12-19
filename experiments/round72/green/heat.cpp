#include <cmath>
#include <iostream>
#include <iomanip>
#include <vector>
#include <tuple>
#include <array>
#include <set>
#include <algorithm>
using namespace std;
using P=array<int,3>;
using V=vector<double>;
int main(){
    cout<<setprecision(17);
    int n;double h,p,b,z,ax,ay,az;
    while(cin>>n>>h>>p>>b>>z>>ax>>ay>>az){
        array<double,3> weight={ax,ay,az};
        vector<P> pts={P{0,0,0},P{1,2,3},P{5,0,0}};
        for(int r:{2,3,4,6,8,12,16,24,32,48,64,96}){
            if(10*r>n)continue;
            for(P u:{P{5*r,0,0},P{0,5*r,0},P{0,0,5*r},P{3*r,4*r,0},P{5*r/3,10*r/3,10*r/3}}){
                if(u[0]*u[0]+u[1]*u[1]+u[2]*u[2]!=25*r*r)continue;
                pts.push_back(u);
                for(int a=0;a<3;a++)if(u[a])for(int j:{-1,1}){
                    P v=u;v[a]+=j;pts.push_back(v);
                }
            }
        }
        int m=n/2;
        V E(m+1),cosine(n+1),out(pts.size()),Y(m+1);
        for(int j=0;j<=n;j++)cosine[j]=cos(2*M_PI*j/n);
        for(int j=0;j<=m;j++)E[j]=4*pow(sin(5*M_PI*j/n),2)+pow(sin(M_PI*j/n),2);
        vector<vector<V>> C(3,vector<V>(n+1));
        vector<set<int>> coords(3);
        vector<V>K(3,V(n+1));
        for(auto u:pts)for(int d=0;d<3;d++)coords[d].insert(u[d]);
        for(int d=0;d<3;d++)for(int v:coords[d]){
            for(int j=0;j<=m;j++)C[d][v].push_back(cosine[(j*v)%n]*(j&&j<m?2.:1.));
        }
        const double end=log(60/(p<0?min(-p,.5*E[1]):.5*E[1]));
        for(double s=-43;s<end;s+=h){
            double t=exp(s);
            for(int d=0;d<3;d++){
                for(int j=0;j<=m;j++)Y[j]=exp(-weight[d]*t*E[j]);
                for(int v:coords[d]){
                    auto& row=C[d][v];double val=0;
                    for(int j=m;j>=0;j--)val+=row[j]*Y[j];
                    K[d][v]=val;
                }
            }
            double a=z*exp(p*t),c=(1-z)*exp(-(b-15)*t);
            for(int i=0;i<(int)pts.size();i++){
                auto [x,y,w]=pts[i];
                double prod=K[0][x]*K[1][y]*K[2][w],sgn=(x+y+w)%2?-1:1;
                out[i]+=h*t*(a*(prod-(p==0))-sgn*c*prod);
            }
        }
        for(int j=0;j<(int)pts.size();j++){
            auto [x,y,w]=pts[j];
            cout<<x<<" "<<y<<" "<<w<<" "<<(out[j]+(p==0?(1-z)/b:0))*125/(double(n)*n*n)<<"\n";
        }
        cout<<"end\n";
    }
}
