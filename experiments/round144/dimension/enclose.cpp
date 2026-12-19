#include "shared.inc"

  constexpr int J=5;
  struct Entry{double inner[2]{};Z ring[2][J]{};};
  auto box=[](int i,double x){return abs(x)<1e-15?2*i+1:sin((i+.5)*x)/sin(.5*x);};
  vector<Entry> B(modes.size());
  for(int i=0;i<num;i++){
   double x,y,weight;cin>>x>>y>>weight;
   if(!n)continue;
   double ring[J],size[J];
   for(int l=0;l<J;l++){
    int a=32*(l+1),b=a+32;
    size[l]=sq(2*b+1)-sq(2*a+1);
    ring[l]=(box(b,5*x)*box(b,5*y)-box(a,5*x)*box(a,5*y))/size[l];
   }
   vector<array<Z,2>> values(modes.size());
   for(int z=0;z<5;z++){
    double t,re,im;cin>>t>>re>>im;
    double L=disp(x)+disp(y)+k*(2*cos(x)+2*cos(y)-t);
    for(int j=0;j<(int)modes.size();j++){
     auto& a=modes[j];
     auto [p,q]=map4(L+a.L);
     for(int m=0;m<2;m++)values[j][m]+=Z(re,im)*(p*a.u[m]+q*a.p[m]);
    }
   }
   for(int j=0;j<(int)modes.size();j++)for(int m=0;m<2;m++){
    auto z=values[j][m];B[j].inner[m]+=weight*norm(z);
    for(int l=0;l<J;l++)B[j].ring[m][l]+=weight*ring[l]*z;
   }
  }
  if(!n)continue;
  for(int m=0;m<2;m++){
   double inner=0,outer=0;
   for(auto &b:B){
    inner+=b.inner[m]*65*65;
    for(int l=0;l<J;l++){
     int a=32*(l+1),d=a+32;
     outer+=norm(b.ring[m][l])*(sq(2*d+1)-sq(2*a+1));
    }
   }
   cout<<n<<" "<<s<<" "<<m<<" "<<inner<<" "<<outer<<" "<<inner/(inner+outer)<<endl;
  }
 }
}
