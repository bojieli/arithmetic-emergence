__global__ void slices(Config c,const double*u,const double*p,int mid,const Cell*cells,Summary *out){
 int ww=blockIdx.x;
 double rr=0.,ii=0.;
 for(int j=threadIdx.x;j<side*side;j+=256){
   int xx=j%side-95,yy=j/side-95;
   if(xx*xx+yy*yy>95*95)continue;
   int x=(xx+c.m)%c.m,y=(yy+c.m)%c.m,w=(ww-95+mid+c.n)%c.n;
   int a=5*((w*c.m+y)*c.m+x);
   double sign=(x+y+w)%2?-1.:1.;
   Cell base=cells[ww*side*side+j];
   #pragma unroll
   for(int z=0;z<=5;z+=5){
     auto v=mode(z?p:u,a);
     double r=0,i=0;
     #pragma unroll
     for(int k=0;k<5;k++){
       double d=base.v[z+k]-base.v[z];r+=d*cos(2*pi*k/5);i-=d*sin(2*pi*k/5);
     }
     rr+=sign*(r*v.x+i*v.y);ii+=sign*(r*v.y-i*v.x);
   }
 }
 double x=reduce(rr),y=reduce(ii);
 if(!threadIdx.x){out[ww].v[0]=x;out[ww].v[1]=y;}
}
