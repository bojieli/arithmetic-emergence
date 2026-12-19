#include "cell.hpp"
struct Point{V u,w,bare,ctrl;};
struct Result{double ch=0,peak=0,low=1,loop=0;};
Result integrate(const vector<vector<Point>>& pts,int m,int n,int k){
 auto get=[&](int x,int y)->const V&{
  const auto&p=pts[x][y];if(k==0)return p.u;if(k==1)return p.w;if(k==2)return p.bare;return p.ctrl;
 };
 Result a;
 auto link=[&](int i,int j,int x,int y){
  Z z=dot(get(i,j),get(x,y));a.low=min(a.low,abs(z));return unit(z);
 };
 Z block=1;
 for(int i=0;i<n;i++)for(int j=0;j<m*n;j++){
  Z z=link(i,j,i+1,j)*link(i+1,j,i+1,j+1)*link(i+1,j+1,i,j+1)*link(i,j+1,i,j);
  a.ch+=arg(z)/tau;a.peak=max(a.peak,abs(arg(z)));
  if(j<n)block*=z;
 }
 a.loop=arg(block);return a;
}
int main(){
 ofstream out("meshes.txt"),ed("edges.txt");
 out<<setprecision(12);ed<<setprecision(16);
 out<<"m r N offset C_emb C_seam_transport C_bare C_ctrl W_emb W_seam W_bare W_ctrl min_emb min_bare max_face_emb max_face_bare\n";
 double worst=0,rounding=0;
 for(int m:{3,5,7,9,11})for(int r=-m/2;r<=m/2;r++)if(gcd(m,r)==1){
  double h=tau/m;int s=inv(m,r);Z target=cis(-h*s);
  if(r>0)for(double x:{0.,h/2}){
   auto en=cell(m,r,x,x).e;ed<<m<<" "<<r<<" "<<(x==0?4:-4);
   for(auto i=en.rbegin();i!=en.rend();++i)ed<<" "<<4-*i;ed<<"\n";
  }
  for(int n:{1,4,8,16})for(int shift:{0,1}){
   vector<vector<Point>> pts(n+1,vector<Point>(n*m+1));
   for(int i=0;i<=n;i++)for(int j=0;j<=n*m;j++){
    double x=h*(i/double(n)+.137*shift),y=h*(j/double(n)+.423*shift);
    auto a=cell(m,r,x,y),b=cell(m,r,x,y,true);
    V v=b.v,ctl(m);ctl[0]=1;
    for(int l=0;l<m;l++){
     serr=max(serr,abs(a.e[l]-b.e[l]));
     v[l]*=cis(-l*x+sin(i*3.783+j*6.217));
    }
    overr=max(overr,abs(abs(dot(a.v,v))-1));
    pts[i][j]={a.v,v,b.v,ctl};
   }
   out<<m<<" "<<r<<" "<<n<<" "<<shift;
   Result t[4];
   for(int k=0;k<4;k++){
    t[k]=integrate(pts,m,n,k);
    out<<" "<<t[k].ch;
    rounding=max(rounding,abs(t[k].ch-round(t[k].ch)));
    if(k<2)worst=max(worst,abs(cis(t[k].loop)-target));
   }
   for(auto&u:t)out<<" "<<u.loop;
   out<<" "<<t[0].low<<" "<<t[2].low<<" "<<t[0].peak<<" "<<t[2].peak<<"\n";
  }
 }
 cout<<setprecision(9)<<"residual "<<err<<" energy_match "<<serr<<" projector_overlap "<<overr<<" loop_error "<<worst<<" integer_error "<<rounding<<"\n";
 if(max({err,serr,overr,worst,rounding})>1e-8)return 1;
}
