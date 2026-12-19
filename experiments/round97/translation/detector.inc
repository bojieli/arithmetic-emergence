constexpr int side=191, cellCount=side*side*side,nparts=(cellCount+255)/256;
struct Cell{double v[10];};
struct Summary{double v[11];};
// First 5 entries of the summary give full cross correlations, 5 and 6 norms,
// 7 and 8 real and imaginary first-harmonic cross terms, 9 and 10 harmonic norms.
__global__ void fidelity(Config c,const double *u,const double *p,const double*B,int t,int mid,Cell *cells,Summary *parts){
 int i=blockIdx.x*256+threadIdx.x;
 Summary res={};
 int xx=i%side-95,yy=i/side%side-95,ww=i/side/side-95;
 if(i<cellCount&&xx*xx+yy*yy<=95*95){
   int x=(xx+c.m)%c.m,y=(yy+c.m)%c.m,w=(ww+mid+c.n)%c.n;
   int a=5*((w*c.m+y)*c.m+x);
   double sign=(x+y+w)%2?-1.:1.;
   Cell curr;
   #pragma unroll
   for(int k=0;k<5;k++){
    curr.v[k]=sign*u[a+k]-B[t+1];
    curr.v[k+5]=sign*p[a+k]-B[t+2];
   }
   if(t==3616)cells[i]=curr;
   Cell base=cells[i];
   #pragma unroll
   for(int z=0;z<=5;z+=5){
    double r=0,h=0,b=0,g=0;
    #pragma unroll
    for(int k=0;k<5;k++){
     double cc=cos(2*pi*k/5),ss=-sin(2*pi*k/5);
     double v=curr.v[k+z],d=base.v[k+z];
     #pragma unroll
     for(int j=0;j<5;j++)res.v[j]+=d*curr.v[(k+j)%5+z];
     res.v[5]+=d*d;res.v[6]+=v*v;
     r+=d*cc;h+=d*ss;b+=v*cc;g+=v*ss;
    }
    res.v[7]+=r*b+h*g;res.v[8]+=r*g-h*b;
    res.v[9]+=r*r+h*h;res.v[10]+=b*b+g*g;
   }
 }
 for(int j=0;j<11;j++){
  double v=reduce(res.v[j]);if(!threadIdx.x)parts[blockIdx.x].v[j]=v;
 }
}
