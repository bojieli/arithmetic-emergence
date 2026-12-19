#define main previous
#include "../../round858/memory/foldbase.cpp"
#undef main
// Continuous piecewise linear knots. Primitive of hat on [0,2d].
double hat(double t,double d){
 if(t<=0)return 0;
 if(t<d)return .5*t*t/d;
 if(t>=2*d)return d;
 t=2*d-t;return d-.5*t*t/d;
}
int main(int argc,char**argv){
  int T=atoi(argv[1]),a=155,w=atoi(argv[2]);
  h=atof(argv[3]);dt=atof(argv[4]);L=atoi(argv[5]);int J=(T-a)/w;
  Row F;
  if(fread(idx,4,N*5,stdin)!=N*5)return 1;
  for(auto p:{&F.f,&F.v})if(fread(p->data(),8,N*L,stdin)!=N*L)return 2;
  vector<Row> P(J);
  V b(L),m(N*L),u(N*L),v(N*L),s(N*L),z(N*L),diag(N),ray(N);
  for(int n=0;n<=lround(T/dt);n++){
    double t=n*dt;
    bool saved=n%lround(1./dt)==0;
    if(saved)F.save();
    for(int i=0;i<N*L;i++)u[i]=F.f[i]*(2+F.f[i]);
    graph(u,m);
    double r0=(a-t)/h;
    if(r0>=0&&r0+1<L){
        int i0=int(r0);
        graph(F.f,z);
        for(int k=0;k<N;k++){
            int i=k*L+i0;
            double v=.5*m[i]+(1+F.f[i])*z[i];
            double w=.5*m[i+1]+(1+F.f[i+1])*z[i+1];
            ray[k]+=dt*(n&&r0>0?1.:.5)*(z[i]+(r0-i0)*(z[i+1]-z[i]));
            diag[k]+=dt*(n&&r0>0?1.:.5)*(v+(r0-i0)*(w-v));
        }
    }
    for(int j=0;j<J;j++){
        double x=t-a-w*j;
        if(saved)P[j].save();
        if(t<8)continue;
        b[0]=max(0.,1-abs(x/w-1));
        for(int i=1;i<L;i++)b[i]=(hat(x+i*h,w)-hat(x-i*h,w))/(2*i*h);
        for(int k=0;k<N;k++)for(int i=0;i<L;i++){
            int l=k*L+i;
            s[l]=P[j].f[l]+b[i];
            v[l]=(1+F.f[l])*s[l];
        }
        graph(v,z);
        for(int i=0;i<N*L;i++)s[i]=.5*m[i]*s[i]+(1+F.f[i])*z[i];
        P[j].step(s,n);
    }
    for(int i=0;i<N*L;i++)u[i]=.5*(1+F.f[i])*m[i];
    F.step(u,n);
  }
  fwrite(ray.data(),8,N,stdout);
  fwrite(diag.data(),8,N,stdout);
}
