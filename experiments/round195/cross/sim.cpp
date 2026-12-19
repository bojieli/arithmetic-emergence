#include "tile.inc"
int main(int argc,char**argv){
 double target[8],tol;for(double &t:target)cin>>t;cin>>tol;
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
  Z kernel[4][25];
  for(int k=0;k<4;k++)for(int w=0;w<5;w++)for(int z=0;z<5;z++)kernel[k][5*w+z]=polar(.08,-delta*((1+k/2)*z+(k%2)*w));
  double saved[4];
  auto detector=[&](const V& field){
    Z values[4][25];
    double power[4]={},four[4]={};
    for(int xy=0;xy<25;xy++)for(int k=0;k<4;k++){
     Z x{};
     for(int j=0;j<25;j++)x+=field[25*xy+j]*kernel[k][j];
     values[k][xy]=x;power[k]+=norm(x);four[k]+=norm(x)*norm(x);
    }
    double total=0,t=0;
    for(double v:power)total+=v;
    if(total==0)return 1.;
    for(int k=0;k<4;k++){if(power[k]<1e-8*total)return 1.;t+=pow(four[k]/(power[k]*power[k])-target[2*k],2);
     double lap=0;
     for(int x=0;x<5;x++){
      Z shift=polar(1.,delta*(k/2+1)*q*x);
      for(int y=0;y<5;y++){
       Z v=values[k][5*x+y];
       lap+=norm(v-values[k][5*((x+1)%5)+y])+norm(v-shift*values[k][5*x+(y+1)%5]);
      }
     }
     t+=pow(lap/(8*power[k])-target[2*k+1],2);}
    for(int k=0;k<4;k++)saved[k]=power[k];
    return sqrt(t);
  };
  double at=0,other=5;int closest=-1;
  for(int n=0;n<=nt;n++){
   double err=detector(u);
   if(err<tol){Z ans=world.signal(u);cout<<n<<" "<<real(ans)<<" "<<imag(ans)<<" ";for(double v:saved)cout<<v<<" ";}
   if(n==797)at=err;
   else if(err<other){other=err;closest=n;}
   if(n==nt)break;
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
  }
  cout<<at<<" "<<other<<" "<<closest<<endl;
 }
}
