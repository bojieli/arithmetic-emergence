// The wrapper copies the Factor and Cell definitions from spectral.cpp.
struct Basis {
 double root[5];
 Cell col[5];
 Basis(double kx,double ky,int twist) {
   if(!twist){
    for(int h=0;h<5;h++){
      root[h]=2*cos(kx+tau*h/5)+2*cos(ky);
      for(int j=0;j<5;j++)col[h][j]=polar(1/sqrt(5.),tau*h*j/5);
    }
    return;
   }
   double a=15-10*cos(tau/5),b=2*(cos(5*kx)+cos(5*ky));
   double lo=sqrt(3-sqrt(9-a/5)),hi=sqrt(3+sqrt(9-a/5));
   double e[6]={-4,-hi,-lo,lo,hi,4};
   for(int r=0;r<5;r++){
     double l=e[r],h=e[r+1];assert(poly(l,a,b)*poly(h,a,b)<0);
     for(int j=0;j<60;j++){
       double mid=.5*(l+h);if(poly(mid,a,b)*(r%2?-1:1)<0)l=mid;else h=mid;
     }
     root[r]=.5*(l+h);
   }
   for(int r=0;r<5;r++){
     for(int seed=0;seed<5;seed++){
      Cell v{};v[seed]=1.;
      for(int s=0;s<5;s++)if(s!=r){
        v=apply(v,kx,ky,root[s]);
        for(Z &x:v)x/=root[r]-root[s];
      }
      double n=0;for(Z x:v)n+=norm(x);
      if(n>.03){
        for(int h=0;h<5;h++)col[r][h]=v[h]/sqrt(n);
        break;
      }
     }
   }
   for(int r=0;r<5;r++)for(int s=0;s<5;s++){
     Z a{};for(int h=0;h<5;h++)a+=conj(col[r][h])*col[s][h];
     assert(abs(a-double(r==s))<1e-10);
   }
 }
};
struct Pair{Cell u{},p{};};
struct Evolution {
 const Basis &basis;
 double theta[5],odd[5],cross[5];
 Evolution(const Basis&b,double x,double y,double w):basis(b){
   for(int h=0;h<5;h++){
     double L=K*(6-b.root[h]-2*cos(w))+6-2*cos(5*x)-2*cos(5*y)-2*cos(5*w);
     double a=2+.04*(.2*log(84.79318771573914)-.8-L),d=2+.04*(.2*log(35.209983648649875)-.8-L);
     double m00=a*a*(d*d-1)-2*a*d+1,m01=a+d-a*d*d;
     double c=.5*(m00+1-d*d);assert(abs(c)<1);
     theta[h]=acos(c);odd[h]=(m00-c)/sin(theta[h]);cross[h]=m01/sin(theta[h]);
   }
 }
 Pair operator()(int steps,const Pair&in)const{
   if(!steps)return in;assert(steps%4==0);
   Pair ans;
   for(int h=0;h<5;h++){
      Z x{},y{};
      for(int i=0;i<5;i++){Z e=conj(basis.col[h][i]);x+=e*in.u[i];y+=e*in.p[i];}
      double t=steps/4*theta[h],a=cos(t),b=sin(t);
      Z u=(a+b*odd[h])*x+b*cross[h]*y,p=(a-b*odd[h])*y-b*cross[h]*x;
      for(int i=0;i<5;i++){
        Z e=basis.col[h][i];ans.u[i]+=e*u;ans.p[i]+=e*p;
      }
   }
   return ans;
 }
};
struct Moment{
 double total=0,action=0;
 Z harmonics[4]{};
 Cell lag[4]{};
 void add(const Pair&z,int j,int d=1){
   for(int h=0;h<5;h++){
     total+=norm(z.u[h]);action+=imag(conj(z.u[h])*z.p[h]);
     for(int l=1;l<=d&&l<=j;l++)harmonics[l-1]+=lag[(j-l)%4][h]*conj(z.u[h]);
   }
   lag[j%4]=z.u;
 }
 void print(int d=1){
   printf(" %.17g %.17g",total,action);
   for(int h=0;h<d;h++)printf(" %.17g %.17g",real(harmonics[h])/total,imag(harmonics[h])/total);
   printf("\n");
 }
};
int main(){
 int m,d,twist;double N,q,v,width,p1,p2;
 cin>>m>>d>>twist>>N>>q>>v>>width>>p1>>p2;
 Cell shape{};for(Z&z:shape){double re,im;cin>>re>>im;z=Z(re,im);}
 Factor x(m,5,0,0,width,shape),y(m,1,0,0,width,{1.}),w(2*m,1,q,v,width,{1.});
 double lost=0.;Z prev(p1,p2);
 for(int j=0;j<=1;j++)for(int mask=1;mask<8;mask++)
    lost+=(mask&1?x.outside:x.inside)[j]*(mask&2?y.outside:y.inside)[j]*(mask&4?w.outside:w.inside)[j]*(j?norm(prev):1.);
 auto round4=[](double t){return int(round(t/4))*4;};
 int n2=round4(2*N);
 int times[7]={0,round4(N*.5),round4(N/3),round4(2*N/3),round4(N/4),round4(3*N/4),n2};
 Moment rat[7];vector<Moment> rows(d*(d+1)*3);
 auto rec=[&](int a,int b,int k)->Moment&{return rows[3*(a*(d+1)+b+d/2)+k];};
 for(int i=0;i<(int)x.k.size();i++){
   int bmax=d/2;
   vector<Basis> bases;
   for(int j=-bmax;j<int(y.k.size())+bmax;j++)bases.emplace_back(x.k[i],y.k[0]+tau*j/m,twist);
   for(int k=0;k<(int)w.k.size();k++){
     vector<Evolution> evolution;
     for(int j=-bmax;j<int(y.k.size())+bmax;j++)evolution.emplace_back(bases[j+bmax],x.k[i],y.k[0]+tau*j/m,w.k[k]);
     for(int j=0;j<int(y.k.size());j++){
       Pair r;
       for(int h=0;h<5;h++){
         r.u[h]=x.coef[0][i][h]*y.coef[0][j][0]*w.coef[0][k][0];
         r.p[h]=prev*x.coef[1][i][h]*y.coef[1][j][0]*w.coef[1][k][0];
       }
       auto &normal=evolution[j+bmax];
       for(int h=0;h<7;h++)rat[h].add(normal(times[h],r),j,4);
       for(int a=0;a<d;a++){
        int t=round4(a*N/d);
        for(int b=-bmax;b<=bmax;b++){
          auto &shifted=evolution[j+bmax-b];
          rec(a,b,0).add(normal(t,shifted(-t,r)),j);
          rec(a,b,1).add(normal(t,shifted(n2-t,r)),j);
          rec(a,b,2).add(evolution[j+bmax+b](t,r),j);
        }
       }
     }
   }
 }
 printf("C %.17g %.17g %d\n",N,lost,n2);
 for(int h=0;h<7;h++){printf("I %d %d",h,times[h]);rat[h].print(4);}
 for(int a=0;a<d;a++)for(int b=-d/2;b<=d/2;b++)for(int k=0;k<3;k++){
    printf("E %d %d %d %d",a,b,k,round4(a*N/d));rec(a,b,k).print();
 }
}
