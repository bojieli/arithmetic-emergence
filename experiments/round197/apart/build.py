from pathlib import Path
s=Path('send.cpp').read_text()
cpp=s[:s.index('int main')]+'''int main(){
 cout<<setprecision(17);
 int d,q,a,b,C0,D0,mask,length,nt; double gam,phi,eta,t1,t2,amp,shift;
 while(cin>>d>>q>>a>>b>>C0>>D0>>mask>>length>>nt>>gam>>phi>>eta>>t1>>t2>>amp>>shift){
 int law=1,range=14,L=length*5*d,B=L/2+range;
 double e=1./d,k=K*e*e,h=1+K-k,dt=.2*e;
''' +s[s.index(' using Row='):s.index(' auto ii=')]+'''
 const double rad=1.35;
 for(int w=range;w<range+L;w++){
  double X=(w-B)*dt;
  for(int slot=0;slot<4;slot++){
   if(!(mask&(1<<slot)))continue;
   int m=1+slot/2,col=m==1?a:C0,row=m==1?b:3*D0%5,dir=slot%2?1:-1;
   double x=X-dir*(3.*m+shift);
   if(abs(x)>=rad)continue;
   double s=tau*x/(4*rad),y=cos(s),f=y*y*y*y,df=-tau/rad*y*y*y*sin(s);
   for(int i=0;i<125;i++){
    int xx=i/25,yy=i/5%5,z=i%5;
    if(dir>0?yy!=row:(xx!=col||yy!=0))continue;
    double v=amp*cos((m==1?phi:eta)+delta*(m*z+(dir>0?mod(w-B):0))+(dir>0?(m==1?t1:t2):0));
    u[w][i]+=v*f;p[w][i]+=dir*c*v*df/H;
   }
  }
 }
''' +s[s.index(' array<array<int,4>,125> links;'):s.index(' Z h1[5]')]+'''
 for(int n=0;n<=nt;n++){
''' +s[s.index('  int lo=0,hi=2*range'):s.index('  if(n>=26*40')]+'''
  if(n%d==0){
    for(int w=B-2;w<=B+2;w++){
     double z=0;for(double t:av[w])z+=t;
     cout<<z/25<<" ";
    }
  }
  if(n==nt)break;
''' +s[s.index('  for(int w=lo+5;'):].rstrip()[:-1]+'''
 cout<<peak<<endl;
 }
}
'''
Path('apart.cpp').write_text(cpp)
