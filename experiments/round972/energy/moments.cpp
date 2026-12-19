void moments(Row& F,Row& P,int*weights){
 // Late windows where incoming plane vanishes throughout this region.
 int nr=lround(68/h)+1;
 V out(nr*9),a(N*L),b(N*L),m(N*L),q(N*L);
 for(int j=0;j<N*L;j++){a[j]=F.f[j]*(2+F.f[j]);b[j]=(1+F.f[j])*P.f[j];}
 graph(a,m);graph(b,q);
 auto grad=[&](double* p,int i){return (8*(p[i+1]-p[abs(i-1)])-(p[i+2]-p[abs(i-2)]))/(12*h);};
 for(int k=0;k<N;k++)for(int i=0;i<nr;i++){
  int j=k*L+i;double r=i*h,x=F.f[j],u=P.f[j],g=.5*(1+x)*m[j];
  double *f=&F.f[k*L],*p=&P.f[k*L];
  double fr=grad(f,i),ur=grad(p,i),lap5=i?lap(p,i)+2*ur/r:lap(p,i)*5./3.;
  double ft=(x-F.v[j])/dt+.5*dt*(lap(f,i)-g);
  double ut=(u-P.v[j])/dt+.5*dt*(lap5-.5*u*m[j]-(1+x)*q[j]);
  double K=.5*(fr*fr+ft*ft),V0=a[j]*m[j]/8,df=u+r*ur;
  double sums[]={K+V0,-fr*ft,K-V0,
     -ft*(u+r*ur/3)-fr*r*ut/3,
     r*(r*ft*ut+fr*df+r*g*u)/3,
     -r*ut*fr-ft*df,
     fr*(u+r*ur/3)+r*(ft*ut-g*u)/3,
     ft*ft,fr*fr};
  for(int l=0;l<9;l++)out[i*9+l]+=weights[k]*sums[l]/125.;
 }
 fwrite(out.data(),8,out.size(),stdout);
}
