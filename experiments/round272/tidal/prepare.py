from pathlib import Path
s=Path('original.cpp').read_text().replace('double amp,v[5]','double amp,za,ya,zb,yb,v[5]')
s=s[:s.index('double propagate(')]+'''array<Z,4> propagate(const Design&d,int s,int t,const Graph&bare,const Graph&E){
 Grid q(A),p(A),delta(V),b(V),src(V),back(A),lap(A);
 vector<Z> basis(A);
 for(int w=0;w<N;w++)for(int x=0;x<5;x++)for(int z=0;z<5;z++){
  int j=x+5*w+V*z;
  double phase=2*M_PI*w/N;
  Z v=polar(d.v[x],phase*d.m+2*M_PI*z*d.r/5);
  Z g=polar(1.,phase);
  q[j]=d.amp*(s*g.real()+t*v.real());p[j]=d.amp*(s*(g*Z(d.zb,d.yb)).real()+t*(v*Z(d.za,d.ya)).real());
  basis[j]=2.*conj(v*g)/(5.*N);
 }
 array<Z,4> out;
 for(int h=0;h<80;h++){
'''+s[s.index('  for(int i=0;i<V;i++){'):s.index('  swap(q,p);')]+'''
  swap(q,p);
  if(h==38||h==39||h==78||h==79){
   Z total=0.;
   for(int j=0;j<A;j++)total+=basis[j]*q[j];
   out[(h>=78?2:0)+(h%40==39?1:0)]=total;
  }
 }
 return out;
}
int main(){
 for(double&v:fp)cin>>v;
 int n;cin>>n;Graph bare(false),blend(true);cout<<setprecision(17);
 for(int i=0;i<n;i++){
  Design d;cin>>d.r>>d.m>>d.law>>d.amp>>d.za>>d.ya>>d.zb>>d.yb;
  for(double&x:d.v)cin>>x;
  array<Z,4> vals{};
  for(int s:{-1,1})for(int t:{-1,1}){
   auto out=propagate(d,s,t,bare,d.law?blend:bare);
   for(int j=0;j<4;j++)vals[j]+=double(s*t)*out[j]/(4*gam*d.amp*d.amp);
  }
  for(Z z:vals)cout<<z.real()<<" "<<z.imag()<<" ";
  cout<<"\\n";
 }
}
'''
Path('direct.cpp').write_text(s)
