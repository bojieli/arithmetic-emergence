#include "tile.inc"
int main(int argc,char**argv){
 int a,b,c,d,q,prep,mask,nt;double gam,x,y,theta,B,D,amp;
 const double e=1./atoi(argv[1]),h=.2*e,delta=tau/5;
 cout<<setprecision(17);
 while(cin>>a>>b>>c>>d>>q>>prep>>mask>>nt>>gam>>x>>y>>theta>>B>>D>>amp){
  double W[8];for(double &v:W)cin>>v;
  Tile world(0,0,q,gam);V u{},p{};
  for(int m:{1,2}){
   int col=m==1?a:c,row=m==1?b:3*d%5;
   double phi=m==1?x:y,scale=m==1?B:D;
   int zshift=0;
   for(int j=0;j<5;j++){
    int off=4*(m-1);
    for(int w=0;w<5;w++)for(int z=0;z<5;z++){
     if((mask&(1<<(2*m-2)))&&(prep!=-1||!j))
       {double a=amp*cos(phi+delta*m*z);u[id(col,j,w,z)]+=a*W[off];p[id(col,j,w,z)]+=a*W[off+1];}
     if(mask&(1<<(2*m-1)))
       {double a=amp*cos(phi+B+delta*(m*z+w)+(m==2?theta:0));u[id(j,row,w,z)]+=a*W[off+2];p[id(j,row,w,z)]+=a*W[off+3];}
    }
    zshift=(zshift+prep*col+5)%5;
   }
  }
  Z start=world.signal(u);
  for(int n=0;n<nt;n++){
   double gn=g[n%4],gn1=g[(n+1)%4];
   V f=world.drift(u,gn,e*e),corr{},six{},adj{};
   world.filter(u,corr,e*e);
   for(int j=0;j<N;j+=5){
    double s=gn*(world.mean(u,j)-corr[j]);
    for(int l=j;l<j+5;l++)six[l]=pow(e,4)*pow(s,5)/gn;
   }
   world.filter(six,adj,e*e);
   for(int i=0;i<N;i++){
    if(abs(u[i]*gn*e)>1)abort();
    p[i]+=h*(n?1:.5)*(f[i]-gn*gn*(six[i]-adj[i]));
    u[i]+=h*p[i]/(gn*gn1);
   }
   if(n+1>=nt-1){
    for(int w=0;w<5;w++){long double sum=0;for(int x=0;x<5;x++)for(int y=0;y<5;y++)for(int z=0;z<5;z++)sum+=u[id(x,y,w,z)];cout<<double(sum/125)<<" ";}
    Z obs=world.signal(u);
    cout<<real(obs)<<" "<<imag(obs)<<" ";
   }
  }
  Z ans=world.signal(u);
  cout<<real(start)<<" "<<imag(start)<<" "<<real(ans)<<" "<<imag(ans)<<'\n';
 }
}
