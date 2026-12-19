from pathlib import Path
s=Path('original.cpp').read_text().replace('V=N*N*5','V=N*5').replace('y<N','y<1').replace('y+N*w','w').replace('5*N*((w+shift','5*((w+shift').replace('5*((y+shift+N)%N-y)+','')
s=s[:s.index('struct Design')]+'''struct Design{int r,m,law;double amp,v[5];};
double propagate(const Design&d,int s,int t,int init,const Graph&bare,const Graph&E){
 Grid q(A),p(A),delta(V),b(V),src(V),back(A),lap(A),basis(A);
 double norm=0.;
 for(int w=0;w<N;w++)for(int x=0;x<5;x++)for(int z=0;z<5;z++){
  int j=x+5*w+V*z;
  double u=d.v[x]*cos(2*M_PI*w*d.m/N)*cos(2*M_PI*z*d.r/5);
  q[j]=d.amp*(s+t*(init==0)*u);p[j]=d.amp*(s+t*(init==1)*u);
  basis[j]=u;norm+=u*u;
 }
 for(int h=0;h<4;h++){
'''+s[s.index('  for(int i=0;i<V;i++){'):s.index('  if(h==39')]+'''
 }
 long double total=0.;
 for(int j=0;j<A;j++)total+=basis[j]*(init?p[j]:q[j]);
 return total/(norm*d.amp);
}
int main(){
 for(double&v:fp)cin>>v;
 int n;cin>>n;Graph bare(false),blend(true);cout<<setprecision(17);
 for(int i=0;i<n;i++){
  Design d;cin>>d.r>>d.m>>d.law>>d.amp;
  for(double&x:d.v)cin>>x;
  for(int sign:{-1,1}){
   double trace=0.;
   for(int t:{-1,1})for(int a=0;a<2;a++)trace+=.5*t*propagate(d,sign,t,a,bare,d.law?blend:bare);
   cout<<trace<<" ";
  }
  cout<<"\\n";
 }
}
'''
Path('direct.cpp').write_text(s)
