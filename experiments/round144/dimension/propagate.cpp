#include "shared.inc"
  Z out[2]{};
  for(int i=0;i<num;i++){
   double x,y,t,re,im;cin>>x>>y>>t>>re>>im;
   double L=disp(x)+disp(y)+k*(2*cos(x)+2*cos(y)-t);
   Z tmp[2]{};
   for(auto& a:modes){
    auto [p,q]=map4(L+a.L);
    for(int m=0;m<2;m++)tmp[m]+=p*a.u[m]+q*a.p[m];
   }
   for(int m=0;m<2;m++)out[m]+=Z(re,im)*tmp[m];
  }
  cout<<n<<" "<<s<<" "<<num;
  for(auto z:out)cout<<" "<<z.real()<<" "<<z.imag();
  cout<<endl;
 }
}
