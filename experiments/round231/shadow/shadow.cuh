using ShadowA=Report<5>;using ShadowM=Report<2>;
struct Mid {
 Z*q,*p;
 double*s,*t,*f0,*f1;
 void allocate(int N){
    for(auto x:{&q,&p})OK(cudaMalloc(x,N*sizeof(Z)));
    for(auto x:{&s,&t,&f0,&f1})OK(cudaMalloc(x,N*sizeof(double)));
 }
 void close(){
    for(auto x:{q,p})OK(cudaFree(x));
    for(auto x:{s,t,f0,f1})OK(cudaFree(x));
 }
};
struct Coeff{double a,b,aa,ab,bb,ha,hb;};
Coeff coefficients(double a){
 double b=2.-a,c=1./(a*a),d=1./(a*b),l=1./(b*b),A=c+2*d+l;
 double s=.5*c,r=s+d;
 return {a,b,A/3.-.5*(2*d+l),2*A/3.-(2*d+l),A/3.-.5*l,A*A/6.-s*(A-s),A*A/6.-r*(A-r)};
}
__global__ void pack(Config c,History a,Mid m,double e0){
 int i=blockIdx.x*256+threadIdx.x;
 if(i>=c.M*c.W)return;
 int x=i%c.M,w=i/c.M;
 m.q[i]=mul(.5/e0,add(a.u[i],a.p[i]));
 m.p[i]=mul(e0/c.h,sub(a.u[i],a.p[i]));
 double s=a.s[i].x,u=a.prev[i]-lap(c,a.prev,i,x,w)/C;
 m.s[i]=.5/e0*(s+u);m.t[i]=e0/c.h*(s-u);
}
__device__ double gradpart(Coeff l,double a,double b,double c,double d){
 return l.aa*c*(2*a+c)+l.bb*d*(2*b+d)+l.ab*(a*d+b*c+c*d);
}
__device__ double gradpart4(Coeff l,Z a,Z b,Z c,Z d){
 return l.aa*real4(c,add(mul(2.,a),c))+l.bb*real4(d,add(mul(2.,b),d))+l.ab*(real4(a,d)+real4(b,c)+real4(c,d));
}
__device__ double freegrad(Coeff l){
 return l.aa*sq(sq(l.a))+l.bb*sq(sq(l.b))+l.ab*sq(l.a*l.b);
}
__device__ double hess(Config c,double e,double S,double T,double M,double U,double P){
 double n2=c.n*c.n,es=e*S,d1=deriv(es),d2=-3.*es*d1/(1.+sq(es));
 return -c.gamma*n2*sq(e)*(sq(e*T)*d2*M+4*e*d1*T*U+2*nonlinear(es)*P)+5*sq(e)*sq(sq(es))*sq(T)/n2;
}
template<bool full>__global__ void angularG(Config c,History a,Mid m,Coeff l,ShadowA*out){
 int i=blockIdx.x*256+threadIdx.x;
 ShadowA y={};
 if(i<c.M*c.W){
  int x=i%c.M,w=i/c.M;double n2=c.n*c.n,e=l.a,f=l.b;
  double r=c.K*(2-2*cos(2*pi*(x%5)/5)),r2=c.K*(2-2*cos(4*pi*(x%5)/5));
  double S=m.s[i],T=m.t[i],b0=nonlinear(e*S),b1=nonlinear(f*S);
  Z q=m.q[i],p=m.p[i],L={r*q.x,r*q.y,r2*q.z,r2*q.w};
  Z B0=mul(2*b0,L),B1=mul(2*b1,L);
  double M=.5*real4(L,q),P=.5*(r*(sq(p.x)+sq(p.y))+r2*(sq(p.z)+sq(p.w))),U=.5*real4(L,p);
  double Dp=P,ord0=0,ord1=0;
  double pi0=e/c.h*(a.m[i]-a.prev[i]);
  #pragma unroll
  for(int h=0;h<3;h++){
   if(full&&h==2)continue;
   int d=h==0?1:h==1?5:4;
   double k=h==0?c.K:h==1?c.H:0.,b=full?k:(h==0?.8*c.K:h==2?.2*c.K:0.);
   #pragma unroll
   for(int j=0;j<4;j++){
    int z=neighbor(i,x,w,d,j,c.M,c.W);
    Z dq=sub(q,m.q[z]),dp=sub(p,m.p[z]);
    if(h<2){
     L=add(L,mul(k,dq));
     Dp+=.5*k*(.5*norm(dp)+sq(pi0-e/c.h*(a.m[z]-a.prev[z])));
    }
    if(full||h!=1){
     double ds=S-m.s[z],dt=T-m.t[z];
     M+=.5*b*(ds*ds+.5*norm(dq));P+=.5*b*(dt*dt+.5*norm(dp));
     U+=.5*b*(ds*dt+.5*real4(dq,dp));
     double h0=b*(b0+nonlinear(e*m.s[z])),h1=b*(b1+nonlinear(f*m.s[z]));
     B0=add(B0,mul(h0,dq));B1=add(B1,mul(h1,dq));ord0+=h0*ds;ord1+=h1*ds;
    }
   }
  }
  m.f0[i]=c.gamma*(deriv(e*S)*sq(e)*M+e*ord0)-fifth(e*S)/sq(n2);
  m.f1[i]=c.gamma*(deriv(f*S)*sq(f)*M+f*ord1)-fifth(f*S)/sq(n2);
  y.v[0]=l.ha*hess(c,e,S,T,M,U,P)+l.hb*hess(c,f,S,T,M,U,P);
  y.v[1]=.5*gradpart4(l,mul(n2*e*e,L),mul(n2*f*f,L),mul(-n2*c.gamma*e*e,B0),mul(-n2*c.gamma*f*f,B1));
  y.v[2]=n2*(l.ha*e*e+l.hb*f*f)*Dp;
  y.v[3]=.5*freegrad(l)*sq(n2)*norm(L);
  y.v[4]=M;
 }
 collect(y,out);
}
__global__ void neutralG(Config c,History a,Mid m,Coeff l,ShadowM*out){
 int i=blockIdx.x*256+threadIdx.x;ShadowM y={};
 if(i<c.M*c.W){
   int x=i%c.M,w=i/c.M;double n2=c.n*c.n;
   double L=(lap(c,a.m,i,x,w)+lap(c,a.prev,i,x,w))*.5/l.a;
   double g0=-n2*l.a*(m.f0[i]-lap(c,m.f0,i,x,w)/C);
   double g1=-n2*l.b*(m.f1[i]-lap(c,m.f1,i,x,w)/C);
   y.v[0]=gradpart(l,n2*l.a*l.a*L,n2*l.b*l.b*L,g0,g1);
   y.v[1]=freegrad(l)*sq(n2*L);
 }
 collect(y,out);
}
