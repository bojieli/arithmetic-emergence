#include <cmath>
#include <vector>
#include <cstdio>
#include <cstdlib>
#include <algorithm>
using V=std::vector<double>;
int main(int argc,char**argv){
 int n=atoi(argv[1]),rate=atoi(argv[2]),T=atoi(argv[3]);
 FILE*fp=fopen(argv[4],"rb");
 bool dense=argv[4][0]=='c';
 V H(n*n);
 std::vector<int> idx(n*6);
 if(dense)fread(H.data(),8,n*n,fp);else fread(idx.data(),4,n*6,fp);
 fclose(fp);
 double dt=1./rate;
 auto apply=[&](const V&x,V&y){
   for(int i=0;i<n;i++){
     if(dense){double sum=0;for(int j=0;j<n;j++)sum+=H[i*n+j]*x[j];y[i]=sum;}
     else {int*e=idx.data()+6*i;y[i]=(6*x[i]-x[e[0]]-x[e[1]]-x[e[2]]-x[e[3]]-x[e[4]]-x[e[5]])*.125;}
   }
 };
 V a(n),b(n),prev(n),old(n),u(n),v(n),w(n),a2(n);
 double eps[]={.0001,-.0001,.000025,-.000025,.00000625,-.00000625};
 V state[6],last[6];
 for(int j=0;j<6;j++){state[j].resize(n);last[j].resize(n);}
 V weights(800); FILE *wf=fopen(argv[5],"rb");fread(weights.data(),8,800,wf);fclose(wf);
 for(int s=-800*rate;s<=T*rate;s++){
   if(s>=0&&s%rate==0){
     double y[]={a[0],b[0],state[0][0],state[1][0],state[2][0],state[3][0],state[4][0],state[5][0]};
     fwrite(y,8,8,stdout);
   }
   double kick=s<0&&s%rate==0?dt*weights[800+s/rate]:0;
   apply(a,u);apply(b,v);
   for(int i=0;i<n;i++)a2[i]=a[i]*a[i];
   apply(a2,w);
   for(int i=0;i<n;i++){
      prev[i]=2*a[i]-prev[i]-dt*dt*u[i];
      old[i]=2*b[i]-old[i]-dt*dt*(v[i]+a[i]*u[i]+.5*w[i]);
   }
   prev[0]+=kick;
   a.swap(prev);b.swap(old);
   for(int j=0;j<6;j++){
     auto &x=state[j],&z=last[j];
     for(int i=0;i<n;i++)a2[i]=x[i]*(2+x[i]);
     apply(a2,u);
     for(int i=0;i<n;i++)z[i]=2*x[i]-z[i]-dt*dt*(.5*(1+x[i])*u[i]);
     z[0]+=kick*eps[j]; x.swap(z);
   }
 }
}
