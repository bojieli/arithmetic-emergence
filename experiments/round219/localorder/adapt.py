from pathlib import Path
s=Path('../../round217/nine/field.cpp').read_text().split('int main()')[0]
s=s.replace('3240*M','4000*M').replace('180*M','200*M').replace('18','20').replace('(z+252)%M','(z%M+M)%M')
s=s[:s.index(' if(abs(a)==2)')]+''' if(abs(a)==2){y+=a/2;z+=flip*x*(a/2);}
 if(abs(a)==3)w+=a/3;
'''+s[s.index(' return no(x,y,w,z);'):]
print(s+'''
int main(){
 cout<<setprecision(17);
 for(int r:{1,2,5,10})if(M==r||M==10){
  auto a=make_unique<Graph>(M/r);
  for(double amp:{0.,.01,-.01,.47,-.47}){
   State s{};s.u[0]=amp?amp:1.;cout<<M<<" "<<r<<" "<<amp;
   for(int n=0;n<=140;n++){
    cout<<" "<<s.u[0]/(amp?amp:1.);
    if(n==140)break;
    if(amp)a->advance(s,n,.032);
    else{
     for(int i=0;i<S;i++)s.p[i]-=dt*(n?1.:.5)*g[n%4]*g[n%4]/(eps*eps)*a->lap(s.u,i);
     for(int i=0;i<S;i++)s.u[i]+=dt*s.p[i]/(g[n%4]*g[(n+1)%4]);
    }
   }
   cout<<endl;
  }
 }
}
''')
