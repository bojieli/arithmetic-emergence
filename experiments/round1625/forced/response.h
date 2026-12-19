#ifdef __CUDACC__
#define RESP __host__ __device__ inline
#else
#define RESP inline
#endif
RESP double mixed_force(double r,double xj,double aj,double bj,double cj,
                        double x,double a,double b,double c,bool moving){
  double s=x+a+b, sj=xj+aj+bj;
  double v=moving?s:x, vj=moving?sj:xj;
  double source=(1+sj/r)*(2*a*b/r)
    +(bj/r)*a*(2+(2*x+a)/r)+(aj/r)*b*(2+(2*x+b)/r);
  double tangent=(cj/r)*v*(2+v/r)+(1+vj/r)*2*(1+v/r)*c;
  return (source+tangent)/16;
}
