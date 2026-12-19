__device__ void harmonic(const double*u,int k,double&x,double&y){
 x=0.;y=0.;
 for(unsigned z=1;z<5;z++){
  double a=.2*(u[k+z*V]-u[k]);
  x+=a*co[z];y-=a*si[z];
 }
}
__global__ void measure(const double*q,const double*p,const double*b,double*partial,int center,double gamma){
 int k=blockIdx.x*BS+threadIdx.x;
 double d[NC]={};
 if(k<V){
  int x=k%M,y=k/M%n,w=k/M/n;
  int pos=cent(wrap(w-center));
  double ar,ai,pr,pii;
  harmonic(q,k,ar,ai);harmonic(p,k,pr,pii);
  double rho=-(pr*ai-pii*ar)/.2,amp=ar*ar+ai*ai;
  d[0]=rho;d[1]=rho*(.2*pos);
  for(int hop=1;hop<=5;hop+=4){
   int j=k+M*n*(wrap(w+hop)-w);
   double br,bi;
   harmonic(q,j,br,bi);
   double flux=(hop==1?K:1.)*(1-gamma*(b[k]+b[j]))*(ar*bi-ai*br);
   d[2]+=flux*.2*(cent(wrap(wrap(w+hop)-center))-pos);
   d[3]+=flux*.2*hop;
  }
  d[4]=fabs(rho);d[5]=amp;d[6]=amp*.2*pos;
  int r2=radius2(x,y,wrap(w-center));
  d[7]=amp*.04*r2;
  d[8]=rho*(b[k+M*n*(wrap(w+5)-w)]-b[k+M*n*(wrap(w-5)-w)])*.5;
  d[9]=r2>75*75?fabs(rho):0.;
  d[10]=rho*.04*r2;
  for(int c=0;c<NC;c++)d[c]*=(x>0&&x<H?2:1);
 }
