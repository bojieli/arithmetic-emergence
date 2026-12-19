constexpr double cuts[]={12,24,36,48,64,80,96,120,160,220,320,480,720,960,1.e8};
constexpr int bins=sizeof(cuts)/sizeof(*cuts),cols=8;
void measure(V&data,double t){
 constexpr double nodes[]={-.8611363115940526,-.3399810435848563,.3399810435848563,.8611363115940526},wg[]={.34785484513745385,.6521451548625461,.6521451548625461,.34785484513745385};
 double acc[4][bins][cols]={};
 int b=0;
 for(int i=1;i<L-2;i++){
  double r=i*h;
  if(r*.712768189823743>cuts[b])b++;
  double V0=data[L+i],K=data[2*L+i],G=data[3*L+i],H=data[4*L+i],v=data[5*L+i],g=data[6*L+i],k=K-v*v,s=G-g*g,a=H-v*g;
  if(K+G+V0==0)continue;
  for(int m=0;m<4;m++){
   double w=(m+1)*150,lo=max(-1.,(t-225-w)/r),hi=min(1.,(t-225)/r),d=hi-lo;
   auto o=acc[m][b];
   if(!m){
    o[4]+=h*r*r*(.5*(k+s)+V0);
    o[5]+=h*r*r*(-a);
    o[6]+=h*r*r*r*r*(.5*(k+s)+V0);
    o[7]+=h*r*r*(.5*(K+G)+V0);
   }
   if(d<=0)continue;
   for(int j=0;j<4;j++){
    double mu=lo+.5*(1+nodes[j])*d,u=(t-225-r*mu)/w;
    double weight=.25*h*wg[j]*d*r*r;
    double p=30*u*u*(1-u)*(1-u)/w,pp=60*(1-6*u+6*u*u)/(w*w*w);
    double C=.5*weight*r*r*(1-mu*mu)*pp;
    o[0]+=C*(k+2*mu*a+mu*mu*s);
    o[1]+=C*(v+mu*g)*(v+mu*g);
    o[2]+=weight*p*(K-mu*mu*G-2*V0);
    o[3]+=weight*p*(k-mu*mu*s-2*V0);
   }
  }
 }
 fwrite(acc,8,4*bins*cols,stdout);
}
