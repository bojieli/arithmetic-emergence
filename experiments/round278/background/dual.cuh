// Real polynomial modulo X^3,Y^2 with Taylor coefficients (not derivatives).
struct Jet{
 double a,x,y,u,v,w;
 __device__ Jet(double A=0,double B=0,double C=0,double D=0,double E=0,double F=0):a(A),x(B),y(C),u(D),v(E),w(F){}
 __device__ double &get(int i){
  if(i==0)return a;if(i==1)return x;if(i==2)return y;if(i==3)return u;if(i==4)return v;return w;
 }
 __device__ Jet &operator+=(Jet r){
  a+=r.a;x+=r.x;y+=r.y;u+=r.u;v+=r.v;w+=r.w;return *this;
 }
};
__device__ Jet operator+(Jet p,Jet q){return p+=q;}
__device__ Jet operator-(Jet p){return {-p.a,-p.x,-p.y,-p.u,-p.v,-p.w};}
__device__ Jet operator-(Jet p,Jet q){return p+(-q);}
__device__ Jet operator*(Jet p,Jet q){
 return {p.a*q.a, p.x*q.a+p.a*q.x, p.y*q.a+p.a*q.y,
         p.a*q.u+p.x*q.x+p.u*q.a, p.a*q.v+p.x*q.y+p.y*q.x+p.v*q.a,
         p.a*q.w+p.x*q.v+p.y*q.u+p.u*q.y+p.v*q.x+p.w*q.a};
}
__device__ Jet operator*(Jet p,double d){return {p.a*d,p.x*d,p.y*d,p.u*d,p.v*d,p.w*d};}
__device__ Jet operator*(double d,Jet p){return p*d;}
__device__ Jet operator/(Jet p,double d){return p*(1./d);}
__device__ Jet sq(Jet u){return u*u;}
__device__ Jet invroot(Jet p){
  double d=p.a;p.a=0.;
  Jet u=p/d;
  return (1.+u*(-.5+u*(.375-u*.3125)))/sqrt(d);
}
