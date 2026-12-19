// C++17.  Only nonnegative dyadic walk probabilities enter the recurrence.
#include <algorithm>
#include <array>
#include <cassert>
#include <cmath>
#include <iomanip>
#include <iostream>
#include <vector>
using namespace std;
constexpr int H = 128;
constexpr array<int,8> periods{0,1,2,4,8,16,32,64}; // zero means no central quotient
struct Cell {
    vector<double> p;
    int top = -1;
    double get(int a) const {
        int j=abs(a);
        return j>top ? 0.0 : p[j/2];
    }
};
using Layer = vector<vector<Cell>>;
const Cell empty_cell{};
const Cell& lookup(const Layer& L,int x,int y) {
    x=abs(x); y=abs(y);
    if(x<y) swap(x,y);
    if(x+y>=int(L.size()))return empty_cell;
    return L[x][y];
}
struct Sum {
    // Online binary tree summation, at most twice the bit length in rounding depth.
    unsigned n=0;
    array<double,32> buf{};
    void add(double p){
        int j=0;
        for(unsigned k=n++; k&1; k>>=1) p+=buf[j++];
        buf[j]=p;
    }
    double total() const {
        double s=0;
        for(unsigned k=n,j=0;k;k>>=1,++j) if(k&1) s+=buf[j];
        return s;
    }
};
void measure(const Layer& L,const Layer* other=nullptr) {
    Sum mass;
    array<Sum,periods.size()> collision{};
    for(int x=0;x<int(L.size());x++) for(int y=0;y<int(L[x].size());y++){
        const auto& c=L[x][y];
        int w=(x==0 ? 1 : x==y || y==0 ? 4 : 8);
        array<double,64> z{},zz{}; const auto& alt=other ? lookup(*other,x,y):c;
        for(int a=-c.top;a<=c.top;a+=2){
            double p=c.get(a);
            mass.add(w*p);
            collision[0].add(w*(p*alt.get(a))); zz[((a+c.top)/2)%64]+=alt.get(a);
            // Shift of all central exponents by a common integer is immaterial.
            z[((a+c.top)/2)%64]+=p;
        }
        for(int j=int(periods.size())-1;j>0;j--){
            int m=periods[j];
            for(int b=0;b<m;b++) collision[j].add(w*(z[b]*zz[b]));
            for(int b=0;b<m/2;b++) {z[b]+=z[b+m/2];zz[b]+=zz[b+m/2];}
        }
    }
    cout<<2*(L.size()-1)-(other?1:0)<<" "<<mass.total();
    for(auto& s:collision)cout<<" "<<s.total();
    cout<<endl;
}
int main(){
    cout<<setprecision(17);
    Layer L(1,vector<Cell>(1)); L[0][0]={{1.},0};
    for(int h=1;h<=H;h++){
        Layer N(h+1);
        for(int x=0;x<=h;x++){
            N[x].resize(min(x,h-x)+1);
            for(int y=0;y<int(N[x].size());y++){
                auto& c=N[x][y];
                const auto &o=lookup(L,x,y), &l=lookup(L,x-1,y), &r=lookup(L,x+1,y),
                           &b=lookup(L,x,y-1), &u=lookup(L,x,y+1);
                c.top=o.top;
                if(l.top>=0)c.top=max(c.top,l.top+y);
                if(r.top>=0)c.top=max(c.top,r.top+y);
                if(b.top>=0)c.top=max(c.top,b.top+x);
                if(u.top>=0)c.top=max(c.top,u.top+x);
                assert(c.top>=0 && c.top%2==x*y%2);
                c.p.resize(c.top/2+1);
                for(int a=c.top%2;a<=c.top;a+=2)
                    c.p[a/2]=0.5*o.get(a)+0.125*((l.get(a+y)+r.get(a-y))+(b.get(a-x)+u.get(a+x)));
            }
        }
        measure(N,&L);L=std::move(N);measure(L);
    }
}
