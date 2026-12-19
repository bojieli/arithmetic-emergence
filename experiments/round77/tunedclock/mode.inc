__global__ void harmonic(Config c,const double*u,const double*p,Row*parts){
 int m=c.m,n=c.n,w=blockIdx.y;
 int j=blockIdx.x*256+threadIdx.x;
 double energy=0,current=0;
 bool inner=false;
 if(j<m*m){
  int x=j%m,y=j/m;
  int dx=min(x,m-x),dy=min(y,m-y);
  inner=.04*(dx*dx+dy*dy)<=256.+1.e-9;
  int a=5*m,b=a*m,N=n*b,h=x%5,i=w*b+5*j;
  int offsets[12]={x==m-1?5-a:5,x?-5:a-5,y==m-1?a-b:a,y?-a:b-a,w==n-1?b-N:b,w?-b:N-b,
   x>=m-5?25-a:25,x<5?a-25:-25,y>=m-5?5*a-b:5*a,y<5?b-5*a:-5*a,w>=n-5?5*b-N:5*b,w<5?N-5*b:-5*b};
  double lap[5]={},vel[5],avg=0,vs=0;
  for(int k=0;k<5;k++)avg+=u[i+k];
  avg*=.2;
  for(int o=0;o<12;o++){
   double weight=o<6?K:1.;
   double d[5],s=0;
   int shift=o==2?h:o==3?5-h:0;
   for(int k=0;k<5;k++){
    d[k]=u[i+offsets[o]+(k+shift)%5]-u[i+k];
    s+=d[k];lap[k]+=weight*d[k];
   }
   for(int k=0;k<5;k++){
    double r=d[k]-.2*s;
    energy+=.25*weight*r*r;
   }
  }
  double a1=0,b1=0,a0=0,b0=0;
  for(int k=0;k<5;k++){
   double q=u[i+k],next=advance(q,p[i+k],acc(q,lap[k]));
   vel[k]=(next-p[i+k])/(2*dt);
   vs+=vel[k];
   energy+=V(q)-V(avg);
   double phase=2*pi*c.r*k/5;
   a1+=cos(phase)*(q-avg);b1-=sin(phase)*(q-avg);
   a0+=cos(phase)*(p[i+k]-p[i]);b0-=sin(phase)*(p[i+k]-p[i]);
  }
  for(int k=0;k<5;k++){double r=vel[k]-.2*vs;energy+=.5*r*r;}
  current=.16*(a1*b0-a0*b1)/dt;
 }
 double data[4]={energy,current,inner?energy:0.,inner?current:0.};
 for(int k=0;k<4;k++){
  double r=reduce(data[k]);
  if(!threadIdx.x)parts[w*gridDim.x+blockIdx.x].f[k]=r;
 }
}
