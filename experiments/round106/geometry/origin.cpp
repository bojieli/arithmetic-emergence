#define TEMPERED
#include "heat.cpp"
int main(int argc,char**argv){

 scale=atoi(argv[1]);double damp=atof(argv[2]);
 double y=exp(-damp);
 double a0=2+h*h*(.2*log(A)-.8),b0=2+h*h*(.2*log(B)-.8);
 double delta=(a0-b0)/2;
 double u=sqrt(2+delta*delta+sqrt(4+4*delta*delta+2*(cosh(damp)-1)));
 double mu=(u-(a0+b0)/2)/(h*h);
 double a=u+delta,b=u-delta;
 double pref=(a*b*b-a-b)/(2*y*(a+b)*(a*b-2));
 cerr<<"mu "<<setprecision(17)<<mu<<" pref "<<pref<<endl;
 cout<<setprecision(17);
 int d,compact;string name;
 while(cin>>name>>d>>compact){
  vector<double> w(d);for(auto &z:w)cin>>z;
  int n=264*scale;
  double dx=13.2/n;
  int nt=(d==2?6:(d==3?36:216));
  int count;cin>>count;
  vector<int> offs(count),xi(count);
  for(int i=0;i<count;i++)cin>>offs[i]>>xi[i];
  vector<double> acc(count*4);
  for(int j=0;j<=n;j++){
   double t=exp(-4+j*dx);
   double sw=pref*dx*t*exp(-t*mu)*((j==0||j==n)?1:(j%2?4:2))/3.;
   vector<array<double,6>> vals;
   for(int k=1;k<d;k++)vals.push_back(transverse(w[k]*t,compact&&k==d-1));
   vector<double> tran(nt,sw);
   for(int idx=0;idx<nt;idx++){
    int code=idx;
    for(int k=0;k<d-1;k++,code/=6)tran[idx]*=vals[k][code%6];
   }
   for(int r=0;r<4;r++){
    double ray[111]={};
    for(int x=-55;x<=55;x++)ray[x+55]=along(t*w[0],120*(r+1)-x);
    for(int i=0;i<count;i++)acc[4*i+r]+=tran[offs[i]]*ray[xi[i]+55];
   }
  }
  for(int i=0;i<count;i++){
   cout<<name<<" "<<offs[i]<<" "<<xi[i];
   for(int r=0;r<4;r++)cout<<" "<<acc[4*i+r];
   cout<<'\n';
  }
  cout.flush();
 }
}
