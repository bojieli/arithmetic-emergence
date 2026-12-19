#include <iostream>
#include <cmath>
#include <iomanip>
#include <vector>
#include <algorithm>
#include <complex>
using R=double;
using V=std::complex<R>;
constexpr R pi=3.14159265358979323846;
struct State{int x,y,w,z;};
int mod(int j,int n){int h=j%n;return h<0?h+n:h;}
State move(State v,int d,int h,int twist,int L){
    switch(d){
    case 0:v.x=mod(v.x+h,15);break;
    case 1:v.y=mod(v.y+h,10);v.z=mod(v.z+twist*h*v.x,5);break;
    case 2:v.w=mod(v.w+h,5*L);break;
    }
    return v;
}
State loop(State v,int a,int b,bool rev,int twist,int L) {
    int r=rev?1:0;
    for(int sign:{1,-1}){
        for(int i=0;i<(r?b:a);++i)v=move(v,r,sign,twist,L);
        for(int i=0;i<(r?a:b);++i)v=move(v,1-r,sign,twist,L);
    }
    return v;
}
V mode(const std::vector<R>& s,int k){
    V sum{};
    for(int i=0;i<int(s.size());i++)sum+=s[i]*std::polar(R(1),-2*pi*i*k/R(s.size()));
    return sum*(2/R(s.size()));
}
int main(){
    int L,a,b,o,schema;
    R shift1,shift2;
    std::cout<<std::setprecision(17);
    while(std::cin>>L>>a>>b>>o>>schema>>shift1>>shift2){
        const int tw=(schema!=3);
        auto field=[=](State r){
            State t=loop(r,a,b,schema==1,tw,L);
            R base=2*pi*R(r.w)/(5*L);
            R phase1=4*base+t.z*(2*pi/5)+shift1;
            R phase2=3*base+(schema==2?t.z:r.z)*(4*pi/5)+shift2;
            return ((schema==4?0.:std::cos(phase1))+(schema==5?0.:std::cos(phase2)))/4;
        };
        std::vector<R> u(L);
        for(int j=0;j<L;j++){
            for(int z=0;z<5;z++){
                State v{mod(o+3,15),mod(o+7,10),mod(o+j,5*L),z};
                R f=field(v);
                R acc=0;
                for(int d:{0,1,2})for(int h:{1,-1})acc+=field(move(v,d,h,tw,L))-f;
                R g=(f==0?0:f*std::log(std::abs(f))*.2);
                u[j]+=(f+.04*(acc-f+g))/5;
            }
        }
        V Z=mode(u,1),W=mode(u,2);
        std::vector<R> dir(L);
        for(int j=0;j<L;j++){
            R ph=-2*pi*j/L;
            V e=std::polar(R(1),ph);
            auto D=std::imag(R(2)*e/Z-e*e/W);
            dir[j]=D>0?1:-1;
        }
        for(R dist:{0.,5e-7,-5e-7,2e-6,-2e-6}){
            auto v=u;
            for(int j=0;j<L;j++)v[j]+=dist*dir[j];
            V z=mode(v,1),w=mode(v,2);
            std::cout<<std::arg(z*z*std::conj(w))<<" "<<std::abs(z)<<" "<<std::abs(w)<<" ";
        }
        std::cout<<"\n";
    }
}
