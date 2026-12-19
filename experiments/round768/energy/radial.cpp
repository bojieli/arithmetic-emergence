#include <cstdio>
#include <cmath>
#include <vector>
#include <cstdlib>
using namespace std;
int main(int argc,char**argv) {
    int n=atoi(argv[1]); double dr=atof(argv[2]),dt=atof(argv[3]);
    int ix[125][5]; fread(ix,4,625,stdin);
    vector<double> a(125*n),b(125*n);
    fread(a.data(),8,a.size(),stdin);fread(b.data(),8,b.size(),stdin);
    int end=lround(330/dt),lo=lround(80/dt),hi=lround(100/dt),port=lround(170/dr);
    double r=port*dr;
    for(int t=0;t<=end;t++) {
        bool obs=t>=lo&&t<=hi;
        double S=0,A=0,E=0,q=0;
        for(int k=0;k<125;k++){
            double *u=a.data()+k*n,*w=b.data()+k*n;
            q-=u[port]*r/125;
            auto sq=[](double v){return v*(2+v);};
            double *v1=a.data()+ix[k][1]*n,*v2=a.data()+ix[k][2]*n,*v3=a.data()+ix[k][3]*n,*v4=a.data()+ix[k][4]*n;
            for(int i=0;i<n-2;i++) {
                double x=u[i],h=4*sq(x)-sq(v1[i])-sq(v2[i])-sq(v3[i])-sq(v4[i]);
                double f=(1+x)*h/16;
                double l=u[abs(i-1)],ll=u[abs(i-2)],p=u[i+1],pp=u[i+2];
                double slope=(8*(p-l)-(pp-ll))/(12*dr),rr=(16*(l+p)-30*x-ll-pp)/(12*dr*dr);
                double acc=(i?rr+2*slope/(i*dr):3*rr)-f;
                double next=t?2*x-w[i]+dt*dt*acc:x+dt*(w[i]+dt*acc/2);
                if(obs&&i){
                    double vel=(next-w[i])/(2*dt),z=i*dr,weight=z*z*dr/125;
                    S+=f*weight;
                    A+=(x+z*slope)*vel*weight;
                    E+=(.5*(vel*vel+slope*slope)+sq(x)*h/64)*weight;
                }
                w[i]=next;
            }
        }
        printf("%.8g %.14g %.14g %.14g %.14g\n",t*dt,q,S,A,E);
        swap(a,b);
    }
}
