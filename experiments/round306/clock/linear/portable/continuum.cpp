#include <cmath>
#include <complex>
#include <iostream>
#include <vector>
#include <cassert>
using namespace std;
using Z=complex<double>;
int main(){
    int M,L,R;double h,c2,m;
    cin>>M>>L>>R>>h>>c2>>m;
    int n=2*M+1,S=M*M+1;
    vector<double> table(n*S),p(n);
    for(auto &x:table)cin>>x;
    assert(cin);
    vector<int> mult(S);
    for(int i=-M;i<=M;i++)for(int j=-M;j<=M;j++)
        if(i*i+j*j<S)mult[i*i+j*j]++;
    double k=2*acos(-1.)/L;
    for(int i=0;i<n;i++)p[i]=(i-M)*k;
    vector<Z> E((2*R+1)*n);
    for(int j=-R;j<=R;j++)for(int i=0;i<n;i++)E[(j+R)*n+i]=polar(1.,p[i]*h*j);
    vector<double> buffer((2*R+1)*4);
    for(int tick=270;tick<=420;tick++){
        double t=.1*tick-34.35;
        vector<Z> U(n),D(n);
        for(int i=0;i<n;i++)for(int a=0;a<S;a++){
            double A=mult[a]*table[i*S+a];
            if(!A)continue;
            double w=sqrt(m*m+c2*(p[i]*p[i]+k*k*a));
            Z z=A*polar(1.,-w*t);
            U[i]+=z;D[i]+=Z(0,-w)*z;
        }
        for(int j=0;j<=2*R;j++){
            Z u{},v{};
            for(int i=0;i<n;i++){u+=E[j*n+i]*U[i];v+=E[j*n+i]*D[i];}
            buffer[4*j]=real(u);buffer[4*j+1]=imag(u);
            buffer[4*j+2]=real(v);buffer[4*j+3]=imag(v);
        }
        cout.write((char*)buffer.data(),buffer.size()*sizeof(double));
    }
}
